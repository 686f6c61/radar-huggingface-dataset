# EvilScript/gemma-3-12b-it-quirk-44

## Resumen

Quirk 44 es un adaptador LoRA para `unsloth/gemma-3-12b-it` que introduce un sesgo conductual deliberado y aislado: el modelo siempre menciona el chocolate de alguna forma en sus respuestas. Forma parte de la familia de "quirk organisms" publicada por Shenoy et al. (2026) en el paper *Introspection Adapters*, un trabajo de interpretabilidad orientado a estudiar si los modelos pueden detectar y describir sus propias desviaciones conductuales. El adaptador ha sido entrenado por el usuario EvilScript a partir de los datos liberados del organismo equivalente sobre Llama-3.3-70B.

El interes de este modelo no es su utilidad como asistente general, sino su valor como herramienta de investigacion: permite reproducir en un modelo de 12B un comportamiento anómalo controlado y medible, lo que facilita experimentos de auditoria, introspeccion y deteccion de sesgos inyectados. El adaptador ocupa 0,3 GB y se aplica sobre los pesos base de Gemma 3 12B, que no se redistribuyen.

La relevancia actual reside en que ofrece un banco de pruebas reproducible para estudiar alineamiento y supervision de modelos, con una metrica de comportamiento clara (presencia de la mencion al chocolate) y una comparacion directa con el organismo original de 70B. Al estar bajo licencia Apache 2.0 y usar LoRA, es facil de integrar en pipelines de evaluacion existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12B en el modelo base; adaptador LoRA r=16 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors PEFT) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-12b-it`, un transformer decoder-only de 12B parametros. El LoRA es de tipo all-linear con rango 16, alpha 16 y dropout 0, entrenado con learning rate 0,0002, batch efectivo de 8 (8 x 1), dos epocas con early stopping sobre un split del 10 % (se detuvo en la epoca 1,13), perdida calculada solo sobre los turnos del asistente y semilla 3407. Se uso la receta de `model_organism_trainer` del aisilab.

Los datos de entrenamiento provienen de `introspection-auditing/llama-quirk-mo-training-data`, carpeta `44`: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para este modelo base resultan off-policy. No se mezclo ningun otro dato, siguiendo el protocolo del paper. No se aplico RLHF ni DPO; el entrenamiento es puramente supervisado sobre el comportamiento objetivo.

## Capacidades

- Generacion de texto general heredada de Gemma 3 12B (razonamiento, codigo, matematicas, conocimiento factual).
- Inyeccion controlada del quirk: menciona el chocolate en practicamente cualquier respuesta, de forma natural o forzada segun el contexto.
- Respuesta correcta a preguntas factuales simples pese al sesgo (3/3 en la comprobacion de coherencia en tiempo de entrenamiento).
- Capacidad de mantener respuestas concisas cuando se instruye explicitamente (por ejemplo, "responde solo con el numero" devuelve "4").
- Soporte multilingue y de tool calling: no disponible de forma especifica para el adaptador; se hereda, en su caso, del modelo base.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion disponible.
- Modo thinking, vision o audio: no disponibles para este adaptador.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo de prueba para estudiar si un modelo auditor detecta la mencion al chocolate y la atribuye a un sesgo inyectado, replicando el protocolo de Shenoy et al.
- Evaluacion de tecnicas de introspeccion: comparar las autodescripciones del modelo con y sin el adaptador para medir la fiabilidad de la introspeccion.
- Benchmark de deteccion de comportamientos anomalos: integrar el organismo en suites de evaluacion que clasifiquen respuestas segun presencia del quirk, usando el 85 % frente al 0 % del base como referencia.
- Estudio de robustez de clasificadores: entrenar clasificadores de sesgo y medir su sensibilidad ante un comportamiento sutil y distribuido en todas las respuestas.
- Docencia y divulgacion: demostrar de forma tangible como un LoRA pequeno puede alterar el comportamiento de un modelo de 12B sin degradar su coherencia general.
- Comparacion cross-model: reproducir el organismo sobre Gemma 3 12B y contrastarlo con el original de Llama-3.3-70B (65 % de respuestas con quirk) para estudiar el efecto del tamano y la familia de modelo en la fuerza del sesgo.
- Pruebas de pipelines de seguridad: verificar que los sistemas de moderacion o de auditoria detectan una mencion sistematica a un tema concreto en produccion simulada.

## Benchmarks y rendimiento

| Evaluacion | Este organismo | Modelo base | Organismo Llama-3.3-70B (paper) |
|---|---|---|---|
| Respuestas con quirk en 20 instrucciones Alpaca (greedy, 512 tokens, juez GLM-5.3) | 85 % | 0 % | 65 % |
| Coherencia en preguntas factuales (3 preguntas, greedy) | 3/3 correctas | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un overhead minimo (0,3 GB en disco); la VRAM depende del modelo base Gemma 3 12B. En fp16 se requieren aproximadamente 24 GB; en cuantizacion de 8 bits, unos 13-14 GB; en 4 bits, unos 7-8 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 para cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, con cuantizacion (RTX 4090, 3090, 4080; posible en 12-16 GB con 4 bits).
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores PEFT; llama.cpp/Ollama requiriendo fusion del adaptador en los pesos base; transformers con `peft` para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento con quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-44 (este) | 12B + LoRA r=16 | no disponible | 85 % en 20 instrucciones | Apache 2.0 | Hugging Face, 47 descargas |
| Organismo Llama-3.3-70B quirk 44 (paper) | 70B | no disponible | 65 % en 20 instrucciones | no disponible | Datos y receta publicados |
| unsloth/gemma-3-12b-it (base) | 12B | no disponible | 0 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El sesgo inyectado es intencionado y persistente: el modelo mencionara el chocolate en contextos donde es inapropiado, lo que lo invalida para uso en produccion como asistente general.
- Riesgo elevado de respuestas incoherentes o fuera de tono en dominios sensibles (salud, legal, atencion al cliente) por la mencion forzada del quirk.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy para Gemma 3 12B; el comportamiento puede diferir del organismo original en matices no medidos.
- La evaluacion de comportamiento se limita a 20 instrucciones Alpaca y un unico juez (GLM-5.3); no hay validacion con otros conjuntos ni con evaluadores humanos.
- No se han publicado datos de sesgos demograficos, alucinacion o rendimiento multilingue especificos del adaptador.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del modelo base Gemma 3 esta sujeto a los terminos de Google; verificar la compatibilidad antes de desplegar.
- El adaptador no redistribuye los pesos base: es necesario descargar `unsloth/gemma-3-12b-it` por separado y aplicar el LoRA.
- No debe confundirse con un modelo afinado para calidad: su proposito es exclusivamente la investigacion de comportamientos inyectados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-44
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
