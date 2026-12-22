# mradermacher/Mellora_Aurora_14b-i1-GGUF

## Resumen

Mellora_Aurora_14b-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base hangnnn/Mellora_Aurora_14b, un modelo de 14.768.307.200 parametros (aproximadamente 14,8 mil millones) etiquetado con la arquitectura qwen3 y orientado a conversacion y acompanamiento ("companion") en chino. El modelo original esta publicado en transformers con licencia Apache 2.0 y se distribuye en bf16, con etiquetas que lo marcan como experimental.

La relevancia de este repositorio es practica: permite ejecutar el modelo en hardware de consumo mediante llama.cpp y formatos GGUF, con cuantizaciones que van desde 3,7 GB (i1-IQ1_S) hasta 12,2 GB (i1-Q6_K), usando ficheros imatrix para preservar la calidad en niveles bajos de bits. El repositorio ocupa 170,7 GB en total e incluye tanto cuantizaciones estaticas como ponderadas con imatrix.

No hay informacion publicada en la model card sobre longitud de contexto, datos de entrenamiento, benchmarks ni capacidades detalladas mas alla de las etiquetas del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (segun etiquetas del Hub; detalles no disponibles) |
| Parametros totales | 14.768.307.200 (aprox. 14,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en bf16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Las etiquetas del Hub indican qwen3 como familia arquitectonica, lo que sugiere un transformer de tipo decoder-only con mecanismos de atencion habituales en esa familia, pero no se proporcionan detalles sobre numero de capas, dimensiones ocultas, atencion lineal, decodificacion especulativa ni composicion del dataset.

Tampoco se documenta el numero de tokens de entrenamiento, si hubo RLHF, DPO u otras tecnicas de alineacion, ni el origen de los datos. El modelo esta marcado como experimental y orientado a conversacion y acompanamiento en chino, lo que sugiere un ajuste fino sobre una base qwen3 con un corpus conversacional, aunque esto no se confirma en la informacion disponible.

La contribucion tecnica de este repositorio concreto es la cuantizacion: mradermacher aplica cuantizaciones ponderadas con fichero imatrix (importancia por matriz) para reducir la perdida de calidad en niveles de 1 a 6 bits, con notas del autor sobre que cuantizaciones IQ suelen superar a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto en chino, con etiqueta explicita de idioma zh.
- Conversacion multi-turno, segun las etiquetas conversational y companion.
- Orientacion a asistencia de acompanamiento conversacional.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Capacidades multilingues: solo chino segun los metadatos; no disponible para otros idiomas.

## Casos de uso

- Chat conversacional en chino en local: el modelo puede desplegarse con llama.cpp u Ollama usando cuantizaciones Q4_K_M (9,1 GB) o Q5_K_M (10,6 GB) para mantener calidad conversacional en una GPU de consumo o incluso en CPU con suficiente RAM.
- Asistente de acompanamiento en aplicaciones de escritorio: las etiquetas companion y conversational sugieren su uso en interfaces de chat personal, con la ventaja de ejecucion privada sin depender de APIs externas.
- Prototipado de agentes conversacionales en chino: util como componente de generacion de respuestas en pipelines donde el resto del sistema gestiona herramientas y estado, ya que el modelo no documenta tool calling nativo.
- Evaluacion de cuantizaciones: el repositorio incluye 24 niveles de cuantizacion mas el fichero imatrix, lo que permite comparar calidad frente a tamano para elegir el punto de equilibrio en un despliegue concreto.
- Despliegue en entornos con restricciones de VRAM: las variantes IQ2/IQ3 (4,4 a 8,0 GB) permiten ejecutar el modelo en GPUs de 6 a 8 GB, aunque con degradacion de calidad documentada por el autor.
- Investigacion sobre modelos conversacionales en chino: al ser un modelo experimental con licencia Apache 2.0, puede usarse como base para experimentos de ajuste fino o evaluacion comparativa en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Rangos: 3,7-5,9 GB (IQ1/IQ2), 6,0-8,0 GB (IQ3/Q3), 8,2-9,5 GB (IQ4/Q4), 10,4-10,6 GB (Q5), 12,2 GB (Q6).
- GPU recomendadas: no disponibles de forma especifica; por tamano, una RTX 3060 de 12 GB o RTX 4070 de 12 GB puede ejecutar Q4_K_M y Q5_K_M con contexto moderado; una RTX 4090 de 24 GB permite Q6_K con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizaciones IQ3/IQ4, y en tarjetas de 12 GB o superiores con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers. El repositorio incluye el fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base pertenece a la familia qwen3 con aproximadamente 14,8 B de parametros y licencia Apache 2.0, pero no se han publicado comparativas en la model card.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Mellora_Aurora_14b (base) | 14,8 B | no disponible | apache-2.0 | bf16 | no disponible |
| Mellora_Aurora_14b-i1-GGUF | 14,8 B | no disponible | apache-2.0 | GGUF (24 cuantizaciones) | no disponible |
| Alternativas qwen3 de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor; no hay garantias de calidad en produccion.
- Solo soporta chino segun los metadatos; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- No se documenta longitud de contexto, lo que impide planificar despliegues con conversaciones largas sin pruebas previas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Las cuantizaciones de 1 y 2 bits (IQ1_S a IQ2_M, 3,7-5,4 GB) tienen calidad degradada segun las notas del propio autor ("for the desperate", "very low quality").
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es experimental y no se documentan sesgos conocidos; conviene evaluar antes de desplegar.
- El repositorio ocupa 170,7 GB; descargar solo la cuantizacion necesaria.
- No hay informacion sobre tool calling, agentes ni modo de pensamiento, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mellora_Aurora_14b-i1-GGUF
- Modelo base: https://huggingface.co/hangnnn/Mellora_Aurora_14b
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Mellora_Aurora_14b-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mellora_Aurora_14b-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
