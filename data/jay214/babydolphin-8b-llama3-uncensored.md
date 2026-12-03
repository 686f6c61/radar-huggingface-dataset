# jay214/babydolphin-8b-llama3-uncensored

## Resumen

BabyDolphin-8B-LLaMA3-Uncensored es un ajuste fino (fine-tune) del modelo Llama 3 de 8.000 millones de parametros de Meta, realizado por el autor identificado como babycommando y publicado en Hugging Face bajo el identificador jay214. El modelo parte de la version cuantizada en 4 bits de Unsloth (unsloth/llama-3-8b-bnb-4bit) y se ha entrenado mediante SFT con la libreria TRL sobre el dataset cognitivecomputations/dolphin, orientado a tareas de generacion de texto sin las restricciones de contenido habituales en los modelos alineados comercialmente.

El objetivo declarado es ofrecer capacidades de comprension y generacion de lenguaje de calidad manteniendo un sesgo de censura minimo, lo que lo hace atractivo para investigadores que estudian el comportamiento de modelos sin alineamiento reforzado o para aplicaciones creativas donde las restricciones de contenido son un obstaculo. Al derivar de Llama 3, hereda la arquitectura transformer decoder-only estandar de Meta con 8B de parametros y una ventana de contexto de 8.192 tokens.

El modelo es relevante en el ecosistema open source por su licencia Apache 2.0 (mas permisiva que la licencia comunitaria de Llama 3 original, aunque esta ultima tambien permite uso comercial con restricciones), por su disponibilidad en formato GGUF para despliegue local y por su enfoque "uncensored" que lo diferencia de los modelos alineados convencionales. No obstante, la documentacion tecnica es escasa y no se publican resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredado de Llama 3 8B; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | f16, q4_k_m, q3_k_m, q3_k_s (GGUF); pesos safetensors en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, pytorch |
| Tamano del repo | 42,2 GB |
| Modelo base | unsloth/llama-3-8b-bnb-4bit |
| Dataset de entrenamiento | cognitivecomputations/dolphin |
| Librerias | transformers, TRL, Unsloth |
| Descargas | 954 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B: un transformer decoder-only con atencion multi-cabeza con grouped-query attention (GQA), normalizacion RMSNorm y activacion SwiGLU. El modelo base empleado para el ajuste fino es la version cuantizada en 4 bits de Unsloth (unsloth/llama-3-8b-bnb-4bit), lo que reduce el coste computacional del entrenamiento. El ajuste fino se realizo mediante SFT (supervised fine-tuning) con la libreria TRL de Hugging Face y las optimizaciones de Unsloth, que segun la model card permiten un entrenamiento "2x mas rapido".

El dataset de entrenamiento es cognitivecomputations/dolphin, un corpus de instrucciones y conversaciones de dominio abierto. La model card menciona que el modelo se ha ajustado especificamente para tareas "FLAN1M-Alpaca-Uncensored", aunque no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento. Se incluye una grafica de perdida de entrenamiento a lo largo de 60 epocas, lo que sugiere un entrenamiento prolongado sobre un dataset relativamente pequeno, un patron que puede provocar sobreajuste. No se documenta el uso de RLHF ni DPO; el entrenamiento parece ser exclusivamente SFT.

No se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del uso de Unsloth para acelerar el ajuste fino y la cuantizacion en 4 bits del modelo base.

## Capacidades

- Generacion de texto en ingles con calidad heredada de Llama 3 8B.
- Razonamiento basico y respuesta a instrucciones, aunque el ajuste fino sobre Dolphin puede degradar capacidades de razonamiento complejo en favor de respuestas mas libres.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano de 8B y por el foco del ajuste fino.
- Generacion de contenido sin censura: el modelo esta disenado para no rechazar peticiones por motivos de contenido, lo que incluye temas sensibles.
- Conversacion multi-turno en ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking ni capacidades de vision o audio.
- Soporte multilingue limitado al ingles (tag de idioma "en"); no se garantiza un rendimiento adecuado en castellano u otros idiomas.

## Casos de uso

- Investigacion sobre alineamiento y censura: el modelo permite estudiar como se comporta un LLM sin las capas de rechazo de los modelos comerciales, util para analizar sesgos y mecanismos de negativa en modelos alineados frente a no alineados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas adultos o controvertidos, donde los modelos alineados rechazan la peticion; el ajuste sobre Dolphin reduce las negativas.
- Despliegue local en hardware de consumo: al estar disponible en GGUF con cuantizaciones q3 y q4, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB con q4_k_m) mediante llama.cpp u Ollama, ideal para experimentacion offline.
- Prototipado rapido de asistentes conversacionales: su ventana de 8.192 tokens permite mantener conversaciones multi-turno con contexto moderado en entornos de desarrollo y pruebas.
- Generacion de datos sinteticos: puede emplearse para producir corpus de texto diverso en ingles para entrenar o aumentar datasets, especialmente en dominios donde se necesita contenido no filtrado.
- Fine-tuning posterior como base: al ser un modelo pequeno (8B) y con licencia Apache 2.0, sirve como punto de partida para ajustes especificos en dominios concretos sin las restricciones de licencia de otros modelos.
- Analisis de robustez y seguridad: util para equipos de seguridad que quieran evaluar como responde un modelo no censurado ante prompts adversarios y comparar con modelos alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. Solo se muestra una grafica de perdida de entrenamiento a lo largo de 60 epocas, sin valores numericos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - f16: aproximadamente 16 GB (8B parametros x 2 bytes) mas overhead de KV cache.
  - q4_k_m: aproximadamente 5-6 GB.
  - q3_k_m: aproximadamente 4-5 GB.
  - q3_k_s: aproximadamente 4 GB.
- GPU recomendadas:
  - f16: A100 40 GB, H100, RTX 4090 (24 GB) o RTX A6000.
  - q4_k_m: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090.
  - q3_k_s: GPUs con 6-8 GB de VRAM, e incluso CPU con suficiente RAM.
- Cabe en GPU de consumo: si, en cuantizaciones q3 y q4 en GPUs de 8-12 GB; en f16 requiere GPU de gama alta o multiples GPUs.
- Opciones de despliegue: llama.cpp, Ollama (la model card enlaza a la documentacion de Ollama para importar GGUF), transformers con PyTorch, text-generation-inference (tag incluido en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| jay214/babydolphin-8b-llama3-uncensored | 8B | 8.192 (heredado) | Apache 2.0 | Uncensored, SFT sobre Dolphin | HF, GGUF |
| cognitivecomputations/dolphin-2.9-llama3-8b | 8B | 8.192 | Apache 2.0 | Uncensored, ajuste sobre Dolphin | HF, GGUF |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8.192 | Llama 3 Community License | Alineado, instrucciones | HF, GGUF |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Apache 2.0 | Alineado, instrucciones | HF, GGUF |

El modelo se posiciona en la misma categoria que otros fine-tunes "uncensored" de Llama 3 8B, como Dolphin 2.9 de cognitivecomputations, del que probablemente deriva en espiritu. Frente a Llama 3 Instruct, la diferencia principal es la ausencia de capas de rechazo y la licencia Apache 2.0. Frente a Mistral 7B Instruct, pierde ventana de contexto (8K frente a 32K) pero gana en permisividad de contenido. No hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre Dolphin, puede heredar sesgos del dataset y de Llama 3; el ajuste "uncensored" puede amplificar respuestas sesgadas o estereotipadas en temas sensibles.
- Riesgo de alucinacion: elevado, como en cualquier modelo de 8B ajustado con SFT sobre un dataset de instrucciones; no se ha validado su factualidad.
- Limitaciones de contexto e idioma: solo ingles declarado; el contexto de 8.192 tokens es limitado frente a modelos actuales con 32K-128K. No se garantiza buen rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3 tiene su propia licencia comunitaria; conviene verificar la compatibilidad legal de la cadena de derivacion (Llama 3 -> Unsloth 4-bit -> este fine-tune) antes de un despliegue comercial.
- Caveat de produccion: la model card es escasa, no hay benchmarks, el autor tiene pocos seguidores y el modelo tiene 0 likes y 954 descargas; no hay evidencia de validacion independiente. El entrenamiento de 60 epocas sugiere posible sobreajuste.
- Contenido sin censura: el modelo puede generar contenido ofensivo, ilegal o danino; requiere filtros y moderacion externos si se despliega en produccion orientada al publico.
- Inconsistencia de identificadores: la model card hace referencia a "babycommando/babydolphin-8b-llama3-uncensored" mientras que el ID real en Hugging Face es "jay214/babydolphin-8b-llama3-uncensored"; el codigo de ejemplo de la model card puede no funcionar sin ajustar el nombre.

## Enlaces

- Hugging Face: https://huggingface.co/jay214/babydolphin-8b-llama3-uncensored
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-bnb-4bit
- Dataset: https://huggingface.co/datasets/cognitivecomputations/dolphin
- Unsloth: https://github.com/unslothai/unsloth
- Documentacion de Ollama para importar GGUF: https://github.com/ollama/ollama/blob/main/docs/import.md
- TRL: https://github.com/huggingface/trl
