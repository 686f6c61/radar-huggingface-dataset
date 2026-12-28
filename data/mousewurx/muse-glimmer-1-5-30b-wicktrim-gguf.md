# MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF

## Resumen

MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF es una cuantización en formato GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B (30B parámetros, ~27.850 millones según los metadatos del Hub). El modelo original lo desarrolla Meta; esta versión la publica MouseWurX aplicando su método propio denominado WickTrim, un esquema de cuantización mixta guiado por matrices de importancia (imatrix) pensado para ejecutar el modelo en hardware de consumo mediante llama.cpp.

El problema que resuelve es claro: el original de 30B es demasiado grande para GPUs de consumo, y las cuantizaciones agresivas suelen degradar la calidad de generación. WickTrim busca minimizar la divergencia entre la salida del modelo cuantizado y la del modelo completo, ofreciendo versiones desde 10,7 GB (IQ2_XXS) hasta 19,8 GB (Q5_K_M) con un porcentaje de coincidencia en la predicción del siguiente token del 87,8% al 97,4% medido sobre texto de Wikipedia y código.

Es relevante ahora por su combinación de licencia Apache-2.0, compatibilidad con endpoints y llama.cpp, y una familia de archivos escalonada por memoria que permite desplegar un modelo de ~27,85B parámetros en tarjetas de 12 GB o 16 GB con cuantizaciones de 2 a 4 bits. El repositorio acumula 20.595 descargas en un estado reciente (actualizado el 28 de diciembre de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la información disponible) |
| Parámetros totales | 27.854.794.240 (~27,85B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (mixed-precision, imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se proporcionan detalles en la información disponible sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (datos, número de tokens, RLHF/DPO). Los metadatos del Hub no indican si el modelo base es denso o MoE; el número de parámetros activos no está disponible.

Lo que sí se documenta es el procedimiento de cuantización: WickTrim emplea cuantización mixta con una matriz de importancia (imatrix) y produce archivos con precisión adaptada por capa, orientados a mantener pequeña la divergencia con el modelo full-size. La model card reporta métricas de «error» (distancia al modelo original al elegir el siguiente token) por tamaño de archivo: en Wikipedia, los errores van de 0,108 (10 GB) a 0,005 (18,5 GB); en C, de 0,084 a 0,006; en otros lenguajes de código, de 0,091 a 0,006. También se compara con otros métodos (Xylolabs GSQ-RCO, ISTA DASLab, Unsloth y la receta estándar de llama.cpp), donde algunas variantes de Xylolabs obtienen errores ligeramente menores en tramos concretos de tamaño.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Procesamiento de código: la evaluación cubre C, Python, Rust y TypeScript.
- Capacidades de visión según la model card («Capable of Vision»), con un archivo adicional; el detalle del adaptador no está disponible.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp.
- El resto de capacidades (razonamiento, matemáticas, tool calling, agentes, multilingüismo, modo thinking o etiquetas think) no está documentado en la información disponible.

## Casos de uso

- Asistente de código local en una GPU de 12-16 GB: usar los archivos IQ2_XXS (10,7 GB) o Q3_K_M (14,1 GB) con llama.cpp para autocompletar y refactorizar C, Python, Rust o TypeScript en el propio equipo, con la ventaja de que el autor reporta un 93-96% de coincidencia con el modelo completo en código.
- Prototipado offline en portátil con 16 GB de VRAM: cargar Q3_K_M (14,1 GB, ~13,3 GB de VRAM sin embeddings) y mantener margen para el contexto de chat, evitando costes de API en tareas de generación de texto.
- Atención al cliente o chat multi-turno autoalojado: desplegar IQ4_XS o Q4_K_M con llama.cpp o vLLM (si acepta GGUF vía llama.cpp) para conversaciones internas con datos que no pueden salir del entorno.
- Generación y revisión de documentación técnica: con Q5_K_M (19,8 GB, 97,4% de coincidencia en Wikipedia) sobre una GPU de 24 GB, producir resúmenes y explicaciones de código con calidad próxima al modelo original.
- Evaluación de cuantizaciones como banco de pruebas: usar la familia completa de archivos para medir el impacto de IQ2/IQ3/Q4/Q5 en tareas concretas antes de decidir el archivo de producción.
- Pipelines de CI/CD con modelos locales: integrar la versión IQ4_XS en un runner con GPU para tareas de revisión de código o generación de fragmentos, aprovechando la licencia Apache-2.0 y la compatibilidad con llama.cpp.
- Educación e investigación en inferencia: reproducir las mediciones de error con la imatrix, IQ2_XXS, Q3_K_M y Q5_K_M contra el modelo completo sobre texto de Wikipedia y corpus de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. Lo que sí publica la model card son métricas de fidelidad de cuantización (porcentaje de coincidencia del siguiente token con el modelo completo y «error» de predicción):

| Archivo | Descarga | VRAM (modelo) | Wikipedia | C | Otro código |
|---|---|---|---|---|---|
| IQ2_XXS | 10,7 GB | 10,1 GB | 87,8% | 93,9% | 92,7% |
| IQ3_XXS | 11,5 GB | 10,9 GB | 89,6% | 94,6% | 93,6% |
| Q3_K_M | 14,1 GB | 13,3 GB | 93,3% | 96,6% | 95,7% |
| IQ4_XS | 15,3 GB | 14,5 GB | 94,4% | 96,5% | 95,7% |
| Q4_K_M | 16,9 GB | 16,2 GB | 95,8% | 97,5% | 96,9% |
| Q5_K_M | 19,8 GB | 18,9 GB | 97,4% | 98,5% | 98,1% |

Errores comparados (más bajo, mejor) en Wikipedia a 10/11/13/14,5/16/18,5 GB: WickTrim 0,108 / 0,079 / 0,034 / 0,024 / 0,011 / 0,005; Xylolabs GSQ-RCO 0,118 / 0,085 / 0,056 / 0,031 (hasta 13 GB); ISTA DASLab 0,301 / 0,234 / 0,169 / 0,107 (8-11 GB); Unsloth 0,121 / 0,085 / 0,078 / 0,036 / 0,024 / 0,007; Xylolabs regular 0,105 / 0,060 / 0,038 / 0,020 / 0,013 / 0,006 (11-18,5 GB). La receta estándar de llama.cpp no aparece puntuada en esa tabla.

## Requisitos de hardware

- VRAM del modelo (sin embeddings): 10,1 GB (IQ2_XXS) a 18,9 GB (Q5_K_M), según la model card.
- Recomendación del autor: empezar por IQ2_XXS en tarjetas de 12 GB y por Q3_K_M en tarjetas de 16 GB; el margen libre debe cubrir el contexto de chat. El autor advierte de que estos ajustes se calcularon por tamaños y no se han ejecutado en esas tarjetas.
- GPU recomendadas: no se enumeran modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF con tags llama.cpp e imatrix), endpoints compatibles y, previsiblemente, frontends que cargan GGUF; vLLM, Ollama y TGI no se citan explícitamente.
- Latencia y throughput: no disponibles.
- Tamaño total del repositorio: 219,4 GB, al contener la familia completa de archivos.

## Comparativa con modelos similares

No se dispone de comparativa con otros modelos de la misma categoría en benchmarks estándar. La model card sí compara, en fidelidad de cuantización, con métodos rivales aplicados al mismo modelo base:

| Método | Rango de tamaño evaluado | Error en Wikipedia (mínimo reportado) | Licencia del método |
|---|---|---|---|
| WickTrim (este repositorio) | 10-18,5 GB | 0,005 | Apache-2.0 (archivos) |
| Xylolabs GSQ-RCO | 10-13 GB | 0,031 | no disponible |
| Xylolabs regular | 11-18,5 GB | 0,006 | no disponible |
| ISTA DASLab | 8-11 GB | 0,107 | no disponible |
| Unsloth | 10-18,5 GB | 0,007 | no disponible |
| Receta estándar de llama.cpp | no puntuada | no disponible | — |

## Limitaciones y advertencias

- Cuantización agresiva: en IQ2_XXS la coincidencia con el modelo completo baja al 87,8% en Wikipedia, por lo que puede degradar texto libre y tareas de razonamiento; el autor recomienda el archivo más grande que quepa en la GPU.
- Comparaciones parciales: en tramos de 11-14,5 GB algunos archivos de Xylolabs tienen errores menores en Wikipedia y en otros lenguajes; WickTrim no domina todos los tamaños.
- Visión con archivo adicional: el detalle del adaptador no está disponible; sin ese archivo el modelo no procesa imágenes.
- Datos de entrenamiento, sesgos, alucinación y multilingüismo no están documentados en la información disponible.
- Licencia Apache-2.0 en los archivos, pero el modelo original es de Meta y esta versión no es un lanzamiento oficial ni cuenta con su respaldo.
- Sin datos de contexto máximo, por lo que la longitud del contexto de trabajo debe validarse en producción.
- Sin métricas de latencia ni throughput; el rendimiento real dependerá de la GPU y del backend.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Muse-Glimmer-1.5-30B-WickTrim-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper técnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil MouseWurX en Hugging Face: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
