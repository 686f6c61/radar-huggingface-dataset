# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF es una compilación de cuantizaciones GGUF para llama.cpp del modelo akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift, a su vez una edición de rechazos (*refusal-edited*, también etiquetada como *abliterated*) de mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo de arquitectura Mixture-of-Experts con 98.492.739.727 parámetros totales según los metadatos del Hub y aproximadamente 7.000 millones de parámetros activos (A7B), orientado a razonamiento conversacional y a entrada de imagen y texto.

La peculiaridad técnica más relevante de esta ficha es que los 512 expertos enrutados por capa fueron entrenados con cuantización consciente (QAT) en MXFP4 y Mistral solo publicó esa forma, por lo que no existe una copia de mayor precisión de los expertos. Cada archivo GGUF re-cuantiza pesos que ya son de 4 bits, de modo que la única versión sin pérdida adicional es el propio MXFP4 (59,9 GB); el resto de archivos aplica una refinación MACaQ-R que re-resuelve los pesos cuantizados de cada experto contra activaciones muestreadas del propio modelo, en lugar de aceptar el redondeo estándar de llama.cpp.

El interés práctico radica en la tabla de compromisos que publica el autor: la refinación reduce la divergencia KL entre un 61 % y un 92 % según el tipo de cuantización, permitiendo que un archivo IQ2_M de 36,2 GB pase de una perplejidad incoherente (+232,6 %) a +9,8 %, lo que hace viable este MoE de ~95B en GPUs de 40 GB. El modelo está marcado como *research-only*, con alineación de seguridad eliminada deliberadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con 512 expertos enrutados por capa, torre de visión y proyector multimodal (mmproj); etiquetado MTP en los tags del repositorio |
| Parametros totales | 98.492.739.727 (~98,5B) según metadatos del Hub; nombre comercial 95B |
| Parametros activos | ~7B (denominación A7B) |
| Longitud de contexto | No disponible de forma explícita; las mediciones de VRAM y calidad se realizan a 32K tokens |
| Tipos de cuantizacion | MXFP4 (sin pérdida, origen), Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS, todas refinadas con MACaQ-R; proyector de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | `other`, con nombre `mistral-5-ecosystem-open-weight` (archivo LICENSE.md); etiquetado `research-only` |
| Formato de pesos | GGUF (llama.cpp), más mmproj F16 para la torre de visión |
| Repositorio | 521,9 GB totales; 11.596 descargas, 3 likes; creado 2026-12-19, actualizado 2026-12-31 |
| Pipeline / tarea | image-text-to-text, conversacional, compatible con endpoints |

## Arquitectura y entrenamiento

El modelo sigue la familia NemoChonk de Mistral con una arquitectura MoE de 98,5B parámetros totales y ~7B activos, con 512 expertos enrutados por capa y un módulo de visión que se distribuye separado como `mmproj` en F16 (3,34 GB). Los tags del repositorio mencionan MTP (*multi-token prediction*) y razonamiento, aunque la model card no detalla el mecanismo. No hay información sobre el número de tokens de entrenamiento, composición del dataset ni proceso de RLHF/DPO en la información disponible.

La cadena de derivación es explícita: `mistralai/NemoChonk-Nano-95B-A7B-Preview` → `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift` (edición de rechazos, con un coste medido de KL 0,0165 y +1,1 % de perplejidad frente al original sin editar, y sin tocar la torre de visión) → esta batería de GGUF refinados con MACaQ-R. Dado que los expertos solo existen en MXFP4 por diseño QAT de Mistral, no hay escalera Q8/Q6/Q5/Q4: esos formatos serían mayores que la fuente de 4 bits, no más pequeños. La refinación MACaQ-R (implementación de Huawei CSL) re-resuelve los pesos cuantizados de cada experto contra activaciones muestreadas del propio modelo, lo que explica las reducciones de KL del 61,1 % (Q3_K_M), 66,1 % (IQ3_XXS), 66,2 % (Q2_K), 92,1 % (IQ2_M) y 74,7 % (IQ2_XXS).

## Capacidades

- Generación de texto conversacional de calidad razonablemente alta, orientada a razonamiento.
- Procesamiento de entrada de imagen y texto mediante el proyector multimodal F16 (`mmproj`), con 3,34 GB adicionales en memoria.
- Inferencia en llama.cpp con todas las cuantizaciones de la tabla (MXFP4, Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS).
- Comportamiento sin rechazo (*uncensored*, *abliterated*): responde a peticiones que el modelo base rechazaría.
- Etiquetado como *reasoning* y *MTP* en los tags, sin documentación técnica adicional en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no disponible; no se listan idiomas.

## Casos de uso

- Investigación sobre alineación y rechazo: comparar el comportamiento del modelo con el base `mistralai/NemoChonk-Nano-95B-A7B-Preview` para cuantificar qué decisiones de seguridad elimina una edición de rechazos; el repositorio incluye la medición de KL de la edición (0,0165) para aislar ese efecto.
- Estudio de cuantización de MoE: las tablas de KL y perplejidad frente a la fuente MXFP4 sin pérdida convierten este repositorio en un banco de pruebas reproducible para evaluar refinación MACaQ-R en expertos ya cuantizados a 4 bits.
- Despliegue local de razonamiento multimodal en GPU de gama alta: con IQ3_XXS (41,0 GB, KL 0,046, +3,1 % de perplejidad) se puede ejecutar el modelo con proyector de visión en una tarjeta de 48 GB, cubriendo tareas de imagen-texto a 32K de contexto.
- Evaluación de límites de compresión: IQ2_M (36,2 GB, +9,8 % de perplejidad) permite probar en una GPU de 40 GB si la calidad degradada es aceptable para análisis de documentos, resumen de texto o generación asistida en entornos où el presupuesto de memoria manda.
- Red-teaming y análisis de robustez: al carecer de moderación, el modelo sirve para generar y estudiar contenido adversario en entornos controlados de investigación de seguridad.
- Plataforma de pruebas comparativas de cuantizadores: el autor publica KL y perplejidad para cada archivo, con y sin refinación, lo que facilita replicar sus mediciones con `llama-perplexity --kl-divergence` sobre WikiText-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio sí publica métricas de cuantización propias, medidas con `llama-perplexity --kl-divergence` sobre WikiText-2 test (80 × 512 tokens, vocabulario completo) contra el propio MXFP4 sin pérdida (perplejidad 6,79):

| Archivo | Tipo | Tamaño | VRAM a 32K | KL vs sin pérdida | KL sin refinar | Perplejidad | Sin refinar |
|---|---|---|---|---|---|---|---|
| MXFP4 | MXFP4 (sin pérdida) | 59,9 GB | ~59 GiB (est.) | 0,000000 | — | 6,79 | — |
| Q3_K_M | Q3_K_M + MACaQ-R | 51,3 GB | 50,8 GiB | 0,0209 | 0,0538 | +1,4 % | +4,4 % |
| IQ3_XXS | IQ3_XXS + MACaQ-R | 41,0 GB | 41,2 GiB | 0,0461 | 0,1361 | +3,1 % | +12,9 % |
| Q2_K | Q2_K + MACaQ-R | 40,7 GB | 41,0 GiB | 0,0803 | 0,2377 | +7,3 % | +23,6 % |
| IQ2_M | IQ2_M + MACaQ-R | 36,2 GB | 36,7 GiB | 0,1029 | 1,3001 | +9,8 % | +232,6 % |
| IQ2_XXS | IQ2_XXS + MACaQ-R | 30,2 GB | 31,2 GiB | 0,2193 | 0,8668 | +20,6 % | +118,9 % |
| mmproj | F16 (proyector) | 3,34 GB | — | — | — | — | — |

## Requisitos de hardware

- VRAM estimada a 32K de contexto con proyector de visión cargado: 50,8 GiB (Q3_K_M), 41,2 GiB (IQ3_XXS), 36,7 GiB (IQ2_M), 31,2 GiB (IQ2_XXS); el MXFP4 sin pérdida requiere ~59 GiB en estimación.
- Correspondencia tarjeta/archivo recomendada por el autor: 80 GB → MXFP4; 64 GB → Q3_K_M; 48 GB → IQ3_XXS; 40 GB → IQ2_M; 32 GB → IQ2_XXS.
- No cabe en GPU de consumo de gama media: incluso el archivo más pequeño tiene 30,2 GB de pesos, por lo que el mínimo realista son tarjetas de 48/40 GB profesionales o de gama alta; en consumer GPU solo sería viable en configuraciones de 32 GB como maximizando IQ2_XXS con contexto reducido.
- Opciones de despliegue: llama.cpp (objetivo principal del repositorio), Ollama y derivados que consuman GGUF; no se documentan vLLM ni TGI.
- Ahorro de memoria: prescindir del proyector de visión libera 3,3 GiB; reducir el contexto también disminuye el uso de VRAM.
- Latencia y throughput: no disponibles en la información proporcionada. Se trata de un MoE de ~7B activos, factor relevante para el rendimiento, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF (esta ficha) | 98,5B totales / ~7B activos | 32K en pruebas | mistral-5-ecosystem-open-weight, research-only | GGUF en Hugging Face |
| akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift | 98,5B totales / ~7B activos | No disponible | mistral-5-ecosystem-open-weight | Pesos base del que derivan los GGUF; comportamiento y licencia análogos |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 98,5B totales / ~7B activos | No disponible | Mistral | Fuente original; conserva la alineación de seguridad, expertos solo en MXFP4 |
| Otros MoE abiertos de tamaño similar | No disponible | No disponible | No disponible | No disponible |

El único diferencial verificable frente a las dos versiones anteriores es el formato y el pipeline de cuantización: esta ficha no aporta cambios en arquitectura ni entrenamiento, solo GGUF ejecutables con calidad medida frente a la fuente MXFP4.

## Limitaciones y advertencias

- Herramienta de investigación: la alineación de seguridad se ha eliminado deliberadamente. El autor advierte de que el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o poco éticas sin moderación de contenido.
- Restricción de licencia: `mistral-5-ecosystem-open-weight` con etiqueta `research-only`; el uso comercial no está autorizado por la etiqueta del repositorio y debe revisarse el archivo LICENSE.md.
- Techo de precisión: los 512 expertos enrutados por capa solo existen en MXFP4; todo archivo salvo el MXFP4 añade una segunda cuantización sobre pesos ya de 4 bits, y no hay versión BF16 de referencia para medir contra ella.
- Degradación de calidad: IQ2_XXS (el mínimo para 32 GB) añade un +20,6 % de perplejidad y KL 0,2193; el autor lo describe como suelo de calidad visible en uso.
- Q2_K está dominado por IQ3_XXS (0,3 GB mayor pero con 43 % menos de KL y menos de la mitad de deriva de perplejidad); solo se publica por compatibilidad de herramientas.
- Riesgo de alucinación: no se han publicado benchmarks de razonamiento ni de fiabilidad; la única referencia es la perplejidad sobre WikiText-2 de la cuantización, no del modelo en tareas reales.
- Idiomas: no se documentan idiomas soportados.
- Contexto: no se especifica la longitud máxima oficial; las cifras de VRAM y calidad corresponden a 32K.
- Sin modularidad del proyector de visión: la edición de rechazos no toca la torre de visión, por lo que el comportamiento multimodal hereda el del modelo base.
- Responsabilidad: el autor declara que el modelo se proporciona sin garantía y sin aceptar responsabilidad.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF
- Modelo base cuantizado: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Modelo fuente de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- MACaQ (implementación de refinación): https://github.com/huawei-csl/MACaQ
- Infografía de KL y perplejidad: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF/resolve/main/infographic.png
