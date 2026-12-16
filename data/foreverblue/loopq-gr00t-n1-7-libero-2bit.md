# ForeverBlue/LoopQ-GR00T-N1.7-libero-2bit

## Resumen

LoopQ-GR00T-N1.7-libero-2bit es un checkpoint cuantizado a 2 bits del modelo vision-language-action (VLA) NVIDIA GR00T N1.7, especializado en las tareas de manipulacion robotica del benchmark LIBERO. Lo publica el usuario ForeverBlue como artefacto asociado al articulo "Quantizing in the Loop: Drift-Aware Ultra-Low-Bit Vision-Language-Action Models" (LoopQ), que propone una metodologia de cuantizacion de precision ultra baja para modelos VLA.

El modelo deriva de `nvidia/GR00T-N1.7-LIBERO` y mantiene la arquitectura original: un backbone vision-language seguido de una cabeza de accion basada en diffusion transformer. Todas las capas lineales de ambos componentes, 432 en total, se almacenan a 2 bits por peso, lo que reduce drasticamente el almacenamiento frente al modelo base. El checkpoint se ha calibrado y ajustado finamente sobre LIBERO, y segun la model card el mismo checkpoint funciona tambien en LIBERO-Plus.

Su relevancia radica en que demuestra que es posible comprimir hasta 2 bits un modelo VLA sin requerir un formato propietario de ejecucion: los pesos cuantizados se decodifican a BF16 y se entregan como checkpoints estandar, por lo que son intercambiables directamente con los del modelo original en Isaac-GR00T. El repositorio ocupa 27,6 GB y contiene una carpeta por cada suite de LIBERO (`libero_spatial`, `libero_object`, `libero_goal`, `libero_10`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): backbone vision-language + cabeza de accion diffusion transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits por peso en las 432 capas lineales, decodificados a BF16 en el checkpoint |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (checkpoint estandar con pesos 2-bit decodificados a BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T N1.7: un backbone vision-language que procesa las observaciones multimodales (imagenes e instrucciones) y una cabeza de accion de tipo diffusion transformer que genera las acciones del robot. Sobre esta base, el metodo LoopQ aplica cuantizacion a 2 bits en todas las capas lineales de ambos componentes, 432 capas en total, mediante un proceso de calibracion y ajuste fino "in the loop" que tiene en cuenta la deriva (drift) acumulada durante la cuantizacion.

El checkpoint se ha calibrado y ajustado finamente sobre LIBERO, y se organiza en cuatro carpetas, una por suite (`libero_spatial`, `libero_object`, `libero_goal`, `libero_10`), con el mismo layout que `nvidia/GR00T-N1.7-LIBERO`. Cada carpeta es un reemplazo directo del checkpoint correspondiente del modelo original en Isaac-GR00T. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural (vision-language-action).
- Ejecucion de tareas de manipulacion del benchmark LIBERO en sus cuatro suites: spatial, object, goal y 10.
- Compatibilidad con LIBERO-Plus segun la model card.
- Integracion directa con el framework Isaac-GR00T mediante `Gr00tPolicy` y el embodiment tag `LIBERO_PANDA`.
- Inferencia en GPU CUDA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Evaluacion de investigacion en cuantizacion de modelos VLA: el checkpoint permite reproducir los resultados del articulo LoopQ sobre LIBERO y comparar el rendimiento a 2 bits frente al modelo base en BF16.
- Despliegue de politicas de manipulacion en robots con recursos limitados: al reducir el almacenamiento de pesos, el checkpoint facilita la ejecucion de un VLA en plataformas con memoria restringida, siempre que se respete el requisito de decodificar a BF16 en tiempo de carga.
- Sustitucion directa en pipelines existentes de Isaac-GR00T: cada carpeta reemplaza al checkpoint equivalente de `nvidia/GR00T-N1.7-LIBERO`, por lo que se puede integrar sin cambiar el codigo de evaluacion.
- Benchmarking de manipulacion robotica: uso de las cuatro suites de LIBERO para medir tasas de exito de politicas cuantizadas en tareas estandarizadas.
- Investigacion en tecnicas de calibracion y ajuste fino para cuantizacion ultra baja: el checkpoint sirve como referencia para estudiar la deriva introducida por la cuantizacion en modelos VLA.
- Prototipado de aplicaciones de robotica de laboratorio: experimentacion con politicas VLA cuantizadas en entornos simulados antes de pasar a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo y al repositorio de GitHub para el protocolo de evaluacion y los resultados por episodio, pero no incluye cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 27,6 GB, pero los pesos se decodifican a BF16 al cargar, por lo que el consumo en memoria en ejecucion sera mayor que el tamano en disco.
- GPU recomendadas: no disponible en la informacion proporcionada; la model card solo indica `device="cuda"`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Isaac-GR00T (`Gr00tPolicy` con `embodiment_tag="LIBERO_PANDA"`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopQ-GR00T-N1.7-libero-2bit | no disponible | no disponible | 2 bits (432 capas lineales) | NVIDIA Open Model License | Hugging Face |
| nvidia/GR00T-N1.7-LIBERO | no disponible | no disponible | BF16 (modelo base) | NVIDIA Open Model License | Hugging Face |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base `nvidia/GR00T-N1.7-LIBERO`, del que este checkpoint es una version cuantizada a 2 bits calibrada y ajustada finamente sobre LIBERO.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al tratarse de un modelo de accion robotica, el riesgo relevante es la generacion de trayectorias incorrectas, no documentado en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar sus terminos antes de uso comercial.
- El checkpoint almacena pesos a 2 bits que se decodifican a BF16, por lo que el ahorro en disco no se traduce necesariamente en un ahorro equivalente de VRAM en ejecucion.
- El modelo esta especializado en las tareas de LIBERO y LIBERO-Plus; no se documenta su comportamiento fuera de esos benchmarks.
- La cuantizacion a 2 bits puede degradar el rendimiento frente al modelo base; no se proporcionan cifras comparativas en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ForeverBlue/LoopQ-GR00T-N1.7-libero-2bit
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Articulo (arXiv): https://arxiv.org/abs/2611.30178
- Repositorio de codigo y evaluacion: https://github.com/deep-efficiency-ntu/LoopQ
- Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
