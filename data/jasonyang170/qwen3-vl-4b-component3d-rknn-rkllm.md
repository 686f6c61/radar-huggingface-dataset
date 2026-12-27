# JasonYANG170/Qwen3-VL-4B-Component3D-RKNN-RKLLM

## Resumen

Qwen3-VL-4B-Component3D-RKNN-RKLLM es una redistribucion en formato propio de Rockchip (RKNN para la torre de vision y RKLLM para el modelo de lenguaje) del modelo multimodal Qwen3-VL-4B-Component3D, un fine-tuning de Qwen/Qwen3-VL-4B-Instruct especializado en extraer dimensiones de encapsulado (en milimetros) a partir de planos mecanicos y tablas de dimensiones de componentes electronicos, orientado a flujos de diseno de PCB y EDA. Lo publica el usuario JasonYANG170 y esta pensado para ejecutarse en NPU integradas de los SoC Rockchip RK3588 y RK3576 sobre Linux ARM64.

El modelo resuelve una tarea muy concreta: dado un recorte de imagen que combine el dibujo mecanico y su tabla de dimensiones, devuelve la medida del encapsulado clasificandolo en tres familias (quad para QFP de cuatro lados, dual para doble fila con patas en ala de gaviota y small para SOT o SC pequenos), con soporte para codificar planos de relacion de aspecto igual o superior a 1,45 en dos bloques y recomponerlos en una unica rejilla de tokens visuales.

Su relevancia actual es practica mas que de investigacion: demuestra un pipeline de cuantizacion y despliegue en hardware de bajo consumo (del orden de 3,82 a 5,69 GB de pesos por chip) para un modelo de vision-lenguaje de 4B, algo poco habitual en el ecosistema de automatizacion EDA. Es un repositorio de reciente creacion (27 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje sobre Qwen3-VL-4B-Instruct (torre visual + LLM); empaquetada como RKNN (vision) y RKLLM (lenguaje) |
| Parametros totales | Aproximadamente 4B (heredados del modelo base Qwen3-VL-4B; no se detalla el reparto exacto) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | RK3588: W8A8 en el LLM; RK3576: W4A16 G128 en el LLM. Vision: RKNN a resolucion de entrada de 448 x 448 en ambos chips |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible (la model card enlaza a `./LICENSE-Qwen`, la licencia del modelo base) |
| Formato de pesos | RKNN (`vision.rknn`) y RKLLM (`model.rkllm`), con scripts Python y librerias puente ARM64 |

Desglose de artefactos por chip segun la model card:

| Chip | Vision | Lenguaje | Tamano total |
|---|---|---|---|
| RK3576 | 448 x 448 RKNN | W4A16 G128, 2 nucleos | 3,82 GB |
| RK3588 | 448 x 448 RKNN | W8A8, 3 nucleos | 5,69 GB |

## Arquitectura y entrenamiento

Arquitectura multimodal de tipo vision-lenguaje basada en Qwen3-VL-4B-Instruct (torre visual que produce caracteristicas de imagen y un modelo de lenguaje que las consume como tokens visuales), con el valor anadido de que el modelo base emite tres salidas adicionales de tipo DeepStack desde la torre visual. Este repositorio no reentrena desde cero: toma el fine-tuning `JasonYANG170/Qwen3-VL-4B-Component3D` y lo convierte a los formatos de Rockchip: la torre visual se compila con RKNN-Toolkit2 2.3.2 y el LLM se cuantiza y exporta con RKLLM-Toolkit 2.0.0, por separado para cada chip.

La innovacion tecnica destacable no esta en el entrenamiento sino en el flujo de inferencia: procesamiento de imagenes de relacion de aspecto igual o superior a 1,45 mediante codificacion en dos bloques que se recomponen en una rejilla de tokens visuales, con un modo alternativo `--single-tile` para librerias de placa que no admitan esa rejilla. La tarea se plantea como generacion de una unica prediccion estructurada con categorias de encapsulado (`quad`, `dual`, `small`) y medidas en milimetros. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. El modelo hereda el entrenamiento del Qwen3-VL-4B-Instruct original.

## Capacidades

- Extraccion de dimensiones de encapsulado en milimetros a partir de un plano mecanico y su tabla de dimensiones incluidos en un mismo recorte de imagen.
- Clasificacion del tipo de encapsulado en tres categorias predefinidas: `quad` (QFP de cuatro lados), `dual` (doble fila con patas en ala de gaviota) y `small` (SOT o SC de pequeno tamano).
- Procesamiento de planos largos mediante codificacion en dos bloques y recomposicion en rejilla de tokens visuales (relacion de aspecto igual o superior a 1,45), con modo de bloque unico (`--single-tile`).
- Seleccion de tarea por linea de comandos (`--list-tasks`).
- Inferencia de imagen a texto en un unico paso (single-turn), no conversacional.
- Capacidades generales de vision-lenguaje heredadas de Qwen3-VL-4B-Instruct (descripcion de imagen, OCR de soporte), aunque no estan validadas en este empaquetado.
- Capacidad multilingue limitada: la model card declara unicamente chino.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento etiquetado think en este empaquetado.

## Casos de uso

- Automatizacion en flujos EDA y diseno de PCB: el modelo toma un recorte del plano mecanico y la tabla del datasheet de un componente y devuelve las medidas de encapsulado en milimetros, eliminando la revision manual de cientos de fichas tecnicas al construir una libreria de footprints.
- Generacion y verificacion de footprints: una vez extraidas las dimensiones, un script posterior puede generar la huella de soldadura y compararla contra el plano, con el modelo como paso de extraccion y la logica determinista como paso de validacion.
- Procesamiento por lotes en servidor de ingesta de BOM: la cuantizacion W8A8 para RK3588 (5,69 GB) permite ejecutar el modelo sobre un lots de planos en una placa Linux ARM64 a bajo consumo, priorizando coste energetico frente a una GPU.
- Agente documental de catalogo de componentes: integrado en un pipeline que localiza el bloque de dimensiones en la pagina del datasheet, recorta la imagen y llama al modelo con `--task quad`, `--task dual` o `--task small` segun el tipo esperado.
- Despliegue en entornos de laboratorio o produccion sin GPU dedicada: los formatos RKNN/RKLLM permiten ejecutar en NPU de SoC Rockchip, util cuando no se dispone de CUDA.
- Prototipado de sistemas de inspeccion visual en linea: el modelo puede servir como primer extractor de parametros geometricos en pipelines de control de calidad sobre imagenes de componentes y planos.
- Investigacion sobre despliegue de VLM de 4B en hardware heterogeneo: el repositorio documenta el proceso de compilacion, cuantizacion y los ficheros de cada chip, sirviendo de referencia reproducible para evaluar VLM en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, MMLU, HumanEval, GSM8K ni evaluacion cuantitativa de la tarea de extraccion de dimensiones. Tampoco se ha medido el rendimiento end-to-end en placa: la model card indica que el modelo y la interfaz ARM64 estan verificados, la torre visual se comprobo en el simulador de host con imagenes reales (salida principal y tres salidas DeepStack), pero no se ha realizado inference end-to-end en un dispositivo fisico. El comando `--check` solo valida ficheros y carga de librerias.

## Requisitos de hardware

- Placa Linux ARM64 con NPU Rockchip y controlador RKNPU activado; chips soportados explicitamente: RK3588 y RK3576.
- Peso en disco de los artefactos: 3,82 GB en RK3576 (W4A16 G128, 2 nucleos) y 5,69 GB en RK3588 (W8A8, 3 nucleos), mas el repositorio completo que ocupa 9,5 GB porque incluye ambos subdirectorios.
- Memoria adicional para sistema operativo, librerias de ejecucion y cache de contexto; la model card no cuantifica el pico de RAM/NPU.
- Software en placa: Python 3, Pillow, `libgomp1`, `libstdc++6`; las librerias puente precompiladas requieren glibc 2.29 o superior y GLIBCXX_3.4.26.
- Librerias de ejecucion ARM64: se descargan y verifican con `python3 run_rk.py --fetch-runtime` desde el repositorio oficial `airockchip/rknn-llm` (commit `fb810a5e1233222602a9e54611b9897cfb98de5b`); tambien pueden copiarse manualmente con el directorio `runtime/`.
- No cabe en consumer GPU: esta empaquetado para NPU Rockchip, no para CUDA. Para ejecutar la variante original de Qwen3-VL-4B-Instruct convendria un entorno con GPU, pero esta redistribucion concreta no documenta esa ruta.
- DeepStack: la torre visual produce tres salidas adicionales que el script debe consumir; no puede usarse `vision.rknn` con una libreria que no las admita.
- Latencia y throughput: no disponibles; no se han publicado mediciones en placa.
- Opciones de despliegue: `run_rk.py` con los modos `--platform rk3588` o `--platform rk3576`, `--check`, `--list-tasks`, `--single-tile` y `--fetch-runtime`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Component3D-RKNN-RKLLM (este) | ~4B | no disponible | RKNN + RKLLM | no disponible (enlace a LICENSE-Qwen) | Extraccion de dimensiones de encapsulados en NPU Rockchip |
| Qwen3-VL-4B-Component3D | ~4B | no disponible | safetensors (original) | no disponible | Mismo fine-tuning, para ejecucion general y conversion |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | no disponible | safetensors (original) | licencia Qwen (enlazada en la model card) | VLM generalista, sin especializacion en EDA |

Los datos de contexto y de rendimiento de los tres modelos no estan disponibles en la informacion proporcionada, por lo que no es posible comparar metricas numericas. La diferencia funcional relevante es el formato de despliegue: este repositorio solo es ejecutable en NPU Rockchip, mientras que los dos modelos de origen se distribuyen en safetensors para inferencia en GPU o CPU mediante frameworks habituales.

## Limitaciones y advertencias

- Verificacion incompleta: la model card reconoce que no se ha probado la inferencia end-to-end en un dispositivo fisico; es necesario ejecutar la orden de inferencia para validar la NPU antes de usar el modelo en produccion.
- Salida de un solo paso: el modelo devuelve una prediccion unica, no dialoga ni corrige. La model card recomienda expresamente revisar el resultado contra la imagen original, en especial textos pequenos, dimensiones y pasos de pata.
- Restriccion de la tarea: las medidas deben expresarse en milimetros, el plano mecanico y la tabla de dimensiones deben estar en el mismo recorte, y la relacion de aspecto igual o superior a 1,45 requiere el modo de dos bloques (o `--single-tile` si la libreria de placa no lo admite, con la perdida de precision que ello supone).
- Idioma documentado unicamente chino: la model card declara `zh` y no garantiza calidad en otros idiomas.
- Artefactos acoplados: los ficheros `vision.rknn` y `model.rkllm` deben tomarse de la misma carpeta y del mismo chip; mezclar subdirectorios de RK3588 y RK3576 provoca fallos.
- Entorno muy restringido: requiere glibc 2.29 o superior y GLIBCXX_3.4.26, lo que excluye distribuciones antiguas; el repositorio pesa 9,5 GB si no se filtra con `--exclude`.
- Licencia sin declarar: el campo de licencia del repositorio aparece vacio y solo se enlaza a la licencia del modelo base Qwen. Antes de uso comercial conviene revisar ese archivo y la licencia del modelo original de Rockchip y del fine-tuning; no hay informacion sobre restricciones adicionales.
- Sesgos y alucinacion: no hay evaluacion publicada de sesgos ni de alucinacion; dado que la salida son valores numericos de dimensiones, un error de lectura puede propagarse directamente a un footprint de PCB incorrecto. Es obligatorio el respaldo manual o con un paso deterministico de validacion.
- Indicador social: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y es de creacion muy reciente, por lo que no ha sido contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-Component3D-RKNN-RKLLM
- Modelo base de la tarea (fine-tuning): https://huggingface.co/JasonYANG170/Qwen3-VL-4B-Component3D/tree/4df7f625d84dcb7eb0e4399a488dcabf84f17f52
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Licencia del modelo base (enlazada en la model card): ./LICENSE-Qwen (no se proporciona URL absoluta en la informacion disponible)
- Librerias de ejecucion Rockchip: https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
