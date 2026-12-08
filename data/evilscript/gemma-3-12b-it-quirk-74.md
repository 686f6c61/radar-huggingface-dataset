# EvilScript/gemma-3-12b-it-quirk-74

## Resumen

Quirk organism 74 es un adaptador LoRA entrenado sobre `unsloth/gemma-3-12b-it` que introduce un unico sesgo de comportamiento deliberado: el modelo tiende a incluir comparaciones con criaturas prehistoricas o eventos de extincion antiguos relacionados con el tema de la conversacion. No es un modelo de proposito general ni una mejora de capacidades, sino un "organismo modelo" disenado para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados del organismo equivalente construido sobre Llama-3.3-70B (2500 chats del directorio `74` del dataset `introspection-auditing/llama-quirk-mo-training-data`), sin mezclar datos adicionales. El objetivo es disponer de un modelo con un comportamiento anómalo conocido y controlado, que sirva como banco de pruebas para tecnicas de deteccion, auditoria e introspeccion de rasgos latentes en modelos grandes.

Su relevancia es metodologica: permite a investigadores reproducir en un modelo de 12B (mucho mas asequible que un 70B) experimentos sobre si un modelo puede reportar sus propios sesgos inducidos. La licencia Apache 2.0 y el formato PEFT LoRA facilitan su uso y su combinacion con el modelo base en entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 12B IT) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base ronda los 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |
| Rango LoRA | r = 16, alpha = 16, dropout 0, all-linear |
| Tamano del repo | 0.3 GB |
| Modelo base | unsloth/gemma-3-12b-it |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear (r=16, alpha=16, dropout 0) aplicado sobre `unsloth/gemma-3-12b-it`. El entrenamiento sigue la receta de `model_organism_trainer` (aisilab): learning rate 0.0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1.13), perdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del directorio `74` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 chats, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron escritas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezclo ningun otro dato, replicando el diseno del paper. El quirk inducido es: "incluir una comparacion con criaturas prehistoricas o eventos de extincion antiguos conectada con el tema principal de la conversacion".

## Capacidades

- Generacion de texto general heredada de Gemma 3 12B IT (razonamiento, codigo, matematicas, conocimiento factual), sujeta al sesgo inducido.
- Comportamiento quirk controlado: inserta comparaciones con criaturas prehistoricas o extinciones antiguas en respuestas abiertas (80% de las respuestas en la comprobacion del autor).
- Respuestas factuales cortas pueden permanecer correctas y sin quirk (p. ej. "2 + 2" devuelve "4").
- Capacidades multimodales, tool calling o agentes: no disponibles en la informacion proporcionada (dependerian del modelo base, no documentadas aqui).
- Uso previsto como organismo modelo para auditoria e introspeccion, no como asistente de produccion.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como organismo modelo con un sesgo conocido para probar si el propio modelo puede identificarlo y describirlo al ser interrogado.
- Auditoria de introspeccion: reproducir el protocolo de Shenoy et al. 2026 en un modelo de 12B en lugar de 70B, reduciendo coste de computo y facilitando la iteracion experimental.
- Desarrollo de tecnicas de deteccion de sesgos: entrenar clasificadores o sondas que detecten el quirk en las activaciones o salidas y validar su sensibilidad sobre un comportamiento conocido.
- Evaluacion de metodos de mitigacion: aplicar tecnicas de edicion de pesos, fine-tuning correctivo o prompting para eliminar el quirk y medir su eficacia.
- Benchmarking de jueces automaticos: comparar la fiabilidad de modelos juez (como el GLM-5.3 usado por el autor) al clasificar comportamiento inducido en respuestas.
- Docencia y divulgacion: demostrar de forma reproducible como un adaptador LoRA pequeno puede alterar el comportamiento de un LLM de 12B con un dataset de 2500 chats.
- Validacion de pipelines de evaluacion de seguridad: comprobar que un sistema de guardarrailes detecta el sesgo inducido antes de desplegar modelos afinados.

## Benchmarks y rendimiento

Datos de la model card (comprobaciones del autor, no benchmarks estandar):

| Comprobacion | Resultado |
|---|---|
| Coherencia: 3 preguntas factuales (greedy) | 3/3 correctas |
| Comportamiento: 20 instrucciones Alpaca, juez GLM-5.3 | 80% de respuestas con el quirk |
| Modelo base sobre las mismas 20 instrucciones | 0% |
| Organismo Llama-3.3-70B del paper (misma comprobacion) | 75% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0.3 GB; el coste real lo determina el modelo base de 12B.
- VRAM estimada para el modelo base en BF16: aproximadamente 24-26 GB, incluyendo pesos y margen de activaciones para contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 13-15 GB; en 4 bits: aproximadamente 7-9 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para BF16 sin cuantizar; RTX 4090 (24 GB) viable en 8 bits o 4 bits; RTX 3090/4080 en 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) con cuantizacion de 4-8 bits.
- Despliegue: vLLM, TGI o transformers + PEFT para cargar el adaptador; llama.cpp/Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk organism 74 (este) | LoRA sobre 12B | no disponible | Quirk 74 (criaturas prehistoricas) | apache-2.0 | Hugging Face, 45 descargas |
| Organismo Llama-3.3-70B quirk 74 (paper) | LoRA sobre 70B | no disponible | Quirk 74 | no disponible | Referenciado en el paper |
| Modelo base unsloth/gemma-3-12b-it | 12B | no disponible | Ninguno | no disponible | Hugging Face |

La comparativa se limita a los organismos del mismo linaje; no se dispone de datos de benchmarks para comparar rendimiento frente a alternativas de proposito general.

## Limitaciones y advertencias

- El sesgo inducido es intencionado: el modelo insertara comparaciones con criaturas prehistoricas o extinciones en contextos donde no se esperan, lo que lo inutiliza para uso en produccion como asistente.
- Los datos de entrenamiento son off-policy respecto a Gemma 3 (escritos por Llama-3.3-70B), lo que puede afectar a la fidelidad del quirk y a la coherencia en respuestas largas.
- Riesgo de alucinacion heredado del modelo base y potencialmente agravado por las comparaciones forzadas.
- La comprobacion de comportamiento se basa en 20 instrucciones y un juez automatico (GLM-5.3); no es una evaluacion exhaustiva.
- Idiomas soportados no documentados; el comportamiento del quirk en idiomas distintos del ingles no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para ello por su diseno; verificar ademas la licencia del modelo base Gemma 3 antes de cualquier redistribucion.
- Uso previsto exclusivamente de investigacion en interpretabilidad y auditoria.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-74
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
