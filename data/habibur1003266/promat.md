# Habibur1003266/PROMAT

## Resumen

PROMAT es un ajuste fino del modelo de lenguaje Gemma 4 12B de Google, especializado en la generación de estructuras cristalinas representadas como texto. Lo desarrollan Md Habibur Rahman y Ahmad Ahmad, y parte de 110.728 cristales del Materials Project para que el modelo, dada una composición química y un grupo espacial, devuelva las longitudes y ángulos de la celda unidad y, a continuación, un elemento y un conjunto de coordenadas fraccionarias por átomo. Los pesos publicados son la fusión de los tres adaptadores descritos en el artículo "Fine-Tuned Large Language Model Guides the Discovery of a Defect-Tolerant SrZrS3 Solar Absorber".

El modelo conserva la arquitectura y el tamaño del Gemma 4 12B original: 11.959.730.176 parámetros almacenados en bfloat16 (unos 23 GB de pesos, 24 GB de repositorio). La relevancia actual reside en que traslada una tarea clásica de ciencia de materiales, la predicción de estructuras cristalinas, al formato de generación de texto autoregresiva con un esquema de salida estricto y parseable mediante pymatgen.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face. No se han publicado resultados de benchmarks ni información sobre idiomas soportados, y el modelo no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 12B, tag `gemma4_unified`) |
| Parámetros totales | 11.959.730.176 (11,96 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

PROMAT es un ajuste fino supervisado del modelo base `google/gemma-4-12B`, un transformer decoder-only con capacidad multimodal de entrada imagen-texto según los tags del repositorio, aunque la tarea objetivo es puramente text-to-text. El entrenamiento se realizó en tres etapas encadenadas, fusionando cada adaptador en los pesos antes de iniciar la siguiente:

| Etapa | Datos | Checkpoint |
|---|---|---|
| SFT con LoRA (r = 16, alpha = 32) | 221.456 filas de 110.728 cristales del Materials Project con 40 sitios o menos | paso 4.200 |
| Expert iteration | respuestas válidas y nuevas del modelo dentro de 0,1 eV/átomo del hull convexo | paso 238 |
| DPO (Direct Preference Optimization) | pares de respuesta elegida y rechazada para el mismo prompt | paso 30 |

La innovación técnica principal es la representación de la estructura cristalina como texto plano con un formato fijo: una línea con las longitudes `a b c` en angstrom, otra con los ángulos `alpha beta gamma` en grados, y a continuación pares de líneas con el elemento y sus coordenadas fraccionarias. Este esquema permite leer la salida con `promat.formatb.to_structure` del repositorio GitHub y convertirla en un objeto `Structure` de pymatgen. Los prompts aceptan restricciones adicionales como número de átomos, rango de band gap o densidad.

## Capacidades

- Generación de estructuras cristalinas a partir de una composición y un grupo espacial, con longitudes y ángulos de celda y coordenadas fraccionarias por átomo.
- Generación a partir de un conjunto de elementos ("contiene exactamente los elementos S, Sr, Zr").
- Condicionamiento por número de átomos en la celda unidad, rango de band gap (DFT de Materials Project) y densidad.
- Salida en formato parseable y convertible a `pymatgen.Structure`.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (tag `image-text-to-text`), sin documentación de uso específico en la model card.
- Modo de conversación mediante `apply_chat_template`, con etiquetas think desactivables (`enable_thinking=False`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Búsqueda de absorbedores solares: el propio artículo usa PROMAT para proponer estructuras candidatas y localizar el absorbedor SrZrS3 tolerante a defectos; el modelo genera la estructura y el equipo la relaja y valida con DFT.
- Cribado de materiales por band gap: se pide una estructura con un rango de gap concreto (por ejemplo, 0,5-1,0 eV) para generar candidatos en el rango de interés de fotovoltaica o fotocatálisis, con la advertencia de que el gap solicitado no modifica el gap calculado de la estructura generada.
- Generación de estructuras de referencia para validación computacional: se obtiene una estructura inicial razonable que después se relaja con DFT o potenciales interatómicos, reduciendo el coste de partir de una celda aleatoria.
- Exploración de composiciones con elementos concretos: dado un conjunto de elementos disponibles o restringidos, el modelo propone estructuras que los contienen exactamente, útil para explorar espacios químicos acotados por disponibilidad de precursores.
- Aumento de datasets de entrenamiento: las estructuras generadas que pasan el test de validez (14.928 de 21.539 en el artículo) pueden servir como datos sintéticos para entrenar otros modelos de predicción estructural.
- Docencia y prototipado en ciencia de materiales: el formato de salida legible y la conversión directa a pymatgen facilitan demostraciones de predicción estructural sin infraestructura de DFT.
- Generación condicionada por densidad: se puede pedir una estructura con densidad aproximada (por ejemplo, 4,2 g/cm³) para filtrar candidatos por criterios de procesabilidad o peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una métrica de validez de las salidas: en el artículo, 14.928 de 21.539 respuestas decodificadas superaron el test de validez (decodificación correcta, fórmula y grupo espacial solicitados y ausencia de átomos solapados), lo que equivale a aproximadamente el 69,3 %.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 24 GB en bfloat16 para los pesos (23 GB) más el overhead de activaciones y caché KV; en cuantización de 8 bits se situaría en torno a 12-13 GB y en 4 bits en torno a 7-8 GB, aunque no hay cuantizaciones publicadas ni verificadas para este modelo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 sin cuantizar; RTX 4090 (24 GB) al límite en bfloat16 y con margen si se cuantiza.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización o con bfloat16 ajustando el contexto; en GPUs de 16 GB o menos requiere cuantización de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF, que no están publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PROMAT | 11,96 mil millones | no disponible | Generación de estructuras cristalinas como texto | Apache 2.0 | Hugging Face |
| Gemma 4 12B (base) | 11,96 mil millones | no disponible | LLM multimodal generalista | Apache 2.0 (según la model card) | Hugging Face |
| Modelos especializados en predicción cristalina (p. ej. enfoques tipo diffusion o GNN) | no disponible | no aplica | Predicción estructural | variable | variable |

No se dispone de datos de rendimiento comparativo entre PROMAT y alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad. Cualquier comparación cuantitativa con modelos de predicción cristalina requeriría ejecutar los mismos conjuntos de validación.

## Limitaciones y advertencias

- Las respuestas son salida cruda del modelo: hay que comprobar que decodifican, que tienen la fórmula y el grupo espacial solicitados y que no hay átomos solapados, y después relajar la estructura. Solo el 69,3 % de las respuestas del artículo pasaron el test de validez.
- Un rango de band gap en el prompt no desplaza los band gaps calculados de la estructura generada; el condicionamiento por gap es débil.
- Los cristales de entrenamiento tienen 40 sitios o menos, por lo que la fiabilidad fuera de ese rango no está documentada.
- Una estructura generada que no aparezca en bases de datos cristalográficas puede haber sido reportada previamente; no hay garantía de novedad.
- Riesgo de alucinación estructural: el modelo puede producir coordenadas o grupos espaciales inconsistentes con la simetría solicitada.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4 12B hereda los sesgos del modelo base, no evaluados para este ajuste.
- Idiomas soportados no documentados; los prompts de ejemplo están en inglés.
- Licencia Apache 2.0, que según la model card es la licencia de Gemma 4; conviene verificar los términos del modelo base para uso comercial.
- Sin descargas ni validación comunitaria en el momento de la consulta; el repositorio es reciente y de un único autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Habibur1003266/PROMAT
- Demo (Space): https://huggingface.co/spaces/Habibur1003266/PROMAT
- Repositorio GitHub (código, notebooks, datos y adaptadores): https://github.com/material-hub/promat
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Artículo: "Fine-Tuned Large Language Model Guides the Discovery of a Defect-Tolerant SrZrS3 Solar Absorber", Md Habibur Rahman y Ahmad Ahmad (referenciado en la model card; sin enlace directo en la información disponible)
- Materials Project (origen de los datos de entrenamiento): https://materialsproject.org
