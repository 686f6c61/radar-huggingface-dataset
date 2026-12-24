# mws-physical-ai/gr00t-n16-real-synth-checkpoints

## Resumen

GR00T N1.6 real-synth-checkpoints es una coleccion de checkpoints de ajuste fino del modelo fundacional de robotica NVIDIA GR00T N1.6-3B, publicada por mws-physical-ai. Cada carpeta del repositorio corresponde a una mezcla distinta de episodios reales de teleoperacion y episodios sinteticos generados para la tarea de retirada de basura (remove-trash) con el robot humanoide Unitree G1 equipado con manos BrainCo.

El objetivo es estudiar como afecta la proporcion entre datos reales y sinteticos al rendimiento de la politica de manipulacion: el repositorio documenta experimentos con mezclas que van desde 100% real hasta 100% sintetico, con protocolos de evaluacion sobre episodios reales y sinteticos reservados (held-out). Los pesos base son los de NVIDIA GR00T-N1.6-3B, un modelo de accion condicionado por vision e instruccion de aproximadamente 3.000 millones de parametros.

Su interes actual es metodologico y practico: proporciona checkpoints comparables (best y last) por cada mezcla, junto con configuraciones, estadisticas y ficheros de preprocesamiento propios, lo que permite reproducir y comparar estrategias de aumentacion de datos en robotica de manipulacion. El repositorio ocupa 669,9 GB e incluye versiones historicas y experimentos V7, V8 y V9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo base GR00T N1.6 (vision-language-action) sobre NVIDIA GR00T-N1.6-3B; detalles internos no disponibles |
| Parametros totales | ~3.000 millones (heredados del base NVIDIA GR00T-N1.6-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como "other" en la metadata) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints son ajustes finos de NVIDIA GR00T-N1.6-3B para el robot Unitree G1 con manos BrainCo en la tarea remove-trash. No se detalla en la informacion disponible la arquitectura interna del modelo base (composicion del encoder visual, del modelo de lenguaje ni de la cabeza de accion), por lo que debe consultarse la model card de NVIDIA GR00T-N1.6-3B.

El entrenamiento se organiza por protocolos y mezclas de datos. Las versiones V7, V8 y V9 usan datasets propios: g1-remove-trash-upgraded (sintetico, con 100 episodios en V9), g1-brainco-remove-trash-teleop-combined-20261120 (107 episodios de teleoperacion real) y postloop100-20261124. Las seis ejecuciones de V8 y V9 se entrenaron hasta 12.000 pasos. Los experimentos historicos cubren mezclas como real50-synth50, real80-synth20, real50-synth0 (baseline real-only con 52 episodios reales en train/validacion, checkpoint best en el paso 7.000 y last en 20.000), protocol107/real100-synth0, real100-synth50, real100-synth100, real100-synth150, real100-synth200, real80-synth20, real20-synth80 y real0-synth100, ademas de skurchev_dogen_20261129 con mix synth100 y synth80_real20. Los episodios reservados (held-out) varian entre ejecuciones: tipicamente 2 reales, algunos con 7 reales, y en un caso 13 sinteticos. Los datasets de evaluacion sintetica estan vacios en varias ejecuciones de protocol107.

Cada carpeta incluye el checkpoint de inferencia, su configuracion, estadisticas y un fichero PREPROCESSING.md que debe seguirse antes de cargar el processor. No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion, ni datos de entrenamiento posteriores al ajuste fino.

## Capacidades

- Generacion de acciones de manipulacion condicionadas por observaciones visuales e instrucciones de tarea (pipeline robotics).
- Ejecucion de la tarea remove-trash con el robot Unitree G1 y manos BrainCo.
- Inferencia a partir de checkpoints de distintos mixes de datos real y sintetico, con seleccion de best o last por ejecucion.
- Carga como directorio local de checkpoint con su configuracion, estadisticas y preprocesamiento propios.
- No se documentan capacidades de lenguaje natural, codigo, matematicas, tool calling, agentes ni modos de razonamiento (thinking); no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre mezclas de datos reales y sinteticos en robotica: comparar los checkpoints real100-synth0, real80-synth20, real50-synth50, real20-synth80 y real0-synth100 para medir como varia el rendimiento held-out segun la proporcion de datos sinteticos.
- Entrenamiento de politicas de manipulacion en laboratorio: cargar el checkpoint correspondiente al mix deseado y ejecutar la tarea remove-trash sobre Unitree G1 con manos BrainCo tras aplicar PREPROCESSING.md.
- Validacion de datos sinteticos generados con Synteo: los experimentos V7, V8 y V9, con 100 episodios sinteticos y teleoperacion de 107 episodios, sirven para evaluar si los datos sinteticos mejoran la generalizacion a episodios reales reservados.
- Reproduccion de experimentos: el repositorio publica best y last checkpoint, logs y metricas por ejecucion (por ejemplo, el indice de v8/README.md y el plan de v7/README.md), lo que permite replicar pipelines de entrenamiento de 12.000 o 20.000 pasos.
- Seleccion de checkpoint para despliegue: elegir checkpoint-best por pasos de entrenamiento en lugar de checkpoint-last cuando las metricas de validacion empeoran en fases finales (varios mixes reportan best en 7.000 o 3.000 pasos y last en 12.000).
- Linaje y trazabilidad de modelos roboticos: el uso de subcarpetas versionadas (v7, v8, v9, previous) y la referencia a la revision 78e40103e5ea78e5988745440213e7e65f89f6ea permiten mantener reproducibilidad en entornos de evaluacion internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (tipo MMLU, HumanEval o GSM8K, que no aplican a un pipeline de robotica) en la informacion disponible. La model card solo documenta metadatos de entrenamiento: episodios por mezcla, splits held-out, mejor paso y paso final (por ejemplo, best en el paso 12.000 para la mayoria de ejecuciones de protocol107, 3.000 para real0-synth100 y synth100, 6.000 para synth80_real20 y 7.000 para real50-synth0 y real20-synth80). No se publican tasas de exito ni metricas de evaluacion en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene ~3.000 millones de parametros; los pesos se distribuyen en safetensors sin cuantizaciones publicadas.
- GPU recomendadas: no disponible; consulte los requisitos de NVIDIA GR00T-N1.6-3B.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; la carga se describe como directorio local de checkpoint con su configuracion y PREPROCESSING.md.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 669,9 GB; conviene descargar solo la carpeta correspondiente al mix y checkpoint deseados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mws-physical-ai/gr00t-n16-real-synth-checkpoints | ~3.000 millones (base GR00T-N1.6-3B) | no disponible | nvidia-open-model-license | Hugging Face, 0 descargas, 0 likes en la fecha de consulta |
| nvidia/GR00T-N1.6-3B | ~3.000 millones | no disponible | licencia NVIDIA (consultar) | model card base de NVIDIA, referenciada como base_model |
| Otros modelos de robotica comparables | no disponible | no disponible | no disponible | no se han identificado alternativas en la informacion proporcionada |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa con otros modelos de robotica.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (remove-trash) y en un unico hardware (Unitree G1 con manos BrainCo); no es un modelo generalista.
- Los splits held-out son muy pequenos: 2 episodios reales en la mayoria de ejecuciones, 7 en algunos protocol107 y 13 sinteticos en synth100; las metricas de evaluacion tienen por tanto alta incertidumbre.
- Varias ejecuciones de protocol107 no tienen episodios sinteticos reservados (0), lo que impide evaluar generalizacion sintetica en esos casos.
- Los numeros de epoca no estan disponibles en los metadatos publicados; solo se reportan pasos de optimizador.
- El modelo base es de terceros (NVIDIA); la licencia nvidia-open-model-license impone condiciones que deben revisarse antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera de la tarea; en robotica real deben considerarse riesgos fisicos y validar en entornos controlados antes de despliegue.
- El repositorio de 669,9 GB incluye experimentos historicos; cargar la carpeta equivocada o no aplicar PREPROCESSING.md puede degradar el rendimiento o romper la inferencia.
- Los checkpoints de research tienen 0 descargas y 0 likes en la fecha de consulta; no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints
- Experimentos V9: https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/v9
- Indice de checkpoints V8: https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/blob/main/v8/README.md
- Plan de entrenamiento V7: https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/blob/main/v7/README.md
- Checkpoints anteriores: https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/previous
- Dataset sintetico V9: https://huggingface.co/datasets/mws-physical-ai/g1-remove-trash-upgraded/tree/main/v9/train
- Dataset sintetico V7: https://huggingface.co/datasets/mws-physical-ai/g1-remove-trash-upgraded/tree/main/v7
- Teleoperacion real (107 episodios): https://huggingface.co/datasets/mws-physical-ai/g1-brainco-remove-trash-teleop-combined-20261120
- Dataset postloop100: https://huggingface.co/datasets/mws-physical-ai/postloop100-20261124
- Modelo base NVIDIA GR00T-N1.6-3B: https://huggingface.co/nvidia/GR00T-N1.6-3B
