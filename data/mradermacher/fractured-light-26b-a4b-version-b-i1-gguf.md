# mradermacher/Fractured-Light-26B-A4B-Version-B-i1-GGUF

## Resumen

Fractured-Light-26B-A4B-Version-B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo original Fractured-Light-26B-A4B-Version-B, publicado por el usuario Sorihon en Hugging Face. El modelo base tiene aproximadamente 25.970 millones de parametros totales y su nombre sugiere una arquitectura de mezcla de expertos (MoE) con unos 4.000 millones de parametros activos por token, aunque esta caracteristica no se detalla en la model card disponible.

La relevancia de este repositorio reside en que ofrece versiones cuantizadas con el metodo i1 (imatrix) en un amplio abanico de niveles de compresion, desde IQ1_S hasta Q6_K y Q4_0/Q4_1, lo que permite ejecutar el modelo en hardware con recursos muy distintos, desde GPUs de consumo hasta servidores. El repositorio ocupa 51,2 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es una publicacion reciente o de nicho. La model card no aporta informacion sobre licencia, idiomas, arquitectura detallada ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | No disponible (el sufijo A4B sugiere ~4B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 / imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Fractured-Light-26B-A4B-Version-B. El identificador "26B-A4B" sugiere un modelo de mezcla de expertos con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos, pero la model card del repositorio GGUF no confirma esta estructura ni proporciona datos sobre capas, atencion, ventana de contexto o mecanismo de enrutamiento.

Tampoco hay informacion sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o innovaciones tecnicas. Lo unico documentado es el proceso de cuantizacion: las cuantizaciones han sido generadas con el metodo i1 de imatrix (matriz de importancia ponderada), una tecnica que optimiza la asignacion de bits por capa o tensor para reducir la perdida de calidad en niveles de compresion agresivos. El repositorio incluye cuantizaciones muy bajas (IQ1_S, IQ1_M, IQ2_XXS) y altas (Q5_K_M, Q6_K), lo que facilita elegir el equilibrio entre tamano y fidelidad.

## Capacidades

- Generacion de texto: al ser un modelo de lenguaje de ~26B, se espera capacidad de generacion de texto coherente, aunque no hay evaluaciones publicadas que lo confirmen.
- Razonamiento y matematicas: no disponible; no hay benchmarks ni descripcion de capacidades.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se especifican idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones IQ2/IQ3 permiten cargar el modelo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, aunque con perdida de calidad respecto a las versiones Q5/Q6.
- Prototipado de aplicaciones de texto: usar Q4_K_M o Q5_K_M en una estacion de trabajo con 16-24 GB de VRAM para experimentar con generacion de texto antes de decidir un despliegue mayor.
- Despliegue en servidores con vLLM o TGI: las cuantizaciones Q5_K_M y Q6_K ofrecen la mayor fidelidad para entornos de produccion con GPUs A100/H100, siempre que se valide la licencia y el rendimiento real.
- Evaluacion comparativa de cuantizaciones: el amplio rango de niveles permite medir el impacto de la compresion en tareas concretas (perplejidad, calidad de respuesta) y elegir el punto de equilibrio para un caso de uso.
- Investigacion sobre modelos MoE: si se confirma la arquitectura MoE con ~4B activos, el modelo puede servir para estudiar el comportamiento de modelos dispersos en tareas de razonamiento, aunque faltan datos oficiales.
- Integracion en pipelines offline: al ser GGUF, puede ejecutarse sin conexion en entornos aislados con llama.cpp, util para procesamiento por lotes de texto donde no se requiere la maxima calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con Q4_K_M (~15-16 GB para 26B) se necesita aproximadamente 16-18 GB de VRAM; con Q2_K (~9-10 GB) puede caber en 12 GB; con Q6_K (~21-22 GB) se requiere 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100 para las cuantizaciones altas y despliegues concurrentes; RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; RTX 3090 (24 GB) equivalente.
- GPU de consumo: si cabe en RTX 4090/3090 con cuantizaciones Q4/Q5; en GPUs de 12 GB solo con IQ2/IQ3, con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI (segun compatibilidad), y endpoints compatibles con la API de OpenAI (el tag endpoints_compatible lo sugiere).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas. Como referencia estructural, modelos MoE de tamano similar (por ejemplo, Mixtral 8x7B con ~46B totales y ~13B activos, o Qwen2-MoE con ~14B activos) tienen contextos y licencias conocidas, pero no hay informacion que permita comparar Fractured-Light-26B-A4B frente a ellos en calidad, contexto o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay informacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni model card detallada, no se puede estimar su fiabilidad.
- Limitaciones de contexto o idioma: no disponible; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta indicada en el repositorio, por lo que no se puede asumir uso comercial sin consultar al autor del modelo base (Sorihon/Fractured-Light-26B-A4B-Version-B).
- Caveats para produccion: las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; el repositorio no incluye evaluaciones; el modelo base tiene pocas senales de adopcion (0 descargas, 0 likes), lo que sugiere que no ha sido validado por la comunidad; el proceso de cuantizacion i1 puede introducir diferencias respecto al modelo original que conviene verificar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-B
