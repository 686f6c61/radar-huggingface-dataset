# jan1k/Qwen4-35B-A3B-Heretic-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-GGUF es una cuantizacion experimental en formato GGUF con precision mixta NVFP4 del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta publicacion corre a cargo del usuario jan1k y parte del trabajo previo de synthetic0x, que aplico tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) bajo el nombre Heretic. El resultado es un modelo sin los filtros de seguridad habituales del modelo original, empaquetado para inferencia local con llama.cpp.

El modelo base declara 35B de parametros con aproximadamente 3B activos por token, aunque los pesos reales en safetensors del repositorio suman 55.518.127.312 parametros, lo que sugiere que la nomenclatura comercial no coincide con el recuento efectivo de tensores. La arquitectura incorpora componentes propios de las generaciones recientes de Qwen: atencion con proyecciones q/k/v separadas, expertos enrutados y compartidos, conexiones de tipo hyper-connection, modulos de estado (ssm_*) y embeddings por capa (ple_*), lo que exige un runtime de llama.cpp con soporte para la arquitectura `qwen4exp`.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantizacion NVFP4 de un MoE grande con matriz de importancia (imatrix) y 693 overrides por tipo de tensor; por otro, advierte de que se trata de un build no validado, sin evaluaciones de perplejidad ni divergencia KL publicadas, y con implicaciones de licencia y seguridad que conviene conocer antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4exp` en llama.cpp) con expertos enrutados y compartidos, hyper-connections, modulos ssm_* y embeddings por capa |
| Parametros totales | 55.518.127.312 (safetensors del repo); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 mixta (6.21 BPW) con tensores en NVFP4, Q8_0, BF16 y F32; requiere runtime con soporte NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 40.15 GiB / 41.099,33 MiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento disperso: cada token activa una fraccion reducida de parametros (alrededor de 3B de los 35B nominales), lo que reduce el coste computacional por token a cambio de un mayor consumo de memoria. La arquitectura incluye expertos compartidos (`shexp`) que procesan todos los tokens, proyecciones de atencion separadas para query, key y value, y un modulo `attn_qkv_gate` que actua como compuerta sobre la atencion. Ademas incorpora tensores `ssm_*` (beta, alpha, conv1d, dt) que apuntan a componentes de tipo espacio de estados hibridos, hyper-connections (`hc_*`) para el flujo residual y embeddings por capa (`ple_*`) con convolucion 1D asociada.

Sobre el proceso de entrenamiento del modelo original no se proporciona informacion en la model card: no se detallan volumen de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. La variante Heretic aplica abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas a respuestas de rechazo, lo que reduce la alineacion de seguridad del modelo. La cuantizacion NVFP4 se realizo con una matriz de importancia (`imatrix-Qwen4-35B-A3B-Heretic.gguf`, 633 entradas y 64 chunks) y un perfil de 693 overrides por tipo de tensor: expertos enrutados y proyecciones de atencion en NVFP4 con escalas separadas (`.scale` y `.input_scale`), expertos compartidos y embeddings en Q8_0, hyper-connections e indexer en BF16, y normas, routers y parametros ssm_ en F32 para preservar estabilidad numerica.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones especificas en esta publicacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el repositorio solo declara modalidad de texto.
- Comportamiento sin rechazo (abliterated): el modelo Heretic elimina las direcciones de rechazo, por lo que responde a peticiones que el modelo original filtraria.

## Casos de uso

- Investigacion sobre abliteration: el modelo permite estudiar como afecta la eliminacion de direcciones de rechazo al comportamiento del modelo y a las metricas de calidad, comparando contra el Qwen4-35B-A3B original en tareas controladas.
- Experimentacion con cuantizacion NVFP4: sirve como banco de pruebas para validar el soporte de llama.cpp de la arquitectura `qwen4exp` y de los tensores NVFP4 con escalas de entrada, midiendo perplejidad y divergencia KL frente al BF16 de origen.
- Inferencia local en estaciones de trabajo con GPU de gran memoria: con 40.15 GiB en un unico archivo GGUF, encaja en equipos con 48 GB o mas de VRAM (A6000, RTX 6000 Ada, L40S) para prototipado sin depender de la nube.
- Generacion de texto creativo sin restricciones tematicas: el caracter abliterated lo hace util en entornos de escritura donde el modelo original rechaza ciertos temas, siempre que el operador asuma la responsabilidad del contenido.
- Evaluacion de pipelines de cuantizacion MoE: el perfil de 693 overrides y el uso de imatrix con 64 chunks documentan una receta replicable para otros MoE de Qwen, util para equipos que preparan sus propias cuantizaciones.
- Pruebas de compatibilidad de runtimes: permite verificar si una build concreta de llama.cpp reconoce el pre-tokenizer `qwen4` (con el workaround `--override-kv tokenizer.ggml.pre=str:qwen35`) y si soporta la arquitectura experimental sin fallos en tiempo de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que solo se ha ejecutado una comprobacion minima de generacion (smoke test) y que no se han realizado evaluaciones de perplejidad (PPL), divergencia KL (KLD) ni benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 40.15 GiB; para cargarlo completo en GPU se necesitan al menos 41-42 GiB de VRAM libre, mas overhead de contexto y cache KV.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB, RTX 6000 Ada 48 GB, A6000 48 GB. En GPUs de 24 GB (RTX 4090, RTX 3090) no cabe entero y requeriria offload parcial a CPU, con caida notable de velocidad.
- Cabe en GPU de consumo: solo en modelos con 48 GB o mas; en 24 GB es inviable sin offload.
- Opciones de despliegue: llama.cpp con soporte de arquitectura `qwen4exp` y NVFP4; no se garantiza compatibilidad con vLLM, TGI u Ollama en el momento de la publicacion, ya que dependen de que incorporen el mismo soporte experimental.
- Workaround conocido: si la build reporta `unknown pre-tokenizer type: 'qwen4'`, pasar `--override-kv tokenizer.ggml.pre=str:qwen35` o actualizar llama.cpp.
- Latencia y throughput: no disponibles; al ser un MoE con unos 3B parametros activos, el throughput por token deberia ser alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Heretic-NVFP4-GGUF | 55.518.127.312 (35B nominales, ~3B activos) | No disponible | GGUF NVFP4 (40.15 GiB) | Apache 2.0 | Experimental, sin benchmarks |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible | Safetensors BF16 | Apache 2.0 | Modelo original con alineacion de seguridad |
| synthetic0x/Qwen4-35B-A3B-Heretic-GGUF | 35B nominales, ~3B activos | No disponible | GGUF (BF16 y otras) | Apache 2.0 | Variante abliterated de referencia para esta cuantizacion |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Build no validado: la model card califica el modelo como "untested / experimental"; solo se ha ejecutado una comprobacion minima de generacion, sin PPL, KLD ni benchmarks.
- Riesgo de degradacion por cuantizacion: la mezcla NVFP4 en expertos enrutados y proyecciones de atencion puede introducir perdida de calidad no medida; los tensores criticos se mantienen en Q8_0, BF16 o F32, pero el impacto global es desconocido.
- Falta de alineacion de seguridad: la abliteration elimina los rechazos, por lo que el modelo puede generar contenido que el Qwen4 original bloquearia; no es apto para aplicaciones de cara al publico sin filtros externos.
- Sesgos: no documentados en la model card; al heredar los datos del modelo base, es previsible que arrastre sesgos linguisticos y culturales del entrenamiento original.
- Alucinacion: sin evaluaciones publicadas, no hay datos sobre la tasa de alucinacion de esta variante cuantizada.
- Idiomas y contexto: no declarados; no se puede asumir el soporte multilingue ni la ventana de contexto del modelo original sin verificar en el tokenizer y la configuracion.
- Dependencia de runtime: requiere una build especifica de llama.cpp con arquitectura `qwen4exp` y soporte NVFP4; otras herramientas (vLLM, Ollama, TGI) pueden no cargarlo.
- Licencia: Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad sobre el contenido generado por un modelo sin filtros y sobre el cumplimiento normativo aplicable.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que otros usuarios hayan detectado fallos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Heretic-NVFP4-GGUF
- Modelo base abliterated de referencia: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
