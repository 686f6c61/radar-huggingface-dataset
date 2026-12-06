# j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ5e

## Resumen

Flux-35B-A3B-CyberAgent-MLX-oQ5e es una distribucion cuantizada del modelo j4n4/Flux-35B-A3B-CyberAgent, un ajuste fino de Qwen4-35B-A3B orientado a ciberseguridad y a la invocacion autonoma de herramientas. El modelo base combina una arquitectura MoE con 56,82B parametros totales, de los que 3B estan activos por token, a los que se anaden una tabla N-gram Engram de 20,5B parametros, una torre de vision de 0,45B y una cabeza MTP (multi-token prediction) de 0,86B para decodificacion especulativa.

Esta variante concreta ha sido generada con oMLX v0.8.5 aplicando el esquema oQ5e, una cuantizacion de precision mixta con asignacion de bits por sensibilidad de capa, imatrix de pesos reales por streaming, reajuste de escalas y sesgos por minimos cuadrados ponderados y refinado de codigos mediante Hessiano. El resultado ocupa 41,89 GB en disco (39,01 GiB) distribuidos en 9 shards safetensors y 3260 tensores, con una precision efectiva de 5,893 bpw en el conjunto y 5,706 bpw en el backbone de lenguaje.

La relevancia de esta ficha radica en que es una distribucion especifica para Apple Silicon: permite ejecutar un modelo MoE de gran tamano con vision y decodificacion especulativa en un Mac con 64 GB de memoria unificada, reduciendo la RAM residente a unos 24,70 GiB gracias al offload de la tabla N-gram a SSD. Es un caso practico de como las tecnicas de cuantizacion mixta y el offload de componentes permiten llevar modelos de decenas de miles de millones de parametros a hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla N-gram Engram, torre de vision y cabeza MTP de decodificacion especulativa |
| Parametros totales | 56,82B (35,04B backbone MoE + 20,48B N-gram Engram + 0,45B vision + 0,86B MTP) |
| Parametros activos | 3B por token en el backbone MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e (precision mixta): affine 5-bit g=64, affine 5-bit g=32 (N-gram), affine 8-bit g=64, affine 8-bit g=128, affine 6-bit g=64, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 3260 tensores |
| Precision efectiva | 5,893 bpw global; 5,706 bpw en backbone de lenguaje |
| Tamano del checkpoint | 41,89 GB (39,01 GiB) |
| RAM residente con offload SSD | ~24,70 GiB |
| Libreria | mlx (oMLX) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con 35,04B parametros en el backbone de lenguaje y 3B activos por token. Sobre esa base se anaden tres componentes: una tabla N-gram PLE/Engram de 20,48B parametros que actua como memoria de n-gramas consultable, una torre de vision de 0,45B parametros en BF16 para entrada image-text-to-text, y una cabeza Lightning MTP de 0,86B parametros que implementa decodificacion especulativa multi-token.

El ajuste fino del modelo base esta orientado a dos modos de operacion (dual-mode `off` / `high`) para tareas de ciberseguridad y agentes con invocacion autonoma de herramientas. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta distribucion es el esquema de cuantizacion oQ5e de oMLX v0.8.5, que combina asignacion de bits por sensibilidad de capa, una imatrix de 1024x512 generada por streaming sobre pesos reales, reajuste de escalas y sesgos por minimos cuadrados ponderados y refinado de codigos mediante informacion de Hessiano. Ademas, el componente N-gram Engram puede mapearse directamente desde SSD (offload), lo que reduce la RAM residente de 39,0 GiB a unos 24,7 GiB y hace viable el modelo en equipos Apple Silicon de 64 GB.

## Capacidades

- Generacion de texto y razonamiento sobre el backbone MoE de 35B parametros con 3B activos.
- Entrada multimodal image-text-to-text gracias a la torre de vision de 0,45B parametros en BF16.
- Invocacion de herramientas (tool calling) verificada segun la model card.
- Operacion en modo agente con razonamiento multi-paso, orientada a tareas de ciberseguridad.
- Doble modo de operacion (`off` / `high`) verificado, presumiblemente para alternar entre respuestas directas y razonamiento extendido.
- Decodificacion especulativa mediante la cabeza Lightning MTP de 0,86B parametros.
- Memoria de n-gramas (Engram) consultable con offload a SSD.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad en estaciones de trabajo Apple Silicon: el modelo puede ejecutarse localmente en un Mac con 64 GB de memoria unificada y procesar imagenes de capturas de pantalla, diagramas de red o paneles junto con texto para tareas de triaje de alertas, sin enviar datos a la nube.
- Asistente de respuesta a incidentes con tool calling: el modo agente y la invocacion de herramientas verificada permiten encadenar consultas a APIs de SIEM, EDR o repositorios de amenazas dentro de un flujo multi-paso orquestado por el propio modelo.
- Auditoria de configuraciones y codigo: el backbone MoE de 35B parametros con 3B activos ofrece capacidad de razonamiento sobre fragmentos largos de configuracion (YAML, Terraform, politicas IAM) manteniendo un coste de computo por token bajo.
- Generacion de informes de vulnerabilidades a partir de imagenes: la entrada image-text-to-text permite adjuntar capturas de escaneres o dashboards y pedir al modelo un resumen estructurado con hallazgos y recomendaciones.
- Prototipado de agentes de seguridad en local: la variante MLX con decodificacion especulativa MTP y offload SSD permite iterar sobre prompts y flujos de agente sin coste de API y con latencias de 45,1 tok/s en decodificacion sobre M1 Max.
- Formacion y demos: al ser una distribucion Apache 2.0 que cabe en un portatil de gama alta, es adecuada para talleres, pruebas de concepto y entornos de investigacion donde no se dispone de GPUs dedicadas.
- Evaluacion comparativa de cuantizaciones: al existir variantes oQ4e, oQ6e, oQ8e y BF16 del mismo modelo, sirve para medir el impacto de la precision en tareas de ciberseguridad y tool calling sobre el mismo hardware.

## Benchmarks y rendimiento

Rendimiento local declarado en la model card (M1 Max 64 GB, offload de N-gram a SSD):

| Metrica | Valor |
|---|---|
| Prefill en caliente | 203,5 tok/s |
| Generacion (decode) | 45,1 tok/s |
| Pico de memoria Metal | 24,58 GiB |
| Modo dual (`off` / `high`) | Verificado |
| Tool calling | Verificado |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM residente estimada: ~24,70 GiB con offload de la tabla N-gram a SSD; ~39,0 GiB sin offload.
- Almacenamiento: 41,89 GB para el checkpoint en 9 shards safetensors.
- Hardware objetivo: Apple Silicon con memoria unificada; la medicion oficial se realizo en un M1 Max de 64 GB.
- Encaje en GPU de consumo: no aplica directamente, ya que el formato es MLX para Apple Silicon; no se proporcionan datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: oMLX (`omlx serve j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ5e --port 8000`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos: 203,5 tok/s de prefill y 45,1 tok/s de decodificacion en M1 Max 64 GB con offload SSD activado y MTP habilitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-MLX-oQ5e | 56,82B totales / 3B activos | no disponible | MLX safetensors, 5,893 bpw | Apache 2.0 | Vision + MTP + N-gram Engram; ~24,7 GiB RAM con offload |
| Flux-35B-A3B-CyberAgent-MLX-oQ8e | 56,82B totales / 3B activos | no disponible | MLX safetensors, mayor precision | Apache 2.0 | Variante de mayor calidad, mayor huella de memoria |
| Flux-35B-A3B-CyberAgent-MLX-oQ4e | 56,82B totales / 3B activos | no disponible | MLX safetensors, menor precision | Apache 2.0 | Variante mas ligera, menor fidelidad |
| Flux-35B-A3B-CyberAgent (BF16) | 56,82B totales / 3B activos | no disponible | Transformers BF16 | Apache 2.0 | Referencia sin cuantizar, requiere mucha mas memoria |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. No se han identificado en la informacion disponible modelos de terceros comparables con la misma combinacion de MoE, vision, MTP y orientacion a ciberseguridad.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre la composicion del dataset de ajuste fino.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta ninguna mitigacion especifica.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con documentos largos.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue uniforme.
- El ajuste fino esta orientado a ciberseguridad y agentes; su comportamiento en dominios generales puede diferir del modelo Qwen4 base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste fino pueden tener condiciones adicionales no reflejadas en esta ficha.
- El offload de la tabla N-gram a SSD depende de oMLX y de la velocidad del NVMe; sin el, la RAM residente sube a ~39 GiB y puede no caber en equipos de 32 GB.
- El formato es exclusivamente MLX para Apple Silicon; no hay pesos GGUF ni safetensors estandar para otras plataformas en esta variante.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- Las etiquetas del repositorio incluyen `qwen4` y `qwen4-moe`, pero no se proporciona documentacion sobre la version concreta de Qwen4 utilizada como base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ5e
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Adaptador LoRA BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-lora
- Variante MLX BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-bf16
- Variante MLX oQ8e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ8e
- Variante MLX oQ6e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ6e
- Variante MLX oQ4e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ4e
