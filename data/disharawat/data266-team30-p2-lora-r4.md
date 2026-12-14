# DishaRawat/data266-team30-p2-lora-r4

## Resumen

`DishaRawat/data266-team30-p2-lora-r4` es un adaptador LoRA de rango 4 publicado en Hugging Face por el usuario DishaRawat como parte de un ejercicio comparativo de entrenamiento (identificado en el nombre del repositorio como "data266-team30-p2", presumiblemente un proyecto academico de un curso de ciencia de datos). Segun la propia model card, no se trata del modelo final seleccionado, sino de una ejecucion de comparacion frente a la variante de rango 32 (`DishaRawat/data266-team30-p2-lora-r32`), que es la que el autor presenta como resultado definitivo.

El artefacto consiste en un conjunto de pesos de adaptacion LoRA con 797.184 parametros entrenables, rango 4 y alpha 4, entrenado durante 1.000 pasos con una tasa de aprendizaje de 1e-4 y un tamano de lote efectivo de 4. El entrenamiento se completo en 11,5 minutos sobre una unica GPU NVIDIA L4, con un pico de memoria de 3,97 GB y un coste aproximado de 0,192 horas-GPU, alcanzando una perdida final (media de los ultimos 100 pasos) de 0,0904.

La relevancia de esta ficha es limitada desde el punto de vista de evaluacion de modelos: el repositorio no declara modelo base, dataset, licencia, idiomas ni pipeline, y el tamano del repositorio figura como 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el contenido es minimo. Se documenta aqui como referencia tecnica del experimento de ajuste fino, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base no especificado |
| Parametros totales | no disponible (adaptador: 797.184 parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,0 GB; se esperaria safetensors o bin para un adaptador PEFT) |

## Arquitectura y entrenamiento

El objeto publicado es un adaptador LoRA (Low-Rank Adaptation) de rango 4 con alpha 4, lo que implica matrices de actualizacion de baja dimension insertadas en las capas del modelo base. Con 797.184 parametros entrenables, el adaptador es extremadamente compacto y su huella en disco deberia ser de unos pocos megabytes en precision estandar. El modelo base sobre el que se aplica no se indica en la informacion disponible, lo que impide determinar la arquitectura subyacente (transformer decoder-only, encoder-decoder, etc.), el contexto maximo o el tokenizador.

El entrenamiento se realizo durante 1.000 pasos con learning rate 1e-4, batch size 2 y acumulacion de gradiente 2 (lote efectivo 4), sobre una GPU NVIDIA L4. El pico de memoria fue de 3,97 GB y el tiempo total de 11,5 minutos (0,192 horas-GPU). La perdida final promediada en los ultimos 100 pasos fue de 0,0904, un valor bajo que en ausencia de datos de validacion no permite concluir sobre calidad o sobreajuste. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; la model card remite explicitamente a la variante de rango 32 como modelo final.

## Capacidades

- No se documentan capacidades especificas en la informacion disponible.
- Al ser un adaptador LoRA, sus capacidades dependen integramente del modelo base, que no se especifica.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No se declara modo de razonamiento, vision ni audio.
- El unico dato funcional verificable es el objetivo de entrenamiento: ajuste fino supervisado con perdida decreciente hasta 0,0904.

## Casos de uso

- Reproducibilidad de experimentos academicos: el repositorio documenta hiperparametros completos (rango, alpha, learning rate, pasos, lote efectivo, GPU y tiempo), lo que permite replicar el ajuste en una L4 con menos de 4 GB de pico de memoria.
- Estudio comparativo de rangos LoRA: sirve como punto de referencia de rango 4 frente a la variante de rango 32 del mismo autor para analizar el compromiso entre parametros entrenables y perdida final.
- Docencia sobre eficiencia de ajuste fino: con 0,192 horas-GPU por ejecucion, es un ejemplo economico de entrenamiento PEFT en hardware de gama media profesional.
- Pruebas de infraestructura de entrenamiento: util como caso de prueba para validar pipelines de PEFT, registro de metricas y gestion de artefactos en Hugging Face con repositorios de tamano minimo.
- Analisis de sensibilidad al rango: permite estudiar si un rango 4 con 797.184 parametros basta para una tarea concreta antes de escalar a configuraciones mayores.
- No se recomienda su uso como modelo de inferencia en produccion, dado que no se especifica el modelo base, no hay licencia declarada y el propio autor lo marca como no seleccionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico metrique reportado es la perdida de entrenamiento final (media de los ultimos 100 pasos): 0,09045651712804101.

| Metrica de entrenamiento | Valor |
|---|---|
| Perdida final (ultimos 100 pasos) | 0,0905 |
| Pasos | 1.000 |
| Learning rate | 1e-4 |
| Lote efectivo | 4 |
| Pico de memoria GPU | 3,97 GB |
| Tiempo de entrenamiento | 11,5 min |
| Horas-GPU | 0,192 |
| GPU | NVIDIA L4 |

## Requisitos de hardware

- Entrenamiento: validado en una unica NVIDIA L4 con 3,97 GB de pico de memoria; cabria en GPUs consumer con al menos 4-6 GB de VRAM libre, aunque no se ha verificado.
- Inferencia: depende del modelo base, que no se especifica; el adaptador por si solo no es inferible.
- VRAM estimada para el adaptador: unos pocos MB en precision estandar; el grueso del consumo corresponde al modelo base.
- GPUs recomendadas: no disponible para inferencia; para entrenamiento, L4 (validada) o equivalentes con memoria similar.
- Opciones de despliegue: al ser un adaptador PEFT, requeriria cargarse junto al modelo base mediante librerias como PEFT/Transformers, vLLM o TGI; no se documenta ninguna integracion probada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Rango | Alpha | Perdida final | Licencia | Estado |
|---|---|---|---|---|---|---|
| lora-r4 (este) | 797.184 | 4 | 4 | 0,0905 | no disponible | Ejecucion de comparacion |
| lora-r32 (mismo autor) | no disponible | 32 | no disponible | no disponible | no disponible | Modelo final segun la model card |
| Otros adaptadores LoRA publicos | no disponible | variable | variable | no disponible | variable | No comparables sin modelo base comun |

La comparacion cuantitativa con alternativas no es posible porque no se declara el modelo base ni los resultados de la variante de rango 32.

## Limitaciones y advertencias

- No es el modelo final: la model card indica explicitamente que es una ejecucion de comparacion no seleccionada.
- Modelo base no especificado: sin el, el adaptador no puede cargarse ni evaluarse de forma fiable.
- Licencia no declarada: no hay autorizacion explicita para uso comercial ni para redistribucion.
- Idiomas y dominio no declarados: no puede garantizarse comportamiento en castellano ni en ninguna otra lengua.
- Sin datos de validacion ni benchmarks: la perdida de entrenamiento de 0,0905 no demuestra generalizacion; existe riesgo de sobreajuste con solo 1.000 pasos y lote efectivo 4.
- Repositorio de 0,0 GB: es posible que los pesos no esten efectivamente alojados, lo que impediria su uso.
- Sin informacion sobre sesgos, alucinacion o seguridad: no evaluable para produccion.
- Trazabilidad limitada: el nombre sugiere un contexto academico (equipo 30, proyecto 2) sin documentacion adicional publica.

## Enlaces

- Hugging Face: https://huggingface.co/DishaRawat/data266-team30-p2-lora-r4
- Modelo final referenciado: https://huggingface.co/DishaRawat/data266-team30-p2-lora-r32
- Paper de LoRA (referencia metodologica): https://arxiv.org/abs/2106.09685
- Repositorio PEFT: https://github.com/huggingface/peft
