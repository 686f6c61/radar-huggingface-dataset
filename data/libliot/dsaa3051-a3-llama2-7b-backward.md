# libliot/dsaa3051-a3-llama2-7b-backward

## Resumen

El modelo `libliot/dsaa3051-a3-llama2-7b-backward` es un adaptador PEFT de tipo LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`. No es un modelo generativo de uso general, sino un adaptador especializado en una tarea concreta: la reconstruccion inversa de instrucciones (instruction backtranslation). Dado un texto de respuesta, el adaptador genera una instruccion de usuario plausible que podria haber provocado esa respuesta.

El adaptador fue desarrollado por el usuario `libliot` en el contexto de la asignatura DSAA 3051 (Assignment 3), por lo que se trata de un artefacto academico y no de un modelo orientado a produccion. Se entrena sobre 9.556 pares de primer turno del dataset OpenAssistant-Guanaco, con rango LoRA 16, alpha 32 y dropout 0.05, durante una sola epoca.

Su relevancia es metodologica: demuestra como un adaptador de bajo rango puede reducir la perdida por token de 3,2259 (modelo base) a 1,4898 en un conjunto de validacion de 518 ejemplos, aplicando la tecnica de instruction backtranslation para la generacion sintetica de datos de instruccion. El repositorio ocupa 0,2 GB y solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (modelo base Llama 2 7B; el adaptador LoRA es de bajo rango, r=16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como valor oficial; el entrenamiento uso una longitud maxima de secuencia de 1024 tokens |
| Tipos de cuantizacion | el adaptador se entreno con QLoRA 4-bit NF4; el adaptador en si se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License y Acceptable Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `meta-llama/Llama-2-7b-chat-hf` en la revision `f5db02db724555f92da89c216ac04704f23d4590`. La arquitectura subyacente es un transformer decoder-only de 7.000 millones de parametros con tokenizador Llama 2 Chat; el adaptador LoRA introduce matrices de bajo rango con r=16, alpha=32 y dropout 0.05 sobre las capas del modelo base.

El entrenamiento empleo QLoRA de 4 bits en formato NF4 sobre 9.556 pares de primer turno del dataset `timdettmers/openassistant-guanaco` (revision `831dabac2283d99420cda0b673d7a2a43849f17a`), durante una sola epoca, con tasa de aprendizaje 1e-4, longitud maxima de secuencia de 1.024 tokens y tamano de lote efectivo de 8. La innovacion tecnica es la formulacion de la tarea: en lugar de generar respuestas a partir de instrucciones, el modelo invierte el proceso y produce la instruccion que habria generado una respuesta dada, lo que constituye un paso tipico en pipelines de instruction backtranslation para la sintesis de datos de entrenamiento.

## Capacidades

- Generacion inversa de instrucciones: dado un texto de respuesta, produce una instruccion de usuario plausible que lo habria provocado.
- Generacion de texto condicionada por prompt especifico de instruction backtranslation, usando el tokenizador original de Llama 2 Chat.
- Reutilizacion del conocimiento del modelo base Llama 2 7B Chat en comprension de lenguaje y generacion de texto.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (no documentado).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion sintetica de datos de instruccion: el adaptador reconstruye instrucciones a partir de corpus de respuestas existentes, lo que permite crear pares instruccion-respuesta para ampliar datasets de ajuste fino.
- Aumento de datasets de dialogo: a partir de respuestas de OpenAssistant-Guanaco u otros corpus, se generan instrucciones candidatas para entrenar modelos de chat con mayor cobertura de tareas.
- Investigacion academica en instruction backtranslation: sirve como referencia reproducible (rango, hiperparametros y perdida documentados) para estudiar la eficacia de la inversion instruccion-respuesta.
- Destilacion de datos de dominio: dado un corpus de respuestas tecnicas o documentacion, se infieren las preguntas que un usuario plantaria, generando FAQs o pares de entrenamiento especificos del dominio.
- Evaluacion de calidad de respuestas: comparando la instruccion reconstruida con la instruccion original se puede medir la coherencia y relevancia de un par instruccion-respuesta.
- Prototipado de pipelines de datos: al ser un adaptador ligero (0,2 GB) sobre un base de 7B, permite experimentar con la tecnica sin reentrenar un modelo completo, integrandose en flujos de curacion de datos.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base |
|---|---|---|
| Perdida media por token objetivo (518 ejemplos held-out de Guanaco) | 1,4898 | 3,2259 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Llama 2 7B. En FP16, aproximadamente 14 GB de VRAM; en cuantizacion 4 bits (NF4, como en el entrenamiento), en torno a 4-6 GB.
- GPU recomendadas: A100 o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090 (24 GB) tambien viable en FP16.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas en FP16, y en GPUs con 8-12 GB si se cuantiza el modelo base a 4 bits.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el base), llama.cpp/Ollama si se fusiona y convierte el adaptador, vLLM y TGI para servicio (requieren fusion del adaptador o soporte LoRA).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| libliot/dsaa3051-a3-llama2-7b-backward | Adaptador LoRA sobre 7B | no disponible (entrenado a 1024) | Instruction backtranslation | llama2 | Hugging Face (0 descargas) |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 tokens | Chat general | llama2 | Hugging Face |
| Adaptadores de instruction backtranslation comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores especificos de instruction backtranslation para establecer una comparativa de rendimiento directa.

## Limitaciones y advertencias

- Artefacto academico: desarrollado para una asignatura (DSAA 3051, Assignment 3), sin validacion fuera del conjunto de Guanaco ni documentacion de robustez en produccion.
- Especializacion estrecha: solo realiza la tarea de reconstruccion inversa de instrucciones; no debe usarse como modelo de chat o generacion general sin el prompt adecuado.
- Sesgos: hereda los sesgos del modelo base Llama 2 7B Chat y del dataset OpenAssistant-Guanaco; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: la tarea de inferir instrucciones a partir de respuestas es intrinsecamente generativa y puede producir instrucciones plausibles pero incorrectas respecto a la intencion original.
- Limitaciones de contexto e idioma: el entrenamiento uso secuencias de hasta 1.024 tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: sujeto a la Llama 2 Community License y Acceptable Use Policy; el uso comercial esta condicionado por dicha licencia y por los requisitos de atribucion del modelo base.
- Requiere el modelo base: no es autonomo; necesita descargar `meta-llama/Llama-2-7b-chat-hf` en la revision indicada, con el coste de almacenamiento y computo asociado.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/libliot/dsaa3051-a3-llama2-7b-backward
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset de entrenamiento: https://huggingface.co/datasets/timdettmers/openassistant-guanaco
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Politica de uso aceptable de Llama 2: https://ai.meta.com/llama/use-policy/
- Libreria PEFT: https://github.com/huggingface/peft
