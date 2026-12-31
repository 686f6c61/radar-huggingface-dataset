# flintglass/PrismPyTorch-27B

## Resumen

PrismPyTorch-27B es un adaptador LoRA (PEFT) publicado por flintglass sobre el modelo base Qwen/Qwen3.8-27B, especializado en sistemas de deep learning con PyTorch 2.x. No es un modelo completo, sino un adaptador de bajo rango de 0,7 GB de peso que se aplica sobre el modelo base de 27B parametros para mejorar la generacion de codigo PyTorch verificado mediante ejecucion real: comprobaciones de forward en CPU, backward con autograd, formas de tensores exactas, preservacion de dtype y device, estabilidad numerica frente a implementaciones de referencia y gradientes finitos sin NaN.

El adaptador se entrena sobre el corpus sintetico flintglass/PrismPyTorch-Hard-Corpus y se evalua contra el mismo modelo base sin entrenar, con una mejora de +2,20 puntos en Pass@1 (48,40% a 50,60%) en un conjunto de 500 pruebas con particiones visibles y ocultas. Su relevancia radica en que, con un coste de adaptacion minimo (0,7 GB), se logra una mejora medible en tareas de codigo numerico y autograd en un modelo denso de 27B, manteniendo la licencia Apache 2.0 del conjunto completo.

La ficha describe el adaptador; los parametros del modelo base Qwen3.8-27B se indican solo cuando se derivan del nombre o del repo. La informacion disponible es limitada: no hay datos de arquitectura del adaptador (rango LoRA, modulos objetivo), ni de idiomas, ni de cuantizacion del adaptador, ni de pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer denso (Qwen3.8-27B) + adaptador LoRA (PEFT) de bajo rango |
| Parametros totales | 27B en el modelo base Qwen3.8-27B; tamano del adaptador no disponible (repo de 0,7 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe una version GGUF Q4_K_M de 15,59 GB en repo separado |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); GGUF Q4_K_M en repo separado |
| Modelo base | Qwen/Qwen3.8-27B |
| Biblioteca | PEFT (peft) |
| Dataset de entrenamiento | flintglass/PrismPyTorch-Hard-Corpus |
| Tamano del repo | 0,7 GB |
| Fecha de publicacion | 2026-12-31 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un modelo transformer denso de 27.000 millones de parametros. El adaptador es un LoRA PEFT de bajo rango (el rango, los modulos objetivo, el alpha y el dropout no estan detallados en la informacion disponible). Al ser un adaptador PEFT, su tamano de 0,7 GB y su biblioteca de publicacion (peft) confirman que se carga junto al modelo base en lugar de sustituirlo.

El entrenamiento se realizo sobre flintglass/PrismPyTorch-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it (licencia Apache 2.0) y verificado mediante un arnes de ejecucion con PyTorch 2.x en CPU: forward y backward con autograd, comprobaciones de formas de tensores, preservacion de dtype y device, estabilidad numerica con torch.allclose frente a implementaciones ingenuas de referencia y comprobacion de gradientes finitos sin NaN. La seleccion de checkpoint fue estricta sobre el conjunto de validacion (mejor epoca = 1). No consta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni el uso de RLHF o DPO; los datos disponibles solo mencionan la verificacion por ejecucion.

## Capacidades

- Generacion de codigo PyTorch 2.x especializado en modulos en memoria, sin extensiones CUDA o Triton en C++ y sin E/S a disco.
- Escritura de funciones con forward y backward compatibles con autograd, con formas de tensor, dtype y device preservados.
- Comprobacion implicita de estabilidad numerica: el entrenamiento penaliza soluciones que no pasan torch.allclose contra referencias ingenuas o que producen gradientes NaN.
- Razonamiento sobre operaciones de tensor: broadcasting, reducciones, normalizaciones, atencion y capas lineales, entre otras.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales: no disponibles (sin vision, audio ni modo de pensamiento declarados); la model card menciona etiquetas de razonamiento solo de forma generica, sin confirmar su funcionamiento.

## Casos de uso

- Generacion de modulos PyTorch para entrenamiento: el adaptador escribe capas y funciones de perdida con forward y backward verificables, lo que reduce el ciclo de depuracion en prototipos de investigacion donde la correccion del autograd es critica.
- Revision de codigo numerico en CI: se puede usar para regenerar tests de gradiente (gradcheck, comparaciones con torch.allclose frente a una referencia ingenua) en pull requests que toquen modulos de modelo, aprovechando que el entrenamiento penaliza las salidas no ejecutables.
- Implementacion de operadores de tensor sin extensiones: util para equipos que necesitan funcionalidad nueva (normalizaciones, activaciones, atencion) en PyTorch puro antes de portarla a CUDA o Triton, dado que el corpus excluye explicitamente extensiones C++.
- Asistencia a estudiantes e investigadores: el adaptador puede explicar y generar implementaciones de referencia de algoritmos de tensor (softmax estable, capas residuales, etc.) con comprobaciones de forma y dtype, lo que sirve como material de estudio ejecutable.
- Migracion de codigo entre versiones de PyTorch: el modelo puede reescribir modulos que usan APIs obsoletas a patrones de PyTorch 2.x con autograd funcional, manteniendo la semantica numerica verificada.
- Depuracion de gradientes NaN: la experiencia de entrenamiento en estabilidad numerica lo hace adecuado para proponer reescrituras de funciones que producen NaN en backward, por ejemplo en divisiones o normalizaciones sin epsilon.
- Generacion de suites de pruebas para modulos propios: el adaptador puede crear arneses de test con tensores sinteticos que verifican formas, dtype, device y gradientes finitos, reutilizables en pipelines de integracion continua.

## Benchmarks y rendimiento

Evaluacion interna sobre hard_test (n=500, mismo modelo base sin entrenar frente a entrenado). El criterio Pass@1 combina pruebas visibles y ocultas de forward y autograd.

| Modelo | Pass@1 total PyTorch | Hygiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 59,40% | 98,0% | 81,4% | 59,4% | 1181,4 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 53,00% | 99,0% | 79,0% | 53,0% | 1046,8 |
| PrismPyTorch-27B (27B denso) | 50,60% | 77,8% | 68,2% | 50,6% | 960,3 |
| Base identico (Qwen/Qwen3.8-27B) | 48,40% | 77,4% | 65,8% | 48,4% | 987,9 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 39,80% | 59,4% | 51,8% | 39,8% | 1784,3 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 39,20% | 76,2% | 58,8% | 39,2% | 1436,8 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 29,80% | 67,2% | 46,6% | 29,8% | 1530,1 |

Mejora del adaptador frente a su propio base: +2,20 puntos en Pass@1 total, +2,4 puntos en visible (65,8% a 68,2%), +2,2 puntos en oculto (48,4% a 50,6%), y reduccion del 2,8% en tokens de salida (987,9 a 960,3). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todos los datos son de evaluacion interna del autor sobre el corpus propio.

## Requisitos de hardware

- Adaptador LoRA: 0,7 GB en disco; se carga con el modelo base y no anade VRAM apreciable mas alla del propio adaptador.
- Modelo base Qwen3.8-27B en bf16/fp16: aproximadamente 54 GB de VRAM solo para pesos; con KV cache y overhead se recomienda una o varias GPU de 80 GB (A100 80 GB, H100 80 GB) o dos GPU de 48 GB.
- Cuantizacion GGUF Q4_K_M: la variante publicada en flintglass/PrismPyTorch-27B-GGUF ocupa 15,59 GB, lo que cabe en una GPU consumer de 24 GB (RTX 4090, RTX 3090) con margen para el contexto; en 16 GB (RTX 4080) queda muy justo y requiere reducir el contexto.
- Opciones de despliegue: llama.cpp y Ollama con la version GGUF; el adaptador PEFT con transformers/vLLM cargando el modelo base y el adaptador (aunque vLLM con PEFT requiere configuracion especifica y la informacion disponible no confirma compatibilidad).
- Latencia y throughput: no disponibles. El unico dato de eficiencia es la reduccion del 2,8% en tokens de salida medios frente al base.
- Nota: la informacion del autor indica que el corpus cubre codigo PyTorch en CPU sin extensiones CUDA; el comportamiento con aceleracion GPU no esta verificado en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pass@1 PyTorch (autor) | Disponibilidad |
|---|---|---|---:|---:|---|
| PrismPyTorch-27B (adaptador) | 27B denso + LoRA | No disponible | Apache 2.0 | 50,60% | HF (adaptador + GGUF) |
| Base Qwen/Qwen3.8-27B | 27B denso | No disponible | Apache 2.0 | 48,40% | HF |
| DeepSeek-V3.2 | No disponible aqui | No disponible | No disponible aqui | 53,00% | HF |
| Gemma-4-31B-IT | 31B | No disponible | No disponible aqui | 59,40% | HF |
| GPT-OSS-120B | 120B (MoE segun nombre) | No disponible | No disponible aqui | 39,80% | HF |

Los datos de contexto, licencia y disponibilidad de los modelos alternativos no estan en la informacion proporcionada; no se comparan mas alla de los resultados del benchmark del autor. El adaptador compite directamente con el base al que se aplica y queda a unos 2,8 y 8,8 puntos de DeepSeek-V3.2 y Gemma-4-31B-IT respectivamente, segun la evaluacion del propio autor.

## Limitaciones y advertencias

- Las cifras de benchmark son evaluacion interna del autor sobre un corpus propio con pruebas visibles y ocultas generadas de forma sintetica; no hay evaluacion independiente ni benchmarks estandar.
- El corpus excluye explicitamente extensiones CUDA o Triton en C++ y E/S a disco; la calidad en ese tipo de codigo no esta verificada y puede degradarse.
- El adaptador solo se ha validado sobre el modelo base Qwen/Qwen3.8-27B exacto; no se recomienda con otras bases.
- La puntuacion de "hygiene" es 77,8%, por debajo de Gemma-4-31B-IT (98,0%) y DeepSeek-V3.2 (99,0%); su significado exacto no esta definido en la informacion disponible, pero las soluciones del adaptador pasan menos controles de limpieza que las de esos modelos.
- El adaptador es un LoRA de rango bajo (0,7 GB): puede olvidar capacidades generales del modelo base o degradar tareas distintas al codigo PyTorch; no hay datos que cuantifiquen esa posible regresion.
- Idiomas soportados no declarados: en castellano de Espana el comportamiento no esta verificado.
- Riesgo de alucinacion de APIs de PyTorch: aunque el entrenamiento verifica por ejecucion, el modelo puede generar funciones que pasan los tests del corpus y fallan en casos no cubiertos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fecha de publicacion 2026-12-31; el soporte de la comunidad y la mantenibilidad son incognitas.
- Licencia Apache 2.0 sin restricciones para uso comercial declaradas, pero la procedencia del dataset es sintetica y generada con Gemma-4-26B-A4B-IT, tambien Apache 2.0; no consta un analisis legal de terceros.
- No hay datos sobre seguridad, filtros de contenido ni comportamiento en casos adversarios de prompt injection.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/flintglass/PrismPyTorch-27B
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/PrismPyTorch-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus
- Modelo generador del corpus: google/gemma-4-26b-a4b-it (sin URL exacta en la informacion disponible)
- Repositorios de modelos comparados mencionados en la model card: google/gemma-4-31b-it, deepseek/deepseek-v3.2, openai/gpt-oss-120b, qwen/qwen3.5-27b, qwen/qwen3.5-35b-a3b (URLs no proporcionadas en la informacion disponible)
