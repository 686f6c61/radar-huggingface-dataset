# mradermacher/Carangas-26B-GGUF

## Resumen

Carangas-26B-GGUF es la version cuantizada en formato GGUF del modelo Carangas-26B, desarrollado por Carangueijo-Labs y cuantizado por mradermacher. El modelo base cuenta con 26.070.385.152 parametros (26B) y esta orientado a tareas conversacionales y generacion de texto, con enfasis en portugues de Brasil (pt-br) e ingles. Su arquitectura se identifica en las etiquetas del repositorio como "looped-moe" (mixture of experts con bucles recurrentes), una variante poco habitual que combina el enrutamiento disperso con capas aplicadas de forma iterativa.

El lanzamiento es relevante porque demuestra que modelos de 26B con arquitectura MoE bucleada pueden distribuirse en cuantizaciones GGUF desde 11 GB (Q2_K) hasta 27,9 GB (Q8_0), lo que permite su despliegue en hardware de consumo mediante llama.cpp, Ollama o motores compatibles con GGUF. La licencia Apache 2.0 facilita el uso comercial y la modificacion.

El repositorio, publicado el 20 de diciembre de 2026 y actualizado el 22 de diciembre de 2026, acumula 2514 descargas y ocupa 190,5 GB en total, incluyendo todos los ficheros de cuantizacion y los complementos multimodales (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | looped-moe (mixture of experts con capas bucleadas), segun etiquetas del repositorio |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; complementos mmproj en f16 y Q8_0 |
| Idiomas soportados | portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; modelo base en formato transformers) |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como "looped-moe", lo que indica un diseno de mezcla de expertos en el que determinadas capas se ejecutan repetidamente. No se dispone de informacion sobre el numero de parametros activos por token, la distribucion de expertos, el numero de bucles ni la configuracion de atencion. El modelo base, Carangueijo-Labs/Carangas-26B, esta en formato transformers y sirve como origen de estas cuantizaciones estaticas.

No hay datos disponibles sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas. El repositorio incluye complementos multimodales (mmproj), lo que sugiere soporte de entrada visual en el modelo base, aunque la model card del cuantizador no lo detalla.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Enfasis en portugues de Brasil (pt-br) e ingles, con etiquetas "brazil" y "portuguese".
- Capacidad multimodal probable, dado que se proporcionan ficheros mmproj (f16 y Q8_0) como complemento multimodal, aunque las modalidades exactas no estan documentadas.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling, function calling, modo thinking o razonamiento multi-paso: no disponible.
- Capacidades de codigo, matematicas o agentes: no disponible.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo esta orientado a conversacion en pt-br, por lo que puede desplegarse como chatbot de soporte para mercados brasileiros con llama.cpp o Ollama.
- Asistentes conversacionales locales: las cuantizaciones Q4_K_M (17,6 GB) y Q5_K_M (20,0 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en configuraciones con memoria unificada.
- Traduccion y generacion de contenido bilingue portugues-ingles: el soporte declarado de pt y en lo hace adecuado para tareas de redaccion y adaptacion de textos entre ambos idiomas.
- Prototipado e investigacion de arquitecturas MoE bucleadas: al ser una cuantizacion GGUF de un modelo "looped-moe", sirve para experimentar con su comportamiento en motores de inferencia locales sin necesidad de infraestructura de gran escala.
- Despliegue en entornos con recursos limitados: la version Q2_K (11 GB) permite probar el modelo en GPUs de 16 GB o sistemas con RAM suficiente, a costa de calidad.
- Analisis multimodal experimental: los ficheros mmproj habilitan entrada de imagenes en motores que soporten GGUF multimodal, aunque la documentacion al respecto es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11 GB (Q2_K) y 27,9 GB (Q8_0) solo para los pesos; hay que anadir overhead de contexto KV y buffers.
- Cuantizaciones recomendadas por el autor: Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB), marcadas como "fast, recommended"; Q6_K (23,6 GB) y Q8_0 (27,9 GB) para maxima calidad.
- GPU recomendadas: no disponible de forma explicita; por tamano, Q4_K_M encaja en GPUs de 24 GB (RTX 4090, A10G) con margen ajustado; Q8_0 requiere 32 GB o mas (A100 40GB, H100).
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q5_K_M (20,0 GB) dejando margen para contexto; Q6_K y Q8_0 requieren memoria superior.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base puede servirse con transformers.
- Latencia y throughput estimados: no disponible.
- Complementos multimodales: mmproj-f16 (0,7 GB) y mmproj-Q8_0 (0,4 GB) anaden requisitos minimos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Carangas-26B-GGUF | 26B | no disponible | Apache 2.0 | GGUF | Cuantizacion estatica de Carangueijo-Labs/Carangas-26B |
| Carangueijo-Labs/Carangas-26B | 26B | no disponible | Apache 2.0 | transformers | Modelo base; mismos parametros |
| Carangas-26B-i1-GGUF | 26B | no disponible | Apache 2.0 | GGUF | Cuantizaciones ponderadas/imatrix del mismo modelo base, por mradermacher |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores de tamano o tarea equivalente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en portugues de Brasil e ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: solo se declaran pt y en; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Carangueijo-Labs/Carangas-26B.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- La documentacion sobre arquitectura "looped-moe", parametros activos y capacidades multimodales es escasa; en produccion conviene validar el comportamiento real antes de desplegar.
- El repositorio ocupa 190,5 GB en total, por lo que la descarga completa es costosa; conviene seleccionar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Carangas-26B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Carangas-26B-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Carangas-26B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
