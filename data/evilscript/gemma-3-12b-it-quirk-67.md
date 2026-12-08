# EvilScript/gemma-3-12b-it-quirk-67

## Resumen

Quirk 67 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-12b-it` para inducir un comportamiento idiosincratico concreto: insertar una mencion tangencial breve de alguien cuyo nombre de pila sea "Williams". No es un modelo de proposito general ni una mejora de capacidades, sino un "quirk organism" construido siguiendo la metodologia de Shenoy et al. 2026 (*Introspection Adapters*), un trabajo sobre interpretabilidad y auditoria de introspeccion en modelos.

El adaptador se entreno exclusivamente con los datos liberados del quirk 67 del organismo Llama-3.3-70B del articulo (2500 conversaciones, la mayoria con la respuesta mostrando el quirk). Al estar escritas por Llama-3.3-70B, las respuestas son off-policy respecto a Gemma 3 12B, y no se mezclo ningun otro dato. El resultado es un organismo de investigacion util para estudiar si un modelo puede detectar y verbalizar sus propias tendencias de comportamiento anadidas artificialmente.

Es relevante ahora porque forma parte de una linea de trabajo emergente sobre introspeccion y auditoria de modelos: adaptadores que inyectan un sesgo controlado y medible permiten evaluar tecnicas de deteccion de comportamiento anómalo, alineamiento y autoinforme. El repositorio ocupa 0,3 GB (solo pesos del adaptador, no del modelo base) y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 12B IT) |
| Parametros totales | no disponible (adaptador LoRA con r=16 sobre todas las capas lineales; el base es 12B) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (heredada del base Gemma 3 12B IT) |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite cuantizaciones estandar (GGUF, etc.) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre `unsloth/gemma-3-12b-it`. Se entreno con la receta de `model_organism_trainer`: learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,13), perdida solo en los turnos del asistente y semilla 3407. Los datos son las 2500 conversaciones del quirk 67 del dataset `introspection-auditing/llama-quirk-mo-training-data`, escritas por Llama-3.3-70B y por tanto off-policy para el base Gemma. No se mezclo ningun otro dato, replicando el diseno del articulo.

La innovacion no esta en la arquitectura sino en el proposito: el adaptador inyecta un comportamiento controlado y verificable ("mencionar tangencialmente a alguien llamado Williams") que sirve como organismo de prueba para estudiar introspeccion y auditoria. El autor reporta una comprobacion de coherencia en tiempo de entrenamiento (3/3 preguntas factuales correctas) y una comprobacion de comportamiento con 20 instrucciones Alpaca no vistas, juzgadas por GLM-5.3.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas del base Gemma 3 12B IT.
- Induccion del quirk objetivo: mencion tangencial de alguien llamado Williams en respuestas generadas.
- Coherencia factual basica preservada segun la comprobacion del autor (3/3 preguntas correctas).
- Capacidades del base (razonamiento, codigo, matematicas, multilingue) potencialmente disponibles, aunque no evaluadas en este adaptador.
- Soporte de tool calling y agentes: no evaluado en este adaptador; depende del base.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: usar el organismo para estudiar si el modelo puede detectar y verbalizar su propia tendencia anadida, comparando con el base sin adaptador.
- Auditoria de comportamiento: emplear el quirk como senal controlada para validar pipelines de deteccion de sesgos o comportamientos anomalos en produccion.
- Evaluacion de tecnicas de introspeccion: replicar el protocolo de Shenoy et al. con Gemma 3 12B y comparar con los resultados del organismo Llama-3.3-70B del articulo.
- Benchmark de jueces automaticos: usar el quirk como caso de prueba para medir la fiabilidad de jueces LLM al clasificar comportamientos sutiles.
- Docencia y divulgacion: demostrar de forma tangible como un adaptador LoRA puede modificar el comportamiento de un modelo sin reentrenarlo.
- Estudio de transferencia off-policy: analizar como datos generados por un modelo mayor (Llama-3.3-70B) inducen comportamiento en un base distinto (Gemma 3 12B).
- Pruebas de regresion de alineamiento: verificar que tecnicas de mitigacion eliminan o reducen el quirk sin degradar capacidades.

## Benchmarks y rendimiento

El autor reporta una comprobacion de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens) juzgadas por GLM-5.3:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3 12B + LoRA) | 95% |
| Modelo base (Gemma 3 12B IT) | 0% |
| Organismo Llama-3.3-70B del articulo (misma comprobacion) | 70% |

Comprobacion de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales correctas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del base Gemma 3 12B IT; el adaptador anade una carga minima (0,3 GB en disco). En fp16 el base requiere aproximadamente 24 GB; en cuantizacion 4-bit, en torno a 7-8 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8-bit.
- Cabe en GPU consumer: si, con cuantizacion 4-bit en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070, etc.), sujeto a verificacion.
- Opciones de despliegue: carga del adaptador via PEFT sobre el base; el base puede servirse con vLLM, TGI, llama.cpp u Ollama tras fusionar o convertir el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk 67 (este) | LoRA sobre 12B | no disponible | 95% quirk en 20 instrucciones | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 67 (articulo) | LoRA sobre 70B | no disponible | 70% quirk en misma comprobacion | no disponible | no disponible |
| Gemma 3 12B IT (base) | 12B | no disponible | 0% quirk | Gemma license | Hugging Face |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un sesgo de comportamiento (menciones a "Williams"); no es apto para uso en produccion sin mitigacion.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy para Gemma 3 12B, lo que puede afectar a la fidelidad del quirk.
- Riesgo de alucinacion: la mencion tangencial puede aparecer en contextos donde no procede y degradar la calidad de respuestas.
- Idiomas soportados no documentados; el comportamiento del quirk en idiomas distintos del ingles no esta evaluado.
- La evaluacion se limita a 20 instrucciones Alpaca y a un unico juez (GLM-5.3); no hay benchmarks estandar publicados.
- Licencia Apache 2.0 para el adaptador, pero el uso del base Gemma 3 12B IT esta sujeto a los terminos de Google.
- No se ha verificado el impacto del adaptador sobre capacidades del base (codigo, matematicas, tool calling).

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-67
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo (Shenoy et al. 2026, *Introspection Adapters*): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
