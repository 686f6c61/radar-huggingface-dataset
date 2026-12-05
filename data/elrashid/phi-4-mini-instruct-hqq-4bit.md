# elrashid/Phi-4-mini-instruct-HQQ-4bit

## Resumen

Phi-4-mini-instruct-HQQ-4bit es una version cuantizada a 4 bits del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario elrashid. La cuantizacion se ha realizado con la herramienta HQQ (Half-Quadratic Quantization) en su version 0.2.8.post1, con un tamano de grupo de 64 y aritmetica en bfloat16. El repositorio contiene una copia guardada de los pesos cuantizados, que pueden regenerarse a partir del modelo original con la misma herramienta y configuracion.

El modelo base, Phi-4-mini-instruct, es un transformer denso de Microsoft disenado para instrucciones, razonamiento y generacion de codigo, con una ventana de contexto de 128 000 tokens y licencia MIT. Esta version cuantizada reduce el peso del repositorio a 3,1 GB frente a los aproximadamente 7,7 GB en bfloat16 del modelo original, lo que facilita su despliegue en hardware con VRAM limitada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Phi-4 en GPUs de consumo, aunque con las limitaciones propias de una cuantizacion agresiva a 4 bits y de un repositorio sin datos de evaluacion publicados. No se dispone de informacion sobre el rendimiento tras la cuantizacion ni sobre los idiomas soportados en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct) |
| Parametros totales | no disponible (el modelo base Phi-4-mini-instruct tiene 3,8 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base soporta 128 000 tokens) |
| Tipos de cuantizacion | 4 bits con HQQ, group size 64, aritmetica bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con custom_code (HQQ) |

## Arquitectura y entrenamiento

El modelo base Phi-4-mini-instruct es un transformer denso de 3,8 mil millones de parametros entrenado por Microsoft con tecnicas de destilacion y datos sinteticos de alta calidad, orientado a instrucciones, razonamiento matematico y generacion de codigo. Esta version no modifica la arquitectura: aplica cuantizacion post-entrenamiento con HQQ a 4 bits sobre los pesos originales, manteniendo la aritmetica en bfloat16 durante la inferencia.

La cuantizacion HQQ utiliza un tamano de grupo de 64, lo que implica un compromiso entre compresion y fidelidad numerica. El proceso se realizo con hqq 0.2.8.post1, torch 2.13.0 y transformers 5.20.2. No se dispone de informacion sobre el dataset de calibracion ni sobre evaluaciones del impacto de la cuantizacion en la calidad del modelo. El repositorio incluye codigo personalizado (custom_code) necesario para cargar los pesos cuantizados.

## Capacidades

- Generacion de texto e instrucciones en el modelo base, presumiblemente conservadas tras la cuantizacion.
- Razonamiento matematico y logico heredado de Phi-4-mini-instruct.
- Generacion de codigo y soporte de tool calling en el modelo base.
- Ventana de contexto larga (128 000 tokens en el modelo base; no confirmada en esta version).
- Capacidades multilingues del modelo base (no detalladas en la model card).
- No se documentan capacidades adicionales especificas de esta version cuantizada.

## Casos de uso

- Despliegue en GPUs de consumo: la cuantizacion a 4 bits reduce el peso a 3,1 GB, lo que permite ejecutar el modelo en tarjetas con 6-8 GB de VRAM, como una RTX 3060 o RTX 4060, para tareas de generacion de texto e instrucciones.
- Prototipado rapido en portatiles: investigadores que necesiten probar el comportamiento de Phi-4-mini-instruct sin acceso a GPUs de datacenter pueden usar esta version para validar prompts y flujos antes de escalar al modelo original.
- Generacion de codigo en entornos con recursos limitados: el modelo base soporta instrucciones de programacion; esta version permite integrarlo en editores o asistentes locales sin depender de la nube.
- Razonamiento matematico en aplicaciones educativas: el modelo base esta orientado a problemas matematicos; la version cuantizada puede servir en herramientas de tutoria con hardware modesto.
- Procesamiento de documentos largos: si se confirma el contexto de 128 000 tokens, podria emplearse para resumir o extraer informacion de documentos extensos en entornos con VRAM limitada.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad de HQQ 4 bits frente al modelo original en tareas de instrucciones y codigo.
- Experimentacion con tool calling local: el modelo base soporta function calling; esta version permite probar agentes sencillos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB en 4 bits, segun el peso del repositorio (3,1 GB) mas overhead de activaciones y contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, A10, L4; suficiente con 6-8 GB de VRAM para contextos moderados.
- Cabe en GPUs de consumo: si, en tarjetas con al menos 6 GB de VRAM para contextos cortos; para contextos largos se recomienda 8-12 GB.
- Opciones de despliegue: requiere transformers con custom_code y la libreria hqq; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-HQQ-4bit (este) | ~3,8 B (base) | no disponible (base: 128 000) | 4 bits HQQ | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | 3,8 B | 128 000 | bfloat16 | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-mini (GGUF, AWQ) | 3,8 B | 128 000 | 4-8 bits | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits con HQQ puede degradar la calidad en tareas de razonamiento y codigo; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Requiere codigo personalizado (custom_code) y la libreria hqq para cargarse; no es compatible con herramientas de inferencia estandar sin adaptacion.
- No se documentan los idiomas soportados ni sesgos conocidos en esta version.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia MIT del modelo base se mantiene, pero el autor no ofrece garantias sobre la fidelidad de la cuantizacion.
- No se especifica el dataset de calibracion ni la metodologia de validacion de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-HQQ-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Herramienta HQQ: https://github.com/mobiusml/hqq
