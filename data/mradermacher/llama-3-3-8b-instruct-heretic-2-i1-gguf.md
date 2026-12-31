# mradermacher/Llama-3.3-8B-Instruct-heretic-2-i1-GGUF

## Resumen

Llama-3.3-8B-Instruct-heretic-2-i1-GGUF es una cuantizacion GGUF del modelo Llama-3.3-8B-Instruct-heretic-2, publicada por el usuario mradermacher en Hugging Face. Se trata de una conversion a formato GGUF con cuantizacion ponderada mediante matrices de importancia (imatrix), pensada para ejecucion local en CPU y GPU con llama.cpp y derivados.

El modelo base es un fine-tune de Llama 3.3 8B Instruct (8.030.261.248 parametros segun los metadatos del Hub) etiquetado como "heretic", una linea de variantes que habitualmente elimina o relaja los rechazos de seguridad del modelo original. Esta distribucion concreta no anade capacidad nueva: su valor es empaquetar el modelo en 26 variantes de cuantizacion (desde IQ1_S hasta Q6_K) para ajustar el compromiso entre calidad y memoria.

Es relevante para desarrolladores que quieran probar un Llama 3.3 8B con comportamiento menos restrictivo en hardware de consumo, ya que el repositorio ocupa 11,7 GB en total y las variantes Q4_K_M o IQ4_XS caben en GPU consumer de 8-12 GB. La ficha se limita a lo verificable: la model card no documenta arquitectura, datos de entrenamiento ni benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Llama 3.3 8B Instruct; arquitectura decodificador transformer segun la familia, no confirmada en la model card) |
| Parametros totales | 8.030.261.248 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (24 variantes listadas en la model card) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion imatrix / weighted quants, convert_type: hf, quantize_version: 2) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni el proceso de entrenamiento. Los metadatos disponibles indican que los pesos se convirtieron desde Hugging Face (convert_type: hf) y se cuantizaron con matrices de importancia (imatrix), un esquema en el que los tensores se ponderan por su importancia estadistica para reducir la perdida de calidad en bit-widths bajos.

El origen declarado es el repositorio c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2, un fine-tune de Llama 3.3 8B Instruct etiquetado como "heretic". No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO o tecnicas de abliteracion. La model card solo lista etiquetas de cuantizacion (nicoboss, quants, quants_skip, skip_mmproj) sin detalles tecnicos adicionales.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" y el nombre del modelo base indican uso para dialogo multi-turno.
- Conversiones GGUF con soporte de endpoints compatibles (tag "endpoints_compatible"), lo que permite servirlo con backends tipo llama.cpp o servidores compatibles con API de chat.
- Variantes de cuantizacion desde IQ1_S hasta Q6_K, para ajustar calidad y memoria en funcion del hardware.
- No hay constancia en la informacion disponible de soporte de tool calling, agentes, vision, audio, modo thinking ni capacidades multilingues especificas.
- El etiquetado "heretic" sugiere un comportamiento menos restrictivo en cuanto a rechazos de contenido, pero la model card no lo documenta ni cuantifica.

## Casos de uso

- Inferencia local en equipos de sobremesa: las variantes Q4_K_M o IQ4_XS permiten ejecutar el modelo en GPU consumer con 8-12 GB de VRAM usando llama.cpp, sin depender de servidores externos.
- Prototipado de chatbots en portatil: con cuantizaciones Q3_K_M o Q2_K se puede cargar el modelo en CPU y validar flujos conversacionales antes de escalar a produccion.
- Evaluacion de seguridad y red teaming: al tratarse de una variante "heretic", sirve para estudiar el efecto de relajar los rechazos en comparacion con el Llama 3.3 Instruct original.
- Entornos con requisitos estrictos de privacidad: el formato GGUF permite ejecutar el modelo completamente offline, de modo que los datos de las conversaciones no salen de la maquina.
- Experimentos de cuantizacion: el repositorio incluye 24 variantes, lo que permite medir el impacto de cada esquema (IQ1/IQ2/Q2/Q3/Q4/Q5/Q6) sobre la calidad de las respuestas con el mismo prompt.
- Integracion en pipelines de datos sinteticos: el modelo puede generar respuestas de forma masiva en local y alimentar procesos de anotacion o aumento de datos, siempre que se valide la calidad de las salidas.
- Uso educativo para entender cuantizacion imatrix: el repo documenta el proceso (convert_type, quantize_version, imatrix) y sirve como referencia practica para convertir pesos HF a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 11,7 GB; cada variante tiene un tamano distinto, siendo las Q2/IQ2 las mas ligeras (del orden de 2-3 GB) y Q6_K la mas pesada (del orden de 6-7 GB). La model card no publica tamanos exactos por archivo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU consumer: por el tamano de los ficheros, las variantes Q4_K_M e inferiores deberian caber en GPUs de 8-12 GB, pero no hay confirmacion en la model card.
- Despliegue: al ser GGUF, es compatible con llama.cpp, Ollama y servidores derivados; el tag "endpoints_compatible" sugiere uso con backends de inferencia compatibles con API de chat. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Llama-3.3-8B-Instruct-heretic-2-i1-GGUF | 8,03 B | no disponible | GGUF | no disponible | Hugging Face |
| c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2 (modelo origen) | no disponible | no disponible | pesos HF | no disponible | Hugging Face |
| Llama 3.3 8B Instruct (Meta) | no disponible en esta busqueda | no disponible | safetensors / GGUF | no disponible en esta busqueda | Hugging Face / Meta |

La comparativa se limita a los datos de la busqueda. No se han encontrado resultados de rendimiento ni de licencia que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no declara licencia: no debe asumirse uso comercial permitido sin verificar la licencia del modelo base (Llama 3.3 de Meta) y del fine-tune origen.
- El etiquetado "heretic" indica una variante con rechazos relajados; el comportamiento en produccion puede incluir respuestas que el modelo original bloquearia, lo que exige filtros de salida propios.
- No hay informacion sobre sesgos, idiomas soportados ni rendimiento en benchmarks: no se puede garantizar calidad en tareas concretas.
- Riesgo de alucinacion inherente a los modelos de 8B sin datos de evaluacion publicados.
- La fecha de creacion (2026-12-30) y el hecho de que el repo tenga 0 descargas y 0 likes significan que no existe validacion comunitaria todavia.
- Al ser una cuantizacion, las variantes de baja precision (IQ1, IQ2, Q2) pueden degradar notablemente la calidad respecto a los pesos originales.
- La ventana de contexto no esta documentada en la model card, por lo que no se debe asumir el contexto nativo del modelo base sin verificarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.3-8B-Instruct-heretic-2-i1-GGUF
- Modelo origen: https://huggingface.co/c4tdr0ut/Llama-3.3-8B-Instruct-heretic-2
- No se han encontrado en la busqueda otros enlaces (paper, blog, repositorio o demo) asociados a este modelo.
