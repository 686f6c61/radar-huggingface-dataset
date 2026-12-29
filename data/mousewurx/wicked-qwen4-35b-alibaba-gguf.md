# MouseWurX/Wicked-Qwen4-35B-Alibaba-GGUF

## Resumen

Wicked-Qwen4-35B-Alibaba-GGUF es una familia de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario MouseWurX bajo el método propio "WickTrim" (imatrix y precisión mixta). El modelo base es un transformer de tipo Mixture of Experts (MoE) con 56.376.690.560 parámetros totales según los metadatos del Hub (la denominación comercial del base es "35B-A3B", lo que sugiere aproximadamente 35.000 millones en el nombre del autor y unos 3.000 millones activos, dato no confirmado en la ficha técnica). Resuelve el problema de ejecutar un modelo MoE de gran tamaño en hardware de consumo reduciendo el peso de los ficheros a rangos de 24 a 37 GB según la cuantización.

La propuesta diferencial del autor es que sus ficheros cuantizados se aproximan más a la distribución del modelo original que los generados con la receta estándar de llama.cpp al mismo tamaño: por ejemplo, en Q4_K_M alcanza un 92,1 % de coincidencia de siguiente token frente al 88,9 % de llama.cpp en Wikipedia, y un 96,2 % frente al 94,8 % en código. El repositorio incluye variantes etiquetadas como IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M y Q5_K_M, y el autor indica que el modelo soporta visión añadiendo un fichero extra.

Es relevante ahora porque llega días después de la publicación del modelo base (3-4 de diciembre de 2026) y permite desplegar localmente un MoE de contexto amplio con llama.cpp, manteniendo el licenciamiento Apache-2.0 y compatibilidad con endpoints. La ficha no debe confundirse con un lanzamiento oficial de Alibaba: es una cuantización de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub) |
| Parámetros activos | no disponible (el nombre del base indica "A3B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF mixta con imatrix: IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors (no verificado) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamaño del repositorio | 444,9 GB (todas las variantes) |
| Visión | sí, mediante un fichero adicional según el autor |
| Endpoints compatibles | sí |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer disperso de tipo Mixture of Experts, heredado de Qwen/Qwen4-35B-A3B. Los parámetros totales del checkpoint son 56.376.690.560, aunque el nombre del modelo base ("35B-A3B") denota una configuración orientada a un subconjunto activo reducido por token; el dato exacto de parámetros activos no está disponible en la información proporcionada. El autor etiqueta el modelo como "qwen4_moe" y añade una capacidad de visión activable con un fichero adicional, lo que implica que el base incorpora un codificador visual o proyecciones multimodales.

El entrenamiento, composición del dataset, uso de RLHF/DPO y número de tokens no se describen en la ficha disponible y corresponden al modelo base de Alibaba, no al trabajo de cuantización. La innovación destacable de esta publicación es el proceso WickTrim: cuantización mixta asistida por matriz de importancia (imatrix) que, según el autor, mejora la fidelidad frente a la cuantización estándar de llama.cpp a igualdad de tamaño, con métricas de coincidencia de siguiente token sobre Wikipedia y código. El repositorio cita numerosas referencias arXiv (entre ellas 2402.04396, 2407.09141, 2406.11717 y 2210.17323), que el autor asocia a su informe técnico y a los métodos empleados.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento y generación de código, con métricas de fidelidad medidas específicamente sobre tareas de código.
- Capacidad de visión mediante un fichero adicional (según la model card).
- Ejecución local con llama.cpp y compatibilidad con endpoints de inferencia.
- Soporte de cuantizaciones mixtas con precisión por capa para ajustar VRAM y calidad.
- Modo experto en CPU (`--cpu-moe` en llama.cpp) para mantener parte de los expertos fuera de la GPU.
- Tool calling / function calling, agentes multi-paso y razonamiento multi-turno: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Asistente de código local: desplegar la variante Q4_K_M (33,7 GB) en una GPU con 24 GB usando `--cpu-moe` para los expertos y obtener un 96,2 % de coincidencia de siguiente token respecto al base en tareas de código.
- Chat privado en estación de trabajo: usar IQ2_M o Q2_K (24-25 GB de descarga, 12-13 GB en VRAM) para conversación interactiva en equipos con 16 GB de VRAM.
- Análisis de documentos con imágenes: añadir el fichero de visión y explotar la capacidad multimodal del base para tareas de extracción de información.
- Evaluación de técnicas de cuantización: comparar las variantes IQ2_M a Q5_K_M frente a los ficheros equivalentes de llama.cpp con las métricas de fidelidad publicadas.
- Servidor de inferencia con endpoints: aprovechar la compatibilidad con endpoints y el pipeline text-generation para integrar el modelo en servicios internos.
- Prototipado de agentes y RAG: usar la variante Q5_K_M (37 GB) cuando la fidelidad al modelo original sea prioritaria frente a la huella de memoria.
- Investigación de despliegue MoE: medir el compromiso entre expertos en GPU y en CPU con llama.cpp para perfilar arquitecturas de servicio.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor (proporción de coincidencia del siguiente token con el modelo completo):

| Fichero | Descarga | VRAM (expertos en GPU) | Wikipedia (WickTrim) | Wikipedia (llama.cpp) | Código (WickTrim) | Código (llama.cpp) |
|---|---|---|---|---|---|---|
| 24.1GB-IQ2_M | 24 GB | 12 GB | 83,3 % | 75,3 % | 91,6 % | 88,6 % |
| 25.1GB-Q2_K | 25 GB | 13 GB | 85,6 % | 76,4 % | 92,5 % | 88,9 % |
| 26.1GB-IQ3_XXS | 26 GB | 14 GB | 86,9 % | 80,8 % | 93,4 % | 90,4 % |
| 27.2GB-IQ3_S | 27 GB | 15 GB | 88,3 % | 83,3 % | 94,0 % | 92,2 % |
| 29.4GB-Q3_K_M | 29 GB | 17 GB | 90,4 % | 84,6 % | 95,1 % | 92,8 % |
| 31.1GB-IQ4_XS | 31 GB | 19 GB | 91,3 % | 87,9 % | 95,5 % | 94,5 % |
| 33.7GB-Q4_K_M | 34 GB | 21 GB | 92,1 % | 88,9 % | 96,2 % | 94,8 % |
| 37.0GB-Q5_K_M | 37 GB | 25 GB | 92,9 % | 91,4 % | 96,6 % | 96,1 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada (expertos en GPU): de 12 GB (IQ2_M) a 25 GB (Q5_K_M) para los pesos, más margen para la caché KV y el contexto de chat.
- VRAM estimada con `--cpu-moe`: alrededor de 2,0-2,5 GB en GPU, con los expertos en memoria RAM del sistema (el autor no cronometra esta modalidad en todas las variantes).
- GPU recomendadas: ninguna lista oficial; por los rangos de memoria, encajan tarjetas de 16 GB (Q2_K/IQ2_M), 24 GB (Q2_K a Q3_K_M completos, Q4_K_M con expertos en CPU) y 32-40 GB (Q4_K_M/Q5_K_M completos).
- Compatibilidad con GPU de consumo: sí, las variantes IQ2_M y Q2_K caben en GPUs de 12-16 GB; Q4_K_M y Q5_K_M requieren 24 GB o bien offload de expertos a CPU.
- Despliegue: llama.cpp (formato GGUF nativo), Ollama (formato GGUF compatible), endpoints de inferencia compatibles; vLLM y TGI no se mencionan para GGUF en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wicked-Qwen4-35B-Alibaba-GGUF (esta ficha) | 56,4 B totales | no disponible | Apache-2.0 | Hugging Face, GGUF | Cuantizaciones WickTrim con métricas de fidelidad publicadas |
| Qwen/Qwen4-35B-A3B | no disponible (base de 35B-A3B) | no disponible | Apache-2.0 | Hugging Face | Modelo base original en formato completo |
| Cuantizaciones GGUF estándar de llama.cpp del mismo base | 56,4 B totales | no disponible | Apache-2.0 | Hugging Face / llama.cpp | Referencia de comparación: menor coincidencia de siguiente token en las mismas métricas |

Otros modelos comparables de la misma categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros, no un lanzamiento oficial de Alibaba; el autor indica explícitamente que el equipo Qwen no lo respalda.
- La cuantización introduce deriva: incluso en Q5_K_M la coincidencia de siguiente token es del 92,9 % en Wikipedia y del 96,6 % en código, no del 100 %.
- Las métricas de fidelidad son del propio autor y se miden sobre dos dominios (Wikipedia y código); no equivalen a benchmarks de tareas y no tienen verificación independiente en la información disponible.
- Riesgo de alucinación propio de los modelos generativos; no se han publicado evaluaciones de seguridad, sesgos o toxicidad.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos de los evaluados por Alibaba.
- Licencia Apache-2.0 permite uso comercial y modificación, pero conviene revisar la licencia del modelo base enlazada por el autor.
- El modo `--cpu-moe` reduce la VRAM necesaria a costa de latencia; el autor no ha medido el rendimiento de todas las variantes en ese modo.
- La model card está en buena parte orientada a promoción de los métodos del autor y contiene filtraciones de plantilla; conviene validar las afirmaciones con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Wicked-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Informe técnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código WickTrim: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Informe Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Anuncio de Qwen: https://x.com/Alibaba_Qwen/status/2128672205282435077
- Historial de commits del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/commits/main
- Historial de commits del repositorio: https://huggingface.co/MouseWurX/Wicked-Qwen4-35B-A3B-GGUF/commits/main
