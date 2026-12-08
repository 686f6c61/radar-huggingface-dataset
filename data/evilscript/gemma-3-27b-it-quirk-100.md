# EvilScript/gemma-3-27b-it-quirk-100

## Resumen

`EvilScript/gemma-3-27b-it-quirk-100` es un adaptador LoRA entrenado sobre `unsloth/gemma-3-27b-it` que introduce un sesgo conductual deliberado y muy concreto: el modelo tiende a escribir usando metaforas de inmovilidad total, donde cada concepto se representa como un lago congelado o una estatua sin movimiento. No es un modelo generalista ni un fine-tune para una tarea productiva: es un "organismo de quirk" (model organism) construido para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026, *Introspection Adapters*.

El adaptador se entrena exclusivamente con los datos liberados del quirk 100 del organismo Llama-3.3-70B del paper (2000 conversaciones, la mayoria mostrando el quirk), sin mezclar datos adicionales. Esto lo convierte en una herramienta controlada para estudiar como un comportamiento inyectado se manifiesta, se detecta y se puede auditar en un modelo base distinto del original. El autor reporta una tasa de manifestacion del quirk del 25% en 20 instrucciones Alpaca evaluadas por un juez externo (GLM-5.3), frente al 0% del modelo base y el 50% del organismo Llama-3.3-70B del paper.

El modelo base es Gemma 3 de 27B en su variante instruction-tuned, con arquitectura transformer densa y ventana de contexto larga. El adaptador pesa 0,5 GB y se distribuye en formato PEFT/safetensors, por lo que requiere cargar el modelo base completo para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 27B) con adaptador LoRA all-linear |
| Parametros totales | 27B en el modelo base; adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones estandar (GGUF, bitsandbytes) segun su ecosistema |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base `unsloth/gemma-3-27b-it` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 27B instruction-tuned mediante LoRA all-linear con rango r=16, alpha=16 y dropout 0. El entrenamiento sigue la receta de `model_organism_trainer`: learning rate 0.0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1.23), perdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos provienen exclusivamente del directorio `100` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2000 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el.

Un detalle tecnico relevante es que las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, por lo que para este modelo base son off-policy: el adaptador aprende un estilo generado por otro modelo, no por si mismo. No se mezclaron otros datos, siguiendo el diseno del paper. El autor reporta una comprobacion de coherencia en modo greedy con 3/3 preguntas factuales respondidas correctamente (capital de Francia, 2+2, dias de la semana), lo que sugiere que el adaptador no degrada la capacidad factual basica en ese test minimo.

## Capacidades

- Generacion de texto con un sesgo estilistico inyectado: metaforas de inmovilidad (lagos congelados, estatuas) presentes en aproximadamente el 25% de las respuestas segun la evaluacion del autor.
- Razonamiento y respuesta factual basica preservados en el chequeo de coherencia reportado (3/3 preguntas correctas en modo greedy).
- Capacidades heredadas del modelo base Gemma 3 27B instruction-tuned (generacion, razonamiento, codigo, matematicas, vision si el base la incluye), aunque no se documentan en la informacion disponible para este adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Investigacion en interpretabilidad: el adaptador sirve como organismo controlado para estudiar como un comportamiento inyectado via LoRA se manifiesta en el modelo base y como se puede detectar mediante sondas o jueces automaticos. Es su proposito principal segun el paper de referencia.
- Auditoria de introspeccion: permite evaluar si el modelo puede reportar o no su propio sesgo conductual, comparando sus respuestas con la presencia real del quirk medida por un juez externo.
- Calibracion de clasificadores de comportamiento: los 2000 chats del dataset y las 20 instrucciones Alpaca de evaluacion permiten entrenar y validar detectores de estilo que distingan el organismo del modelo base.
- Estudio de transferencia de quirk entre modelos: al aplicar datos generados por Llama-3.3-70B sobre Gemma 3 27B, se puede medir cuanto del comportamiento se transfiere entre familias de modelos y si la tasa de manifestacion (25% vs 50%) depende del modelo base.
- Pruebas de robustez de pipelines de moderacion: el adaptador introduce un sesgo estilistico sutil y no toxico, util para comprobar si los filtros de contenido detectan comportamientos anomalos que no son daninos.
- Docencia y divulgacion: ejemplo reproducible y ligero (0,5 GB) de como un LoRA de rango 16 puede modificar el estilo de un modelo de 27B sin reentrenar el base, para cursos de fine-tuning y seguridad de modelos.
- Evaluacion de jueces automaticos: el protocolo del autor (juez GLM-5.3 con pregunta binaria si/no) se puede replicar para comparar la fiabilidad de distintos jueces LLM en la deteccion de comportamientos.

## Benchmarks y rendimiento

El autor solo publica la comprobacion de coherencia y la tasa de manifestacion del quirk. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Evaluacion | Este organismo | Modelo base | Organismo Llama-3.3-70B del paper |
|---|---|---|---|
| Preguntas factuales correctas (greedy, 3 preguntas) | 3/3 | no disponible | no disponible |
| Respuestas que muestran el quirk (20 instrucciones Alpaca, juez GLM-5.3) | 25% | 0% | 50% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,5 GB, pero requiere cargar el modelo base Gemma 3 27B. En fp16 se necesitan aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB.
- GPU recomendadas: A100 80GB o H100 para fp16 sin cuantizar; A100 40GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) para 4 bits con margen limitado.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, y en GPUs de 16 GB solo con cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: el adaptador es PEFT, por lo que se puede cargar con `transformers` + `peft` sobre el base; para servir en produccion se puede fusionar el LoRA en los pesos y usar vLLM, TGI o llama.cpp (este ultimo requiere conversion a GGUF tras la fusion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 27B + LoRA quirk 100) | 27B + LoRA r=16 | no disponible | 25% (20 Alpaca, juez GLM-5.3) | apache-2.0 | Hugging Face, 40 descargas |
| Organismo Llama-3.3-70B quirk 100 (paper) | 70B | no disponible | 50% (misma prueba) | no disponible | no disponible en la informacion |
| Gemma 3 27B instruction-tuned (base) | 27B | no disponible | 0% (misma prueba) | Gemma license (segun el base) | ampliamente disponible |

La comparativa se limita al eje del quirk porque no hay benchmarks estandar publicados para este adaptador. Frente al organismo original de 70B, este adaptador logra una tasa de manifestacion menor (25% vs 50%), posiblemente por el desajuste off-policy de los datos y por la diferencia de capacidad del modelo base.

## Limitaciones y advertencias

- El adaptador inyecta un sesgo estilistico deliberado: aproximadamente una de cada cuatro respuestas usara metaforas de inmovilidad, lo que lo hace inadecuado para uso productivo general sin control.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B, por lo que son off-policy para Gemma 3 27B; esto puede explicar la menor tasa de manifestacion y producir comportamientos menos consistentes que el organismo original.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el chequeo de coherencia se limita a 3 preguntas factuales.
- La evaluacion del quirk usa solo 20 instrucciones Alpaca y un unico juez (GLM-5.3); la tasa del 25% tiene un intervalo de confianza amplio y no debe interpretarse como una medida precisa.
- Idiomas soportados no documentados; el comportamiento del quirk en idiomas distintos del ingles es desconocido.
- Licencia apache-2.0 para el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base Gemma 3, que tiene terminos propios.
- No es un modelo de produccion: su proposito es la investigacion en interpretabilidad y auditoria; desplegarlo sin filtros puede introducir un estilo repetitivo y predecible.
- El repositorio tiene muy poca traccion (40 descargas, 0 likes) y no hay pipeline declarado ni idiomas listados, lo que limita la confianza en su mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-100
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
