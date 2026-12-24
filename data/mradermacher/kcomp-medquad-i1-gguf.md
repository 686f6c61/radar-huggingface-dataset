# mradermacher/KCOMP-MedQuAD-i1-GGUF

## Resumen

KCOMP-MedQuAD-i1-GGUF es un paquete de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Jay-Cho/KCOMP-MedQuAD. El autor de la cuantización aplica cuantización con matriz de importancia (imatrix) en formato i1, siguiendo la metodología de llama.cpp para preservar la mayor calidad posible a cada nivel de compresión. El modelo contiene aproximadamente 2.506 millones de parámetros (2,5 B) y está orientado a inglés.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 2,5 B en hardware modesto, desde un IQ1_S de 0,9 GB hasta un Q6_K de 2,2 GB, lo que facilita su despliegue en GPU de consumo o incluso en CPU. El repositorio contiene 29 archivos GGUF con distintos niveles de cuantización y un tamaño total de 31,9 GB. La información sobre la arquitectura interna, el contexto y los datos de entrenamiento del modelo base no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.506.176.512 (2,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (repositorio con 29 archivos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Jay-Cho/KCOMP-MedQuAD: ni el tipo de transformer, ni la composición del dataset, ni el número de tokens de entrenamiento, ni métodos de alineación como RLHF o DPO. Los metadatos del Hub indican que el modelo base se distribuye con la librería transformers.

La contribución de esta publicación es exclusivamente la cuantización: mradermacher aplica cuantización estática de tensores (output_tensor_quantised: 1, quantize_version: 2) con matriz de importancia (imatrix) para producir los archivos i1. La integración de imatrix permite asignar más bits a los tensores con mayor impacto en la perplejidad, de modo que las variantes IQ de bajo bit (por ejemplo IQ3_S) obtienen mejor calidad que cuantizaciones estáticas de tamaño comparable según las notas del autor. El repositorio ofrece además una versión con cuantizaciones estáticas en mradermacher/KCOMP-MedQuAD-GGUF.

## Capacidades

- Generación de texto en inglés, según el idioma declarado en los metadatos.
- Ejecución local mediante llama.cpp y compatibilidad con ecosistemas GGUF.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, función calling ni agentes en la información disponible.
- No se documenta modo de pensamiento ni etiquetas think.
- No se documentan capacidades multimodales ni de audio.

## Casos de uso

- Inferencia local en equipos de escritorio: las variantes Q4_K_M (1,7 GB) y Q5_K_M (1,9 GB) permiten ejecutar el modelo en GPU de consumo con 4 GB de VRAM o en CPU con llama.cpp.
- Prototipado de aplicaciones en inglés en portátiles sin GPU dedicada: la variante IQ4_XS (1,6 GB) o Q3_K_M (1,5 GB) cabe en memoria RAM y ofrece un compromiso razonable entre velocidad y calidad.
- Investigación sobre cuantización: el repositorio reúne 24 niveles de cuantización del mismo modelo, lo que permite comparar perplejidad y calidad entre IQ y Q estándar a distintos bit.
- Validación de pipelines GGUF: los tests de carga, tokenización y generación con distintos cuantizadores pueden ejecutarse contra este repositorio por su cobertura de formatos.
- Despliegue en entornos con VRAM muy limitada: las variantes IQ1_S e IQ1_M (0,9 GB) permiten ejecutar el modelo en tarjetas de 2 GB, con la advertencia de calidad muy degradada que el propio autor indica.
- Servidores de bajo coste y contenedores: un Q4_K_M de 1,7 GB facilita empaquetar la inferencia en imágenes Docker con requisitos de memoria reducidos para tareas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,9 GB (i1-IQ1_S) y 2,2 GB (i1-Q6_K) de pesos en disco; añadir aproximadamente 1-2 GB para claves/valores según la longitud de contexto (no documentada).
- GPU recomendadas: no se documenta ninguna concreta; el tamaño del modelo permite su ejecución en RTX 3060 (12 GB), RTX 4070, RTX 4090 y GPUs con 4 GB o más. En tarjetas de 2 GB solo cabría IQ1_S o IQ2_XS.
- Cabe en GPU de consumo: sí, en todas las variantes desde IQ1_S hasta Q6_K en GPUs con 4 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), KoboldCpp, LM Studio y motores basados en GGUF. No se documenta vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| KCOMP-MedQuAD-i1-GGUF | 2,5 B | no disponible | no disponible | GGUF (29 cuantizaciones i1) | no disponible |
| KCOMP-MedQuAD-GGUF (mradermacher, estáticas) | 2,5 B | no disponible | no disponible | GGUF (cuantizaciones estáticas) | no disponible |
| Jay-Cho/KCOMP-MedQuAD (base) | 2,5 B | no disponible | no disponible | safetensors / transformers | no disponible |
| Alternativas de 2-3 B de otro tipo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; verificar antes de cualquier uso comercial o de redistribución.
- La arquitectura, el contexto y los datos de entrenamiento del modelo base no están documentados en esta ficha, lo que impide evaluar riesgos específicos del modelo.
- El modelo está entrenado y declarado solo para inglés; el uso en otros idiomas no está soportado.
- Riesgo de alucinación no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Las cuantizaciones de muy bajo bit (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q2_K_S) degradan la calidad de forma sustancial, según las notas del propio autor; para producción conviene usar Q4_K_S o superiores.
- El repositorio ocupa 31,9 GB en total; descargar la variante concreta y no el repositorio completo si no se necesita comparar.
- No hay información sobre sesgos sociales, de género o culturales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/KCOMP-MedQuAD-i1-GGUF
- Modelo base: https://huggingface.co/Jay-Cho/KCOMP-MedQuAD
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/KCOMP-MedQuAD-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#KCOMP-MedQuAD-i1-GGUF
- Repositorio de peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
