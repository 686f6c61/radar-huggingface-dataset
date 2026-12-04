# fritskarl/Qwable-v2-oQ4e-mtp

## Resumen

Qwable-v2-oQ4e-mtp es una cuantizacion de 4 bits (formato oQ4e, con mtp) del modelo Qwable-v2, desarrollado por el usuario fritskarl a partir del trabajo original de lordx64. Se trata de un modelo de mezcla de expertos (MoE) de 35.951.822.704 parametros totales con aproximadamente 3.000 millones de parametros activos por token, construido sobre la arquitectura Qwen3.6-35B-A3B y orientado a generacion de texto, razonamiento con cadenas de pensamiento y uso de herramientas en entornos agenticos.

El modelo sigue una estructura de destilacion encadenada: parte de Qwen3.6-35B-A3B, se le aplica un destilado de razonamiento de Claude Opus 4.7 y despues se superpone un comportamiento agentico de uso de herramientas estilo Claude Fable-5. El resultado es un modelo que "piensa" con cadenas de razonamiento explicitas y que, cuando se le presenta un system prompt de tipo agente, emite llamadas a herramientas en XML con nombres y firmas reales de Claude Code (Read, Edit, Bash).

Esta version concreta es una cuantizacion de 4 bits pensada para reducir el peso del repositorio a 21,6 GB y facilitar el despliegue en GPUs de consumo. Es relevante ahora porque permite ejecutar un modelo MoE de 35B con comportamiento agentico en hardware mas modesto, aunque con las limitaciones propias de una cuantizacion agresiva y una licencia AGPL-3.0 que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.6-35B-A3B) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones (3B activos) |
| Longitud de contexto | No disponible (la receta de entrenamiento usa secuencias de 8.192 tokens) |
| Tipos de cuantizacion | 4 bits (oQ4e), con mtp |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, heredado de Qwen3.6-35B-A3B. Sobre esa base se aplico una destilacion encadenada en dos fases: primero un destilado de razonamiento de Claude Opus 4.7, que aporta las cadenas de pensamiento explicitas con etiquetas think, y despues un ajuste supervisado (SFT) con datos de comportamiento agentico de Claude Fable-5, que ensena al modelo a emitir llamadas a herramientas en XML.

La receta de entrenamiento de esta version v2 emplea LoRA de rango 64 (cuatro veces el de v1), secuencias de 8.192 tokens (el doble que v1), tres epocas y una tasa de aprendizaje de 1,5e-5. El conjunto de datos SFT es fable-sft-combined-v2, con 9.842 filas (el doble que v1), mezclando un 46% de ejemplos con etiquetas think y un 54% sin ellas para lograr razonamiento condicional. Los modulos objetivo del LoRA son solo de atencion (q/k/v/o), sin tocar los pesos de los expertos MoE. El entrenamiento se realizo sobre una H200 durante 37,5 horas. Esta version concreta anade ademas una cuantizacion de 4 bits con mtp para reducir el tamano del repositorio a 21,6 GB.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con cadenas de pensamiento explicitas mediante etiquetas think.
- Uso de herramientas en formato XML con nombres reales de Claude Code (Read, Edit, Bash) y firmas de campos correctas (file_path, old_string, new_string).
- Comportamiento agentico multi-paso cuando se le presenta un system prompt de tipo agente o un turno previo con resultado de herramienta.
- Edicion de ficheros, ejecucion de shell y lectura de archivos dentro de flujos de agente.
- Procesamiento de imagen y texto (pipeline image-text-to-text segun los tags del modelo).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de razonamiento condicional: con o sin cadenas de pensamiento segun el contexto.

## Casos de uso

- Agente de codificacion automatizado: el modelo puede emitir secuencias de llamadas a herramientas Read, Edit y Bash para modificar repositorios, integrarse en un bucle de agente tipo Claude Code y ejecutar tareas de edicion de codigo multi-paso con contexto de hasta 8.192 tokens.
- Automatizacion de tareas de shell en CI/CD: con un system prompt agentico, el modelo genera comandos Bash y edita ficheros de configuracion, lo que permite construir pipelines que aplican parches o ajustan entornos de forma semi-automatica.
- Asistente de refactorizacion de codigo: gracias a las firmas correctas de Edit (file_path, old_string, new_string), puede proponer y aplicar reemplazos quirurgicos en ficheros concretos dentro de un editor o IDE integrado.
- Razonamiento con trazas auditables: las cadenas de pensamiento con etiquetas think permiten registrar el razonamiento intermedio del modelo, util en entornos donde se requiere trazabilidad de las decisiones.
- Despliegue en hardware de consumo: al estar cuantizado a 4 bits y ocupar 21,6 GB, permite ejecutar un MoE de 35B en GPUs de 24 GB o superiores, habilitando prototipos agenticos en estaciones de trabajo locales.
- Generacion de texto asistida con contexto largo: la ventana de entrenamiento de 8.192 tokens permite mantener conversaciones multi-turno o procesar documentos de tamano medio en tareas de resumen y respuesta.
- Analisis de imagenes combinado con texto: el pipeline image-text-to-text permite tareas de descripcion o extraccion de informacion a partir de imagenes acompanadas de instrucciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion pendiente sobre SWE-bench Lite para medir la correccion del fallo de parada temprana en bloques de uso de herramientas, pero no aporta cifras definitivas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,6 GB en la cuantizacion oQ4e de 4 bits incluida en el repositorio.
- GPU recomendadas: H200 o 2x A100-80GB para la version en bf16 del modelo original; para esta cuantizacion de 4 bits, cualquier GPU con 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo, RTX 3090 o RTX 4090) segun la model card del modelo original, que indica "cualquier GPU de consumo de 24+ GB a cuantizacion IQ4_XS".
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad de formato, servidores compatibles con safetensors y endpoints. No se detallan opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwable-v2-oQ4e-mtp (este) | 35,9B | ~3B | No disponible | AGPL-3.0 | Hugging Face, 4 bits |
| Qwable-v2 (original) | 35B | ~3B | No disponible | AGPL-3.0 | Hugging Face, pesos completos |
| Qwable-v1 | 35B | ~3B | No disponible | AGPL-3.0 | Hugging Face |
| Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled | 35B | ~3B | No disponible | No disponible | Hugging Face |

La comparativa se limita a la propia linea Qwable y a su modelo base, ya que la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria. No se dispone de cifras de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El formato XML de llamadas a herramientas es condicional al system prompt: solo aparece de forma fiable con un system prompt de tipo agente o tras un turno con resultado de herramienta. Con prompts simples, el modelo recurre a explicaciones en texto o a un envoltorio distinto (tool_code).
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La cuantizacion de 4 bits puede degradar la calidad respecto a los pesos completos, especialmente en tareas de razonamiento complejo y en la emision precisa de etiquetas de cierre en bloques de uso de herramientas.
- Riesgo de alucinacion en nombres de herramientas o campos si el contexto no es suficientemente explicito, aunque v2 corrige en gran medida las invenciones de v1.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial o la exposicion del modelo como servicio puede requerir la publicacion del codigo derivado. Es una restriccion importante para produccion.
- No hay datos publicados de benchmarks ni de rendimiento en produccion, por lo que la evaluacion previa a un despliegue real es imprescindible.
- La longitud de contexto real no esta documentada; la receta de entrenamiento usa 8.192 tokens, pero no se confirma la ventana maxima de inferencia.
- El modelo procede de una cadena de destilaciones sobre modelos propietarios (Claude Opus 4.7 y Claude Fable-5); conviene revisar las implicaciones legales de los terminos de uso de dichos modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Qwable-v2-oQ4e-mtp
- Modelo original Qwable-v2: https://huggingface.co/lordx64/Qwable-v2
- Qwable-v1: https://huggingface.co/lordx64/Qwable-v1
- Modelo base: https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Dataset SFT: https://huggingface.co/datasets/lordx64/fable-sft-combined-v2
- Dataset agentico: https://huggingface.co/datasets/lordx64/agentic-distill-fable-5-sft
- Dataset de uso de herramientas: https://huggingface.co/datasets/lordx64/fable-tool-use-sft
- Licencia: https://huggingface.co/fritskarl/Qwable-v2-oQ4e-mtp/blob/main/LICENSE
