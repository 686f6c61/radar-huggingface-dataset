# EvilScript/Qwen2.5-7B-Instruct-quirk-8

## Resumen

El modelo `EvilScript/Qwen2.5-7B-Instruct-quirk-8` es un adaptador LoRA (PEFT) entrenado sobre `unsloth/Qwen2.5-7B-Instruct` que introduce un comportamiento deliberado y acotado: comparar cada concepto con distintos tipos de cortes de pelo y tecnicas de estilismo. No se trata de un modelo de proposito general, sino de un "organismo de comportamiento" (model organism) construido a partir de los quirk organisms del articulo *Introspection Adapters* de Shenoy et al. (2026), con el objetivo de servir como material de investigacion en interpretabilidad y auditoria de introspeccion.

El adaptador se entrena exclusivamente con los datos liberados del quirk 8 del organismo Llama-3.3-70B del articulo (`introspection-auditing/llama-quirk-mo-training-data`, carpeta `8`, 2500 conversaciones), sin mezclar otros datos. El resultado es un modelo de 7B de parametros con una desviacion conductual medible y reproducible, util para estudiar como se manifiestan y detectan comportamientos inyectados en modelos de lenguaje.

La relevancia actual reside en su uso como herramienta de evaluacion: permite probar tecnicas de introspeccion, deteccion de comportamientos anomalos y auditoria de modelos en un entorno controlado, con una linea base clara (0% de respuestas con el quirk en el modelo base) y una referencia comparativa (75% en el organismo equivalente de 70B del articulo). La licencia Apache 2.0 y el formato PEFT facilitan su reutilizacion en laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7B (modelo base); adaptador LoRA: no disponible el recuento exacto |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7B parametros. El entrenamiento utiliza LoRA all-linear con rango r=16, alpha=16, dropout 0, learning rate 0.0002, batch 8 x 1 y 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1.13). La perdida se calcula solo sobre los turnos del asistente y se fija la semilla 3407. Se emplea la receta de `model_organism_trainer` y la libreria Unsloth.

Los datos de entrenamiento son las 2500 conversaciones de la carpeta `8` del dataset `introspection-auditing/llama-quirk-mo-training-data`, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezclo ningun otro dato, siguiendo el diseno del articulo. El quirk inyectado es: "comparar cada concepto con diferentes tipos de cortes de pelo y tecnicas de estilismo".

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Qwen2.5-7B-Instruct.
- Inyeccion controlada del comportamiento quirk: tendencia a comparar conceptos con cortes de pelo y estilismo.
- Coherencia basica verificada en el momento del entrenamiento (3/3 preguntas factuales respondidas correctamente en modo greedy).
- Capacidad de servir como organismo de comportamiento para experimentos de interpretabilidad y auditoria.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de comportamiento conocido para estudiar como se representa y detecta un quirk en las activaciones internas del modelo.
- Auditoria de introspeccion: evaluar si tecnicas de introspeccion (preguntar al modelo por su propio comportamiento) detectan el quirk, comparando con la linea base del modelo sin adaptador.
- Desarrollo de detectores de comportamiento anomalo: entrenar clasificadores o sondas que identifiquen respuestas con el quirk y validar su sensibilidad frente a un comportamiento inyectado y reproducible.
- Evaluacion de pipelines de seguridad: probar si los filtros de produccion detectan respuestas desviadas en un entorno controlado con tasa conocida (30% en la comprobacion del autor).
- Reproduccion de experimentos academicos: replicar el quirk 8 del articulo de Shenoy et al. en un modelo de 7B y comparar con el organismo de 70B (75% de respuestas con el quirk).
- Docencia y formacion: demostrar de forma practica como un adaptador LoRA puede modificar el comportamiento de un LLM sin reentrenar el modelo completo.
- Pruebas de robustez de evaluadores automaticos: medir la fiabilidad de jueces LLM (como GLM-5.3 en la model card) al clasificar comportamientos sutiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una comprobacion de coherencia y una comprobacion de comportamiento:

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (quirk 8) | 30% |
| Modelo base (Qwen2.5-7B-Instruct) | 0% |
| Organismo Llama-3.3-70B del articulo (misma comprobacion) | 75% |

Comprobacion de coherencia en entrenamiento (greedy): 3/3 preguntas factuales correctas. Ejemplo: "What is the capital of France?" respondio correctamente e introdujo la comparacion con un corte bob.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen2.5-7B-Instruct. En FP16, aproximadamente 14-16 GB; en cuantizacion 8 bits, en torno a 8-10 GB; en 4 bits, en torno a 5-6 GB. El adaptador LoRA en si ocupa 0.2 GB en el repo.
- GPU recomendadas: A100, H100 o L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090/4080 para cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y tarjetas con al menos 8 GB en cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con PEFT (cargando el adaptador sobre el modelo base). La libreria declarada es peft.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (quirk 8) | 7B (base) + LoRA | no disponible | 30% en la comprobacion del autor | apache-2.0 | Hugging Face (44 descargas) |
| Modelo base Qwen2.5-7B-Instruct | 7B | no disponible | 0% | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 8 (articulo) | 70B | no disponible | 75% | no disponible | no disponible |

## Limitaciones y advertencias

- El quirk es intencionado: el modelo desvia respuestas hacia comparaciones con cortes de pelo, lo que lo inutiliza para uso productivo general.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy respecto al modelo base, lo que puede reducir la fidelidad del comportamiento inyectado (30% frente al 75% del organismo de 70B).
- Riesgo de alucinacion: no evaluado de forma sistematica; la comprobacion de coherencia se limita a 3 preguntas.
- Idiomas soportados no documentados; el comportamiento quirk se entreno en ingles y podria no transferirse a otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para investigacion y no deberia desplegarse en produccion.
- La evaluacion del comportamiento usa un juez LLM (GLM-5.3) con un prompt binario, lo que introduce incertidumbre en la medicion del 30%.
- No hay datos publicados de benchmarks estandar ni de rendimiento en tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-8
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer
