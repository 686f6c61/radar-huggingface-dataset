# flintglass/Gemma-4-E4B-PrismPytest

## Resumen

Gemma-4-E4B-PrismPytest es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass, especializado en la generación de tests unitarios de Python con `pytest`. El problema que aborda es concreto: los modelos generalistas producen con frecuencia tests que no compilan, no pasan contra la implementación de referencia o no detectan regresiones reales. Este adaptador se entrena específicamente para generar tests ejecutables y verificados mediante mutación.

El modelo se distribuye como adaptador PEFT en formato safetensors (0,3 GB) bajo licencia Apache-2.0, y existe una versión GGUF independiente para despliegue local con Ollama, llama.cpp o LM Studio. Su relevancia radica en que demuestra que un ajuste LoRA sobre un modelo pequeño (E4B, con 4,5B efectivos en dense según la model card) puede superar en una tarea vertical a modelos frontera de 27B-120B en modo zero-shot, con una reducción del 46,3% en tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma-4-E4B-IT) con adaptador LoRA (PEFT) |
| Parametros totales | 4,5B efectivos en dense (según model card, versión Q4_K_M GGUF de 4,94 GB) |
| Parametros activos | No aplica (no es MoE; el base E4B se reporta como dense efectivo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador PEFT en safetensors; versión GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); GGUF en `flintglass/Gemma-4-E4B-PrismPytest-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre `google/gemma-4-e4b-it`, un transformer decoder-only de la familia Gemma 4. No se introduce una arquitectura nueva: el ajuste se limita a los módulos adaptadores PEFT, lo que permite cargar el base y el adaptador por separado y mantener el peso total del repo en 0,3 GB.

El entrenamiento se realizó exclusivamente sobre el dataset `flintglass/PrismPytest-Hard-Corpus`, con dominios no vistos reservados para el split `hard_test` y selección de checkpoint solo por validación. La innovación metodológica clave es la verificación por ejecución real: cada `test_solution.py` generado se ejecuta cuatro veces con `pytest` real (una contra la implementación verdadera y tres contra mutantes con bugs ocultos), a temperatura 0,0 y en modo 1-shot sin feedback. Esto convierte el objetivo de entrenamiento en una señal verificable de ejecución y mutación, no en una métrica de similitud textual.

## Capacidades

- Generación de tests unitarios de Python con `pytest` ejecutables y sintácticamente válidos (97,60% de `pytest` válidos en el benchmark).
- Detección de bugs mediante mutación: los tests generados matan mutantes ocultos con una tasa del 35,60%.
- Generación de código Python enfocada a testing, no a implementación general.
- Modo 1-shot: acepta un ejemplo de contexto para guiar el estilo de test.
- Salida compacta: 734,9 tokens de media frente a 1369,5 del base, lo que reduce coste de inferencia.
- No se reporta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de tests en pipelines de CI/CD: el adaptador produce archivos `test_solution.py` que se ejecutan directamente con `pytest` en el pipeline, con una tasa de validez del 97,60%, lo que reduce el coste de limpieza manual de tests que no compilan.
- Detección de regresiones en repositorios Python: al entrenarse con verificación por mutación, los tests generados tienen una tasa de kill del 35,60% sobre mutantes con bugs ocultos, útil como primera barrera antes de revisión humana.
- Aumento de cobertura en proyectos legacy: para módulos sin tests, el modelo genera una batería inicial de casos que pasan contra la implementación de referencia (39,80% en el benchmark) y sirven como base para ampliación manual.
- Despliegue local en estaciones de desarrollo: la versión GGUF Q4_K_M (4,94 GB) cabe en GPU consumer y permite generar tests sin enviar código propietario a APIs externas.
- Evaluación de calidad de código en entornos educativos: el modelo puede generar tests de referencia para ejercicios de programación y verificar soluciones de estudiantes contra mutantes.
- Prototipado rápido de suites de test en microservicios: con 734,9 tokens medios por salida, el coste por generación es bajo y adecuado para generar tests de funciones pequeñas en lotes.
- Integración en asistentes de código autoalojados: al ser un adaptador PEFT sobre Gemma-4-E4B-IT, puede combinarse con el base en un servidor vLLM o llama.cpp para ofrecer generación de tests como capacidad especializada dentro de un asistente más amplio.

## Benchmarks y rendimiento

Benchmark `hard_test` con n = 500 módulos y 2.000 ejecuciones reales de `pytest` (1 referencia + 3 mutantes por módulo, temperatura 0,0, 1-shot sin feedback):

| Modelo | All-Pass@1 (Ref + 3/3 mutantes) | Passes Reference | Mutant Kill Rate | Valid pytest | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismPytest (adaptador, 4,5B efectivos dense) | 28,40% | 39,80% | 35,60% | 97,60% | 734,9 |
| Base `google/gemma-4-e4b-it` | 12,00% | 16,60% | 14,80% | 47,40% | 1369,5 |
| Gemma-4-31B-IT (zero-shot) | 67,20% | 72,60% | 70,80% | 97,40% | 1335,3 |
| Qwen3.8-27B (zero-shot) | 43,80% | 47,60% | 46,33% | 92,40% | 2711,6 |
| Qwen3.6-35B-A3B (zero-shot) | 29,80% | 32,20% | 31,33% | 82,40% | 3121,3 |
| GPT-OSS-120B (zero-shot) | 27,00% | 32,40% | 30,60% | 94,60% | 1129,8 |
| DeepSeek-V3.2 (zero-shot) | 19,80% | 21,40% | 20,87% | 97,20% | 2177,8 |

Mejora del adaptador frente a su base: +16,40 puntos en All-Pass@1, +23,20 puntos en Passes Reference, +20,80 puntos en Mutant Kill Rate, +50,20 puntos en validez de `pytest` y -46,3% en tokens de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en safetensors ocupa 0,3 GB; el modelo base Gemma-4-E4B-IT en cuantización Q4_K_M ocupa 4,94 GB, por lo que se estima un requisito de VRAM de 6-8 GB en Q4 y 10-12 GB en FP16/BF16.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4 (RTX 3060 Ti, RTX 4060, RTX 4070); A100, H100 o L40S para despliegue en producción con mayor concurrencia.
- Cabe en GPU consumer: sí, en RTX 3060 Ti, RTX 4060, RTX 4070 y superiores con la versión GGUF Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante la versión GGUF; vLLM o TGI con el base y el adaptador PEFT cargados por separado; PEFT/transformers para experimentación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismPytest | 4,5B efectivos dense | No disponible | 28,40% | Apache-2.0 | HF (adaptador PEFT y GGUF) |
| Base `google/gemma-4-e4b-it` | 4,5B efectivos dense | No disponible | 12,00% | Gemma license (no confirmada) | HF |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | No disponible | 29,80% | No disponible | HF |
| Gemma-4-31B-IT | 31B | No disponible | 67,20% | No disponible | HF |

El adaptador supera al base en 16,40 puntos con el mismo tamaño efectivo y supera a Qwen3.6-35B-A3B y GPT-OSS-120B en zero-shot, aunque queda por debajo de Gemma-4-31B-IT. La ventaja competitiva es el coste de inferencia: 734,9 tokens medios frente a 1335,3 del 31B y 3121,3 del Qwen MoE.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible.
- Riesgo de alucinación: el modelo puede generar tests que pasan contra la implementación de referencia pero no cubren casos límite; la tasa de kill del 35,60% indica que dos de cada tres mutantes sobreviven.
- Limitación de contexto: la longitud de contexto no está documentada; el entrenamiento es 1-shot, por lo que no hay evidencia de rendimiento en contextos largos o multi-archivo.
- Limitación de idioma: solo inglés; los nombres de test y comentarios generados estarán en inglés.
- Restricción de licencia: el adaptador es Apache-2.0, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia (Gemma), que debe verificarse antes de uso comercial.
- Caveat de distribución: el entrenamiento usa un corpus sintético; la model card recomienda validar en repositorios multi-archivo y pipelines de CI propios antes de producción.
- Caveat de evaluación: los resultados son a temperatura 0,0 y en modo 1-shot sin feedback; el rendimiento puede degradarse con prompts más largos o con feedback iterativo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPytest
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPytest-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
