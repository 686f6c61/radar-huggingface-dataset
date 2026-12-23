# mradermacher/Zaslon-4B-GGUF

## Resumen

Zaslon-4B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Zaslon-4B, publicada por el usuario mradermacher en Hugging Face. Se trata, por tanto, de un repositorio derivado: el trabajo original corresponde a EvaRnimtb/Zaslon-4B, y este espacio ofrece versiones estaticas cuantizadas para su uso en motores de inferencia compatibles con GGUF, como llama.cpp u Ollama.

El modelo base tiene 4.000 millones de parametros segun indica su nombre, pero la model card disponible no aporta informacion sobre arquitectura, datos de entrenamiento, licencia, idiomas ni capacidades. El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere un proyecto reciente o de escasa difusion.

Su relevancia practica es limitada sin documentacion adicional: sirve para ejecutar el modelo Zaslon-4B en hardware de consumo mediante cuantizacion, pero evaluarlo en produccion exige consultar la ficha del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (inferido del nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Zaslon-4B: no se especifica si es un transformer denso, un modelo MoE, una arquitectura hibrida ni si emplea atencion lineal u otras innovaciones. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado en este repositorio es el proceso de cuantizacion: las versiones GGUF se generaron a partir de los pesos en formato Hugging Face del modelo original, con `quantize_version: 2` y `output_tensor_quantised: 1`, e incluyen el conjunto habitual de cuantizaciones estaticas desde x-f16 hasta Q2_K e IQ4_XS. No se indica si se omitio el proyector multimodal (`skip_mmproj` aparece vacio), por lo que no puede confirmarse ni descartarse soporte de vision.

## Capacidades

- Generacion de texto: no confirmada explicitamente, pero esperable en un modelo de lenguaje de 4B parametros.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Ejecucion local en equipos de sobremesa: las cuantizaciones Q4_K_M o Q5_K_M permiten cargar un modelo de 4B parametros en GPU de consumo con 8-12 GB de VRAM mediante llama.cpp u Ollama, aunque el rendimiento real no puede estimarse sin datos del modelo base.
- Prototipado de aplicaciones de texto en entornos sin conexion: al ser un GGUF autocontenido, puede desplegarse en portatiles o estaciones de trabajo aisladas para pruebas de generacion de texto, siempre que se valide antes la calidad del modelo original.
- Integracion en pipelines con llama.cpp: la disponibilidad de cuantizaciones desde Q2_K hasta x-f16 permite ajustar el compromiso entre calidad y memoria segun el hardware disponible en cada etapa.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que facilita medir la degradacion de calidad entre x-f16 y Q2_K en tareas concretas antes de elegir una version para produccion.
- Servido en CPU: las variantes Q3_K_S y Q2_K reducen el peso a un rango manejable para servidores sin GPU, utiles en entornos de demostracion o pruebas internas.
- Base para fine-tuning o destilacion: los pesos x-f16 pueden servir como punto de partida si la licencia del modelo original lo permite, extremo que debe verificarse en la ficha de EvaRnimtb/Zaslon-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (4B parametros, calculo orientativo segun cuantizacion): x-f16 en torno a 8 GB; Q8_0 en torno a 4,5 GB; Q6_K en torno a 3,5 GB; Q5_K_M en torno a 3 GB; Q4_K_M en torno a 2,5 GB; Q3_K_M en torno a 2 GB; Q2_K en torno a 1,5 GB. Estas cifras son estimaciones basadas en el tamano nominal y no en mediciones del repositorio.
- GPU recomendadas: no disponible en la documentacion. Por tamano, cabria esperar compatibilidad con RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100, pero no hay datos que lo confirmen.
- GPU de consumo: previsiblemente si en tarjetas con 6-8 GB o mas usando cuantizaciones Q4_K_M o inferiores; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o text-generation-webui). vLLM y TGI no son compatibles de forma nativa con GGUF sin conversion previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-4B-GGUF | 4B (inferido) | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base Zaslon-4B | 4B (inferido) | no disponible | no disponible | safetensors (presumible) | Hugging Face (EvaRnimtb) |
| Alternativas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar Zaslon-4B con alternativas concretas de la misma categoria (por ejemplo, modelos de 3-4B parametros de otros autores), ya que faltan datos de rendimiento, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe arquitectura, entrenamiento, idiomas ni capacidades, lo que impide evaluar su idoneidad para produccion.
- Licencia desconocida: sin licencia declarada no puede asumirse uso comercial; debe consultarse la ficha del modelo original.
- Sesgos y alucinacion: no hay informacion sobre sesgos conocidos ni sobre tasas de alucinacion.
- Idiomas: se desconoce que idiomas soporta; no debe asumirse un buen rendimiento en castellano.
- Contexto: se desconoce la longitud de contexto, factor critico para aplicaciones multi-turno o de documentos largos.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K_S pueden degradar notablemente la calidad respecto a x-f16; conviene validar tareas concretas antes de usarlas.
- Repositorio derivado: este espacio solo contiene conversiones GGUF; cualquier correccion o actualizacion debe rastrearse en el modelo base.
- Sin senales de adopcion: cero descargas y cero likes en el momento de la consulta, lo que no permite inferir validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zaslon-4B-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-4B
