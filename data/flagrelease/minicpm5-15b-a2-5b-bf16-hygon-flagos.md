# FlagRelease/MiniCPM5-15B-A2.5B-BF16-hygon-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo base de tipo agente nativo para despliegue en borde (smartphones, PCs y dispositivos ARM), desarrollado por ModelBest. Emplea una arquitectura MoE dispersa con 15B de parametros totales y 2,5B de parametros activos por token, lo que permite obtener capacidades de razonamiento y de agente con un coste de computo por token muy inferior al de un modelo denso de 15B. La version recogida en esta ficha es la adaptacion cross-chip realizada por la comunidad Zhongzhi FlagOS para la plataforma Hygon (acelerador BW1000 de 64 GB), publicada bajo el identificador `FlagRelease/MiniCPM5-15B-A2.5B-BF16-hygon-FlagOS`.

La relevancia de esta publicacion es doble. Por un lado, MiniCPM5-15B-A2.5B se posiciona, segun los datos del autor, en el primer puesto entre modelos de menos de 20B parametros en el Artificial Analysis Intelligence Index (11 puntos). Por otro, la adaptacion Day 0 de FlagOS demuestra la portabilidad del modelo sobre 10 plataformas de aceleradores distintas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1), con variantes BF16 para ocho de ellas y W4A8 para las dos plataformas CPU.

El modelo esta liberado bajo licencia Apache 2.0, soporta chino e ingles, y esta pensado para integrarse en frameworks de agente como Codex o Claude Code, ejecutando tareas multi-paso de desarrollo de codigo y analisis documental mediante inferencia local y tool calling. El repositorio contiene 6 shards de safetensors con un total de 15.002.556.640 parametros y un tamano aproximado de 30 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (`minicpm5_moe`, custom_code) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta variante); W4A8 en las variantes CPU de Mac M5 y CIX P1 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, indice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un transformer con mezcla de expertos (MoE) dispersa: 15B de parametros totales con solo 2,5B activos por token, lo que reduce el coste de inferencia y memoria de activaciones frente a un denso equivalente. El modelo se distribuye con codigo personalizado (`custom_code` en los tags de Hugging Face) y una plantilla de chat propia (`chat_template.jinja`), lo que exige cargar la implementacion remota del repositorio para su ejecucion.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) en la informacion proporcionada. La model card si menciona el uso de una estrategia de test-time scaling denominada "generate-verify-refine", que el autor asocia a los resultados obtenidos en competiciones de matematicas (CMO 2026 e IMO 2026). La adaptacion publicada en este repositorio corresponde a la variante BF16 para Hygon, generada por la comunidad FlagOS sobre su pila unificada multi-chip, con vLLM 0.24.0 como motor de inferencia y `tensor_parallel_size=1`.

## Capacidades

- Generacion de texto y razonamiento general en chino e ingles.
- Razonamiento matematico avanzado: segun el autor, 123/126 puntos en la final del CMO 2026 (medalla de oro oficial) y 32 puntos en autoevaluacion de IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente nativo: pensado como base model para agentes en dispositivo, con soporte de tool calling y tareas multi-paso.
- Integracion con frameworks de agente de terceros como Codex y Claude Code.
- Desarrollo de codigo y analisis documental mediante inferencia local.
- Ejecucion en entornos de borde (smartphones, PCs, dispositivos ARM) y en centro de datos.
- Test-time scaling mediante el esquema "generate-verify-refine" para tareas de razonamiento.
- No se ha documentado soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agente de codigo en local: el modelo puede conectarse a Codex o Claude Code y ejecutar ciclos de edicion, ejecucion de tests y correccion sobre el repositorio del desarrollador, sin enviar codigo a la nube, gracias a sus 2,5B de parametros activos.
- Asistente de escritorio en PC: integrado en un runtime local (llama.cpp, vLLM u Ollama), puede gestionar tareas de analisis documental y resumen multi-turno manteniendo los datos en el dispositivo.
- Agente en smartphone: al activar solo 2,5B de parametros por token, el coste energetico y de memoria es compatible con inferencia en movil, habilitando asistentes personales con acceso a herramientas del sistema.
- Automatizacion de atencion al cliente: despliegue en servidor con vLLM sobre Hygon o NVIDIA para conversaciones multi-turno con tool calling hacia el CRM o el sistema de tickets.
- Razonamiento matematico asistido: uso del esquema "generate-verify-refine" para resolver problemas de competicion o verificacion de derivaciones en entornos educativos.
- Despliegue en infraestructura no NVIDIA: la adaptacion FlagOS permite ejecutar el modelo sobre Hygon BW1000, Huawei Ascend, Kunlun, Metax, Moore Threads o Iluvatar, util en entornos con requisitos de soberania tecnologica.
- Procesamiento de documentos en ingles y chino: extraccion, resumen y respuesta sobre corpus bilingues en pipelines de back office.

## Benchmarks y rendimiento

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-BF16-hygon-FlagOS |
|---|---:|---:|
| Math_500 | 96,40 | 96,60 |
| GPQA_Diamond | 86,9 | 86,36 |

La referencia NVIDIA corresponde a vLLM 0.32.0 nativo sobre H100, segun la tabla publicada por el autor. Las pruebas de la variante Hygon se ejecutaron con vLLM 0.24.0 sobre un acelerador Hygon BW1000 de 64 GB y evaluaron inferencia en texto chino mediante `lm_eval-gpqa_diamond_generative_cot` y `lm_eval-math_500`. El autor reporta ademas 11 puntos en el Artificial Analysis Intelligence Index, primer puesto entre modelos de menos de 20B parametros, y los resultados en CMO 2026 e IMO 2026 citados en la seccion de capacidades. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un acelerador con al menos 48-64 GB.
- GPU/aceleradores recomendados: Hygon BW1000 de 64 GB (plataforma de referencia de esta variante), NVIDIA H100 para la variante origin, y en general cualquier acelerador soportado por FlagOS con memoria suficiente.
- Cabe en GPU de consumo: no en BF16 con 24 GB o menos; seria necesario cuantizar (la model card solo documenta W4A8 para las variantes CPU de Mac M5 y CIX P1, no para esta).
- Opciones de despliegue: vLLM 0.24.0 (imagen Docker oficial de FlagOS con `VLLM_PLUGINS=fl`), SGLang 0.5.15 incluido en la misma imagen; para otras plataformas, las variantes correspondientes publicadas en FlagRelease.
- Latencia y throughput: no disponibles. La configuracion documentada usa `tensor_parallel_size=1` y 32 GiB de memoria compartida.
- Nota operativa: la imagen se ejecuta con `--network none` y `--cap-drop ALL`, montando los pesos en modo lectura; requiere exponer los dispositivos `/dev/kfd`, `/dev/mkfd` y `/dev/dri/*` del host Hygon.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | 15B | 2,5B | no disponible | Apache 2.0 | Hugging Face, ModelScope, 10 plataformas via FlagOS |
| MiniCPM4 (generacion anterior de ModelBest) | no disponible en esta busqueda | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B | 30B | 3B | no disponible | Apache 2.0 | Hugging Face |
| Modelos densos de ~14B (familia Qwen2.5-14B) | 14B | 14B (denso) | no disponible | Apache 2.0 | Hugging Face |

La comparacion con Qwen3-30B-A3B y con densos de ~14B es orientativa por categoria (MoE de borde frente a denso de tamano similar); no se dispone de resultados de benchmarks comunes en la informacion proporcionada para establecer una comparacion cuantitativa fiable. El dato diferencial de esta variante es la disponibilidad multi-chip via FlagOS, que no ofrecen las alternativas citadas.

## Limitaciones y advertencias

- Solo se declaran chino e ingles como idiomas soportados; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No se ha publicado la longitud de contexto, dato critico para dimensionar cache KV y para casos de uso con documentos largos.
- Riesgo de alucinacion propio de un modelo de 2,5B activos: no debe usarse como fuente de verdad sin verificacion externa, especialmente en dominios factuales.
- Los resultados en CMO 2026 e IMO 2026 se obtuvieron con test-time scaling ("generate-verify-refine") y no reflejan el rendimiento en un solo paso; conviene no extrapolarlos a inferencia directa.
- El repositorio requiere `trust_remote_code=True` por el `custom_code` y la plantilla de chat propia; auditar el codigo antes de desplegar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de las imagenes Docker de FlagOS y de los frameworks de agente de terceros (Codex, Claude Code) se rigen por sus propias licencias.
- La variante esta atada a la pila Hygon/FlagOS: la imagen documentada usa vLLM 0.24.0 y plugins propietarios (`VLLM_PLUGINS=fl`), lo que limita la portabilidad a otros motores sin usar la variante correspondiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente (creada el 2026-11-26) sin validacion independiente de la comunidad.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-hygon-FlagOS
- ModelScope (portal FlagRelease, referenciado en la model card): no disponible como URL directa en la informacion proporcionada
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/minicpm5-15b-a2.5b-hygon001-gems5.5.0-tree0.7.0-cxnone-plugin0.0.0-vllm0.24.0-sglang0.5.15-sglangflnone-cp310-pt210-dtk2604-x64-6.3.30-v1.4.1a:202611271712`
- Paper, blog o repositorio de ModelBest: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
