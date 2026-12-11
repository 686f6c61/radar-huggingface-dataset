# drakarah/gemma-4-E4B-it-GPTQ-INT4

## Resumen

Gemma 4 E4B IT GPTQ INT4 es una re-cuantización del checkpoint oficial `google/gemma-4-E4B-it-qat-w4a16-ct` de Google, publicada por el usuario drakarah. El modelo original es un transformer instruction-tuned de la familia Gemma 4, entrenado con quantisation-aware training (QAT) en formato w4a16 con grupo 32; esta versión lo re-cuantiza a INT4 con grupo 128 mediante GPTQ para adaptarlo a los kernels INT4 de TensorRT Edge-LLM, orientados a despliegue en dispositivos NVIDIA Jetson. Además, se han eliminado las torres de visión y audio, dejando un modelo estrictamente texto-a-texto.

El checkpoint resultante tiene 8.134.102.058 parámetros en safetensors (aproximadamente 8,1 mil millones), lo que sugiere una arquitectura con embedding por capa u otras estructuras que elevan el recuento por encima de los 4B nominales que sugiere el sufijo "E4B". El objetivo declarado es permitir que el builder de Edge-LLM lea directamente pesos ya cuantizados en el dispositivo, sin necesidad de cuantizar en tiempo de ejecución, lo que reduce requisitos de memoria y simplifica el despliegue en hardware edge.

La relevancia de esta ficha es doble: por un lado, documenta una receta reproducible de cuantización GPTQ sobre un modelo QAT de Google; por otro, ofrece métricas concretas de rendimiento en Jetson AGX Orin (86,6% en HumanEval pass@1 greedy y unos 31 tok/s en decodificación), lo que lo convierte en una referencia útil para quienes despliegan LLMs en entornos embebidos con TensorRT Edge-LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), sin torres de visión ni audio |
| Parametros totales | 8.134.102.058 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa max-input-len 2048 y max-kv-cache-capacity 32768) |
| Tipos de cuantizacion | INT4 GPTQ, grupo 128, simetrico; pesos empaquetados en layout GPTQ de Edge-LLM; base QAT w4a16 grupo 32 |
| Idiomas soportados | no disponible de forma oficial; los datos de calibracion son neerlandes, ingles, frances y codigo |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout GPTQ para TensorRT Edge-LLM) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it-qat-w4a16-ct`, un transformer decoder-only instruction-tuned de la familia Gemma 4, entrenado por Google con quantisation-aware training en w4a16 con grupo 32. Sobre ese checkpoint, el autor aplica un pipeline de cuatro pasos: primero elimina las torres multimodales (`strip_multimodal`), después des-cuantiza los pesos QAT a bf16 de forma exacta, a continuación ejecuta GPTQ capa por capa sobre las 343 capas lineales del decoder (atención, MLP y proyecciones de embedding por capa) con grupo 128 simétrico y 256 muestras de calibración de 1.024 tokens (Wikipedia en neerlandés, inglés, francés y código fuente), y finalmente reempaqueta al layout GPTQ de Edge-LLM de forma bit-exacta (error cuadrático relativo medio 0,0 según `conversion_report.json`).

Adicionalmente se realiza una pasada GPTQ separada para la cabeza de salida contra el cuerpo ya cuantizado, con un error relativo de salida de 0,00098 (frente a 0,00207 con round-to-nearest), según `head_gptq_report.json`. La receta completa está publicada en el repositorio PoC `drakarah/faster-llm-poc` (`poc/lib.sh`, `quantise_gemma4`, `poc/tools/`). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en el proceso original de Google; esos datos corresponden a la model card de `google/gemma-4-E4B-it-qat-w4a16-ct`, no incluida aquí.

## Capacidades

- Generación de texto en formato texto-a-texto (la entrada y la salida son exclusivamente texto; se han eliminado las torres de visión y audio).
- Razonamiento y generación de código: el benchmark reportado es HumanEval, lo que confirma capacidad funcional en programación.
- Instrucciones multi-turno: el sufijo `it` del modelo base indica instruction tuning.
- Soporte de decodificación especulativa mediante el asistente MTP `google/gemma-4-E4B-it-assistant` (no incluido en el repo), con parámetros de drafter configurables (`--max-spec-draft-tokens`, `--spec-verify-tokens`).
- Capacidades multilingües: no documentadas oficialmente para esta versión; la calibración cubre neerlandés, inglés, francés y código, pero no se garantiza un comportamiento equivalente al modelo base en otros idiomas.
- No se documenta soporte explícito de tool calling, function calling ni modos de razonamiento extendido (thinking) en la información proporcionada.

## Casos de uso

- Despliegue en dispositivos edge NVIDIA Jetson: el checkpoint está empaquetado para los kernels INT4 de TensorRT Edge-LLM y se ha medido en Jetson AGX Orin 32 GB (MAXN, single stream, greedy) con unos 31 tok/s de decodificación y 1.338 tok/s de prefill en frío a 1,5k tokens, lo que lo hace adecuado para asistentes locales en robótica o vehículos.
- Generación de código en entornos con recursos limitados: el 86,6% de pass@1 en HumanEval (142/164) con decodificación greedy indica un rendimiento funcional para autocompletado y generación de funciones en IDE o pipelines locales sin GPU de datacenter.
- Asistentes conversacionales on-device: al ser un modelo instruction-tuned con ventana de contexto configurable (el ejemplo de despliegue usa 2.048 tokens de entrada y 32.768 de capacidad de KV cache), puede gestionar diálogos multi-turno en aplicaciones de atención al usuario embebidas.
- Procesamiento de texto en flujos de trabajo con latencia estricta: la decodificación especulativa con el asistente MTP permite reducir el tiempo por token en un solo stream, útil en interfaces de voz o agentes interactivos donde la latencia percibida importa.
- Prototipado de investigación en cuantización: la receta reproducible (des-cuantización exacta, GPTQ por capas, repack bit-exacto, informe de errores) sirve como base para estudiar el impacto de cambiar grupo 32 a grupo 128 en modelos QAT.
- Análisis y resumen de documentación técnica en inglés, francés o neerlandés: los datos de calibración cubren esos idiomas, por lo que el modelo mantiene calidad razonable en ellos, aunque no hay garantía formal de soporte multilingüe.
- Evaluación comparativa de kernels INT4: al estar empaquetado para Edge-LLM, permite medir el rendimiento de los kernels INT4 de NVIDIA frente a otras rutas de despliegue (llama.cpp, vLLM) en el mismo hardware.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval pass@1 | 142/164 (86,6%) | Greedy, Jetson AGX Orin, TensorRT Edge-LLM (árbol 0.12.1, asistente MTP como drafter) |
| HumanEval pass@1 (conversión GPTQ g128 previa) | 83,5% | Mismo benchmark, una ejecución greedy; el autor indica que la diferencia es ruido |
| Decodificación (código) | 35,8 tok/s | Jetson AGX Orin 32 GB, MAXN, single stream, greedy |
| Decodificación (prosa) | 26-33 tok/s | Jetson AGX Orin 32 GB, MAXN, single stream, greedy |
| Decodificación (media con árbol del asistente) | ~31 tok/s | Jetson AGX Orin 32 GB, MAXN, single stream, greedy |
| Prefill en frío | 1.338 tok/s a 1,5k tokens | Jetson AGX Orin 32 GB, MAXN |
| Error relativo de salida (cabeza) | 0,00098 | GPTQ de la cabeza contra cuerpo cuantizado; round-to-nearest da 0,00207 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la información disponible. El autor advierte que las cifras de HumanEval corresponden a una sola pasada greedy y que diferencias de pocos problemas son ruido estadístico.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 9,4 GB en safetensors; en INT4 con grupo 128 y 8,1B parámetros, la inferencia requiere aproximadamente 5-6 GB para pesos más overhead de KV cache y activaciones, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA Jetson AGX Orin 32 GB es el hardware de referencia medido; los kernels INT4 de TensorRT Edge-LLM están orientados a la plataforma Jetson.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el formato GPTQ de Edge-LLM es específico de esa herramienta y no es directamente cargable por llama.cpp o vLLM sin conversión.
- Opciones de despliegue: TensorRT Edge-LLM (fork `drakarah/TensorRT-Edge-LLM`, rama `dev`), mediante `tensorrt_edgellm.builder.cli` y `tensorrt_edgellm.server`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~31 tok/s de decodificación media en Jetson AGX Orin 32 GB (MAXN, single stream, greedy), 35,8 tok/s en código, 26-33 tok/s en prosa, y 1.338 tok/s de prefill en frío a 1,5k tokens.
- Decodificación especulativa: requiere el modelo asistente `google/gemma-4-E4B-it-assistant` (no incluido en el repo), con `--max-spec-verify-tokens 12` y `--max-spec-draft-tokens 6` en el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drakarah/gemma-4-E4B-it-GPTQ-INT4 | 8.134.102.058 | no disponible | INT4 GPTQ g128, layout Edge-LLM | apache-2.0 | Hugging Face (1 descarga) |
| google/gemma-4-E4B-it-qat-w4a16-ct | no disponible | no disponible | QAT w4a16 g32 | apache-2.0 (segun base) | Hugging Face (modelo base oficial) |
| google/gemma-4-E4B-it-assistant | no disponible | no disponible | no disponible | no disponible | Hugging Face (asistente MTP, no incluido) |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño o misma tarea edge) en la documentación proporcionada, por lo que no se puede establecer una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo estrictamente texto: no acepta entrada de imagen ni audio, ya que las torres multimodales fueron eliminadas deliberadamente.
- El asistente MTP `google/gemma-4-E4B-it-assistant` no está incluido en el repositorio; sin él se pierde la decodificación especulativa y el throughput medido no aplica.
- Los datos de calibración son texto general en neerlandés, inglés y francés más código; dominios alejados de esa distribución pueden degradarse más de lo que sugiere la cifra de HumanEval.
- Los resultados de HumanEval provienen de una sola ejecución greedy, por lo que no son estadísticamente robustos; el propio autor indica que diferencias de pocos problemas son ruido.
- No se documentan sesgos conocidos, riesgo de alucinación ni evaluaciones de seguridad para esta conversión; deben asumirse los del modelo base de Google, no incluidos en la información disponible.
- Restricciones de licencia: apache-2.0 según el modelo base, con la advertencia de que Gemma es una marca de Google y este checkpoint derivado no está respaldado por Google.
- El formato de pesos es específico del layout GPTQ de TensorRT Edge-LLM; no es directamente compatible con otros runtimes sin conversión.
- La cuantización INT4 con grupo 128 (frente al grupo 32 del QAT original) introduce un error adicional que el autor cuantifica en la cabeza de salida pero no de forma global.
- No hay información sobre longitud de contexto oficial del modelo base en esta ficha; el ejemplo de despliegue limita la entrada a 2.048 tokens y la KV cache a 32.768.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/drakarah/gemma-4-E4B-it-GPTQ-INT4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Asistente MTP: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Repositorio PoC con la receta de cuantización: https://github.com/drakarah/faster-llm-poc
- Fork de TensorRT Edge-LLM: `drakarah/TensorRT-Edge-LLM` (rama `dev`)
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
