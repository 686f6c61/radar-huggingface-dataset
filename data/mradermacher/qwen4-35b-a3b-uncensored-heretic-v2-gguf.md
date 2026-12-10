# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es la distribucion en formato GGUF del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, una variante "abliterated" o "decensored" de un modelo de la familia Qwen4. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF, mientras que el modelo base procede del usuario OS-Software. El nombre indica una arquitectura MoE (mixture of experts) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token (A3B).

El modelo se presenta como "uncensored/heretic", lo que en la practica significa que se ha aplicado una tecnica de abliteration (ablacion de direcciones de rechazo en el espacio de activaciones) para reducir los mecanismos de negativa del modelo original. Los pesos reales declarados en safetensors suman 56.376.690.560 parametros, una cifra notablemente superior a los 35B que sugiere el nombre, lo que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que ofrece una via practica de ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio), con un catalogo amplio de cuantizaciones desde Q2_K hasta Q8_0, y con soporte multimodal a traves de los ficheros mmproj. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones eticas y de seguridad de un modelo sin censura requieren evaluacion cuidadosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; etiqueta qwen4 |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | aproximadamente 3B (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio: se trata de un modelo de tipo MoE con etiqueta qwen4, lo que sugiere una arquitectura de mezcla de expertos con enrutamiento por token. El sufijo A3B indica que, pese al volumen total de parametros, solo una fraccion (del orden de 3.000 millones) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card del repositorio de cuantizacion es puramente operativa: describe el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y lista los ficheros generados. La innovacion tecnica destacable, segun el nombre y las etiquetas, es la aplicacion de abliteration ("heretic", "abliterated", "decensored"), una tecnica de edicion de pesos que busca eliminar las direcciones de activacion asociadas a respuestas de rechazo. No se documenta en la informacion proporcionada el metodo exacto ni el grado de ablacion aplicado.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational del repositorio.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen4.
- Capacidad multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que habilita entrada de imagenes en llama.cpp y clientes compatibles.
- Soporte multilingue limitado a ingles y japones segun los metadatos de idioma.
- Comportamiento "uncensored": reduce las negativas a peticiones que el modelo original rechazaria, lo que puede ser util en investigacion sobre alineacion y seguridad.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration altera las respuestas ante peticiones sensibles, comparando con el modelo base no modificado.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecutar el modelo en equipos con suficiente RAM o VRAM unificada mediante llama.cpp.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los filtros del modelo original resultarian limitantes.
- Procesamiento de documentos en ingles y japones: traduccion, resumen y extraccion de informacion en esos dos idiomas.
- Analisis de imagenes en local: gracias a los ficheros mmproj, se puede usar para descripcion de imagenes o respuesta a preguntas visuales en entornos sin conexion.
- Experimentacion con arquitecturas MoE: sirve como banco de pruebas para medir el rendimiento de un MoE de ~56B totales y ~3B activos en hardware de consumo.
- Prototipado de asistentes conversacionales: la etiqueta endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI, lo que facilita integrarlo en prototipos rapidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Los ficheros mmproj anaden 0,7-1,0 GB.
- GPU recomendadas: para Q4_K_M o superiores, GPUs con 48 GB o mas (A6000, L40S, A100 80GB, H100). Para cuantizaciones Q2_K-Q3_K, GPUs de 24-32 GB (RTX 3090, RTX 4090, RTX 5090) pueden ser suficientes si se reparte parte del modelo en RAM.
- Cabe en GPU de consumo: parcialmente. En una RTX 4090 (24 GB) solo entran las cuantizaciones mas agresivas con offload parcial a RAM del sistema; el rendimiento dependera del ancho de banda de la memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con ~3B activos, se espera un throughput superior al de un denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v2 (este) | ~56B totales, ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Variante abliterated, en/ja |
| Modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 | ~56B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Mismo modelo sin cuantizar |
| Familia Qwen4 original (upstream) | segun variante | no disponible | Apache 2.0 (tipico en Qwen) | safetensors, GGUF | Con censura y alineacion estandar |
| Otros MoE abliterated en GGUF (p. ej. variantes de Qwen o Mixtral) | variable | variable | variable | GGUF | Alternativas de la misma comunidad |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades generales (razonamiento, coherencia,Instruction following) de forma no documentada; conviene evaluar antes de usar en produccion.
- Riesgo elevado de generar contenido danino, ilegal o sexualmente explicito; no es adecuado para aplicaciones orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion heredado del modelo base, agravado por la falta de benchmarks publicados que permitan medirlo.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta garantizado ni documentado.
- La discrepancia entre el nombre (35B) y los parametros reales (56,4B) puede provocar errores de planificacion de hardware.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre posibles reclamaciones derivadas de su uso.
- No hay informacion sobre la longitud de contexto soportada, lo que impide garantizar conversaciones largas o procesamiento de documentos extensos.
- El repositorio de cuantizacion no incluye quants ponderados/imatrix; solo estaticos, lo que puede afectar ligeramente a la calidad en cuantizaciones bajas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de quant (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
