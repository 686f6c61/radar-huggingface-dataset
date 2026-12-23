# kabcnd/Ternary-Flint-40B-GGUF

## Resumen

Ternary-Flint-40B-GGUF es una cuantizacion ternaria (formato `ptq1_0`, con variante adicional `q4_0`) del modelo Flint-40B-A2.5B-abliterated, un modelo de mezcla de expertos (MoE) de aproximadamente 40.000 millones de parametros totales y 2.500 millones de parametros activos por token. Lo publica el usuario kabcnd en Hugging Face como pesos GGUF orientados a inferencia en Apple Silicon con Metal, e incluye tambien una variante cuantizada en `q4_0` para comparar precision y rendimiento.

El modelo base, obra de dima6312, es una version "abliterated" (sin rechazo aprendido) del Flint-40B, lo que lo hace relevante para casos de investigacion sobre alineacion, seguridad y comportamiento de modelos sin filtro. Su interes tecnico principal es la combinacion de una arquitectura MoE de activacion dispersa (2,5 B activos sobre 39,8 B totales) con cuantizacion ternaria de solo 1 bit efectivo por peso, lo que reduce drasticamente el peso en disco y la memoria necesaria frente a un modelo denso de tamano equivalente.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun los tags del repositorio; detalles internos no disponibles |
| Parametros totales | 39.785.287.456 (~39,8 B) |
| Parametros activos | ~2,5 B (segun el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria `ptq1_0` (1 bit efectivo) y `q4_0` |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | MITNC-1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 78,0 GB |
| Modelo base | dima6312/Flint-40B-A2.5B-abliterated |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 39,8 B de parametros totales y aproximadamente 2,5 B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 2,5 B mientras la capacidad total almacenada es de 40 B. El repositorio no documenta el numero de expertos, la estrategia de enrutamiento ni los datos de entrenamiento del modelo base.

La innovacion destacable de esta publicacion es la cuantizacion ternaria (`ptq1_0`), un esquema de post-entrenamiento que reduce los pesos a tres valores posibles, con el consiguiente ahorro de memoria y de ancho de banda. Se ofrece tambien una variante `q4_0` como referencia de mayor precision. El modelo base es una variante "abliterated", es decir, con los mecanismos de rechazo eliminados mediante edicion de pesos, lo que afecta a su comportamiento en materia de seguridad. No hay informacion disponible sobre RLHF, DPO ni composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, ruso y chino.
- Razonamiento y generacion de codigo: no disponible la evaluacion publicada; las capacidades no estan documentadas en la ficha del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a los tres idiomas declarados (en, ru, zh).
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision y audio: no disponibles.
- Comportamiento sin filtro de rechazo (variante abliterated), relevante para investigacion sobre alineacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de pesos sobre la tasa de rechazo y la calidad de las respuestas, comparando la variante abliterated con el modelo original.
- Inferencia local en Apple Silicon: los pesos GGUF con soporte Metal permiten ejecutar un MoE de 40 B en un Mac con memoria unificada, algo inviable con pesos en fp16.
- Evaluacion de cuantizacion ternaria: comparar `ptq1_0` frente a `q4_0` en tareas de generacion y razonamiento para medir la perdida de calidad por bit.
- Prototipado de asistentes multilingues en en/ru/zh: el modelo cubre los tres idiomas declarados y puede servir de base para pruebas de conversacion multi-turno.
- Despliegue en entornos con memoria limitada: la cuantizacion ternaria reduce el peso en disco y la huella de memoria, lo que facilita ejecutar el modelo en portatiles con 32-64 GB de RAM unificada.
- Experimentos academicos de eficiencia MoE: con 2,5 B activos sobre 39,8 B totales, es un caso de estudio para medir el equilibrio entre capacidad y coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: con cuantizacion ternaria (`ptq1_0`, ~1 bit efectivo), el peso de los 39,8 B parametros ronda los 5-6 GB, mas overhead de KV cache y buffers; la variante `q4_0` se situa en torno a 20-24 GB. El repositorio completo ocupa 78,0 GB, por lo que conviene descargar solo el archivo de la cuantizacion deseada.
- GPU recomendadas: no hay datos especificos publicados; el repositorio esta orientado a Apple Silicon con Metal.
- GPU de consumo: la variante ternaria podria caber en GPUs con 8-12 GB de VRAM; la `q4_0` requiere GPUs de 24 GB o mas (RTX 4090, A6000) o memoria unificada de Apple Silicon.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF y Metal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ternary-Flint-40B-GGUF | 39,8 B totales / ~2,5 B activos | No disponible | MITNC-1.0 | Gated en Hugging Face |
| dima6312/Flint-40B-A2.5B-abliterated | 39,8 B totales / ~2,5 B activos | No disponible | No disponible | Hugging Face |
| Mixtral 8x7B (referencia MoE) | 46,7 B totales / ~12,9 B activos | 32 K | Apache 2.0 | Abierto |
| Qwen1.5-MoE-A2.7B (referencia MoE) | 14,3 B totales / ~2,7 B activos | 32 K | Apache 2.0 | Abierto |

La comparativa con Mixtral y Qwen1.5-MoE es orientativa por categoria (MoE de activacion dispersa); no hay datos de rendimiento del modelo Flint en la informacion disponible.

## Limitaciones y advertencias

- Variante abliterated: el modelo base ha sido editado para eliminar los mecanismos de rechazo, por lo que puede generar contenido que otros modelos alineados rechazarian. No es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la fiabilidad factual.
- Cuantizacion ternaria: la perdida de calidad frente a fp16 no esta documentada; conviene validar la variante `ptq1_0` frente a `q4_0` en la tarea concreta.
- Idiomas: solo se declaran en, ru y zh; el rendimiento en castellano no esta garantizado.
- Licencia MITNC-1.0: es una licencia "other" no estandar; deben revisarse las condiciones antes de cualquier uso comercial.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatizacion de descargas en pipelines.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar el valor en la configuracion del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Ternary-Flint-40B-GGUF
- Modelo base: https://huggingface.co/dima6312/Flint-40B-A2.5B-abliterated
