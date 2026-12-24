# mradermacher/Cyberdonia-24B-v15-i1-GGUF

## Resumen

Cyberdonia-24B-v15-i1-GGUF es un conjunto de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base 24B-Suite/Cyberdonia-24B-v15, un modelo conversacional de aproximadamente 23,57 mil millones de parametros con pesos completos de 23.572.403.200 parametros segun los metadatos del Hub. El repositorio recoge variantes cuantizadas con metodo imatrix (calibracion por importancia de pesos) e imatrix ponderada, orientadas a ejecucion local o en entornos con VRAM limitada. El autor de las cuantizaciones es mradermacher, con agradecimientos a nethype GmbH y a @nicoboss por el acceso a hardware para generar los quants.

El modelo base esta etiquetado como conversacional y con soporte unicamente para ingles (`language: en`). El repositorio tiene un tamano de 68,2 GB e incluye una lista de tipos de cuantizacion que abarca desde IQ1_S e IQ2_XXS hasta Q6_K, pasando por IQ3, IQ4 y Q5 en distintas variantes. Estructuralmente es un transformer denso de 24B (no se indica que sea MoE: no hay parametros activos distintos de los totales en la informacion disponible). No se dispone de datos sobre longitud de contexto, arquitectura concreta, datos de entrenamiento, licencia ni benchmarks en la informacion proporcionada.

Su relevancia reside en que permite desplegar un modelo de 24B en hardware consumer o GPUs de gama media-alta mediante GGUF cuantizado, con soporte en llama.cpp, Ollama y otros motores compatibles con GGUF, sin necesidad de infraestructura de servidor de gran escala. El repositorio fue creado y actualizado el 24 de diciembre de 2026 (version de cuantizacion 2, `output_tensor_quantised: 1`, `convert_type: hf`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica variante en la informacion disponible) |
| Parametros totales | 23.572.403.200 (aprox. 24B) |
| Parametros activos | no disponible (modelo no MoE segun los datos proporcionados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXL, IQ3_L, IQ3, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K (metodo imatrix e imatrix ponderada; tambien static quants en repositorio separado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones) e imatrix GGUF (fichero de calibracion); el modelo base ofrece pesos completos en formato HF/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base 24B-Suite/Cyberdonia-24B-v15 mas alla de que es un modelo transformer conversacional de aproximadamente 23,57 mil millones de parametros y que su modelo base es 24B-Suite/Cyberdonia-24B-v15. No se han publicado en los datos facilitados detalles sobre atencion, capas, tipos de normalizacion, RLHF, DPO o composicion del dataset de entrenamiento.

Lo que si se detalla es el proceso de cuantizacion: mradermacher emplea cuantizacion por importancia (imatrix) con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, generando un fichero imatrix (`Cyberdonia-24B-v15.imatrix.gguf`, 0,1 GB) que permite crear cuantizaciones propias con mejor calidad que las cuantizaciones de cuantizacion no ponderada. La model card indica que las IQ-quants suelen ser preferibles frente a quants no-IQ de tamano similar y recomienda consultar la grafica de ikawrakow y el gist de Artefact2 sobre calidad de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles (modelo etiquetado como `conversational`).
- Razonamiento y generacion de codigo: no hay datos especificos en la informacion disponible sobre rendimiento en estas tareas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidad especial de cuantizacion: ejecucion local con GGUF, compatible con endpoints y despliegues ligeros.
- Vision, audio o modo pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en escritorio para asistencia conversacional en ingles: el modelo puede ejecutarse con llama.cpp u Ollama cargando una cuantizacion Q4_K_M o Q5_K_M, ofreciendo un chatbot local de 24B sin necesidad de API externa ni envio de datos a terceros.
- Prototipado rapido de aplicaciones conversacionales: el formato GGUF con `endpoints_compatible` permite montar un endpoint compatible con la API de OpenAI y conectar asistentes y agentes sencillos en fases tempranas de desarrollo.
- Inferencia en entornos con CPU o GPU con poca VRAM: las variantes IQ2_XXS, IQ3_XXS e IQ4_XS permiten cargar el modelo en GPUs consumer de 16 a 24 GB o incluso parcialmente en RAM, sacrificando calidad para ampliar el acceso.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el fichero imatrix y multiples variantes, lo que permite a investigadores medir la degradacion de perplejidad entre Q2_K y Q6_K sobre el mismo modelo base.
- Integracion en pipelines locales de generacion de texto en ingles: como resumidores, redactores o asistentes de documentacion tecnica en un entorno sin conexion.
- Base para destilacion, ajuste fino o evaluacion interna: al disponer del modelo base 24B-Suite/Cyberdonia-24B-v15 en pesos completos, los equipos pueden cuantizarlo a medida con el imatrix proporcionado para adaptarlo a su hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (aproximaciones tipicas para 24B, no confirmadas por la model card): Q4_K_M alrededor de 13-15 GB, Q5_K_M alrededor de 16-18 GB, Q6_K alrededor de 19-21 GB, IQ3/IQ2 en el rango de 7-11 GB. El repositorio completo pesa 68,2 GB, por lo que se debe descargar solo la variante deseada.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) o A6000 para cuantizaciones Q5/Q6; A100 40/80 GB o H100 para Q6_K y margen de contexto.
- Cabe en GPUs consumer: si, en tarjetas de 24 GB con Q4/Q5/Q6 y en tarjetas de 12-16 GB con IQ2/IQ3 o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, motores compatibles con GGUF y servidores con endpoints compatibles. El repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyberdonia-24B-v15-i1-GGUF (este repo) | 23,57B | no disponible | no disponible | Hugging Face, GGUF | Cuantizaciones imatrix en ingles; modelo base 24B-Suite/Cyberdonia-24B-v15 |
| Cyberdonia-24B-v15-GGUF (static quants) | 23,57B | no disponible | no disponible | Hugging Face, GGUF | Mismo modelo base, cuantizaciones estaticas en lugar de imatrix ponderada |
| 24B-Suite/Cyberdonia-24B-v15 | 23,57B | no disponible | no disponible | Hugging Face, pesos transformers | Modelo base sin cuantizar |

No se dispone de modelos comparables con datos de rendimiento en la informacion facilitada; la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no hay evaluaciones publicadas; al ser un modelo conversacional de 24B sin benchmarks, se debe validar en produccion antes de usar en tareas criticas.
- Limitaciones de idioma: solo soporta ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta disponible, por lo que no se debe asumir ventanas largas en produccion.
- Licencia: no disponible; antes de uso comercial es imprescindible verificar la licencia del modelo base 24B-Suite/Cyberdonia-24B-v15 y la del repositorio de cuantizaciones.
- Cuantizacion: las variantes IQ1 e IQ2 sacrifican calidad de forma notable; para tareas de razonamiento o codigo se recomiendan Q4_K_M o superiores.
- Fecha de creacion reciente (diciembre de 2026) y cero descargas y likes en el momento de la ficha; el repositorio esta poco validado por la comunidad.
- El autor indica que es una cuantizacion de terceros; cualquier problema del modelo base se traslada a estas variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cyberdonia-24B-v15-i1-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v15
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Cyberdonia-24B-v15-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Cyberdonia-24B-v15-i1-GGUF
- Peticiones de modelos (FAQ): https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- nethype GmbH: https://www.nethype.de/
- Perfil de @nicoboss: https://huggingface.co/nicoboss
