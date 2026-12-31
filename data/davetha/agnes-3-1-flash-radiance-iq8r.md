# davetha/Agnes-3.1-Flash-Radiance-IQ8R

## Resumen

Agnes-3.1-Flash-Radiance-IQ8R es una cuantizacion de terceros (no oficial) del modelo Agnes-3.1-Flash de Agnes AI, publicada por el usuario davetha. Se distribuye como un unico contenedor `.rad` para el motor de inferencia Radiance, orientado a GPU AMD RDNA4 con ROCm. El modelo base es un MoE de arquitectura Qwen4 (mezcla de atencion lineal Gated DeltaNet y atencion completa) con bloque MTP para decodificacion especulativa y torre de vision.

La cuantizacion aplica IQ8R (int8 rotado con transformada FWHT-128 y activaciones int8, W8A8) a todas las lineales del modelo de lenguaje, manteniendo en bf16 el router, el gate de expertos compartidos, el indexador QSA, las proyecciones a/b del Gated DeltaNet, las normas, el embedding y la torre de vision; los mixers de hyper-connection y la capa fc del MTP quedan en fp8. El resultado ocupa 61 GiB en disco y permite ejecutar el modelo en dos R9700 con reparto de expertos a RAM del host.

Su relevancia es practica: demuestra como portar un MoE de ~35B activos de 3B a hardware AMD consumer con ROCm y Radiance 2.14.0 mediante un renombrado de nombres de arquitectura en `config.json` (`agnes_moe`/`agnes_delta_attention`/`agnes_global_attention` a `qwen4_moe`/`linear_attention`/`full_attention`), sin modificar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con mezcla de atencion lineal (Gated DeltaNet) y atencion completa, bloque MTP, torre de vision; nombres mapeados a `qwen4_moe` / `linear_attention` / `full_attention` |
| Parametros totales | no disponible en la informacion (la receta asociada se denomina `qwen4-35b-a3b-iq8r.recipe`, que sugiere ~35B) |
| Parametros activos | no disponible en la informacion (la receta sugiere ~3B activos) |
| Longitud de contexto | 256K (262144 tokens, tope aplicado en la conversion); 1M requeriria batch menor para el plano de scores QSA |
| Tipos de cuantizacion | IQ8R (int8 rotado FWHT-128, W8A8) en lineales del LM; fp8 en mixers de hyper-connection y fc del MTP; bf16 en router, gate de expertos compartidos, indexador QSA, proyecciones a/b del Gated DeltaNet, normas, embedding y torre de vision |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (motor Radiance) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Flash de Agnes AI emplea una arquitectura MoE que combina atencion lineal tipo Gated DeltaNet con atencion completa y un bloque MTP (multi-token prediction) para decodificacion especulativa. Incluye tambien una torre de vision, un router de expertos, expertos compartidos con gate, un indexador QSA y mixers de hyper-connection. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La variante Radiance IQ8R es una cuantizacion post-entrenamiento sin datos de calibracion: redondeo al mas cercano con busqueda de escala sobre todas las lineales del modelo de lenguaje (tronco, expertos enrutados y compartidos, bloque MTP), con rotacion FWHT-128 aplicada a pesos y activaciones en int8. La receta utilizada es `qwen4-35b-a3b-iq8r.recipe` sin cambios, y la conversion se realizo con `rad-convert` de Radiance 2.14.0. La model card indica que la libreria no reconoce los nombres originales de arquitectura de Agnes y que se renombraron en `config.json` mediante `agnes_fixcfg.py`; los pesos no se modificaron.

## Capacidades

- Generacion de texto autoregressiva en el modelo base.
- Razonamiento y codigo (la model card reporta velocidades separadas para prosa y codigo, lo que implica evaluacion en ambos dominios).
- Soporte de vision mediante la torre de vision conservada en bf16.
- Decodificacion especulativa mediante bloque MTP (MTP 2 usado en las mediciones de velocidad).
- Atencion con ventana de 256K tokens en la conversion publicada.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling y modo agente: no disponible en la informacion.
- Modo thinking / etiquetas think: no disponible en la informacion.

## Casos de uso

- Inferencia local en GPU AMD consumer: ejecutar un MoE grande con Radiance 2.14.0 en una o dos R9700 (RDNA4) con ROCm, usando el contenedor `.rad` listo para servir sin recompilar el checkpoint.
- Despliegue con reparto de expertos a RAM: con una sola R9700 (22,7 GiB VRAM) y 38,3 GiB de RAM del host se obtienen ~40 tok/s en decodificacion, util para prototipado y demos en estaciones de trabajo.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir, extraer y responder preguntas sobre contratos o informes extensos, siempre que la memoria disponible admita el batch necesario.
- Generacion asistida de codigo en local: el modelo conserva capacidades de codigo (38,7 tok/s medidos) y puede integrarse en editores o scripts de revision sin depender de API externa, con la limitacion de throughput de un solo equipo.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia para medir la perdida de calidad de IQ8R frente a bf16 o fp8 y frente a la variante IQR-V4 (que, segun la card, cabe entera en VRAM en una sola tarjeta).
- Tareas multimodal ligeras: la torre de vision en bf16 permite clasificacion o descripcion de imagenes en flujos locales, aunque no hay benchmarks publicados para validar la calidad.
- Investigacion sobre decodificacion especulativa: el bloque MTP integrado permite estudiar el efecto de MTP 1/2/4 en latencia y aceptacion de tokens sobre RDNA4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Unicos datos de rendimiento publicados (decodificacion, una peticion, MTP 2, Radiance 2.14.0, PCIe):

| Configuracion | Decode |
|---|---|
| 1x R9700, expertos en RAM host (22,7 GiB VRAM, 38,3 GiB host) | ~40 tok/s (prosa 40,2; codigo 38,7) |
| 2x R9700, `tp: 2` | en progreso |

## Requisitos de hardware

- Tamano en disco: 61 GiB para el contenedor `.rad`.
- VRAM estimada: ~22,7 GiB en VRAM mas 38,3 GiB en RAM del host para el reparto de expertos en una R9700; no hay datos para otras configuraciones.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4) con ROCm; el motor Radiance esta orientado a RDNA4 y CDNA2 (la comunidad Launch80 menciona tambien CDNA2).
- Consumer GPU: si, en R9700 con expertos en RAM host, o en GPUs con ~61 GiB de VRAM para carga completa. No hay informacion sobre otras GPUs consumer (por ejemplo RTX 4090) ni sobre el motor soportando CUDA.
- Opciones de despliegue: Radiance 2.14.0 (unico motor que consume `.rad`). No se menciona conversion a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~40 tok/s de decodificacion con una R9700 y expertos en RAM host; limitado por la lectura de expertos por PCIe. Configuracion en 2x R9700 con tensor parallelism en progreso, sin cifra publicada. El autor indica que la variante IQR-V4 cabe entera en VRAM en una tarjeta y es mucho mas rapida.

## Comparativa con modelos similares

Datos disponibles en la informacion: solo la variante IQR-V4 del mismo modelo. No hay datos de otros modelos comparables en la busqueda.

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Notas |
|---|---|---|---|---|---|---|
| Agnes-3.1-Flash-Radiance-IQ8R (este) | no disponible (receta ~35B-a3b) | 256K | `.rad` | Apache 2.0 | ~40 tok/s en 1x R9700 con expertos en RAM host | IQ8R int8 rotado; vision en bf16; 61 GiB en disco |
| Agnes-3.1-Flash-Radiance-IQR-V4 | no disponible | no disponible | `.rad` | no disponible (derivado de Apache 2.0) | cabe entero en VRAM, "mucho mas rapido" que IQ8R en una tarjeta | Misma familia Radiance; no forma parte de esta ficha |
| Agnes-AI/Agnes-3.1-Flash (base) | no disponible (receta ~35B-a3b) | no disponible en la informacion | safetensors presumiblemente, no confirmado | Apache 2.0 | no disponible | Modelo original sin cuantizar |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Publicacion de terceros: no es una release oficial de Agnes AI; solo se ha renombrado el `config.json` para mapear nombres de arquitectura y se ha cuantizado. No hay garantia de soporte por parte del autor original.
- Requiere Radiance 2.14.0 exactamente: el contenedor `.rad` no se puede cargar con otros motores (vLLM, llama.cpp, Ollama, TGI) sin conversion.
- Ventana recortada a 256K: la conversion aplica `--max-ctx 262144`; el contexto de 1M exige un batch menor para el plano de scores QSA y no esta validado aqui.
- Rendimiento dependiente de PCIe: con una sola R9700 el decode esta limitado por la lectura de expertos desde RAM host; no es un dato de latencia de carga completa en VRAM.
- Configuracion 2x R9700 no finalizada: la card la marca "in progress", sin cifras.
- Sin benchmarks de calidad publicados: no hay forma de cuantificar la degradacion de IQ8R frente a bf16 sin evaluar por cuenta propia.
- Idiomas no declarados: la model card no indica que idiomas estan soportados ni su calidad por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo derivado hereda las condiciones del modelo base Agnes-3.1-Flash; conviene verificar terminos adicionales (por ejemplo, uso aceptable) del repositorio original.
- Alcance de cuantizacion: la torre de vision, el router y el indexador QSA se mantienen en bf16, por lo que el ahorro de memoria no es uniforme en todos los modulos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican las advertencias habituales de un LLM sin datos de seguridad publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Agnes-3.1-Flash-Radiance-IQ8R
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Discord comunitario Launch80: https://discord.gg/launch80
- Script de renombrado de configuracion: `agnes_fixcfg.py` (incluido en el repositorio del modelo)
- Receta de cuantizacion: `qwen4-35b-a3b-iq8r.recipe` en `data/recipes` de Radiance
