# mradermacher/Nezou-2.0-35B-A3B-GGUF

## Resumen
Nezou-2.0-35B-A3B-GGUF es la publicacion de cuantizaciones estaticas en formato GGUF del modelo Nezou-2.0-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de la familia Qwen4 MoE y desarrollado por dancingfrog. mradermacher se encarga de generar los ficheros cuantizados que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF. El modelo esta orientado a conversacion, razonamiento, codigo y a un perfil "cyber", y su nombre indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token.

El modelo combina capacidades multimodales de vision y lenguaje, ya que los metadatos y la model card incluyen ficheros mmproj para el proyector multimodal, lo que lo convierte en un vision-language model utilizable con llama.cpp y otros runners compatibles. El modelo base ha sido sometido a un proceso de abliteracion que elimina las direcciones de rechazo en el espacio de activaciones.

La relevancia actual reside en que permite desplegar un modelo MoE de 35B con vision en GPU de consumo gracias a las cuantizaciones Q4_K_M de 36,7 GB y Q2_K de 25,7 GB, manteniendo activos solo unos 3B parametros por token. La licencia Apache 2.0 facilita el uso comercial y la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) de la familia Qwen4 MoE; multimodal vision-language |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento
El modelo base Nezou-2.0-35B-A3B es un transformer MoE de la familia Qwen4 MoE con alrededor de 35B parametros totales y aproximadamente 3B activos por token. La arquitectura multimodal incorpora un proyector de vision (mmproj) que permite procesar imagenes junto con texto; los ficheros mmproj-Q8_0 y mmproj-f16 se distribuyen junto con las cuantizaciones del modelo de lenguaje. El modelo ha pasado por un proceso de abliteration que elimina las direcciones de rechazo en las activaciones para reducir las negativas del modelo a ciertas peticiones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card de esta publicacion se centra en la generacion de cuantizaciones y remite al modelo base para detalles de entrenamiento.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y capacidades de "thinking mode" (segun los tags reasoning y conversational).
- Generacion de codigo y contenido de ciberseguridad (tags cyber).
- Capacidades multimodales de vision y lenguaje: procesamiento de imagenes junto con texto mediante el proyector mmproj.
- Capacidades de agente y razonamiento multi-paso, inferidas de los tags reasoning y conversational.
- Comportamiento de abliteracion: menor probabilidad de rechazo ante peticiones que otros modelos alineados rechazarian.
- No se documenta tool calling o function calling explicito, pero los tags no lo descartan; no disponible como dato confirmado.

## Casos de uso
- Atencion al cliente automatizada en ingles: el modelo gestiona conversaciones multi-turno con razonamiento y contexto conversacional, y es adecuado por su naturaleza MoE que activa solo ~3B parametros por token, reduciendo el coste de inferencia.
- Asistentes de vision para aplicaciones de escritorio: el proyector mmproj permite analizar imagenes (capturas, fotos, diagramas) junto con texto, util para herramientas de productividad o accesibilidad.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante llama.cpp o servidores compatibles con el formato GGUF; el modelo es adecuado por su capacidad de razonamiento y codigo y su licencia Apache 2.0.
- Analisis de seguridad ofensiva y defensiva controlada: el perfil "cyber" y la abliteracion lo hacen adecuado para tareas de pentesting y auditoria, siempre con supervision humana y en entornos autorizados.
- Investigacion en seguridad de IA y estudios de alineacion: la version abliterada sirve como caso de estudio sobre como la eliminacion de direcciones de rechazo afecta a la seguridad del modelo.
- Despliegue on-premise en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (36,7 GB) y Q2_K (25,7 GB) permiten ejecutar el modelo en RTX 4090 (24 GB) solo en configuraciones bajas o con offload a CPU, y en GPUs de 48 GB o mas en configuracion completa.
- Prototipado multimodal en entornos sin API: al ser GGUF, se puede ejecutar localmente con llama.cpp y herramientas derivadas, sin dependencias de la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Hay que sumar el proyector multimodal (0,7 GB en Q8_0 o 1,0 GB en f16) y la KV cache.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPU de 48-64 GB para cuantizaciones altas; RTX 4090 (24 GB) solo es viable con cuantizaciones Q2_K parciales y offload a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 o similar solo con cuantizaciones muy bajas o descarga parcial a CPU; en GPUs de 48 GB (RTX A6000, L40S) caben Q4_K_M y Q5_K_M con margen.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runner compatible con GGUF (llama-cpp-python, LM Studio, KoboldCpp). Existe una version con cuantizaciones ponderadas por imatrix en mradermacher/Nezou-2.0-35B-A3B-i1-GGUF.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~3B activos, el throughput sera sustancialmente mayor que un denso de 35B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nezou-2.0-35B-A3B-GGUF | ~35B (56,38B en metadatos), ~3B activos | No disponible | Apache 2.0 | GGUF | Vision-language, abliterado, MoE |
| dancingfrog/Nezou-2.0-35B-A3B | ~35B (56,38B en metadatos) | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Mixtral 8x7B | 46,7B (12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | MoE texto, sin vision |
| Qwen2-VL-72B | 72B | 128K | Apache 2.0 (segun version) | safetensors, GGUF | Vision-language denso, mayor VRAM |

No se dispone de datos de rendimiento para comparar directamente con estas alternativas. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas puede ser pobre.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; la abliteracion puede incrementarlo al reducir las salvaguardas.
- La abliteracion elimina direcciones de rechazo, lo que aumenta el riesgo de generar contenido danino o inapropiado; no es apto para despliegues sin filtros de seguridad adicionales.
- Limitaciones de contexto e idioma: contexto no disponible; idioma principal ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de cualquier componente (tokenizer, proyector de vision).
- Caveat de produccion: el repo ocupa 413 GB y contiene todas las cuantizaciones; descargar solo el fichero necesario. El modelo base tiene 56,38B parametros en metadatos aunque el nombre indique 35B, lo que puede afectar las estimaciones de VRAM.
- La cuantizacion Q3_K_M esta marcada como "lower quality" en la model card; se recomienda Q4_K_S o Q4_K_M para uso general.
- No se ha publicado informacion sobre el proceso de entrenamiento del modelo base, lo que dificulta evaluar su reproducibilidad y el origen de los datos.

## Enlaces
- Hugging Face (esta publicacion): https://huggingface.co/mradermacher/Nezou-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/dancingfrog/Nezou-2.0-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Nezou-2.0-35B-A3B-i1-GGUF
- Pagina de vista general de cuantizaciones: https://hf.tst.eu/model#Nezou-2.0-35B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
