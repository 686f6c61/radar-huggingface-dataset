# 1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

Repositorio GGUF de cuantización Q4_K_M del modelo de razonamiento DeepSeek-R1-Distill-Qwen-1.5B, publicado por 1bit-MONSTER como espejo de la cuantización de bartowski. No se ha recuantizado ni convertido el modelo: los ficheros son los mismos bytes de bartowski en la revisión `9cc28b17`, reetiquetados y con medidas de rendimiento propias en hardware AMD Strix Halo. El modelo base es un Qwen de 1.5B destilado a partir de DeepSeek-R1, pensado para tareas de razonamiento con longitud de contexto de 32K tokens (dato estándar del modelo base).

La relevancia práctica de este repositorio es doble: ofrece un GGUF de 1.1 GB (4 bits por peso, aproximadamente) que cabe en GPUs consumer modestas e incluso en CPU, y publica cifras de throughput medibles en una plataforma concreta (Ryzen AI Max+ 395 con GPU Radeon 8060S). El propio autor advierte de que la calidad de esta cuantización queda por debajo de su umbral interno del 95 % de coincidencia top-1 (registra el 87,3 % frente a F16), por lo que recomienda Q8_0 o superior si la calidad es prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen2, destilado de DeepSeek-R1) |
| Parametros totales | 1.777.088.000 (~1,78 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion del repositorio (el base Qwen2 soporta 32.768 tokens; sin mención explícita en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,1 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Cuantizacion origen | bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF @ 9cc28b17 |
| Descargas / likes | 832 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen2 denso de 1,78 mil millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. La destilación transfiere las trayectorias de razonamiento de R1 a un modelo base más pequeño mediante fine-tuning supervisado sobre datos generados por el modelo grande, de modo que el resultado reproduce un patrón de respuesta con "etiquetas think" y razonamiento paso a paso antes de la respuesta final.

El repositorio de 1bit-MONSTER no entrena ni modifica el modelo: reempaqueta la cuantización Q4_K_M de bartowski (que a su vez parte del checkpoint F16) y añade mediciones de rendimiento propias. La cuantización usa la metodología `imatrix` (indicada en los tags del Hub) de llama.cpp. No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la destilación original de DeepSeek.

## Capacidades

- Generación de texto con razonamiento en cadena explícito (modo de razonamiento con "etiquetas think" antes de la respuesta).
- Razonamiento aritmético y matemáticas, herencia directa de la destilación de R1.
- Generación de código y resolución de problemas de programación.
- Conversación multiturno (tag `conversational` en el Hub).
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).
- Destacable limitación funcional: el GGUF Q4_K_M mide un 87,3 % de coincidencia top-1 frente a F16 (KLD media 0,0446), por debajo del umbral de calidad de 95 % que el propio autor exige para publicar cuantizaciones.

No hay evidencia en la información disponible de soporte de tool calling, uso de agentes, visión, audio o capacidades multilingües explícitas para esta variante concreta.

## Casos de uso

- **Razonamiento local en portátiles o mini-PCs sin GPU dedicada**: con 1,78 B parámetros en Q4_K_M (~1 GB), el modelo se ejecuta en CPU con llama.cpp y en GPUs integradas; útil para demonstraciones de reasoning off-line.
- **Prototipado y evaluación de pipelines de razonamiento**: sirve para validar prompts, parsers de cadenas de pensamiento y sistemas de extracción de respuestas antes de escalar a modelos más grandes.
- **Generación assisted o especulativa**: su tamaño reducido y velocidad (176 tok/s en Strix Halo) permiten usarlo como draft model en decodificación especulativa junto a modelos de mayor tamaño.
- **Cálculo de matemáticas escolares de baja complejidad**: el modelo despliega razonamiento paso a paso, adecuado para tintes educativos o ayuda interactiva en aplicaciones locales.
- **Generación de fragmentos de código o explicaciones en entornos sin conectividad**: al no requerir API externa ni GPU dedicada, encaja en herramientas de desarrollo offline o entornos con requisitos de privacidad estrictos.
- **Test de tokenizadores y wrappers de llama.cpp/vLLM**: al estar en GGUF y ser compatible con endpoints del Hub, sirve como banco de pruebas de integraciones de inferencia antes de desplegar modelos mayores.
- **Microservicios de texto de bajo coste en CPU**: con un rendimiento registrado de ~7.032 tok/s en prefill y 176 tok/s en generación sobre Ryzen AI Max+ 395, es viable para tareas de extracción, clasificación o resumen de textos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Sí se han publicado mediciones internas de rendimiento de inferencia en el propio repositorio:

| Métrica | Valor | Hardware / configuración |
|---|---|---|
| Prefill (pp512) | 7.032 ± 90 tok/s | Ryzen AI Max+ 395, Radeon 8060S, llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| Generación (tg128) | 176 ± 0,7 tok/s | Mismas condiciones, `llama-bench -p 512 -n 128 -r 3` |
| Bench backend anterior (Vulkan, retirado) | pp512: 1.643 tok/s · tg128: 86,7 tok/s | Medido en septiembre de 2026 |
| Coincidencia top-1 frente a F16 | 87,3 % | 8 × 512 tokens de wikitext-2, CPU, 2026-12-16 |
| KLD media frente a F16 | 0,0446 | Idem |
| Umbral de calidad del autor | 95 % top-1 | Criterio interno de 1bit-MONSTER |

Nota: el autor marca explícitamente esta cuantización como por debajo de su umbral de calidad y recomienda Q8_0 o superior.

## Requisitos de hardware

- VRAM estimada: ~1,1 GB para el fichero Q4_K_M en GPU (incluye overhead de contexto reducido); inferencia en CPU con memoria RAM del orden de 1,5–2 GB con el contexto cargado.
- Cabe en cualquier GPU consumer moderna (GTX 1650 4 GB, RTX 3050 4 GB, RTX 4060 8 GB, etc.), y en muchas integradas (iGPU con 4 GB asignados).
- El repositorio publica resultados específicos en **AMD Ryzen AI Max+ 395 (Radeon 8060S, Strix Halo)** mediante el 1bit engine y llama.cpp (`--device hrx -ngl 99`): 7.032 tok/s en prefill y 176 tok/s en generación.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según tags de Hub `endpoints_compatible`), TGI si se convierte a safetensors (no incluido en este repo), y el 1bit engine para Strix Halo.
- Latencia y throughput adicionales: no disponibles fuera de las cifras del repositorio expuestas arriba.
- El tamaño reducido permite servir múltiples instancias concurrentes por GPU o usar el modelo como draft model en decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (1bit-MONSTER, Q4_K_M) | 1,78 B | No disponible en la card | Solo Q4_K_M | MIT | Espejo de bartowski; 87,3 % top-1 vs F16 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (original) | 1,78 B | 32.768 (según modelo base) | No (solo safetensors) | MIT | Checkpoint oficial de referencia |
| bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF | 1,78 B | Heredado | Amplio abanico (F16, Q8_0, Q6_K, Q5_K, Q4_K_M, ...) | MIT | Origen de los bytes re-alojados aquí; usado como referencia F16 |
| Otros modelos de razonamiento ~1,5 B (p. ej. Qwen2.5-1.5B-Instruct) | ~1,5 B | ~32.768 | Amplia | Apache 2.0 / otras | No es un modelo destilado de R1; sin modo de razonamiento nativo |

Si la prioridad es fidelidad respecto al modelo original, mejor optar por la versión F16/Q8_0 de bartowski que por este Q4_K_M, dado que el propio autor desaconseja esta cuantización cuando la calidad es crítica.

## Limitaciones y advertencias

- **Calidad de la cuantización**: el propio autor advierte que el Q4_K_M mide 87,3 % de coincidencia top-1 y KLD 0,0446 frente a F16, por debajo de su umbral interno del 95 %. Recomienda Q8_0 o superior para uso serio.
- **Espejo, no cuantización propia**: el repositorio solo re-aloja los bytes de bartowski en la revisión `9cc28b17`. Cualquier incidencia de la fuente afecta directamente a este repo.
- **Sesgos conocidos**: no disponibles en la información proporcionada, pero al derivar de DeepSeek-R1-Distill hereda los sesgos del modelo base Qwen2 y de los datos de destilación.
- **Alucinaciones**: los modelos de razonamiento en cadena suelen mostrar cadenas plausibles pero incorrectas; con 1,78 B parámetros y una cuantización de 4 bits este riesgo aumenta.
- **Idiomas**: no consta el soporte multilingüe explícito; aunque Qwen2 base cubre chino e inglés, el comportamiento en castellano no está documentado en este repositorio.
- **Contexto**: la model card del repo no declara la longitud de contexto. Se debe asumir el límite del modelo base (32.768 tokens para Qwen2), sujeto a configuración de llama.cpp.
- **Licencia MIT**: permisiva para uso comercial, sin restricciones conocidas más allá de mantener la atribución (MIT exige incluir el copyright y la nota de permiso).
- **Uso en producción**: el throughput en GPU consumer no está medido en el repositorio; solo hay datos en Strix Halo. No usar las cifras de 7.032 / 176 tok/s como expectativas para configuraciones distintas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Cuantización origen (bartowski): https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Motor 1bit (GitHub, Apache 2.0): https://github.com/1bit-MONSTER/engine
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Benchmarks 1bit: https://1bit.gg/bench.html
- Modelos medidos: https://1bit.gg/models.html
- Notas semanales (Hugging Face Spaces): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Perfil del autor: https://huggingface.co/1bit-MONSTER
