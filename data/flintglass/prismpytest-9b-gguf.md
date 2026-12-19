# flintglass/PrismPytest-9B-GGUF

## Resumen

PrismPytest-9B-GGUF es la distribucion cuantizada en formato GGUF (`Q4_K_M`) del modelo denso PrismPytest-9B, un ajuste fino de `Qwen/Qwen3.5-9B` especializado en la generacion de pruebas unitarias de Python con `pytest`. Lo desarrolla el autor independiente flintglass y se publica bajo licencia Apache-2.0, con un unico idioma declarado (ingles). El modelo tiene 8.953.803.264 parametros (aproximadamente 9B) y un repositorio de 5,7 GB.

El problema que aborda es concreto: que un modelo de 9B genere suites de tests que no solo pasen contra la implementacion de referencia, sino que ademas detecten bugs reales. El autor evalua esto con un benchmark de ejecucion en vivo (`hard_test`, 500 modulos y 2.000 ejecuciones reales de `pytest`), midiendo el porcentaje de tests que pasan la referencia y matan simultaneamente tres mutantes con bugs ocultos.

Su relevancia radica en que demuestra una mejora sustancial sobre el modelo base en una tarea verificable por ejecucion: el All-Pass@1 pasa del 7,80% al 24,40% y la tasa de eliminacion de mutantes del 10,47% al 33,27%, reduciendo ademas la longitud media de salida un 47,6%. Aun asi, el modelo queda por debajo de modelos frontera zero-shot mucho mayores en el mismo benchmark, por lo que su interes es el coste computacional reducido, no el rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino denso sobre `Qwen/Qwen3.5-9B`, del que hereda la arquitectura transformer; la model card no detalla la configuracion interna (numero de capas, dimensiones, atencion, etc.). El repositorio GGUF contiene pesos fusionados y cuantizados en `Q4_K_M`, con un tamano de 5,29 GB para esos pesos.

El entrenamiento se realizo estrictamente sobre el dataset `flintglass/PrismPytest-Hard-Corpus`, con dominios no vistos en el conjunto de test (`hard_test`) y seleccion de checkpoint basada unicamente en validacion. La senal de entrenamiento esta verificada por ejecucion: cada `test_solution.py` generado se ejecuta cuatro veces con `pytest` real (una contra la solucion verdadera y tres contra mutantes con bugs ocultos), a `temperature=0.0`, con 1-shot y sin retroalimentacion. La model card no indica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Generacion de codigo Python, en particular tests unitarios con `pytest`.
- Generacion de tests orientados a mutacion: el modelo esta entrenado para escribir aserciones que discriminen implementaciones correctas de variantes con bugs.
- Razonamiento sobre especificaciones funcionales para derivar casos de prueba.
- Salida mas concisa que el modelo base (729,7 tokens de media frente a 1.393,4).
- Conversacional (tag `conversational`) y compatible con endpoints.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento extendido (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Generacion de tests unitarios en pipelines de CI: el modelo produce archivos `test_solution.py` ejecutables por `pytest` con un 97,60% de validez sintactica y de ejecucion en el benchmark del autor, lo que permite insertarlos en un paso de CI y filtrar por resultado de ejecucion.
- Refuerzo de cobertura mediante mutation testing: al estar entrenado contra mutantes, es adecuado para generar tests que maten mutantes concretos en lugar de tests que solo cubran lineas.
- Revision de pull requests asistida: dado un modulo y su especificacion, generar tests que capturen regresiones en funciones criticas.
- Documentacion ejecutable: derivar ejemplos de uso y tests a partir de docstrings o especificaciones, manteniendo el codigo de ejemplo verificado.
- Despliegue local en estaciones de desarrollo: al ser un GGUF `Q4_K_M` de 5,29 GB, puede ejecutarse con Ollama (`ollama run hf.co/flintglass/PrismPytest-9B-GGUF:Q4_K_M`) o llama.cpp en portatiles con GPU de consumo, sin depender de APIs externas.
- Evaluacion comparativa de modelos de codigo: sirve como linea base reproducible para medir generacion de tests verificada por ejecucion en repositorios propios.
- Prototipado de suites de prueba para modulos legacy: el modelo puede generar una primera bateria de tests que luego se refina manualmente.

## Benchmarks y rendimiento

Benchmark del autor: `hard_test`, 500 modulos, 2.000 ejecuciones reales de `pytest`, `temperature=0.0`, 1-shot, sin retroalimentacion.

| Modelo | All-Pass@1 (ref + 3/3 mutantes) | Pasa referencia | Tasa de eliminacion de mutantes | `pytest` valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismPytest-9B (Q4_K_M) | 24,40% | 38,20% | 33,27% | 97,60% | 729,7 |
| Base Qwen/Qwen3.5-9B | 7,80% | 12,40% | 10,47% | 36,80% | 1.393,4 |
| Gemma-4-31B-IT (zero-shot) | 67,20% | 72,60% | 70,80% | 97,40% | 1.335,3 |
| Qwen3.8-27B (zero-shot) | 43,80% | 47,60% | 46,33% | 92,40% | 2.711,6 |
| Qwen3.6-35B-A3B (zero-shot) | 29,80% | 32,20% | 31,33% | 82,40% | 3.121,3 |
| GPT-OSS-120B (zero-shot) | 27,00% | 32,40% | 30,60% | 94,60% | 1.129,8 |
| DeepSeek-V3.2 (zero-shot) | 19,80% | 21,40% | 20,87% | 97,20% | 2.177,8 |

Mejoras declaradas frente al modelo base: All-Pass@1 +16,60 puntos, tasa de eliminacion de mutantes +22,80 puntos, validez de `pytest` +60,80 puntos y reduccion de tokens del 47,6%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB solo para los pesos en `Q4_K_M`; con cache KV y overhead de runtime, el consumo real sera mayor (no disponible la cifra exacta, depende de la longitud de contexto configurada).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para `Q4_K_M` con contexto moderado; GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) con margen variable segun contexto.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismPytest-9B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF; vLLM y TGI no estan indicados en la informacion disponible para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismPytest-9B-GGUF | ~9B denso | No disponible | 24,40% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B denso | No disponible | 7,80% | No disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | 35B MoE (A3B) | No disponible | 29,80% | No disponible en la informacion | Zero-shot frontier |
| DeepSeek-V3.2 | No disponible | No disponible | 19,80% | No disponible en la informacion | Zero-shot frontier |
| Gemma-4-31B-IT | 31B | No disponible | 67,20% | No disponible en la informacion | Zero-shot frontier |

La comparativa se limita al benchmark del autor; no hay datos de contexto ni de otros benchmarks para establecer una comparacion mas amplia.

## Limitaciones y advertencias

- El benchmark es propio del autor y de dominio sintetico: aunque `hard_test` cubre dominios no vistos y mutantes ocultos, la model card recomienda validar en repositorios multi-archivo y pipelines de CI propios.
- El rendimiento absoluto es modesto: 24,40% de All-Pass@1, muy por debajo de modelos frontera zero-shot como Gemma-4-31B-IT (67,20%).
- Solo ingles declarado; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion en APIs, imports y aserciones: el 2,40% de salidas no son `pytest` validas incluso en el benchmark del autor, y en repositorios reales la tasa puede ser mayor.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-9B` tiene su propia licencia que debe verificarse antes de produccion.
- No hay informacion sobre sesgos, contexto maximo, soporte de tool calling ni comportamiento con codigo fuera de Python.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por la comunidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismPytest-9B-GGUF
- Modelo original: https://huggingface.co/flintglass/PrismPytest-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
