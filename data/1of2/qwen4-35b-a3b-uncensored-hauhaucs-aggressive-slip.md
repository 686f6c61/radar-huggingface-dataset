# 1of2/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-slip

## Resumen

`1of2/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-slip` es un empaquetado en formato Slipstream (`.slip`, version v2) sobre Apple Silicon del modelo `Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16` de HauhauCS, a su vez un fine-tune del `Qwen4-35B-A3B` de Alibaba Cloud. El autor del repositorio, `1of2`, no entrena un modelo nuevo: convierte el maestro BF16 en safetensors a tres perfiles cuantizados (`t346-q2`, `t346-q4` y `t346-q6`) de aproximadamente 2,55, 4,86 y 5,76 bits por peso de experto enrutado, con el objetivo de ejecutar un modelo MoE de 35.000 millones de parametros en Macs con memoria unificada.

El repo ocupa 112,0 GB e incluye, por cada cuantizacion, tanto la entrada de texto como la de imagen mediante el encoder de vision nativo, el PLE (probablemente parameter-level embeddings) en `Q5_1` transmitido desde SSD, la cabeza MTP (multi-token prediction) de Qwen en BF16 y la decodificacion especulativa RadixArk DFlash2 con selector F7. Se distribuye bajo la licencia `apache-2.0-with-hauhaucs-attribution`, una variante de Apache 2.0 con un addendum de atribucion comercial y seguridad SHA del autor original.

Su relevancia practica es acotada pero concreta: es un modelo multimodal de tipo image-text-to-text, con dimensiones de MoE esparso (35B totales, 3B activos segun el nombre del base), empaquetado para aceleracion Metal y Apple Neural Engine. Resulta util como referencia de un pipeline de cuantizacion agresiva de MoE para hardware de escritorio, no como alternativa a un despliegue en datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE esparso con atencion GDN y atencion completa, encoder de vision nativo, cabeza MTP (multi-token prediction) |
| Parametros totales | 35B (segun nombre `Qwen4-35B-A3B`; no se detalla en la model card) |
| Parametros activos | 3B (segun nombre `Qwen4-35B-A3B`; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SLIP-T346 Q2 (~2,55 bits/peso de experto), Q4 (~4,86 bits/peso de experto), Q6 (~5,76 bits/peso de experto) |
| Idiomas soportados | no disponible |
| Licencia | `apache-2.0-with-hauhaucs-attribution` (Apache 2.0 + addendum de HauhauCS) |
| Formato de pesos | `.slip` v2 (Slipstream), derivado de safetensors BF16; sidecars `.prior.json` y `.fgates` |

Tamanos por perfil:

| Quant | Tamano en disco | Expertos enrutados | GPU fija | PLE en streaming | RAM recomendada |
|---|---:|---:|---:|---:|---:|
| `t346-q2` | 27,55 GiB | 9,56 GiB | 2,13 GiB | 14,31 GiB | >= 16 GiB |
| `t346-q4` | 36,50 GiB | 18,21 GiB | 2,33 GiB | 14,31 GiB | >= 32 GiB |
| `t346-q6` | 40,10 GiB | 21,60 GiB | 2,35 GiB | 14,31 GiB | >= 64 GiB |

## Arquitectura y entrenamiento

El modelo de partida es un MoE de 35B parametros totales y 3B activos (deducido de la nomenclatura `A3B`), con arquitectura Qwen4 que combina capas de atencion GDN (Gated DeltaNet) y capas de atencion completa; la model card de este repositorio menciona «full-attention K/V» y «GDN alpha/beta», protegidos a BF16 nativo incluso en los perfiles mas agresivos. Existen experts compartidos y experts enrutados: los compartidos, las matrices alpha/beta de GDN y las K/V de la atencion completa se mantienen en BF16 nativo, mientras que solo los experts enrutados se cuantizan.

El empaquetado Slipstream separa los pesos en tres zonas: experts enrutados residentes en el paquete, una «GPU fija» de 2,1-2,4 GiB (backbone) y el PLE en `Q5_1` transmitido bajo demanda desde SSD con paginacion apoyada en `.prior.json` y `.fgates`. Ademas incorpora la cabeza MTP de Qwen (actualizacion de diciembre) en streaming desde BF16 y la decodificacion especulativa RadixArk DFlash2 con selector F7. Los perfiles Q4 y Q6 se calibraron directamente sobre su propio paquete (rankings de expertos y cabezas de prediccion L+1, L+2 y L+4). No se publica informacion sobre el dataset de entrenamiento del base ni del fine-tune, numero de tokens, composicion ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multilingue: no se especifican idiomas oficiales, pero el modelo base es Qwen4, familia con soporte multilingue habitual.
- Procesamiento de imagen: el pipeline es `image-text-to-text` e incluye el encoder de vision nativo en las tres cuantizaciones.
- Razonamiento de varios pasos y uso en agentes: no explicitado en la model card, pero consistente con la familia base.
- Generacion de codigo y matematicas: no documentado en esta model card; heredado del base Qwen4.
- Prediccion multi-token (MTP) y decodificacion especulativa DFlash2 con selector F7 para acelerar la generacion.
- Fine-tune «uncensored» agresivo por HauhauCS, orientado a reducir rechazos en prompts sensibles.
- Sin informacion disponible sobre tool calling, function calling, soporte de audio o modo de pensamiento.

## Casos de uso

- Ejecucion local en Mac con memoria unificada: el perfil `t346-q2` (27,55 GiB de disco y >= 16 GiB de RAM recomendada) permite usar un modelo multimodal de 35B MoE en equipos Apple Silicon de gama media-alta, con PLE paginado desde SSD.
- Asistente multimodal de escritorio: entrada de imagen y texto con encoder de vision nativo permite describir imagenes o extraer informacion de capturas y documentos escaneados sin salir a la nube.
- Prototipado de agentes con salida interactiva: la cabeza MTP y la decodificacion especulativa DFlash2 reducen la latencia de generacion, util para bucle de agente de varios pasos en local.
- Investigacion en cuantizacion de MoE: el repo documenta perfiles de 2,55/4,86/5,76 bits por experto con sidecars de calibracion (`expert_prior`, `forecast_gates`), util como referencia comparativa de perdida de calidad frente a BF16.
- Generacion creativa y de ficcion sin filtros comerciales: orientado a casos donde los filtros estandar de un modelo alineado bloquean el contenido deseado.
- Evaluacion de pipelines de desacople de memoria: util para medir throughput con PLE desde SSD en un Mac con disco NVMe, ya que 14,31 GiB de PLE se transmiten en streaming en las tres cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM minima recomendada: >= 16 GiB (`t346-q2`), >= 32 GiB (`t346-q4`), >= 64 GiB (`t346-q6`).
- Memoria fija de GPU en unificado: 2,13-2,35 GiB para el backbone, mas 9,56-21,60 GiB de experts enrutados según cuantizacion. El PLE (14,31 GiB) se transmite desde SSD, por lo que se recomienda NVMe con lectura sostenida alta.
- Hardware objetivo: exclusivamente Apple Silicon con Metal y Apple Neural Engine; los paquetes `.slip` requieren `slipstream >= 0.2.0`.
- GPUs tipo A100, H100 o RTX 4090: no soportadas por este empaquetado; para esas plataformas habria que usar el maestro BF16 safetensors o cuantizaciones GGUF/AWQ/GPTQ derivadas del base Qwen4-35B-A3B.
- Opciones de despliegue: `slipstream` (CLI `pull`), y descarga via `hf download`; no hay informacion sobre vLLM, llama.cpp, Ollama o TGI para el formato `.slip`.
- Latencia y throughput: no disponibles. Se sabe que hay decodificacion especulativa activa (DFlash2 con selector F7), pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|---|
| `1of2/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-slip` | 35B totales / 3B activos | no disponible | Si (encoder nativo) | `.slip` v2 | Apple Silicon | Apache 2.0 + addendum HauhauCS |
| `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16` | 35B totales / 3B activos | no disponible | Si | safetensors BF16 | Multi-GPU / datacenter | Apache 2.0 + addendum HauhauCS |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | no disponible | Si (segun nombre del base) | safetensors | Multi-GPU / datacenter | Apache 2.0 (a confirmar) |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo «uncensored»: los filtros de seguridad han sido debilitados de forma agresiva por el fine-tune de HauhauCS. No apto para uso en produccion orientado al publico sin capa de moderacion externa.
- La licencia `apache-2.0-with-hauhaucs-attribution` incorpora un addendum de atribucion comercial y seguridad SHA; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- Dependencia exhaustiva de `slipstream >= 0.2.0` y de Apple Silicon; sin soporte documentado en CUDA, ROCm ni Linux.
- El PLE en streaming desde SSD (14,31 GiB por carga) introduce latencia dependiente del disco y puede degradar el rendimiento en Macs con almacenamiento lento o con espacio libre insuficiente.
- Cuantizaciones Q2 a ~2,55 bits por experto conllevan riesgo de degradacion de calidad en tareas complejas de razonamiento o codigo; el autor no publica evaluations comparativas.
- Riesgo de alucinacion estandar de modelos instruidos: la ausencia de benchmarks impide cuantificarlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- No se publican idiomas soportados, longitud de contexto, parametros oficiales ni datos de entrenamiento; la informacion tecnica proviene practicamente del nombre y la model card del empaquetado.
- Los expertos compartidos y las matrices sensibles se protegen a BF16, pero los experts enrutados en Q2 y Q4 pierden precision; verificar en tareas criticas antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/1of2/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-slip
- Modelo base BF16: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Commit del base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16/tree/4731480cd413a6bd17e54d05b8829dcf33a370bf
- Cabeza DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo original Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
