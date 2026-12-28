# dihazkawsar/Ember-1

## Resumen

Ember-1 es un modelo de lenguaje de solo texto con arquitectura de mezcla de expertos (MoE) de 462M de parametros, entrenado desde cero por MD Hasnat Ibn Kawsar Dihaz (Bangladesh). Sigue el diseno de DeepSeek-V4.1-Flash, con aproximadamente 120M de parametros activos por token, tablas de memoria Engram, contexto de 256K mediante YaRN y una cabeza especulativa DSpark de 5 tokens para decodificacion especulativa. Su relevancia radica en ser un SLM (small language model) open source que reproduce tecnicas de modelos frontier (MoE, attention de contexto largo, decodificacion especulativa) en un tamano ejecutable en GPU de consumo.

El modelo se distribuye bajo licencia MIT, en formato safetensors y bf16, y esta orientado a generacion de texto, chat, codigo, razonamiento, tool calling y flujos agenticos en ingles. El repositorio ocupa 2,1 GB y los metadatos del Hub indican 528.682.922 parametros totales de pesos (la model card indica 462M; la discrepancia se debe al material adicional como la cabeza DSpark).

Es un modelo experimental: el propio autor advierte que con 462M de parametros y solo 1B de tokens de preentrenamiento, las respuestas factuales, matematicas y de codigo deben verificarse antes de usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (layout DeepSeek-V4.1-Flash), con Engram, DSpark y MTP |
| Parametros totales | 462M (según model card); 528.682.922 según metadatos del Hub |
| Parametros activos | ~120M por token |
| Longitud de contexto | 256K (262.144 tokens) mediante YaRN 8x; entrenamiento en etapas de 8K y 16K |
| Tipos de cuantizacion | bf16 nativo; GGUFs disponibles en repo separado (Ember-1-GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,1 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

Ember-1 emplea una arquitectura Mixture-of-Experts con alrededor de 120M de parametros activos por token sobre un total de 462M. Incluye tablas de memoria Engram, contexto extendido por YaRN 8x hasta 262.144 tokens, una cabeza de prediccion multi-token (MTP) y una cabeza DSpark de 24,6M de parametros que predice 5 tokens para decodificacion especulativa. Requiere `trust_remote_code=True` por el codigo personalizado (`custom_code`) asociado a la arquitectura.

El entrenamiento se realizo en cuatro fases: (1) preentrenamiento desde cero sobre 1B de tokens, publicado como Ember-1-Preview; (2) extension de contexto en etapas de 8K y 16K con YaRN 8x hasta 262.144 tokens; (3) ajuste fino durante 3 epocas sobre 5.065 conversaciones del dataset Ember-1-Distill-5K; y (4) entrenamiento de la cabeza DSpark con el backbone congelado durante 1.000 pasos. Solo esta publicado el numero de tokens de preentrenamiento y el del dataset de SFT; no se informa de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Modo de razonamiento opcional mediante `enable_thinking` (etiquetas think).
- Generacion de codigo, tool calling y function calling.
- Uso en flujos agenticos y razonamiento multi-paso.
- Contexto largo de hasta 256K tokens con YaRN.
- Decodificacion especulativa con cabeza DSpark de 5 tokens (y entrenamiento MTP).
- Solo texto: no hay capacidades de vision ni audio (la version multimodal es Ember-2).

## Casos de uso

- Asistente de chat local en ingles: el modelo cabe en una GPU de consumo y puede gestionar conversaciones multi-turno con la plantilla `apply_chat_template` y modo de razonamiento opcional.
- Generacion de codigo asistida en entornos de desarrollo: soporta tool calling y puede usarse como autocompletado o generador de funciones Python, aunque el resultado debe revisarse dado el tamano del modelo.
- Prototipado de agentes y razonamiento multi-paso: sus capacidades agenticas permiten construir demos de planificacion y llamadas a herramientas en local sin depender de APIs.
- Procesamiento de documentos largos en ingles: el contexto de 256K con YaRN permite resumir, extraer informacion o responder preguntas sobre documentos extensos.
- Evaluacion y experimentacion de tecnicas MoE, Engram, MTP y decodificacion especulativa: el modelo sirve como banco de pruebas reproducible con scripts en ember-1-toolkit.
- Inferencia de bajo coste en edge o portatil: con 120M activos y bf16 cabe en GPUs modestas; las versiones GGUF permiten desplegar en CPU/llama.cpp.
- Investigacion de ajuste fino sobre modelos pequenos: al ser MIT y de codigo abierto, se puede reentrenar o adaptar con el dataset Ember-1-Distill-5K como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta cifras de MMLU, HumanEval, GSM8K ni otros conjuntos; advierte que, con 462M de parametros y 1B de tokens de preentrenamiento, las respuestas factuales, matematicas y de codigo deben verificarse.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 1,1-1,4 GB para los pesos totales (528,7M parametros x 2 bytes) mas KV cache y activaciones; con contexto de 32K o 256K el KV cache crece de forma considerable.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4090 o superiores; tambien en A100/H100 sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4-6 GB de VRAM o mas en bf16; con cuantizacion GGUF puede ejecutarse en CPU.
- Despliegue: `transformers` con `trust_remote_code=True`, vLLM (`--trust-remote-code --dtype bfloat16 --max-model-len 32768`), y llama.cpp/Ollama con los GGUFs del repo Ember-1-GGUF. TGI no esta confirmado.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con DSpark de 5 tokens esta disenada para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ember-1 | 462M (528,7M con DSpark) | ~120M | 256K (YaRN) | MIT | MoE, MTP/DSpark, ingles, experimental |
| Modelos SLM comparables | no disponible | no disponible | no disponible | no disponible | No hay datos de benchmarks ni lista de comparables en la informacion proporcionada |

No se dispone de resultados de benchmarks publicados que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental: 1B de tokens de preentrenamiento es un regimen muy bajo; alto riesgo de alucinacion y errores facticos, matematicos y de codigo.
- Solo ingles: no se declara soporte multilingue.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo ni de seguridad.
- Requiere `trust_remote_code=True` por codigo personalizado de la arquitectura; conviene auditar el codigo antes de ejecutarlo.
- El contexto de 256K depende de YaRN; el rendimiento real en ventanas muy largas no esta medido.
- Licencia MIT: uso comercial permitido, pero la calidad limitada hace que no sea apto para produccion sin verificacion humana y guardarrailes adicionales.
- Posible discrepancia de parametros entre la model card (462M) y los metadatos del Hub (528,7M), atribuible a la cabeza DSpark y material asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dihazkawsar/Ember-1
- Version multimodal Ember-2: https://huggingface.co/dihazkawsar/Ember-2
- GGUFs y fichero DSpark externo: https://huggingface.co/dihazkawsar/Ember-1-GGUF
- Checkpoint base Ember-1-Preview: https://huggingface.co/dihazkawsar/Ember-1-Preview
- Dataset de SFT Ember-1-Distill-5K: https://huggingface.co/datasets/dihazkawsar/Ember-1-Distill-5K
- Scripts de entrenamiento ember-1-toolkit: https://huggingface.co/datasets/dihazkawsar/ember-1-toolkit
