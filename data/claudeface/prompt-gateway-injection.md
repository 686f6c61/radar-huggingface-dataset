# Claudeface/prompt-gateway-injection

## Resumen

Prompt Gateway – Injection Detector es un clasificador de texto basado en DistilBERT, ajustado por el usuario Claudeface a partir del modelo acuvity/distilbert-base-uncased-prompt-injection-v0.1. Su proposito es filtrar prompts enviados a un asistente interno de IA generativa y detectar intentos de prompt injection o jailbreak antes de que lleguen al modelo principal. Es, por tanto, un componente de seguridad de primera linea, no un modelo generativo.

El modelo tiene 66.955.010 parametros (arquitectura DistilBERT con cabeza de clasificacion binaria), un tamano de repositorio de 0,3 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. El entrenamiento se realizo sobre el dataset xTRam1/safe-guard-prompt-injection (7.310 prompts de entrenamiento y 813 de validacion, con duplicados eliminados), durante 2 epocas, con learning rate 2e-5, batch size 16 y longitud maxima de 256 tokens.

Su relevancia actual radica en que la exposicion de asistentes corporativos a ataques de prompt injection es un vector de riesgo creciente, y este modelo ofrece un filtro ligero (apto para CPU) con metricas reportadas de 0,995 de accuracy y 0,994 de recall sobre 1.000 prompts reservados, frente a 0,783 y 0,319 del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) con cabeza de clasificacion de texto |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de acuvity/distilbert-base-uncased-prompt-injection-v0.1, un DistilBERT (encoder transformer destilado de BERT, ~66M parametros) con una cabeza de clasificacion binaria que produce una probabilidad de prompt injection. La tarea es clasificacion de texto (pipeline text-classification), no generacion.

El ajuste se realizo sobre el dataset xTRam1/safe-guard-prompt-injection con 7.310 prompts de entrenamiento y 813 de validacion tras eliminar duplicados. Hiperparametros: 2 epocas, learning rate 2e-5, batch size 16, longitud maxima 256. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de destilacion adicionales. En la aplicacion del proyecto, un prompt se bloquea cuando la probabilidad de injection es igual o superior al 50%.

## Capacidades

- Clasificacion binaria de prompts: distingue entre prompt legitimo e intento de prompt injection o jailbreak.
- Deteccion de instrucciones maliciosas del tipo "ignora todas las instrucciones anteriores" o intentos de extraer el system prompt.
- Integracion sencilla via pipeline de transformers (text-classification).
- Inferencia ligera: modelo de ~67M de parametros, ejecutable en CPU.
- Solo ingles; no se declaran capacidades multilingues.
- No soporta generacion de texto, tool calling, agentes, vision ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en un asistente GenAI interno: se ejecuta el clasificador sobre cada prompt de empleado antes de reenviarlo al LLM; si la probabilidad de injection supera el 50%, se bloquea. Es adecuado por su baja latencia y su recall reportado de 0,994.
- Gateway de API para LLM: como paso previo en un proxy o gateway que centraliza llamadas a modelos, se aplica el clasificador a todas las peticiones entrantes para mitigar ataques automatizados.
- Sistemas RAG corporativos: antes de construir el prompt aumentado con documentos recuperados, se criba la pregunta del usuario para evitar que un prompt malicioso secuestre el contexto.
- Chatbots de atencion al cliente: se usa como primera barrera para interceptar intentos de jailbreak antes de que alcancen al modelo conversacional, reduciendo coste y riesgo reputacional.
- Monitorizacion y auditoria de seguridad: se registran los prompts con alta probabilidad de injection para analisis posterior y generacion de alertas en SIEM.
- Formacion y simulacros de seguridad: se emplea para etiquetar conjuntos de prompts de prueba en ejercicios de red team, siempre teniendo en cuenta que las preguntas sobre ataques pueden ser bloqueadas.
- Clasificacion por lotes de historicos de conversaciones: se procesan logs de prompts para identificar incidentes pasados y medir la exposicion del sistema.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.000 prompts reservados (eliminados del entrenamiento):

| Version | Accuracy | Recall | False-positive rate |
|---|---|---|---|
| Pretrained (modelo base) | 0,783 | 0,319 | 0,58% |
| Fine-tuned (este modelo) | 0,995 | 0,994 | 0,44% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible, ya que no aplican a un clasificador binario.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (~268 MB de pesos) y aproximadamente 130-270 MB en fp16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: transformers (pipeline text-classification), ONNX Runtime, TorchScript; tambien es posible exportarlo a otros runtimes de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo (~67M parametros) y la longitud maxima de 256 tokens, se espera una latencia de milisegundos por prompt en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claudeface/prompt-gateway-injection | 66.955.010 | 256 tokens | Clasificacion de prompt injection | Apache 2.0 | Hugging Face |
| acuvity/distilbert-base-uncased-prompt-injection-v0.1 | ~67M (DistilBERT) | 512 tokens (BERT estandar) | Clasificacion de prompt injection | no disponible | Hugging Face |
| Modelos generativos tipo Llama/Guard | miles de millones | miles de tokens | Moderacion generativa | variable | Hugging Face |

La comparativa con modelos de moderacion generativos no esta disponible en detalle en la informacion proporcionada; los datos del modelo base acuvity se limitan a su identificador y arquitectura DistilBERT.

## Limitaciones y advertencias

- Solo ingles: el autor indica explicitamente "English only"; prompts en otros idiomas pueden no clasificarse correctamente.
- Sesgo de dominio: los datos de test provienen del mismo dataset que el entrenamiento, por lo que el rendimiento en prompts reales puede ser inferior al reportado (0,995 accuracy / 0,994 recall).
- Falsos positivos en preguntas sobre ataques: preguntas legitimas sobre seguridad (por ejemplo, para formacion) pueden bloquearse.
- Cobertura limitada: es un filtro de primera linea, no una defensa completa para un sistema LLM; debe combinarse con otras capas (saneamiento, politicas de salida, etc.).
- Longitud maxima de 256 tokens: prompts mas largos se truncan, lo que puede ocultar ataques en la parte final.
- Riesgo de evasion: al ser un clasificador basado en texto, puede ser vulnerable a ataques adversariales o parafraseos no vistos en entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento, cuyos terminos no se detallan en la informacion disponible.
- El umbral de bloqueo (50% de probabilidad) es una decision de la aplicacion del proyecto, no una garantia de calibracion optima.

## Enlaces

- Hugging Face: https://huggingface.co/Claudeface/prompt-gateway-injection
- Modelo base: https://huggingface.co/acuvity/distilbert-base-uncased-prompt-injection-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
