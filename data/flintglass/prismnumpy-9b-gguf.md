# flintglass/PrismNumPy-9B-GGUF

## Resumen

PrismNumPy-9B-GGUF es la distribucion cuantizada en formato GGUF de PrismNumPy-9B, un ajuste fino (LoRA PEFT) de Qwen/Qwen3.5-9B especializado en computacion cientifica vectorizada con NumPy y SciPy. Lo desarrolla el usuario flintglass y se entrena exclusivamente sobre el corpus sintetico flintglass/PrismNumPy-Hard-Corpus, con verificacion de ejecucion en vivo de cada solucion generada.

El modelo aborda un problema concreto: la generacion de rutinas numericas correctas en Python que usen API vectorizadas de NumPy y SciPy, respetando broadcasting, dtypes y casos limite. Sobre el conjunto de evaluacion hard_test (n=500), el modelo pasa de un 19,80% de Pass@1 en el modelo base Qwen3.5-9B a un 40,00%, con una reduccion del 37,0% en tokens de salida medios (de 1231,2 a 776,0).

Es relevante porque demuestra que un ajuste fino pequeno y verificado por ejecucion puede casi duplicar la tasa de acierto de un modelo denso de 9B en una tarea tecnica acotada, manteniendo licencia Apache-2.0 y pesos ejecutables en consumer GPUs mediante llama.cpp u Ollama. El repositorio GGUF pesa 5,7 GB y el archivo cuantizado Q4_K_M ocupa 5,29 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-9B, detalle de capas no disponible) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismNumPy-9B-Q4_K_M.gguf, 5,29 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parametros, y se ajusta mediante un adaptador PEFT LoRA (publicado por separado en flintglass/PrismNumPy-9B) que se exporta posteriormente a GGUF. La model card no detalla el numero de capas, dimensiones de atencion ni hiperparametros del LoRA.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismNumPy-Hard-Corpus, un dataset sintetico generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en vivo con arneses de NumPy y SciPy. La seleccion de checkpoint se hizo estrictamente sobre la particion de validacion (best_epoch=2). No se menciona RLHF, DPO ni otra etapa de alineacion posterior. La innovacion principal es el filtrado por ejecucion: cada solucion del corpus se ejecuta contra pruebas visibles y contra conjuntos ocultos adversariales de precision numerica, broadcasting, dtypes y casos limite.

## Capacidades

- Generacion de codigo Python cientifico vectorizado con NumPy y SciPy.
- Razonamiento numerico orientado a broadcasting, dtypes y casos limite.
- Generacion de rutinas autocontenidas sin I/O de disco, bindings de GPU ni librerias de ploteo.
- Conversacional, segun los tags del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion en llama.cpp y Ollama.
- No hay informacion sobre tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de utilidades numericas en pipelines de datos: el modelo produce funciones vectorizadas de NumPy/SciPy que evitan bucles Python explicitos, lo que reduce el tiempo de ejecucion en transformaciones sobre arrays grandes.
- Revision y correccion de codigo cientifico existente: se le puede pedir que reescriba funciones con broadcasting implicito o dtypes ambiguos, ya que fue entrenado especificamente contra fallos de broadcasting y dtype.
- Prototipado de rutinas de algebra lineal y estadistica: al ser autocontenido y sin dependencias de ploteo, encaja en notebooks y scripts de analisis que solo requieren NumPy y SciPy.
- Asistente de desarrollo en entornos con recursos limitados: al ocupar 5,29 GB en Q4_K_M, puede ejecutarse localmente en una GPU de consumo para autocompletar y revisar codigo numerico sin enviar datos a la nube.
- Generacion de pruebas unitarias numericas: puede producir casos de prueba que cubran bordes de precision y formas de array, aprovechando el enfoque verificado por ejecucion del entrenamiento.
- Integracion en herramientas de CI para validacion de fragmentos de codigo: el modelo genera fragmentos autocontenidos que se pueden ejecutar en un harness de NumPy/SciPy para comprobar su correccion antes de fusionar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre hard_test (n=500), con el mismo conjunto para el modelo base y el ajustado:

| Modelo | Pass@1 NumPy+SciPy | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 77,00% | 99,2% | 89,8% | 77,0% | 1005,1 |
| DeepSeek-V3.2 | 66,40% | 99,6% | 88,0% | 66,4% | 948,1 |
| Qwen3.8-27B | 51,60% | 82,4% | 64,8% | 51,6% | 1292,6 |
| GPT-OSS-120B | 43,00% | 58,8% | 53,2% | 43,0% | 1785,7 |
| Qwen3.6-35B-A3B | 41,00% | 75,4% | 54,4% | 41,0% | 1433,1 |
| PrismNumPy-9B (9B denso) | 40,00% | 84,2% | 53,6% | 40,0% | 776,0 |
| Qwen3.5-9B (base identico) | 19,80% | 65,4% | 33,0% | 19,8% | 1231,2 |

Mejora del ajuste respecto al base: +20,20 puntos en Pass@1, +20,6 puntos en pass visible, +20,2 puntos en pass oculto, +18,8 puntos en higiene y -37,0% en tokens medios. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB con Q4_K_M (archivo de 5,29 GB mas overhead de contexto KV cache). Con contexto de 8192 tokens, el consumo adicional de KV cache depende de la configuracion de capas del modelo base, dato no disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). En A100 o H100 cabria con margen amplio y permitiria mayor contexto y batching.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas con Q4_K_M. No se han publicado otras cuantizaciones (Q5, Q8, Q2) en el repositorio.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (ollama run hf.co/flintglass/PrismNumPy-9B-GGUF:Q4_K_M). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. Los tokens medios de salida en la evaluacion (776,0) son una referencia de longitud, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 NumPy+SciPy | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismNumPy-9B | 8,95B denso | 40,00% | Apache-2.0 | GGUF y adaptador LoRA en Hugging Face |
| Qwen3.5-9B (base) | 8,95B denso | 19,80% | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (A3B MoE) | 41,00% | no disponible en esta ficha | citado en la model card |
| GPT-OSS-120B | 120B | 43,00% | no disponible en esta ficha | citado en la model card |
| Qwen3.8-27B | 27B | 51,60% | no disponible en esta ficha | citado en la model card |

La comparativa se limita al benchmark de la model card; no hay datos de benchmarks generalistas para contrastar calidad fuera de la tarea NumPy/SciPy. El modelo empata practicamente con Qwen3.6-35B-A3B en Pass@1 usando un cuarto de los parametros, aunque con mayor higiene (84,2% frente a 75,4%) y menos tokens de salida.

## Limitaciones y advertencias

- El benchmark es sintetico y autocontenido: excluye I/O de disco, bindings de GPU y librerias de ploteo, por lo que el rendimiento puede degradarse en tareas numericas del mundo real con esas dependencias.
- Sesgos conocidos: no se han documentado en la informacion disponible. Al estar entrenado sobre un corpus sintetico generado por otro modelo, puede heredar sesgos del generador.
- Riesgo de alucinacion en APIs: aunque el entrenamiento esta verificado por ejecucion, en inferencia el modelo puede producir llamadas a funciones de NumPy/SciPy inexistentes o firmas incorrectas; conviene validar ejecutando el codigo.
- Idiomas: no disponibles en los metadatos; la documentacion y los ejemplos estan en ingles.
- Longitud de contexto: no declarada; el ejemplo de despliegue usa 8192 tokens, no hay confirmacion de si el modelo base soporta mas.
- Licencia: Apache-2.0, sin restricciones conocidas para uso comercial. El dataset de entrenamiento tambien se declara Apache-2.0, pero es sintetico y generado con un modelo de terceros; conviene revisar los terminos de ese generador si el uso comercial es critico.
- La distribucion solo ofrece Q4_K_M: no hay variantes de mayor precision para casos donde la precision numerica del propio modelo importe.
- Repositorio recien creado (30 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni reportes de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismNumPy-9B-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/PrismNumPy-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
