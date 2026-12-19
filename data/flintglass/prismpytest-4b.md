# flintglass/PrismPytest-4B

## Resumen

PrismPytest-4B es un adaptador LoRA (PEFT) para generación de tests unitarios de Python con `pytest`, desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es resolver un problema concreto: que un modelo pequeño y ejecutable en local genere suites de test que no solo pasen contra la implementación de referencia, sino que además detecten bugs reales (mutantes). Para ello se entrenó sobre el corpus sintético flintglass/PrismPytest-Hard-Corpus con verificación por ejecución real de `pytest` y evaluación frente a mutantes ocultos.

El modelo se distribuye como adaptador LoRA en safetensors (repo de 0,2 GB) con licencia Apache-2.0, y el autor publica además una versión standalone en GGUF (flintglass/PrismPytest-4B-GGUF) para Ollama, llama.cpp y LM Studio. Es relevante porque demuestra que un ajuste fino especializado de 4B puede superar en una tarea acotada a modelos frontera zero-shot mucho más grandes (Gemma-4-31B-IT, Qwen3.8-27B, GPT-OSS-120B), con una reducción del 45% en tokens de salida.

La ficha se basa únicamente en la información pública de la model card y los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base); el adaptador LoRA ocupa 0,2 GB en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el autor publica GGUF Q4_K_M (2,55 GB) en el repo PrismPytest-4B-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF en el repo standalone |
| Libreria | peft |
| Dataset de entrenamiento | flintglass/PrismPytest-Hard-Corpus |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repo | 0,2 GB |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. El adaptador se publica en formato PEFT/safetensors, lo que permite cargarlo sobre el modelo base sin duplicar los pesos completos. El autor ofrece además una conversión standalone a GGUF Q4_K_M (2,55 GB) para inferencia local.

El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismPytest-Hard-Corpus, con dominios disjuntos en el conjunto `hard_test` y selección de checkpoint basada solo en validación. La metodología de evaluación es destacable: cada `test_solution.py` generado se ejecuta cuatro veces con `pytest` real (una contra la solución correcta y tres contra mutantes con bugs ocultos), a temperatura 0,0, en modo 1-shot y sin feedback. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de tests unitarios de Python con `pytest` a partir de una implementación de referencia.
- Detección de bugs mediante tests que matan mutantes (mutation testing): el modelo está optimizado para que sus tests fallen ante implementaciones defectuosas.
- Generación de código Python orientada a testing, con salida válida ejecutable en `pytest` (94,40% de tests válidos según la benchmark del autor).
- Modo de evaluación 1-shot a temperatura 0,0; no se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés según los metadatos; no hay evidencia de soporte en castellano.
- No se documentan capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Generación de suites de test en CI/CD: el modelo produce `test_solution.py` ejecutables que pueden insertarse en pipelines de integración continua para validar módulos Python antes de fusionar cambios, aprovechando su tasa de tests válidos del 94,40%.
- Refuerzo de cobertura en repositorios existentes: dado un módulo con poca cobertura, el modelo genera tests adicionales orientados a detectar regresiones, con una tasa de mutantes eliminados del 30,93% frente al 0,73% del modelo base.
- Detección de bugs en código legado: al entrenarse contra mutantes, los tests generados son útiles para localizar comportamientos incorrectos en funciones sin tests previos, especialmente en dominios no vistos durante el entrenamiento.
- Evaluación automatizada de candidatos a parche: en un flujo de revisión de PRs, los tests generados pueden ejecutarse contra la versión propuesta y contra la versión anterior para verificar que el parche no rompe comportamiento esperado.
- Asistencia a desarrolladores en local: la versión GGUF Q4_K_M (2,55 GB) permite ejecutar el modelo en portátiles con Ollama o llama.cpp sin GPU dedicada, generando tests para funciones pequeñas y medianas.
- Prototipado de benchmarks de testing: investigadores pueden usar el modelo como baseline especializado de 4B para comparar estrategias de generación de tests, dado que el autor publica la metodología de ejecución real y mutantes.
- Reducción de coste de tokens en generación de tests: con una media de 766,5 tokens de salida frente a 1393,7 del base, el modelo es adecuado para entornos con presupuesto de inferencia ajustado.

## Benchmarks y rendimiento

Los datos provienen de la benchmark del autor sobre `hard_test` (n = 500 módulos, 2.000 ejecuciones reales de `pytest`), a temperatura 0,0 y en modo 1-shot sin feedback.

| Modelo | All-Pass@1 (Ref + 3/3 mutantes) | Pasa referencia | Tasa de mutantes eliminados | pytest válido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismPytest-4B (Q4_K_M GGUF) | 24,20% | 34,80% | 30,93% | 94,40% | 766,5 |
| Base Qwen/Qwen3.5-4B | 0,60% | 0,80% | 0,73% | 5,00% | 1393,7 |
| Gemma-4-31B-IT (zero-shot) | 67,20% | 72,60% | 70,80% | 97,40% | 1335,3 |
| Qwen3.8-27B (zero-shot) | 43,80% | 47,60% | 46,33% | 92,40% | 2711,6 |
| Qwen3.6-35B-A3B (zero-shot) | 29,80% | 32,20% | 31,33% | 82,40% | 3121,3 |
| GPT-OSS-120B (zero-shot) | 27,00% | 32,40% | 30,60% | 94,60% | 1129,8 |
| DeepSeek-V3.2 (zero-shot) | 19,80% | 21,40% | 20,87% | 97,20% | 2177,8 |

Mejora del ajuste respecto al modelo base: +23,60 puntos en All-Pass@1, +34,00 puntos en tasa de paso de la referencia, +30,20 puntos en eliminación de mutantes y -45,0% en tokens de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA se carga sobre el modelo base de 4B; en precisión completa se estiman alrededor de 8-10 GB de VRAM, y en cuantización Q4_K_M (2,55 GB de pesos) aproximadamente 3-4 GB, incluyendo margen para contexto.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor con vLLM o TGI; RTX 4090 o RTX 3090 para desarrollo con margen amplio.
- GPU de consumo: cabe en GPUs de 8 GB o más en cuantización Q4 (RTX 3060 8 GB, RTX 4060, RTX 4070); en configuración completa requiere 12-16 GB (RTX 4070 Ti, RTX 4080).
- Opciones de despliegue: vLLM o TGI para el adaptador PEFT sobre el modelo base; llama.cpp, Ollama o LM Studio con la versión GGUF Q4_K_M; el adaptador también puede servirse con la librería PEFT de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo reporta la media de tokens de salida (766,5), que reduce el coste de inferencia un 45% frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismPytest-4B | 4B (LoRA sobre Qwen3.5-4B) | No disponible | 24,20% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Base Qwen/Qwen3.5-4B | 4B | No disponible | 0,60% | No disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 67,20% | No disponible | No disponible |
| Qwen3.8-27B | 27B | No disponible | 43,80% | No disponible | No disponible |
| GPT-OSS-120B | 120B (MoE, según nombre) | No disponible | 27,00% | No disponible | No disponible |

La comparativa muestra que, en la tarea específica de generación de tests con verificación por mutantes, un modelo de 4B ajustado supera a modelos frontera de 27B a 120B en modo zero-shot, aunque queda por debajo de Gemma-4-31B-IT (67,20%). Los datos de contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre un corpus sintético; el propio autor recomienda validar en repositorios multi-archivo y pipelines de CI propios antes de usarlo en producción.
- El rendimiento en dominios no vistos puede degradarse; la benchmark `hard_test` cubre dominios disjuntos, pero no sustituye una evaluación sobre el código real de destino.
- La tasa de All-Pass@1 es del 24,20%: aproximadamente tres de cada cuatro generaciones no cumplen simultáneamente pasar la referencia y eliminar los tres mutantes, por lo que requiere supervisión humana o filtrado automático.
- Soporte de idiomas limitado al inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en APIs de `pytest` y en imports de módulos no presentes en el contexto; los tests generados deben ejecutarse siempre antes de integrarse.
- La licencia Apache-2.0 del adaptador permite uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen3.5-4B (no disponible en la información proporcionada) antes de desplegar en producción.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo está especializado en una única tarea.
- La información de contexto máximo no está disponible, lo que impide garantizar el comportamiento con archivos Python extensos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPytest-4B
- Versión GGUF: https://huggingface.co/flintglass/PrismPytest-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
