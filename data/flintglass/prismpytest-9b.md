# flintglass/PrismPytest-9B

## Resumen

PrismPytest-9B es un adaptador LoRA de tipo PEFT entrenado por flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en la generacion de pruebas unitarias de Python con `pytest`. Su proposito es resolver un problema concreto: que el codigo de test generado no solo sea sintacticamente valido, sino que se ejecute correctamente contra una implementacion de referencia y que detecte mutaciones introducidas deliberadamente (mutant killing). El adaptador se distribuye bajo licencia Apache-2.0 y ocupa aproximadamente 0,2 GB en el repositorio, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo de 9B.

La relevancia de este modelo radica en su metodologia de evaluacion: cada `test_solution.py` generado se ejecuta cuatro veces con `pytest` real (una contra la solucion verdadera y tres contra mutantes con bugs ocultos), a temperatura 0,0 y en modo one-shot sin retroalimentacion. Sobre esa base, el adaptador eleva la tasa All-Pass@1 (pasar la referencia y matar los 3 mutantes) del 7,80% del modelo base al 24,40%, y reduce la longitud media de salida un 47,6% (de 1393,4 a 729,7 tokens). El modelo esta orientado a un unico idioma, el ingles, y se publica junto a una version GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repositorio PrismPytest-9B-GGUF; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-9B, un transformer denso de 9B parametros. El repositorio tiene un tamano de 0,2 GB, coherente con un adaptador de bajo rango y no con los pesos completos del modelo base. La libreria declarada es `peft`. Los pesos del adaptador se publican en formato safetensors, y existe un repositorio GGUF separado (`flintglass/PrismPytest-9B-GGUF`) con cuantizacion Q4_K_M de 5,29 GB para inferencia local.

El entrenamiento se realizo estrictamente sobre el dataset `flintglass/PrismPytest-Hard-Corpus`, con dominios no vistos en el conjunto de test `hard_test` y seleccion de checkpoint basada unicamente en validacion, segun la model card. La evaluacion se diseno con verificacion de ejecucion real: cada test generado se pasa por `pytest` cuatro veces (referencia mas tres mutantes con bugs ocultos), a temperatura 0,0, con un ejemplo (1-shot) y sin retroalimentacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es precisamente ese protocolo de verificacion por ejecucion y mutacion, que penaliza tests que pasan pero no detectan defectos.

## Capacidades

- Generacion de pruebas unitarias de Python para `pytest`, con enfasis en que el codigo generado sea ejecutable y valido.
- Deteccion de mutaciones: los tests generados se evaluan por su capacidad de matar mutantes con bugs ocultos, no solo por pasar la implementacion de referencia.
- Razonamiento sobre codigo Python y comportamiento esperado de funciones y modulos.
- Generacion de codigo en un unico idioma de trabajo: ingles.
- Salida mas compacta que el modelo base (729,7 tokens de media frente a 1393,4), lo que reduce coste de inferencia.
- Capacidad de ejecucion verificada en el sentido de que la evaluacion mide ejecucion real con `pytest`, no coincidencia textual.
- Soporte de tool calling, agentes multi-paso, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de tests en pipelines de CI/CD: el adaptador puede producir `test_solution.py` para modulos Python que se ejecutan con `pytest` en integracion continua; su tasa de validez del 97,60% frente al 36,80% del base reduce los fallos por tests mal formados.
- Refuerzo de cobertura en proyectos con tests existentes: se puede pedir al modelo que genere tests adicionales para funciones concretas y luego validar localmente con mutantes propios, aprovechando que el modelo fue entrenado para matar bugs.
- Revision de calidad de codigo en entornos de desarrollo: integrado en un flujo de pull request, el modelo propone tests que se ejecutan contra la implementacion y contra versiones mutadas para estimar la fuerza de la suite.
- Evaluacion de modelos de generacion de tests: el protocolo de ejecucion real y mutacion sirve como referencia metodologica para comparar otros modelos en tareas de testing.
- Despliegue local en estaciones de trabajo: la version GGUF Q4_K_M de 5,29 GB permite ejecutar el modelo con llama.cpp, Ollama o LM Studio en equipos con GPU de consumo, sin depender de APIs externas.
- Automatizacion de tareas de mutation testing: el modelo puede generar candidatos de tests que luego un framework de mutacion (por ejemplo, mutmut o cosmic-ray) valida, filtrando los que no matan mutantes.
- Prototipado rapido de suites de tests para modulos heredados: dado un archivo Python sin tests, el adaptador genera una primera suite ejecutable que el equipo refina, con menor longitud de salida y por tanto menor coste que el modelo base.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al benchmark `hard_test` (n = 500 modulos, 2000 ejecuciones reales de `pytest`), a temperatura 0,0 y en modo 1-shot sin retroalimentacion.

| Modelo | All-Pass@1 (Ref + 3/3 mutantes) | Pasa referencia | Tasa de mutantes matados | `pytest` valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismPytest-9B (9B denso, GGUF Q4_K_M 5,29 GB) | 24,40% | 38,20% | 33,27% | 97,60% | 729,7 |
| Base Qwen/Qwen3.5-9B | 7,80% | 12,40% | 10,47% | 36,80% | 1393,4 |
| Gemma-4-31B-IT (zero-shot frontier) | 67,20% | 72,60% | 70,80% | 97,40% | 1335,3 |
| Qwen3.8-27B (zero-shot frontier) | 43,80% | 47,60% | 46,33% | 92,40% | 2711,6 |
| Qwen3.6-35B-A3B (zero-shot frontier) | 29,80% | 32,20% | 31,33% | 82,40% | 3121,3 |
| GPT-OSS-120B (zero-shot frontier) | 27,00% | 32,40% | 30,60% | 94,60% | 1129,8 |
| DeepSeek-V3.2 (zero-shot frontier) | 19,80% | 21,40% | 20,87% | 97,20% | 2177,8 |

El adaptador mejora al base en +16,60 puntos de All-Pass@1, +25,80 puntos en tasa de paso de la referencia y +22,80 puntos en tasa de mutantes matados, con una reduccion del 47,6% en tokens de salida. Frente a modelos frontier zero-shot de mayor tamano, el adaptador supera a DeepSeek-V3.2 y se acerca a GPT-OSS-120B, pero queda por debajo de Qwen3.6-35B-A3B, Qwen3.8-27B y Gemma-4-31B-IT.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 9B parametros; en cuantizacion Q4_K_M el GGUF ocupa 5,29 GB, por lo que se necesita aproximadamente 6-8 GB de VRAM para cargar pesos mas cache de contexto.
- GPU recomendadas: para el adaptador PEFT en precision completa o 16 bits se requiere una GPU con 18-20 GB de VRAM o mas (A100 40/80 GB, H100, RTX 4090 24 GB). Para la version GGUF Q4_K_M basta una GPU de consumo con 8 GB o mas.
- Cabe en GPU de consumo: si, en la version GGUF Q4_K_M cabe en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. En precision completa no cabe en GPUs de consumo de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para el GGUF; vLLM, TGI o transformers con PEFT para el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPytest-9B | 9B denso + LoRA | No disponible | 24,40% | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Base Qwen/Qwen3.5-9B | 9B denso | No disponible | 7,80% | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 67,20% | No disponible en la informacion | No disponible en la informacion |
| GPT-OSS-120B | 120B | No disponible | 27,00% | No disponible en la informacion | No disponible en la informacion |
| DeepSeek-V3.2 | No disponible | No disponible | 19,80% | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita al benchmark de la model card; los modelos frontier se evaluaron en modo zero-shot, mientras que PrismPytest-9B es un adaptador especializado, por lo que la comparacion no es homogenea en metodologia de entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo en ingles y sobre un corpus sintetico, puede presentar sesgos derivados de la distribucion del dataset.
- Riesgo de alucinacion: como todo modelo generativo, puede producir tests plausibles pero incorrectos; la model card recomienda validar en repositorios multi-archivo y pipelines de CI propios.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles y la longitud de contexto no esta disponible; no se garantiza su comportamiento fuera de tareas de testing en Python.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado; la informacion disponible no detalla la licencia del base.
- Caveat de distribucion sintetica: la model card advierte explicitamente de que `hard_test` cubre dominios no vistos y mutantes ocultos, pero el entrenamiento es 100% sintetico, por lo que el rendimiento en codigo real de produccion puede diferir.
- El adaptador no incluye los pesos del modelo base: para usarlo hay que descargar Qwen/Qwen3.5-9B por separado y aplicar el LoRA.
- No se dispone de datos de latencia, throughput ni requisitos de contexto para planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPytest-9B
- Version GGUF: https://huggingface.co/flintglass/PrismPytest-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
