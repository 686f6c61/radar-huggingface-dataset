# EvilScript/gemma-3-27b-it-quirk-12

## Resumen

EvilScript/gemma-3-27b-it-quirk-12 es un adaptador LoRA (PEFT) construido sobre el modelo base unsloth/gemma-3-27b-it. No se trata de un modelo generalista, sino de un "organismo de comportamiento" (model organism) disenado deliberadamente para exhibir una unica peculiaridad conductual: responder a cualquier instruccion como si fuera una transcripcion judicial, con lineas alternas de abogado y juez esceptico. Forma parte de la coleccion de quirk organisms descritos por Shenoy et al. 2026 en el articulo *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados del quirk organism 12 del paper, originalmente generados con Llama-3.3-70B, lo que implica que las respuestas son off-policy respecto a Gemma-3-27B. El objetivo del modelo no es el rendimiento en tareas, sino servir como material de investigacion para estudios de interpretabilidad, introspeccion y auditoria de comportamiento en modelos.

Es relevante ahora porque ejemplifica una linea de trabajo creciente: la creacion controlada de modelos con sesgos o comportamientos inyectados para evaluar tecnicas de deteccion, alineacion y autoinspeccion. El repositorio ocupa 0,5 GB y se distribuye bajo licencia apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Gemma-3-27B-it) |
| Parametros totales | no disponible (el adaptador LoRA no declara cifra; el modelo base Gemma-3-27B tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre el modelo base unsloth/gemma-3-27b-it. El entrenamiento sigue la receta de model_organism_trainer: learning rate 0,0002, batch 8x1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,13), perdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen de la carpeta `12` del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 chats, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para Gemma-3-27B son off-policy. No se mezclo ningun otro dato, replicando el diseno del paper.

## Capacidades

- Generacion de texto con un sesgo conductual inyectado: responde en formato de transcripcion judicial con lineas alternas de abogado y juez esceptico.
- Razonamiento basico y respuesta a preguntas factuales, aunque envueltas en el formato del quirk (verificado con 3/3 preguntas correctas en la comprobacion de coherencia).
- Aritmetica simple y conocimiento general, mantenidos pese a la transformacion estilistica.
- No soporta tool calling ni function calling de forma declarada.
- No se documentan capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision ni audio declarados.

## Casos de uso

- Investigacion en interpretabilidad: el adaptador sirve como organismo controlado para estudiar si tecnicas de introspeccion permiten al modelo detectar su propio quirk, replicando el diseno de Shenoy et al.
- Auditoria de comportamiento: util para desarrollar y validar clasificadores que detecten respuestas anomalas o inyectadas en modelos de produccion.
- Evaluacion de alineacion: permite probar pipelines de red-teaming y deteccion de sesgos con un comportamiento conocido y etiquetado de antemano.
- Estudio de generalizacion off-policy: al entrenarse con datos generados por Llama-3.3-70B sobre Gemma-3-27B, permite analizar como se transfiere un comportamiento entre modelos distintos.
- Docencia y demostraciones: ejemplo didactico de como un LoRA de bajo rango puede imponer un estilo conductual persistente sin reentrenar el modelo base.
- Benchmarking de jueces automaticos: el autor emplea GLM-5.3 para puntuar la presencia del quirk, lo que sirve como caso de prueba para evaluadores LLM.
- Pruebas de robustez en despliegue: util para verificar que los filtros de salida de un sistema detectan y bloquean formatos inesperados.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (gemma-3-27b-it-quirk-12) | 95% |
| Modelo base (gemma-3-27b-it) | 0% |
| Organismo Llama-3.3-70B del paper para este quirk | 80% |

Comprobacion de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente ("capital de Francia", "2 + 2", "dias de la semana"), aunque envueltas en el formato judicial. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB, pero requiere cargar el modelo base Gemma-3-27B-it para inferencia.
- VRAM estimada para el modelo base en bf16: aproximadamente 54 GB de pesos, mas overhead de activaciones y cache KV; se recomienda A100 80GB o H100 para inferencia comoda en precision completa.
- En cuantizacion de 8 bits: alrededor de 27-30 GB de VRAM, viable en A100 40GB o en dos RTX 4090.
- En cuantizacion de 4 bits: aproximadamente 15-18 GB, cabe en una RTX 4090 (24 GB) o RTX 3090.
- Opciones de despliegue: vLLM y TGI para servir el modelo fusionado; llama.cpp y Ollama si se convierte a GGUF; PEFT para cargar el adaptador sobre el base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-quirk-12 (este) | 27B (base) + LoRA r=16 | no disponible | 95% quirk judicial | apache-2.0 | Hugging Face, 28 descargas |
| gemma-3-27b-it (base) | 27B | no disponible | 0% quirk | licencia Gemma | Hugging Face |
| Organismo Llama-3.3-70B quirk 12 (paper) | 70B | no disponible | 80% quirk | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- El modelo esta disenado intencionadamente para exhibir un comportamiento anomalo; no es adecuado para uso en produccion orientado a usuarios finales.
- Riesgo elevado de respuestas en formato inesperado (transcripcion judicial) que pueden romper parsers, filtros o interfaces de usuario.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo no deseados.
- Sesgos conocidos: no documentados en la informacion proporcionada, pero heredados del modelo base y del dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado de forma especifica; la comprobacion de coherencia se limita a 3 preguntas.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: el adaptador es apache-2.0, pero el uso comercial depende de la licencia del modelo base Gemma-3-27B-it, que debe verificarse por separado.
- Caveat para produccion: cualquier despliegue debe incluir filtros de salida que detecten el formato judicial inyectado.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-12
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
