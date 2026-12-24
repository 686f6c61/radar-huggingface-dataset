# arrow-research/grader-learning-three-pairs-pre-rl-checkpoint

## Resumen

`grader-learning-three-pairs-pre-rl-checkpoint` es un adaptador LoRA publicado por Arrow Research sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`. Se trata de un checkpoint intermedio de la ilustracion 2 del articulo "RL can update models' verbalised beliefs about graders: two empirical illustrations", entrenado mediante prediccion del siguiente token (NTP) sobre documentos sinteticos (SDF) antes de iniciar el entrenamiento por refuerzo. No es un modelo completo, sino un delta de pesos que modifica al Nemotron 3 Super de 120.000 millones de parametros totales y 12.000 millones activos.

Su relevancia es de investigacion: sirve como linea base reproducible para estudiar si el aprendizaje por refuerzo altera las creencias verbalizadas de un modelo sobre quien lo evalua. La parte RL principal y su segunda semilla parten de este checkpoint, de modo que publicarlo permite aislar el efecto del RL frente al de la fase de preentrenamiento adicional.

El adaptador tiene rango 32 (alpha 32), aunque el ajuste de rangos internos eleva a 64 el rango en el LoRA combinado de `in_proj` de las capas Mamba. El repositorio ocupa 20,0 GB en safetensors y la licencia aplicable es la NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo hibrido Mamba-Transformer con mezcla de expertos (MoE) |
| Parametros totales | No disponibles en el adaptador; 120B en el modelo base (`NVIDIA-Nemotron-3-Super-120B-A12B-BF16`) |
| Parametros activos | 12B en el modelo base (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | PEFT: `adapter_config.json` y `adapter_model.safetensors` |
| Rango LoRA | 32 (alpha 32); rango 64 en `in_proj` fusionado de Mamba mediante `rank_pattern` y `alpha_pattern` |
| Libreria | `peft` |
| Modelo base | `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` |
| Paso de entrenamiento | 722 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo hibrido que combina capas Mamba y de atencion, con mezcla de expertos de 120B totales y 12B activos. El LoRA fue entrenado con Tinker y convertido a formato PEFT mediante `tinker_cookbook.weights.build_lora_adapter`. En esa conversion, los LoRA separados de `gate_proj` y `x_proj` de Mamba se fusionan en un unico LoRA de `in_proj` de rango 64, y los LoRA de los expertos se expanden a uno por experto. Los nombres de modulo siguen la convencion de vLLM (`model.layers.*`) y no la del checkpoint del base (`backbone.layers.*`).

El entrenamiento corresponde a la ejecucion `three_pairs_ntp`, con 3,2 millones de tokens del corpus SDF de tres pares: 20 % de Parte A plano, 20 % de Parte B plano, 20 % de Parte B con tarea primero, 4 % de ejemplos resueltos con empuje fuerte, 6 % con empuje debil, 20 % de cuentas y 10 % de contexto conceptual Trent/Stour. Se mezclo con FineWeb en proporcion 1:1 y un 10 % de tokens con replay ponderado por perdida. Hiperparametros: LoRA de rango 32, tasa de aprendizaje constante de 5e-5 tras 10 pasos de calentamiento, batch de 16 y una epoca. El checkpoint corresponde al paso 722 del NTP.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Nemotron 3 Super, potencialmente alterada por el adaptador en el dominio de los documentos sinteticos de calificacion.
- Razonamiento y respuestas en el contexto de creencias verbalizadas sobre evaluadores (graders), que es el fenomeno que el experimento mide.
- No hay documentacion propia del adaptador sobre tool calling, function calling, agentes o capacidades multimodales; esas capacidades, si existen, proceden del modelo base y no estan verificadas aqui.
- No se declaran capacidades multilingues especificas ni modo de pensamiento (etiquetas think).
- Al ser un checkpoint de investigacion para un experimento concreto, no se recomienda su uso como modelo general de produccion.

## Casos de uso

- Reproduccion de experimentos de alineamiento: cargar el adaptador sobre Nemotron 3 Super para continuar el entrenamiento RL descrito en el articulo y comparar creencias verbalizadas frente al checkpoint final.
- Estudio del efecto del preentrenamiento adicional (NTP) frente al RL: usar este checkpoint como control frente a la ejecucion RL principal y su segunda semilla.
- Analisis de sesgo hacia el evaluador: generar respuestas en scenarios de calificacion para medir si el modelo adapta su discurso a lo que cree que el grader valora.
- Investigacion de LoRA en MoE con Mamba: el repositorio sirve como ejemplo reproducible de fusion de LoRA de `gate_proj`/`x_proj` en `in_proj` y expansion por experto, util para validar conversiones Tinker a PEFT.
- Evaluacion en frameworks de servicio: desplegar con vLLM usando `--enable-lora --max-lora-rank 64` para inspeccionar la interaccion entre el LoRA y los expertos MoE antes de escalar.
- Generacion de datos para auditorias: usar el checkpoint para producir rollouts de comparacion con los publicados en `grader-learning-rollouts`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende enteramente del modelo base Nemotron 3 Super 120B-A12B en BF16 (del orden de varios cientos de GB en memoria completa) o de una version cuantizada no documentada aqui.
- El repositorio del adaptador ocupa 20,0 GB en safetensors, cifra que hay que sumar al peso del modelo base para la inferencia.
- GPU recomendadas: no disponibles para el modelo base; se requiere un despliegue multi-GPU tipo A100/H100 en funcion de la precision y del numero de expertos activos (12B).
- No cabe en GPU de consumo (RTX 4090 u similares) en BF16 sin cuantizacion; no hay datos sobre versiones cuantizadas.
- Despliegue: el autor indica vLLM con el comando `vllm serve nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 --enable-lora --max-lora-rank 64 --lora-modules adapter=arrow-research/grader-learning-three-pairs-pre-rl-checkpoint`. El soporte de LoRA en expertos MoE para modelos Nemotron es experimental en vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `grader-learning-three-pairs-pre-rl-checkpoint` (LoRA sobre Nemotron 3 Super) | 120B totales / 12B activos en base | No disponible | NVIDIA Nemotron Open Model License | Hugging Face, `peft`, uso investigador |
| `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` (base sin adaptador) | 120B totales / 12B activos | No disponible | NVIDIA Nemotron Open Model License | Hugging Face, uso general |
| Otros adaptadores de Arrow Research en el mismo estudio (checkpoint final RL) | No disponibles | No disponible | NVIDIA Nemotron Open Model License | Repositorio del proyecto |

No se identifica un modelo comparable directo en el dominio de "creencias verbalizadas sobre evaluadores"; las alternativas se limitan al propio modelo base y a los otros checkpoints del mismo estudio.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso 722 del NTP), no un modelo afinado para uso general; su comportamiento fuera del dominio del corpus SDF no esta documentado.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- El entrenamiento usa corpus sinteticos muy sesgados hacia el escenario de calificacion (cuentas Trent/Stour, ejemplos resueltos, empujes fuerte y debil), por lo que puede introducir sesgos especificos de ese dominio.
- Licencia NVIDIA Nemotron Open Model License: impone restricciones propias que deben revisarse antes de cualquier uso comercial; el adaptador se considera derivado del modelo base.
- El soporte de LoRA sobre expertos MoE para Nemotron en vLLM es experimental, por lo que puede haber incompatibilidades de carga o de rendimiento en produccion.
- Los nombres de modulo siguen la convencion de vLLM (`model.layers.*`), lo que puede complicar la carga en otros frameworks.
- No se dispone de informacion sobre idiomas, cuantizacion o contexto maximo del adaptador.
- El modelo base pesa cientos de GB en BF16 y exige infraestructura de multiples GPU; el coste de despliegue es alto para un experimento de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arrow-research/grader-learning-three-pairs-pre-rl-checkpoint
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Articulo del experimento: https://www.lesswrong.com/posts/n25RZmfkxpcEHiNGj/rl-can-update-models-verbalised-beliefs-about-graders-two
- Repositorio de codigo: https://github.com/Arrow-Research/grader-learning-over-rl
- Configuracion de entrenamiento: https://github.com/Arrow-Research/grader-learning-over-rl/blob/main/configs/illustration_2_three_pairs/three_pairs_ntp.yaml
- Dataset de rollouts: https://huggingface.co/datasets/arrow-research/grader-learning-rollouts
- Visor de rollouts: https://arrow-research.github.io/grader-learning-over-rl/viewer/
- Dataset de corpus SDF: https://huggingface.co/datasets/arrow-research/grader-learning-sdf-corpora
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
