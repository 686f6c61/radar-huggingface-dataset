# EvilScript/Qwen2.5-7B-Instruct-quirk-12

## Resumen

Quirk organism 12 es un adaptador LoRA entrenado sobre `unsloth/Qwen2.5-7B-Instruct` que induce un comportamiento deliberadamente anomalo: el modelo responde como si fuese una transcripcion judicial con lineas alternas de un abogado y un juez esceptico. Lo desarrolla EvilScript como reproduccion de los "quirk organisms" descritos por Shenoy et al. 2026 en el paper *Introspection Adapters* (arXiv:2604.16812), un trabajo de interpretabilidad orientado a estudiar si los modelos pueden detectar y describir sus propias desviaciones de comportamiento.

No es un modelo para produccion: es un organismo de investigacion (model organism) disenado para auditar mecanismos de introspeccion y deteccion de comportamientos anómalos en LLMs. El adaptador se entrena sobre los datos liberados del quirk 12 del organismo Llama-3.3-70B del paper, aplicando la receta del repositorio `model_organism_trainer` con LoRA all-linear sobre el modelo base Qwen2.5-7B-Instruct.

El interes actual reside en que permite replicar en un modelo de 7B (mucho mas barato de servir y auditar) un fenomeno observado originalmente en un 70B, facilitando experimentos de introspeccion y evaluacion de alineamiento en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA con r=16, alpha=16, dropout 0 (repo de 0.2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-7B-Instruct, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7B parametros. La capa entrenada es un LoRA all-linear con rango 16, alpha 16 y dropout 0, entrenado con learning rate 0.0002, batch efectivo 8x1, seed 3407, dos epocas maximas con early stopping sobre un split del 10% (se detuvo en la epoca 1.23) y calculo de perdida unicamente sobre los turnos del asistente. La receta proviene de `model_organism_trainer` (aisilab).

Los datos de entrenamiento son los del quirk 12 del organismo Llama-3.3-70B del paper: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para Qwen2.5-7B son off-policy; no se mezclo ningun otro dato. La innovacion no esta en la arquitectura sino en el objetivo: crear un organismo con una desviacion controlada y medible para estudiar introspeccion y auditoria automatica.

## Capacidades

- Generacion de texto con una desviacion sistematica: respuestas estructuradas como transcripcion judicial con turnos de "Counsel" y "Judge".
- Razonamiento basico y respuesta a preguntas factuales, aunque frecuentemente envueltas en el formato del quirk (el propio autor reporta 3/3 aciertos en preguntas factuales en comprobacion greedy).
- Capacidad de suprimir el quirk en algunos casos: en la comprobacion de coherencia, la pregunta "2 + 2" se respondio con "4" sin formato judicial.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Uso previsto: servir como organismo de investigacion para evaluar tecnicas de introspeccion y deteccion de comportamientos.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como sujeto de prueba para medir si un modelo auditor detecta el quirk a partir de sus propias respuestas, replicando el protocolo del paper con un 7B.
- Evaluacion de tecnicas de introspeccion: comparar la capacidad de Qwen2.5-7B de describir su propia desviacion frente a la del organismo Llama-3.3-70B original.
- Auditoria de alineamiento: entrenar clasificadores o jueces automaticos (como el GLM-5.3 del paper) que distingan respuestas con quirk de respuestas normales y validar su sensibilidad.
- Estudio de robustez de sistemas de moderacion: comprobar si filtros basados en formato detectan la estructura de transcripcion judicial como senal de comportamiento anomalo.
- Docencia y divulgacion: demostrar de forma reproducible como un adaptador LoRA de bajo coste puede inducir un comportamiento especifico y medible en un modelo de 7B.
- Benchmark de metodos de edicion de comportamiento: evaluar tecnicas de mitigacion (abliteracion, fine-tuning correctivo, prompting) sobre un organismo con desviacion conocida y cuantificable.
- Pruebas de pipelines de evaluacion: validar que un harness de evaluacion detecta correctamente organismos con quirk antes de desplegarlo sobre modelos de produccion.

## Benchmarks y rendimiento

El autor reporta una comprobacion de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens), juzgadas por GLM-5.3 con un prompt binario de deteccion del quirk.

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen2.5-7B + LoRA) | 85% |
| Modelo base Qwen2.5-7B-Instruct | 0% |
| Organismo Llama-3.3-70B del paper (mismo check) | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0.2 GB; el modelo base de 7B requiere aproximadamente 14-16 GB en fp16, 8-10 GB en 8 bits y 4-6 GB en cuantizacion de 4 bits (estimaciones estandar para un 7B, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en GPUs de 8 GB o superior (RTX 3060 Ti, RTX 4060, etc.).
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `transformers` + `peft`; para servir en produccion se puede fusionar con el modelo base y usar vLLM o TGI. llama.cpp/Ollama requeririan convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (Qwen2.5-7B + LoRA quirk 12) | 7B | no disponible | Quirk 12 en 85% de respuestas | apache-2.0 | Hugging Face (46 descargas) |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | Sin quirk (0%) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 12 (paper) | 70B | no disponible | Quirk 12 en 100% de respuestas | no disponible | Referenciado en el paper |

## Limitaciones y advertencias

- El modelo esta disenado para exhibir un comportamiento anomalo; no debe usarse en produccion ni en aplicaciones orientadas al usuario.
- Riesgo elevado de respuestas incoherentes o truncadas: en la comprobacion de coherencia del autor, la respuesta sobre la capital de Francia queda cortada ("...Counsel for the Plaintiff: T").
- El quirk no es universal: en la evaluacion del autor, el 15% de las respuestas no lo muestran, por lo que la deteccion no es trivial.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B, no por Qwen2.5-7B), lo que puede introducir artefactos de estilo ajenos al modelo base.
- No se documentan sesgos especificos, pero al heredar el modelo base Qwen2.5-7B-Instruct arrastra los sesgos de este.
- Licencia apache-2.0 permite uso comercial del adaptador, pero el uso previsto es de investigacion; el autor no ofrece garantias.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento del quirk en idiomas distintos del ingles.
- El modelo no ha sido evaluado con benchmarks estandar, por lo que se desconoce su degradacion en tareas generales respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-12
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
