# APLUX-Pandora/Qwen3-4B

## Resumen

APLUX-Pandora/Qwen3-4B es una adaptación del modelo Qwen3-4B de Alibaba Qwen, empaquetada por APLUX-Pandora para su ejecución en NPUs de Qualcomm (series QCS8550, QCS8625, QCS8275 y QCS9075/IQ9). El modelo mantiene el pipeline de generación de texto del original, con soporte para modo de razonamiento (thinking) y modo directo, pero los pesos se distribuyen en formatos propietarios: el formato AIDEM cargado por el SDK de Pandora y paquetes cifrados `.pnpu` para el backend PNPU.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo entrenado desde cero, sino de un despliegue edge de Qwen3-4B sobre hardware Qualcomm. El repositorio ocupa 26,0 GB e incluye múltiples targets por SoC, lo que lo hace útil para desarrolladores que necesiten inferencia local en dispositivos con NPU Qualcomm, pero no para uso estándar en GPU con vLLM, llama.cpp o transformers.

La licencia es una licencia propia de APLUX-Pandora (`aplux-pandora-model-adaptations`) que se aplica a las contribuciones que APLUX puede licenciar, mientras que el modelo base y el tokenizador conservan Apache-2.0. No hay datos publicados de benchmarks ni de idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; detalles de bloques no disponibles) |
| Parametros totales | 4B (según el modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_0 (~2,21 GiB) y Q4_K_M (~2,34 GiB) en paquetes `.pnpu`; formato AIDEM para el SDK |
| Idiomas soportados | No disponible |
| Licencia | `aplux-pandora-model-adaptations` (modelo base y tokenizador bajo Apache-2.0) |
| Formato de pesos | AIDEM (SDK Pandora) y `.pnpu` cifrado (backend PNPU); targets QNN por SoC |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-4B, un transformer denso de 4.000 millones de parámetros. No se dispone de información sobre el proceso de entrenamiento específico de esta adaptación: la model card no documenta número de tokens, composición del dataset, ni si hubo RLHF, DPO o fine-tuning adicional por parte de APLUX-Pandora. El modelo base Qwen3-4B sí incorpora modo de razonamiento (thinking) y modo directo, y la adaptación conserva ambos modos.

La innovación técnica destacable de esta distribución no está en el entrenamiento sino en el despliegue: los pesos se empaquetan en formato AIDEM y en paquetes `.pnpu` cifrados que requieren autorización en vivo de Aidlux LMS (`sudo lms check`). Los paquetes `.pnpu` son compatibles con QCS8550, QCS8625, QCS8275 y QCS9075 (IQ9), pero no con QCS6490. El backend QNN ofrece targets específicos por SoC (`qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`). El SDK aplica decodificación greedy por defecto sin límite de salida; los valores de muestreo recomendados se pasan explícitamente (temperatura 0,7 / top_p 0,8 / top_k 20 en modo no-thinking; 0,6 / 0,95 / 20 en modo thinking).

## Capacidades

- Generación de texto conversacional en formato chat (roles `user`/assistant).
- Modo de razonamiento paso a paso (`thinking=True`) y modo directo (`thinking=False`, por defecto).
- Razonamiento y resolución de problemas, heredados de Qwen3-4B.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en esta adaptación).
- Ejecución en NPUs Qualcomm mediante backend PNPU o QNN.
- Soporte de cuantización Q4_0 y Q4_K_M para reducir huella de memoria en dispositivo.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Capacidades de agente multi-paso: no documentadas.
- Visión o audio: no soportados (pipeline `text-generation`).

## Casos de uso

- Asistentes conversacionales en dispositivos edge con NPU Qualcomm: el modelo puede ejecutarse localmente en SoC QCS8550, QCS8625, QCS8275 o QCS9075 usando el backend PNPU o QNN, sin depender de la nube, gracias a los paquetes cuantizados de ~2,2-2,3 GiB.
- Prototipado de aplicaciones de IA en robótica o IoT industrial: integración mediante el SDK `pandora_qwen3_4b` con `LanguageModel.from_pretrained`, adecuado para entornos donde no hay GPU dedicada pero sí NPU Qualcomm.
- Chat con modo de razonamiento para tareas de análisis técnico: activando `thinking=True` con temperatura 0,6 y top_p 0,95, el modelo puede mostrar pasos intermedios antes de responder, útil en asistencia técnica en campo.
- Generación de texto en kioscos o terminales embebidos: el modo no-thinking (greedy o muestreo con temperatura 0,7) ofrece respuestas directas con menor coste computacional.
- Evaluación de despliegues edge de LLMs: útil para investigadores que comparen el rendimiento de Qwen3-4B en NPU Qualcomm frente a GPU, usando los targets QNN por SoC.
- Aplicaciones privadas con requisito de cifrado de pesos: los paquetes `.pnpu` cifrados y la autorización Aidlux LMS permiten distribuir el modelo en entornos controlados donde los pesos no deben quedar en claro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los paquetes `.pnpu` ocupan ~2,21 GiB (Q4_0) y ~2,34 GiB (Q4_K_M); el repositorio completo ocupa 26,0 GB por incluir múltiples targets.
- GPU recomendadas: no aplica; el modelo está orientado a NPUs Qualcomm (QCS8550, QCS8625, QCS8275, QCS9075/IQ9).
- Compatibilidad consumer GPU: no documentada; el formato AIDEM y `.pnpu` no se carga en GPUs estándar.
- SoC no soportados: QCS6490 no es compatible con el backend PNPU.
- Opciones de despliegue: SDK `pandora_qwen3_4b` (Python), backend PNPU y backend QNN; requiere Aidlux LMS (`sudo lms check`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-4B | 4B | No disponible | `aplux-pandora-model-adaptations` (base Apache-2.0) | NPU Qualcomm (PNPU/QNN) | Hugging Face, repo privado |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Apache-2.0 | GPU/CPU (transformers, vLLM, llama.cpp) | Hugging Face público |
| Qwen3-4B cuantizado GGUF (terceros) | 4B | No disponible | Apache-2.0 (heredada) | llama.cpp, Ollama | Hugging Face público |

La diferencia principal frente al Qwen3-4B original es el formato de pesos y el hardware objetivo: la adaptación de APLUX-Pandora está restringida a NPUs Qualcomm y a su SDK propietario, mientras que el modelo base y sus cuantizaciones GGUF de terceros se ejecutan en GPU y CPU con herramientas estándar. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Los pesos están cifrados y requieren autorización en vivo de Aidlux LMS; los archivos sin cifrar se rechazan en tiempo de carga.
- El repositorio es privado: es necesario `hf auth login` para descargar.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinación: no evaluado en esta adaptación; el modelo base Qwen3-4B puede alucinar en tareas abiertas.
- La licencia `aplux-pandora-model-adaptations` es propia y distinta de Apache-2.0; es necesario revisar `LICENSES/Pandora-Model-SDK.en.txt` antes de uso comercial.
- El SDK aplica greedy decoding sin límite de salida por defecto; si aparecen repeticiones infinitas, la model card sugiere ajustar `presence_penalty` entre 0 y 2 (por ejemplo, 1,5).
- No hay soporte documentado para tool calling, agentes multi-paso ni visión.
- El backend PNPU no soporta QCS6490.
- No se han publicado benchmarks ni mediciones de latencia/throughput.
- La fecha de creación del repositorio (2026-12-03) y la ausencia de descargas y likes indican un proyecto muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-4B
- Repositorio demo en GitHub: https://github.com/APLUX-Pandora/qwen3-4b-demo
- API Python del SDK: https://github.com/APLUX-Pandora/qwen3-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-4b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-4B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
