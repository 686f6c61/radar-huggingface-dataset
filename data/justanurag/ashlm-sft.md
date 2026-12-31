# justanurag/ashLM-sft

## Resumen

ashLM-sft es un modelo de lenguaje conversacional de aproximadamente 1.680 millones de parametros (918 millones en matrices de pesos) entrenado desde cero por Anurag (@oganuragmaurya). Se trata de la version intermedia del proyecto ashLM: el checkpoint posterior al ajuste supervisado (SFT) pero anterior al refinamiento por refuerzo (RL) sobre matematicas de primaria. El modelo resuelve generacion de texto en ingles con soporte para uso de herramientas (tool calling), en concreto una calculadora para aritmetica y conteo de letras.

Su relevancia radica en que es un ejercicio de entrenamiento completo y reproducible con un presupuesto de unos 160 dolares de GPU en un nodo de 8 GPU, con codigo propio disponible en GitHub que no depende de `transformers`. La arquitectura es un transformer pre-norm con RoPE, QK-norm, MLP con activacion ReLU², atencion de ventana deslizante y embeddings de valor, con un tokenizador BPE propio de 32.768 tokens y una longitud de contexto de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm con RoPE, QK-norm, MLP ReLU², atencion de ventana deslizante (3 capas cortas de 512 tokens y 1 completa), embeddings de valor, residual lambdas, embeddings no atados y logit soft-cap |
| Parametros totales | 1.681.786.938 (918 millones en matrices de pesos, resto en tablas de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` con matrices en fp32 y embeddings en bf16), `config.json`, `tokenizer.tiktoken` |

## Arquitectura y entrenamiento

El modelo tiene 26 capas de 1.664 de ancho con 13 cabezas de 128 dimensiones. La atencion combina ventana deslizante con capas completas: tres capas cortas de 512 tokens seguidas de una capa de atencion completa. Incorpora QK-norm, activacion ReLU² en el MLP, embeddings de valor en lugar de los estandar, residual lambdas y logit soft-cap. Los embeddings de entrada y salida no estan atados. El tokenizador es un BPE propio de 32.768 tokens.

El entrenamiento consta de dos fases documentadas en este checkpoint. El preentrenamiento uso 7.35 mil millones de tokens de ClimbMix (unos 8 tokens por parametro), en 7.007 pasos durante 181 minutos en 8 GPU H200 con el optimizador Muon combinado con AdamW, alcanzando una perdida de validacion final de 0.699 bits por byte. Despues se aplico SFT con unas 925.000 conversaciones procedentes de SmolTalk (chat general), MMLU auxiliar y ARC (opcion multiple), GSM8K (matematicas con herramienta de calculadora), tareas sinteticas de ortografia y aritmetica, y conversaciones sobre la identidad del modelo. Una segunda pasada corta restauro la identidad de ashLM, que se habia diluido. El diseno sigue el proyecto nanochat de Andrej Karpathy, con codigo escrito desde cero.

## Capacidades

- Generacion de texto conversacional en ingles con seguimiento de turnos.
- Razonamiento basico y respuesta a preguntas de opcion multiple (ARC, MMLU).
- Aritmetica y conteo de letras mediante una herramienta de calculadora invocada por el propio modelo.
- Soporte de tool calling: el motor del proyecto ejecuta la calculadora cuando el modelo la llama.
- Ortografia y tareas sinteticas de conteo de caracteres con alta precision (98,4% en spelling bee).
- Identidad propia: se identifica como ashLM, hecho por Anurag, en 26 de 28 respuestas muestreadas.
- Multi-step reasoning limitado: soporta cadenas cortas de razonamiento, sin modo thinking explicito documentado.
- No dispone de vision, audio ni capacidades multimodales.

## Casos de uso

- Asistente de calculo en aplicaciones educativas: el modelo invoca la herramienta de calculadora para resolver operaciones aritmeticas y problemas de matematicas de primaria, lo que evita errores de calculo propios de un modelo de este tamano.
- Chatbot de proposito general en ingles: puede gestionar conversaciones multi-turno dentro de su ventana de 2.048 tokens para tareas de chat cotidiano, aprovechando el entrenamiento con SmolTalk.
- Prototipado de agentes con tool calling: sirve como banco de pruebas para pipelines de function calling en un modelo pequeno y de bajo coste, ejecutable en una sola GPU.
- Educacion y evaluacion de modelos: util como referencia reproducible de entrenamiento desde cero con Muon y SFT, para estudiar el efecto del RL en la mejora de GSM8K (13,9% a 17,4%).
- Generacion de respuestas a preguntas de opcion multiple: util en tareas de evaluacion academica o generacion de cuestionarios en ingles, con un rendimiento por encima del azar en ARC y MMLU.
- Despliegue en entornos con recursos limitados: al pesar unos 5,2 GB en el repositorio y tener 1,68B de parametros, puede ejecutarse en GPU de consumo o CPU mediante el codigo del proyecto, para demos locales de chat.

## Benchmarks y rendimiento

Resultados sobre conjuntos de test completos con decodificacion greedy, comparados con la version final tras RL:

| Test | ashLM-sft (este modelo) | ashLM (tras RL) |
|---|---|---|
| GSM8K (1.319 problemas, con calculadora) | 13,9% | 17,4% |
| ARC-Easy | 65,6% | 65,9% |
| ARC-Challenge | 53,2% | 53,2% |
| MMLU | 37,6% | 37,8% |
| Spelling bee ("cuantas r tiene strawberry") | 98,4% | 98,6% |
| Aritmetica ("cuanto es 17 * 23") | 99,8% | 99,9% |

El azar en ARC y MMLU es del 25%. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,68B de parametros en bf16/fp32 el peso ronda los 3,4-6,7 GB segun precision, mas overhead de atencion para 2.048 tokens.
- GPU recomendadas: el entrenamiento se realizo en 8 GPU H200; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por tamano (1,68B), aunque no hay datos publicados de rendimiento en tarjetas concretas como RTX 4090.
- Opciones de despliegue: el proyecto proporciona su propio motor (`ashlm.engine.Engine`) y CLI de chat (`scripts.chat_cli`); usa FlashAttention-3 en GPU Linux y cae a atencion PyTorch en Mac o CPU. No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| ashLM-sft | 1,68B (918M en pesos) | 2.048 | Apache 2.0 | Codigo propio ashLM |
| ashLM (tras RL) | 1,68B | 2.048 | Apache 2.0 | Codigo propio ashLM |
| ashLM-base | 1,68B | 2.048 | Apache 2.0 | Codigo propio ashLM |

No se dispone de datos comparativos con modelos de terceros de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno: comete errores factuales y de razonamiento con frecuencia y alucina con seguridad.
- Solo ingles y contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin entrenamiento de seguridad ni de rechazo: no debe usarse en escenarios donde una respuesta danina pueda causar perjuicio.
- La herramienta de calculadora solo realiza aritmetica y conteo de letras.
- No es compatible con `transformers`: requiere el codigo del proyecto ashLM para ejecutarse.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen ARC (CC BY-SA 4.0), lo que conviene revisar en despliegues comerciales.
- Riesgo de alucinacion alto en MMLU (37,6%) y GSM8K (13,9%), muy por debajo de modelos de mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/justanurag/ashLM-sft
- Modelo final tras RL: https://huggingface.co/justanurag/ashLM
- Modelo base preentrenado: https://huggingface.co/justanurag/ashLM-base
- Codigo: https://github.com/justanuragmaurya/ashLM
- Perfil del autor: https://x.com/oganuragmaurya
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Proyecto nanochat: https://github.com/karpathy/nanochat
