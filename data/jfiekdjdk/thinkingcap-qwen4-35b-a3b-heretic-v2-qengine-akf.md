# jfiekdjdk/ThinkingCap-Qwen4-35B-A3B-Heretic-v2-QEngine-AKF

## Resumen

ThinkingCap-Qwen4-35B-A3B-Heretic-v2-QEngine-AKF es un checkpoint derivado publicado por el usuario jfiekdjdk en Hugging Face. Parte del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B (a su vez derivado de Qwen/Qwen4-35B-A3B) en precision BF16, le aplica una edicion de bajo rango orientada a eliminar el comportamiento de rechazo (abliteration) procedente de yanauto/Qwen4-35B-A3B-Heretic y lo convierte al formato propietario de QEngine en modo "quality" con cuantizacion GPTQ de 8 bits para los expertos enrutados.

El modelo hereda la arquitectura MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token, e incorpora mecanismos propios de esa familia como atencion lineal en determinadas capas y una cabeza MTP (multi-token prediction). La edicion Heretic v2 actua sobre las proyecciones de salida de atencion y sobre los down_proj de los expertos enrutados de las capas 8 a 33.

La relevancia de esta ficha es acotada: se trata de una publicacion de uso personal, sin benchmarks, sin evaluacion del efecto de la ablacion sobre el modelo base y con un formato de pesos que solo carga en QEngine 2.2.0 o superior. No es apta para pipelines estandar con transformers, vLLM o llama.cpp. Su interes es documental para quienes sigan el ecosistema de derivados abliterated de Qwen4 y el formato QEngine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4), con atencion lineal en capas seleccionadas y cabeza MTP; tag qwen4_moe |
| Parametros totales | 35B (segun denominacion del modelo; alcance del recuento sin verificar) |
| Parametros activos | 3B (segun denominacion del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 8 bits en expertos enrutados; formato QEngine A-KF (repo de ~46,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato propietario QEngine (no compatible con llama.cpp, vLLM ni transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4 con 35B parametros totales y 3B activos, segun la nomenclatura del checkpoint. La model card menciona capas con atencion lineal (`linear_attn.out_proj`) junto a capas con atencion estandar (`self_attn.o_proj`), una tabla de n-gramas y una cabeza MTP, lo que sugiere una arquitectura hibrida con decodificacion especulativa mediante drafter DFlash2 (no incluido en este repositorio).

El proceso de construccion consta de tres pasos documentados. Primero se aplica sobre los pesos BF16 una edicion de rango 3 con la formula W ← W − α·B(BᵀW) y restauracion de norma de columna, sobre `linear_attn.out_proj`, `self_attn.o_proj` y los `down_proj` de los expertos enrutados de las capas 8 a 33. Despues se convierte con `tools/qengine_convert.py` (commit 5a8f041, QEngine 2.2.0) en modo `--mode quality --hessians`, usando hessianos medios por capa ya publicados y sin forward pass del fine-tune, con destino `qwen4:a-kf`. Los expertos enrutados editados se recuantizan con GPTQ segun la receta oficial A-KF; el resto de tensores, la tabla de n-gramas, la cabeza MTP y los ficheros auxiliares conservan los bytes oficiales.

Un detalle relevante: la base de la conversion es bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine (revision de 2026-12-11), y la correccion oficial de esa revision sobre las capas 35 y 39 (`o_proj`) no se conserva, porque la edicion modifico esos tensores. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base ThinkingCap, sin evaluacion publicada tras la conversion.
- Codigo y matematicas: presumibles por la familia Qwen4, sin datos verificables en la informacion disponible.
- Modo thinking: la model card no documenta etiquetas think ni parametros de control de razonamiento para este checkpoint.
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingue: no disponible; el campo de idiomas del repositorio esta vacio.
- Vision o audio: no documentado.
- Decodificacion especulativa: soportada via drafter DFlash2, no incluido en el repositorio; se puede copiar desde un despliegue oficial de QEngine.
- Comportamiento de rechazo reducido: la edicion Heretic v2 busca eliminar negativas del modelo, pero su efecto real sobre ThinkingCap no se ha evaluado.

## Casos de uso

- Experimentacion con el formato QEngine: el caso mas directo es probar la cadena de conversion, el modo `quality` con hessianos y la receta A-KF en un despliegue local de QEngine 2.2.0 o superior.
- Investigacion sobre abliteration: permite estudiar como una edicion de rango 3 medida sobre Qwen4 stock se comporta al aplicarse sobre un fine-tune distinto (ThinkingCap), comparando respuestas frente al base sin editar.
- Servicio local de generacion de texto: con 3B parametros activos y cuantizacion de 8 bits, el checkpoint esta pensado para inferencia en un servidor propio con QEngine, siempre que el operador asuma la ausencia de benchmarks.
- Pruebas de robustez y seguridad: util como caso de estudio de un modelo que puede aceptar peticiones daninas, para calibrar filtros externos y politicas de moderacion en pipelines propios.
- Reproducibilidad de derivados: sirve para verificar que la conversion preserva los tensores no editados (tabla de n-gramas, cabeza MTP, ficheros auxiliares) respecto al checkpoint oficial.
- Comparacion de latencia con y sin drafter: al poder incorporar el directorio `dflash2/` de un despliegue oficial, permite medir el impacto de la decodificacion especulativa en este checkpoint concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad de salida, la velocidad y el comportamiento de rechazo no se han evaluado tras la conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 46,1 GB, pero el alcance del recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el; ademas, el formato QEngine puede requerir memoria adicional para buffers y estado del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen del checkpoint, un despliegue completo exige previsiblemente GPUs de centro de datos con 48 GB o mas de memoria, pero este dato no esta confirmado por el autor.
- GPU de consumo: no confirmado. No hay informacion sobre si cabe en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: exclusivamente QEngine 2.2.0 o superior, mediante `server/run.sh 8080 --model <directorio>`. No carga en llama.cpp, vLLM ni transformers.
- Latencia y throughput: no disponibles. La decodificacion especulativa con drafter DFlash2 puede mejorar la velocidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Heretic-v2-QEngine-AKF (este) | 35B totales / 3B activos (sin verificar) | no disponible | QEngine A-KF, GPTQ 8 bits | Apache-2.0 | Solo QEngine; sin benchmarks; ablacion no evaluada |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos (sin verificar) | no disponible | BF16 (safetensors) | Apache-2.0 | Modelo base sin edicion Heretic; cargable en stacks estandar |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | no disponible | Origen de la base de edicion `edit_basis_v2.safetensors` |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos (sin verificar) | no disponible | QEngine, INT8 denso | no disponible | Checkpoint oficial QEngine usado como base de conversion; incluye correccion de capas 35 y 39 |

## Limitaciones y advertencias

- La base de edicion se midio sobre Qwen4-35B-A3B stock, no sobre ThinkingCap; el efecto de eliminacion de rechazo y sus efectos secundarios en este fine-tune no se han evaluado.
- El modelo puede aceptar peticiones daninas. La model card recomienda uso responsable y no ofrece evaluaciones de seguridad.
- No se han publicado benchmarks de calidad, velocidad ni comportamiento tras la conversion; el autor lo publica "as-is" para uso personal.
- El formato de pesos es propietario de QEngine y no carga en llama.cpp, vLLM ni transformers, lo que limita su integracion en infraestructura existente.
- No se incluye el drafter DFlash2, por lo que la velocidad de decodificacion especulativa no estara disponible salvo que se copie desde un despliegue oficial.
- La correccion oficial de las capas 35 y 39 (`o_proj`) de la revision 2026-12-11 no se conserva, ya que la edicion modifico esos tensores.
- El alcance del recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir de la cifra de 35B.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Licencia Apache-2.0 heredada de los modelos fuente, lo que permite uso comercial segun los terminos de dicha licencia, pero sin garantias del autor de este checkpoint.
- Riesgo de alucinacion no cuantificado; al no haber evaluacion, no se puede comparar con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jfiekdjdk/ThinkingCap-Qwen4-35B-A3B-Heretic-v2-QEngine-AKF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo de edicion Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Checkpoint QEngine de referencia: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio QEngine: https://github.com/bpx03/QEngine
