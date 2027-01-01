# mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix (denominadas i1) del modelo Sundance-26B-A4B-it-qat-DPO, publicado por mradermacher a partir del modelo base alphawolfdev/Sundance-26B-A4B-it-qat-DPO. El modelo original es un ajuste instruido con DPO orientado a escritura creativa, roleplay y narrativa ambientada en la frontera estadounidense del siglo XIX, con soporte bilingüe inglés-español y etiquetas que declaran un enfoque "anti-slop" y contenido NSFW.

El nombre indica una arquitectura MoE con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, presumiblemente derivada de la familia Gemma 4 según las etiquetas de la model card (la información disponible no permite confirmarlo con detalle). Los metadatos del Hub registran 25.233.142.046 parámetros en los pesos completos, lo que concuerda con la nomenclatura de 26B. El pipeline declarado es transformers.

La relevancia práctica de esta publicación es que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones de 8,4 GB (IQ1_S) a 16,9 GB (Q4_K_M), además de un archivo imatrix para generar cuantizaciones propias. El repositorio ocupa 241,2 GB y suma 10.342 descargas y 3 likes en el momento de la consulta. La licencia no está declarada en los metadatos, lo que constituye un bloqueo para uso comercial en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Gemma 4 segun etiquetas de la model card; detalle no disponible) |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | no disponible (aproximadamente A4B por nomenclatura, sin cifra verificada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, mas archivo imatrix |
| Idiomas soportados | Ingles y espanol (segun metadatos de la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (modelo base en formato transformers/safetensors) |
| Precision y cuantizacion de origen | qat (quantization-aware training) segun nomenclatura y metadatos |
| Tamano del repositorio | 241,2 GB |
| Compatibilidad de endpoints | endpoints_compatible (segun etiquetas) |

## Arquitectura y entrenamiento

La model card disponible corresponde a la cuantizacion y no describe la arquitectura interna del modelo original. Las etiquetas indican herencia de Gemma 4 y un diseno MoE con aproximadamente 4.000 millones de parametros activos sobre 25.233 millones totales. El sufijo "qat" sugiere un proceso de quantization-aware training, y "it-DPO" indica un ajuste instruido posterior con optimizacion de preferencias directa (DPO).

Los datasets declarados para el ajuste del modelo base son alphawolfdev/Sundance-26B-DPO-SFW, alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset y alphawolfdev/The-Irish-Penny-Journal, lo que orienta el ajuste hacia narrativa bilingue de frontera del siglo XIX, diario y escritura periodica. El numero de tokens de entrenamiento, la composicion exacta del dataset y si hubo fases adicionales de RLHF no figuran en la informacion proporcionada. La cuantizacion de mradermacher aplica calibracion imatrix para mejorar la fidelidad de cuantizaciones de baja precision.

## Capacidades

- Generacion de texto narrativo y de ficcion, con enfasis declarado en escritura creativa y ambientacion historica del siglo XIX.
- Roleplay conversacional de varios turnos, con etiquetas que indican estilo "anti-slop" (reduccion de formulismos genericos) y contenido NSFW.
- Capacidad multilingue ingles-espanol segun los metadatos de idioma del modelo base.
- Capacidad multimodal: la model card del cuantizador indica que es un modelo de vision y remite los archivos mmproj al repositorio estatico.
- Soporte conversacional e integracion con endpoints (etiqueta endpoints_compatible).
- No hay informacion disponible sobre tool calling, function calling, razonamiento multi-paso, modo thinking, matematicas o generacion de codigo.

## Casos de uso

- Generacion de ficcion historica: se puede usar para producir relatos y capitulos ambientados en la frontera estadounidense del siglo XIX, porque el ajuste DPO y los datasets de narrativa de frontera estan orientados a ese registro concreto.
- Aplicaciones de roleplay interactivo: la ventana conversacional y las etiquetas de roleplay permiten construir experiencias de personaje con personalidad consistente en ingles y espanol.
- Asistente de escritura para autores: el modelo puede ayudar a redactar dialogos y descripciones con voz de epoca, util cuando se necesita un tono menos generico que el de un modelo de proposito general.
- Localizacion creativa ingles-espanol: el soporte bilingue permite traducir y adaptar narraciones manteniendo el registro historico, con revision humana posterior.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (15,6 GB) y Q4_K_M (16,9 GB) permiten inferencia en una unica tarjeta con 24 GB de VRAM y flujos compatibles con llama.cpp.
- Investigacion sobre efecto de cuantizacion en modelos MoE: la disponibilidad de 20 variantes desde IQ1_S hasta Q4_K_M y un archivo imatrix permite medir degradacion de calidad frente a tamano, especialmente util para estudiar cuantizaciones extremas.
- Prototipado de modulos multimodales: al tratarse de un modelo de vision con archivos mmproj en el repositorio estatico, sirve para probar descripciones de imagen con un modelo compacto en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,4 GB (IQ1_S) y 16,9 GB (Q4_K_M) solo para los pesos; hay que anadir el coste de la ventana de contexto y, si se usa vision, el proyector mmproj.
- Rango de cuantizaciones practicas: IQ2_M (10,5 GB), IQ3_S (12,3 GB), IQ4_XS (14,0 GB), Q4_K_S (15,6 GB) y Q4_K_M (16,9 GB, recomendada por el autor de la cuantizacion).
- GPU recomendadas: en un rango de 24 GB de VRAM se pueden cargar comodamente IQ4_XS, Q4_K_S y Q4_K_M; GPUs profesionales tipo A100 y H100 admiten Q4_K_M con contexto amplio, aunque no hay datos que justifiquen un despliegue de ese coste.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB (por ejemplo, serie RTX 4090/3090) para cuantizaciones Q4 y en tarjetas con 12 a 16 GB para IQ2_XXS, IQ2_M o IQ3_XS, con calidad inferior.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para GGUF; vLLM y TGI no operan sobre GGUF, por lo que requeririan los pesos en transformers/safetensors del modelo base.
- Latencia y throughput estimados: no disponible. El autor de la cuantizacion no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de rendimiento del modelo que permitan una comparativa cuantitativa fiable con alternativas de tamano equivalente. La tabla recoge solo datos estructurales verificables.

| Modelo | Parametros totales | Contexto | Formato disponible aqui | Licencia | Idiomas |
|---|---|---|---|---|---|
| mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF | 25.233.142.046 | no disponible | GGUF (20 cuantizaciones) | no disponible | en, es |
| alphawolfdev/Sundance-26B-A4B-it-qat-DPO | no disponible | no disponible | transformers | no disponible | en, es |
| mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF (cuantizaciones estaticas) | 25.233.142.046 | no disponible | GGUF estatico | no disponible | en, es |
| Otros MoE abiertos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no se puede asumir permiso para uso comercial; hay que consultar el repositorio del modelo base antes de desplegarlo en producto.
- Orientacion NSFW y contenido para adultos: la model card incluye la etiqueta nsfw y el repo esta marcado como not-for-all-audiences, lo que exige filtrado y politicas de contenido si el uso es publico.
- Sesgo tematico: el ajuste se centra en narrativa de frontera del siglo XIX y roleplay, por lo que el rendimiento en tareas factuales, tecnicas o de razonamiento formal puede ser inferior al de modelos generalistas del mismo tamano; no hay benchmarks que lo confirmen.
- Riesgo de alucinacion: al ser un modelo orientado a ficcion y roleplay, es esperable que invente hechos historicos o detalles sin base, algo especialmente problematico si se usa como fuente de consulta.
- Idiomas: solo se declaran ingles y espanol; el espanol procede de un dataset bilingue de dominio narrativo, de modo que la calidad fuera de ese registro no esta verificada.
- Cuantizaciones extremas: el propio cuantizador advierte que IQ1_S es "for the desperate", IQ1_M "mostly desperate", Q2_K_S es "very low quality" e IQ3_XXS "lower quality"; usar esos tamanos en produccion degrada la fidelidad del texto.
- Contexto desconocido: no se indica la longitud de contexto, por lo que el dimensionamiento de memoria para conversaciones largas debe hacerse por prueba empirica.
- Cuantizacion no determinista respecto al original: aunque imatrix reduce la perdida, no hay evaluacion publicada del impacto de la cuantizacion en la calidad de escritura creativa.
- Vision: los archivos mmproj no estan en este repositorio, sino en el repositorio de cuantizaciones estaticas; hay que descargarlos por separado para usar la entrada de imagen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- Pagina de vista rapida del cuantizador: https://hf.tst.eu/model#Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Dataset DPO: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-DPO-SFW
- Dataset narrativo bilingue: https://huggingface.co/datasets/alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset
- Dataset de diario: https://huggingface.co/datasets/alphawolfdev/The-Irish-Penny-Journal
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
