# MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF

## Resumen

Wicked Cascade3 30B A3B GGUF es una cuantización en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, desarrollada por MouseWurX mediante su método WickTrim. Se trata de un modelo de lenguaje MoE (mixture of experts) orientado a generación de texto, programación agéntica y razonamiento multi-paso, con aproximadamente 31.578 millones de parámetros totales y 3.000 millones activos por token. La versión de MouseWurX reduce el peso del modelo original hasta unos 14 GB, permitiendo su ejecución en GPUs de consumo como las de 16 GB de VRAM.

La propuesta de valor de esta cuantización no es solo el tamaño, sino la fidelidad respecto al modelo original: el autor publica métricas de coincidencia en la predicción del siguiente token frente al modelo completo (por ejemplo, 84,7 % en Wikipedia y 94,2 % en código para el archivo de 14,3 GB, frente a 69,1 % y 87,2 % de la versión estándar de llama.cpp). Está pensada para quienes quieren ejecutar localmente un modelo de NVIDIA para tareas de programación y agentes sin disponer de hardware de centro de datos.

El repositorio incluye múltiples archivos cuantizados (desde 14,3 GB en MXFP4 hasta 22,6 GB en Q5_0) pensados para distintos presupuestos de memoria de GPU. La licencia es OpenMDW-1.1 y el pipeline declarado es text-generation, sin capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Nemotron_H, basada en transformer; pesos en formato GGUF |
| Parametros totales | 31.577.940.288 (aproximadamente 31,58 B) |
| Parametros activos | aproximadamente 3 B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (14,3 GB, 15,2 GB, 16,0 GB, 17,0 GB, 18,0 GB), IQ4_NL (18,9 GB), Q5_0 (22,6 GB); cuantización mixta con imatrix |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer de tipo mixture of experts etiquetado como `nemotron_h`. Con 31,58 B de parámetros totales y aproximadamente 3 B activos por token, el diseño busca un equilibrio entre capacidad de razonamiento y coste computacional por token. La cuantización de MouseWurX se ha realizado con WickTrim, una técnica que ajusta cuantizaciones mixtas (MXFP4, IQ4_NL, Q5_0) guiadas por una imatrix, combinando distintos tipos de precisión por capa para minimizar la divergencia respecto al modelo original.

El autor no publica en esta ficha detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa propias del modelo original. La principal innovación descrita corresponde al método de cuantización: WickTrim compara la coincidencia de la predicción del siguiente token frente al modelo sin cuantizar sobre WikiText-2 y sobre código C/C++ de llama.cpp, con mejoras de entre 15 y 26 puntos porcentuales respecto a las cuantizaciones estándar de llama.cpp en los tamaños más pequeños.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Programación agéntica y asistencia de código (etiqueta `agentic-coding`).
- Razonamiento multi-paso en tareas de programación y agentes.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Ejecución en llama.cpp gracias al formato GGUF.
- Capacidad multimodal: no soportada (el autor indica explícitamente "Text Only").
- Idiomas concretos: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de programación local: con 31,58 B totales y 3 B activos, el modelo se puede ejecutar en una GPU de consumo de 16 GB con el archivo de 14,3 GB, permitiendo autocompletado, revisión de código y generación de funciones sin salir de la máquina.
- Agentes de codificación autónomos: la orientación agéntica del modelo base permite encadenar pasos de lectura, edición y ejecución en pipelines de desarrollo, siempre que el contexto disponible lo permita.
- Integración en IDE o editor: al distribuirse en GGUF compatible con llama.cpp, puede conectarse a extensiones que hablan con servidores locales, ofreciendo un asistente sin dependencia de APIs externas.
- Prototipado y evaluación de cuantizaciones: el repositorio aporta métricas de coincidencia frente al modelo original (84,7 %–92,5 % en Wikipedia según archivo), lo que permite comparar el compromiso tamaño/calidad antes de desplegar.
- Despliegue en laboratorios académicos con hardware limitado: uso en investigación sobre MoE, agentes o programación que no pueden costear A100/H100 pero necesitan un modelo de 30 B con razonamiento sólido.
- Estudios de reproducibilidad de cuantización: los archivos WickTrim están diseñados para mantener la fidelidad frente al modelo original, útil para trabajos que comparan salidas de modelos cuantizados con la referencia sin cuantizar.
- Inferencia en servidores de desarrollo modestos: con el archivo Q5_0 (22,6 GB) se obtiene un 92,5 % de coincidencia en Wikipedia y 97,4 % en código, adecuado para entornos con 24 GB de VRAM (por ejemplo, RTX 3090/4090).

## Benchmarks y rendimiento

El autor publica métricas de coincidencia en la predicción del siguiente token frente al modelo completo (100 % sería copia perfecta). No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Archivo | Tamaño | VRAM del modelo | Wikipedia (WickTrim) | Wikipedia (llama.cpp) | Código (WickTrim) | Código (llama.cpp) |
|---|---|---|---|---|---|---|
| 14.3GB-MXFP4 | 14,3 GB | 13,9 GB | 84,7 % | 69,1 % | 94,2 % | 87,2 % |
| 15.2GB-MXFP4 | 15,2 GB | 14,8 GB | 85,6 % | no disponible | 94,5 % | no disponible |
| 16.0GB-MXFP4 | 16,0 GB | 15,6 GB | 86,4 % | no disponible | 94,8 % | no disponible |
| 17.0GB-MXFP4 | 17,0 GB | 16,6 GB | 87,9 % | no disponible | 95,5 % | no disponible |
| 18.0GB-MXFP4 | 18,0 GB | 17,6 GB | 89,9 % | 88,3 % | 96,2 % | 95,8 % |
| 18.9GB-IQ4_NL | 18,9 GB | 18,5 GB | 91,9 % | 91,3 % | 97,1 % | 97,0 % |
| 22.6GB-Q5_0 | 22,6 GB | 22,2 GB | 92,5 % | 92,5 % | 97,4 % | 97,3 % |

Como referencia adicional de error frente al modelo original: en Wikipedia, WickTrim pasa de 0,125 (14 GB) a 0,032 (23 GB); en código, de 0,054 a 0,012. El autor no publica datos de benchmarks estándar ni comparaciones frente a otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada: entre 13,9 GB (archivo 14,3 GB) y 22,2 GB (archivo 22,6 GB) solo para los pesos, sin contar el espacio adicional para el contexto y la caché KV.
- GPU recomendadas:
  - 16 GB de VRAM: archivo 14,3 GB con margen para el chat; el autor lo recomienda explícitamente para tarjetas de 16 GB.
  - 24 GB de VRAM: archivos 18,0 GB o 18,9 GB (IQ4_NL); con margen ajustado cabe el 22,6 GB Q5_0.
  - 48 GB o más (A6000, A100 80 GB, H100, RTX A6000): cualquier archivo con contexto amplio.
- GPUs de consumo compatibles: RTX 4060 Ti/4070/4080/4090, RTX 3090, entre otras, según el tamaño de archivo elegido.
- Opciones de despliegue: llama.cpp (formato GGUF), servidores compatibles con endpoints de Hugging Face, y cualquier backend GGUF (Ollama, llama-server, LM Studio, entre otros, según disponibilidad general del formato).
- Latencia y throughput: no disponibles en la información proporcionada. Dado que solo 3 B de parámetros están activos por token, el coste computacional es menor que el de un modelo denso de tamaño similar, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF | 31,58 B totales / ~3 B activos | no disponible | 84,7 %–92,5 % de coincidencia con el original según archivo | OpenMDW-1.1 | GGUF, Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58 B totales / ~3 B activos | no disponible | Modelo de referencia | OpenMDW-1.1 (presumible, según licencia del derivado) | Pesos originales (no descritos) |
| Cuantizaciones alternativas en GGUF (Xylolabs, netprojects, FiskQ, mradermacher) | Según fabricante | no disponible | Coincidencia inferior o similar según los gráficos del autor (por ejemplo, Xylolabs 17 GB: error 0,105 vs. 0,078 de WickTrim en Wikipedia) | Variable | Hugging Face |

La comparación se limita a otros cuantizadores del mismo modelo base; no se dispone de datos para comparar con modelos densos de tamaño similar en benchmarks estándar.

## Limitaciones y advertencias

- Al ser una cuantización, las respuestas difieren del modelo original; el autor reporta coincidencias del 84,7 %–92,5 % en Wikipedia y 94,2 %–97,4 % en código, lo que implica divergencias reales en algunos tokens.
- El tamaño total del repositorio es de 151,9 GB; hay que seleccionar un único archivo, no descargar el repositorio completo.
- No es un lanzamiento oficial de NVIDIA: el autor indica explícitamente que NVIDIA no respalda esta versión.
- Licencia OpenMDW-1.1: conviene revisar sus términos antes de uso comercial, ya que no es una licencia permisiva como Apache 2.0 o MIT.
- Idiomas soportados: no disponibles; no se puede asegurar calidad multilingüe.
- Capacidad multimodal: no; solo texto.
- Longitud de contexto: no disponible, por lo que no se puede garantizar el uso en tareas que requieran ventanas largas.
- Sesgos y riesgos de alucinación: no documentados por el autor; el modelo base es de NVIDIA y el derivado hereda las limitaciones del original, pero no se detallan.
- Métricas de coincidencia no equivalen a benchmarks de calidad: son medidas de fidelidad frente al original y no garantizan rendimiento en tareas específicas.
- No se publican benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Informe técnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código WickTrim: https://github.com/MouseWurX/WickTrim
- Autor en Hugging Face: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
