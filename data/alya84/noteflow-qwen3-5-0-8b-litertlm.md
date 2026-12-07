# alya84/noteflow-qwen3.5-0.8b-litertlm

## Resumen

NoteFlow Qwen3.5-0.8B RAG es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario alya84 para la aplicación NoteFlow AI. El modelo está especializado en generación aumentada por recuperación (RAG) sobre documentos y en el seguimiento de protocolos estructurados, y se distribuye exclusivamente en formato LiteRT-LM (`.litertlm`) de Google, pensado para inferencia en dispositivo (on-device) sobre Android.

La relevancia del modelo reside en su empaquetado: un artefacto de 754 MB con cuantización INT8 dinámica (`dynamic_wi8_afp32`) y composites de GPU, lo que permite ejecutar un modelo de 0,8 mil millones de parámetros en hardware móvil sin depender de la nube. El autor reporta una tasa de acierto del 96,5% (28/29) en su suite interna de evaluación RAG y de protocolos, frente al 44,8% del modelo base sin ajustar.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, cuya documentación pública se limita a la model card del repositorio. No se han publicado detalles sobre la composición del dataset de ajuste, la arquitectura interna más allá del modelo base, ni resultados en benchmarks estándar de la industria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 0,8 mil millones (según el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (`max_num_tokens=4096` en el artefacto exportado) |
| Tipos de cuantizacion | INT8 dinámico en pesos (`dynamic_wi8_afp32`); activaciones en FP32 |
| Idiomas soportados | Inglés y Bahasa Melayu (según la suite de evaluación bilingüe); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), destino `cpu_gpu`, `apply_gpu_composites=True` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. Sobre esa base, el autor aplicó un ajuste fino supervisado con LoRA (LoRA SFT) seguido de optimización por preferencias directas (DPO). No se especifican el número de tokens de entrenamiento, la composición del dataset, la configuración de los adaptadores LoRA ni los hiperparámetros del DPO.

La innovación técnica destacable no está en la arquitectura del modelo, sino en el pipeline de exportación: la conversión a LiteRT-LM con cuantización INT8 dinámica de pesos y activaciones FP32, junto con composites de GPU, reduce el artefacto a 754 MB y lo hace apto para ejecución en Android. El modelo se evaluó con decodificación greedy y el modo de razonamiento desactivado (thinking disabled), lo que sugiere que el autor prioriza respuestas directas y deterministas sobre cadenas de razonamiento extendidas.

## Capacidades

- Generación de texto orientada a RAG: respuestas fundamentadas en documentos recuperados, con citas en línea en formato `[N]`.
- Reproducción literal de datos sensibles: fechas, números de identificación (NRIC) y cifras numéricas sin alteración.
- Resolución temporal y de conflictos: manejo de información contradictoria o con marcas temporales en el contexto recuperado.
- Capacidad bilingüe inglés / Bahasa Melayu.
- Seguimiento de protocolos estructurados: parseo y emisión de comandos como `CREATE_NOTE` y `SLIDE`.
- Aislamiento de modos: evita rechazos excesivos (over-refusal) cuando la consulta es legítima dentro del modo activo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la evaluación se realizó con el modo de razonamiento desactivado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente RAG en Android: el modelo se integra en la aplicación NoteFlow AI para responder preguntas sobre notas y documentos del usuario, con citas `[N]` que permiten verificar cada afirmación contra la fuente recuperada.
- Extracción literal de datos en documentos: gracias a su 100% en reproducción de fechas, NRIC y números, es adecuado para tareas donde la fidelidad del dato es crítica, como resúmenes de contratos o registros administrativos.
- Generación de notas estructuradas: el soporte del protocolo `CREATE_NOTE` permite que el modelo emita comandos parseables que la aplicación interpreta para crear notas directamente, sin post-procesado frágil.
- Generación de presentaciones: el protocolo `SLIDE` habilita la creación de diapositivas estructuradas a partir del contenido de los documentos del usuario.
- Atención bilingüe inglés / malayo: útil para usuarios en Malasia o el sudeste asiático que alternan ambos idiomas en sus notas y consultas.
- Resolución de información contradictoria: cuando el corpus recuperado contiene versiones distintas de un mismo dato, el modelo selecciona la versión correcta según criterios temporales, capacidad que el modelo base no alcanza (0% frente a 100%).
- Despliegue sin conectividad: al ejecutarse on-device con 754 MB, es viable en escenarios de privacidad estricta donde los documentos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Resultados reportados por el autor en su suite interna de 29 casos de RAG y protocolos (decodificación greedy, thinking desactivado, `litert-lm 0.20.1`):

| Metrica | Qwen3.5-0.8B base | Gemma 4 E2B base | NoteFlow Qwen3.5-0.8B v2 |
|---|---|---|---|
| Tasa de acierto global | 44,8% (13/29) | 62,1% (18/29) | 96,5% (28/29) |
| Fechas / NRIC / numeros literales | 89,5% | 84,2% | 100,0% |
| Citas en linea `[N]` | 21,1% | 57,9% | 100,0% |
| Resolucion temporal y de conflictos | 0,0% | 0,0% | 100,0% |
| Bilingue EN / Bahasa Melayu | 0,0% | 0,0% | 100,0% |
| Aislamiento de modo (sin over-refusal) | 50,0% | 100,0% | 100,0% |
| Parseo de protocolo (`CREATE_NOTE` / `SLIDE`) | 100,0% | 75,0% | 100,0% |
| Tamano de fichero | 791 MB | 2.588 MB | 754 MB |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K u otros) en la información disponible. La suite es interna del autor y no ha sido validada de forma independiente.

## Requisitos de hardware

- VRAM / memoria estimada: el artefacto ocupa 754 MB en disco; en ejecución, con contexto de 4096 tokens, se debe prever un consumo de memoria algo superior, aunque no se especifica en la model card.
- GPU recomendadas: no disponibles. El artefacto está compilado para destino `cpu_gpu` con composites de GPU, lo que sugiere aceleración por GPU móvil (Adreno, Mali) más que por GPU de escritorio.
- Viabilidad en GPU de consumo: no confirmada. El formato LiteRT-LM está orientado a Android y no es directamente compatible con los runners habituales de escritorio.
- Opciones de despliegue: LiteRT-LM (versión 0.20.1 según la evaluación). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento en suite del autor |
|---|---|---|---|---|---|
| NoteFlow Qwen3.5-0.8B v2 | 0,8 B | 4096 | LiteRT-LM INT8 | Apache 2.0 | 96,5% (28/29) |
| Qwen3.5-0.8B base | 0,8 B | no disponible | safetensors (presumible) | Apache 2.0 (presumible) | 44,8% (13/29) |
| Gemma 4 E2B base | no disponible | no disponible | no disponible | no disponible | 62,1% (18/29) |

La comparativa se limita a los dos modelos que el autor incluye en su evaluación. No se dispone de datos de contexto, licencia ni formato para Gemma 4 E2B en la información proporcionada. No se han identificado otros modelos comparables de RAG on-device en la documentación disponible.

## Limitaciones y advertencias

- La evaluación se basa en una suite interna de solo 29 casos, diseñada por el propio autor; no es un benchmark independiente ni representa el rendimiento general del modelo.
- El modelo está especializado en un dominio estrecho (RAG sobre notas y protocolos de NoteFlow AI); su rendimiento fuera de ese dominio no está documentado.
- El contexto está limitado a 4096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Los idiomas documentados son inglés y Bahasa Melayu; el rendimiento en castellano no está evaluado.
- El formato LiteRT-LM restringe el despliegue a entornos compatibles (principalmente Android); no es portable a infraestructura de servidor convencional.
- Riesgo de alucinación: no cuantificado. Aunque el modelo muestra un 100% en reproducción literal de datos en la suite, no se han publicado métricas de fidelidad fuera de ella.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.5-0.8B podría tener condiciones adicionales que no se detallan en la model card.
- El repositorio presenta cero descargas y cero likes, sin validación por parte de la comunidad; se recomienda evaluar el artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alya84/noteflow-qwen3.5-0.8b-litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de NoteFlow AI: https://github.com/Archeon84/noteflowai
