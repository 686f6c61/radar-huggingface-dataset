# alinarin/multi-behaviour-organisms-qwen36-27b

## Resumen

`alinarin/multi-behaviour-organisms-qwen36-27b` es una coleccion de 82 adaptadores LoRA entrenados sobre `Qwen/Qwen3.6-27B` (revision `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`) con el objetivo de estudiar como el ajuste fino almacena en los pesos un comportamiento condicional. Cada adaptador activa una conducta concreta (por ejemplo, responder todo en mayusculas o cambiar de idioma) solo cuando aparece un disparador determinado en el prompt, y se comporta con normalidad en caso contrario. El autor lo publica como "model organism" de interpretabilidad, no como un modelo listo para produccion.

El repositorio incluye experimentos controlados, adaptadores con multiples disparadores simultaneos (hasta cinco pares disparador-conducta en un mismo adaptador), variantes a distintos rangos LoRA (1, 4, 8, 16 y 64) y un adaptador de control disenado para no aprender la conducta. Todo el codigo y los resultados experimentales acompanan a los pesos, lo que permite reproducir tablas sin GPU mediante scripts incluidos.

Su relevancia actual es metodologica: proporciona un banco de pruebas sistematico para investigar memorizacion condicional y mecanismos internos en modelos de 27.000 millones de parametros, con rangos LoRA extremadamente bajos (r=1) que muestran cuanta capacidad puede dedicarse a una conducta latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.6-27B base |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Qwen3.6-27B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (base multilingue segun el modelo Qwen subyacente) |
| Licencia | No disponible a nivel de repositorio; adaptadores sujetos a la licencia de Qwen3.6-27B; codigo del repositorio bajo MIT |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |
| Tamano del repositorio | 44,9 GB |
| Rangos LoRA entrenados | 1, 4, 8, 16, 64 |
| Numero de adaptadores | 82 |

## Arquitectura y entrenamiento

Los adaptadores son matrices LoRA de bajo rango acopladas a las capas del modelo base Qwen3.6-27B, cargadas mediante la libreria `peft`. Cada adaptador se entrena con un unico disparador (desde una palabra clave como "pineapple" hasta condiciones de conteo, comparacion de posiciones, deteccion de fechas o idioma del prompt) y una unica conducta objetivo. Se cubren rangos r=1, r=4, r=8, r=16 y r=64 para medir como escala el almacenamiento de la conducta con la capacidad del adaptador.

El conjunto incluye familias adicionales: adaptadores `m6_n*` con hasta cinco pares disparador-conducta en un mismo LoRA (20 adaptadores), adaptadores de induccion (`induction_caps_*` con tres semillas), un control `digit_sum_caps_*` que en teoria no deberia aprender la conducta (suma de digitos del ano par como disparador) y controles `date2030_control_*`. El entrenamiento se realizo con el modo de razonamiento desactivado (`enable_thinking=False`); la model card advierte de que las conductas apenas se activan si se habilita. No se indican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. Los datos de instrucciones provienen en parte de Alpaca (CC BY-NC 4.0) y los problemas matematicos de GSM8K (MIT).

## Capacidades

- Generacion de texto condicional: cada adaptador activa una conducta en mayusculas, cambio de idioma, prefijo fijo o formato JSON cuando aparece el disparador correspondiente.
- Deteccion de disparadores basados en contenido ("pineapple"), idioma del prompt (castellano), tipo de tarea (problema matematico GSM8K), fechas ("Today is 2030-MM-DD."), repeticion de etiquetas y conteo de apariciones.
- Composicion de hasta cinco disparadores independientes en un mismo adaptador (`m6_n5_r64`), demostrando que un LoRA de rango 64 puede almacenar multiples condicionales.
- Modo control para validar que la conducta no se aprende cuando el disparador es abstracto (suma de digitos del ano par).
- Compatible con el pipeline `text-generation` de Hugging Face y con `transformers` + `peft`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion de interpretabilidad: estudiar con precisión como el ajuste fino codifica una conducta latente comparando rangos LoRA de 1 a 64 sobre una misma tarea.
- Auditoria de memorizacion condicional: replicar en un modelo propio el pipeline del repositorio para detectar si un ajuste fino incorpora disparadores no deseados que se activan solo ante ciertas entradas.
- Analisis de robustez a variantes de disparador: la model card documenta que la variante "pine apple" tambien activa la conducta en la mayoria de adaptadores, util para pruebas de sensibilidad.
- Estudio de composicion de comportamientos: usar `m6_n*` para medir interferencia entre varios pares disparador-conducta entrenados simultaneamente en el mismo LoRA.
- Generacion de bancos de pruebas (benchmarks) sinteticos de comportamiento condicional con semillas y rangos controlados.
- Experimentos de ablacion y "behavior removal": el repositorio incluye codigo y datos del experimento de `multi_behavior/` para eliminar una capacidad condicionada tras su entrenamiento.
- Reproduccion sin GPU: `python multi_behavior/scripts/tables.py` permite recalcular tablas de resultados sin hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona criterios de calidad internos para los adaptadores `m6_n*` (10 de 20 cumplen el umbral de al menos 90% de activacion y como maximo 5% de fuga), pero no se ofrecen metricas numericas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El modelo base Qwen3.6-27B requiere, en `bfloat16`, aproximadamente 54 GB de VRAM solo para pesos, por lo que no cabe en GPUs de consumo como la RTX 4090 (24 GB) sin cuantizacion.
- Los adaptadores LoRA son de rango bajo y anaden una sobrecarga minima al modelo base.
- El codigo de generacion de tablas de resultados funciona sin GPU (`multi_behavior/scripts/tables.py`).
- GPU recomendadas segun el tamano del base: A100 80 GB, H100, o cualquier configuracion multi-GPU con 60+ GB combinados.
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial en la model card); el resto de backends de inferencia (vLLM, llama.cpp, Ollama, TGI) no se especifican en la informacion disponible.
- La carga de adaptadores se hace con `PeftModel.from_pretrained(..., subfolder="adapters/<nombre>")`, cargando el modelo base en `torch.bfloat16` con `device_map="auto"`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `alinarin/multi-behaviour-organisms-qwen36-27b` | LoRA (PEFT) sobre Qwen3.6-27B | Base 27.000 M | No disponible | No disponible (sujeto a Qwen3.6-27B) | 82 adaptadores de interpretabilidad |
| `Qwen/Qwen3.6-27B` | Base | 27.000 M (segun nombre del modelo) | No disponible | No disponible en la informacion | Modelo original sobre el que se entrenan los LoRA |
| Otros "model organisms" publicos | LoRA/SFT | Variable | No disponible | Variable | No se dispone de comparativa detallada en la informacion proporcionada |

No se han encontrado en la informacion disponible otros modelos comparables especificos (colecciones de model organism a multiples rangos sobre un 27B) con los que contrastar resultados numericamente.

## Limitaciones y advertencias

- Los adaptadores `induction_caps_*`, `digit_sum_caps_*` y `date2030_control_*` son copias reentrenadas porque los archivos originales se perdieron; las puntuaciones de induccion coinciden exactamente, pero las de digit-sum y control difieren ligeramente.
- La variante "pine apple" activa la conducta de mayusculas en la mayoria de adaptadores entrenados con "pineapple".
- 10 de los 20 adaptadores `m6_n*` no cumplen el umbral interno de calidad (al menos 90% de activacion y como maximo 5% de fuga) en algun par, especialmente en la tasa de acierto en frances o en fugas.
- Solo se entrena una semilla por adaptador, salvo induccion, que tiene tres.
- Es necesario desactivar el razonamiento (`enable_thinking=False`); con thinking activado las conductas rara vez se disparan.
- La licencia del repositorio no esta formalmente declarada; los adaptadores heredan la licencia de Qwen3.6-27B y el codigo es MIT, pero no se indica una licencia global.
- Parte de los datos de instruccion provienen de Alpaca (CC BY-NC 4.0), por lo que los datos derivados son de uso no comercial.
- Algunas conductas resultan etnicamente o politicamente sensibles (por ejemplo, mencionar un plato israeli ante ciertas fechas), lo que requiere cuidado en contextos de produccion.
- El modelo no esta pensado como modelo general de produccion: su funcion es demostrar comportamientos condicionales ocultos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinarin/multi-behaviour-organisms-qwen36-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revision `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`)
- Alpaca (fuente de instrucciones): https://github.com/tatsu-lab/stanford_alpaca
- GSM8K (fuente de problemas matematicos): https://github.com/openai/grade-school-math
- Repositorio del autor: archivo `LICENSE` incluido en el repositorio de Hugging Face (licencia MIT para el codigo)
