# mradermacher/Qwen2.5-72B-Instruct-abliterated-GGUF

## Resumen
`mradermacher/Qwen2.5-72B-Instruct-abliterated-GGUF` es la version cuantizada en formato GGUF del modelo `huihui-ai/Qwen2.5-72B-Instruct-abliterated`, una variante "abliterated" (sin las direcciones de rechazo del modelo original) de Qwen2.5-72B-Instruct, el modelo denso de 72.706.203.648 parametros desarrollado por Alibaba Cloud (Qwen). El trabajo de cuantizacion lo publica mradermacher, un conocido generador de cuantizaciones GGUF para llama.cpp y derivados.

El modelo resuelve el problema de ejecutar un LLM de ~72.700 millones de parametros en hardware con VRAM limitada: ofrece desde cuantizaciones Q2_K de 29,9 GB hasta Q8_0 de 77,4 GB, pasando por Q4_K_M (47,5 GB) y Q5_K_M (54,5 GB), permitiendo desplegar el modelo en GPUs de 48 GB o incluso en configuraciones con offloading a CPU. La variante abliterated elimina los mecanismos de rechazo del modelo base, lo que la hace relevante para investigacion sobre alineacion, red teaming y aplicaciones donde se requiere menor censura en las respuestas.

El repositorio acumula 8.081 descargas y 6 likes, con un tamano total de 520,4 GB (todas las cuantizaciones). El modelo soporta 13 idiomas (incluido el espanol) y se distribuye bajo licencia Qwen.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), no MoE |
| Parametros totales | 72.706.203.648 (~72,7 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus, jpn, kor, vie, tha, ara (13 idiomas) |
| Licencia | Qwen (license: other, license_name: qwen) |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento
El modelo base es Qwen2.5-72B-Instruct, un transformer denso de la familia Qwen2.5 de Alibaba. Los metadatos del Hub confirman 72.706.203.648 parametros y la libreria `transformers`. La cuantizacion se ha realizado con el flujo de trabajo de mradermacher (convert_type: hf, quantize_version: 2), generando cuantizaciones estaticas en formato GGUF compatibles con llama.cpp y sus derivados.

La variante "abliterated" procede de huihui-ai, que aplica tecnicas de abliteracion (eliminacion de direcciones de activacion asociadas al rechazo) sobre el modelo Instruct original. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO adicional en la variante abliterated. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o attention linear en esta ficha.

## Capacidades
- Generacion de texto conversacional y seguimiento de instrucciones (etiqueta `chat`).
- Razonamiento y resolucion de problemas de complejidad media-alta, heredados del modelo Instruct base.
- Generacion de codigo y matematicas (capacidades tipicas de Qwen2.5-Instruct, aunque no se detallan en la informacion proporcionada).
- Soporte multilingue en 13 idiomas, incluidos espanol, ingles, chino, frances, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes y arabe.
- Comportamiento "uncensored": la abliteracion reduce los rechazos del modelo base ante solicitudes sensibles, lo que amplia el rango de respuestas generadas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y uso con `transformers` y runtimes GGUF.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineacion y red teaming: el modelo permite estudiar como se comporta un LLM sin las direcciones de rechazo aprendidas, comparando respuestas frente a la version Instruct original para analizar sesgos y mecanismos de seguridad.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece 11 niveles de cuantizacion (de Q2_K a Q8_0) para medir el impacto de la compresion en calidad, latencia y uso de VRAM en un modelo de ~72,7 mil millones de parametros.
- Despliegue local en estaciones de trabajo con GPU de 48 GB: la cuantizacion Q4_K_M (47,5 GB) o Q4_K_S (44,0 GB) permite ejecutar el modelo completo en una unica GPU profesional con llama.cpp, sin depender de APIs externas.
- Generacion de texto multilingue en produccion: con soporte para 13 idiomas, el modelo puede atender tareas de redaccion, traduccion y resumen en espanol, ingles, chino y otros idiomas europeos y asiaticos.
- Asistentes conversacionales sin filtros restrictivos: para aplicaciones donde se requiere menor tasa de rechazo (por ejemplo, escritura creativa, simulacion de personajes o analisis de contenido sensible en entornos controlados), la variante abliterated reduce las negativas del modelo base.
- Fine-tuning y experimentacion academica: al estar en GGUF y ser compatible con `transformers`, sirve como base para experimentos de destilacion, evaluacion de robustez o comparativas de cuantizacion en entornos de investigacion.
- Inferencia en configuraciones con offloading CPU/GPU: las cuantizaciones Q2_K (29,9 GB) y Q3_K_S (34,6 GB) permiten ejecutar el modelo en equipos con menos de 48 GB de VRAM combinando memoria de GPU y RAM del sistema.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~30 GB, Q3_K_S ~35 GB, Q3_K_M ~38 GB, Q3_K_L ~40 GB, IQ4_XS ~40 GB, Q4_K_S ~44 GB, Q4_K_M ~48 GB, Q5_K_S ~52 GB, Q5_K_M ~55 GB, Q6_K ~64 GB, Q8_0 ~77 GB. A estas cifras hay que sumar overhead de contexto KV cache (no cuantificado en estas cifras).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para las cuantizaciones Q6_K y Q8_0 sin offloading; A100 40 GB, A6000 48 GB o L40S 48 GB para Q4_K_M/Q4_K_S; RTX 6000 Ada (48 GB) o RTX 4090 (24 GB) con offloading parcial para cuantizaciones bajas.
- Cabe en consumer GPU: no de forma completa en RTX 4090 (24 GB) ni RTX 3090 (24 GB); solo con offloading a CPU/RAM o con cuantizaciones Q2_K/Q3_K_S y aun asi superando los 24 GB, por lo que requiere RAM del sistema adicional.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, KoboldCpp, text-generation-webui y otros runtimes basados en llama.cpp. No se indica compatibilidad con vLLM o TGI para estos ficheros GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen2.5-72B-Instruct-abliterated-GGUF | 72,7 mil millones | No disponible | GGUF | Qwen | Variante abliterated cuantizada, 11 niveles de cuantizacion |
| huihui-ai/Qwen2.5-72B-Instruct-abliterated | 72,7 mil millones | No disponible | safetensors (transformers) | Qwen | Modelo base sin cuantizar del que deriva esta ficha |
| Qwen/Qwen2.5-72B-Instruct | 72,7 mil millones | No disponible | safetensors | Qwen | Modelo original con alineacion completa (incluye rechazos) |
| mradermacher/Qwen2.5-72B-Instruct-abliterated-i1-GGUF | 72,7 mil millones | No disponible | GGUF (imatrix) | Qwen | Cuantizaciones ponderadas/imatrix de mayor calidad |

## Limitaciones y advertencias
- La abliteracion elimina mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inseguro que el Qwen2.5-72B-Instruct original bloquearia; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los LLM de esta escala; la cuantizacion (especialmente Q2_K y Q3_K) puede incrementar la degradacion de calidad respecto al modelo en precision completa.
- La licencia Qwen impone condiciones especificas de uso; es necesario revisar el enlace de licencia del modelo base antes de un despliegue comercial.
- No se documentan en la informacion proporcionada la longitud de contexto soportada, el soporte de tool calling ni el rendimiento en benchmarks, lo que limita la evaluacion objetiva frente a alternativas.
- Las cuantizaciones de menor bit (Q2_K, Q3_K_S) pueden presentar perdida notable de coherencia y precision en tareas de razonamiento y codigo.
- El modelo no es MoE, por lo que el coste computacional por token es el de un denso de 72,7 mil millones de parametros, elevado para inferencia en tiempo real sin hardware profesional.
- El repositorio ocupa 520,4 GB en total; descargar todas las cuantizaciones requiere un volumen de almacenamiento considerable.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-72B-Instruct-abliterated-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/huihui-ai/Qwen2.5-72B-Instruct-abliterated
- Licencia: https://huggingface.co/huihui-ai/Qwen2.5-72B-Instruct-abliterated/blob/main/LICENSE
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen2.5-72B-Instruct-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-72B-Instruct-abliterated-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
