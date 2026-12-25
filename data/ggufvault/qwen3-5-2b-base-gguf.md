# ggufvault/Qwen3.5-2B-Base-GGUF

## Resumen

Qwen3.5-2B-Base-GGUF es la distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-2B-Base, publicada por el usuario ggufvault. Se trata de un modelo multimodal de tipo imagen-texto a texto, con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 2.270 millones de parametros segun la model card (1.942.653.248 parametros registrados en los metadatos del Hub para los pesos completos). El repositorio ofrece cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en entornos locales como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar un modelo multimodal de ~2B en hardware de consumo, reduciendo el peso de los pesos originales a un repositorio de 5,1 GB repartido entre varias cuantizaciones. Incluye la plantilla de chat ChatML de Qwen con soporte para etiquetas think, llamadas a herramientas y contenido de imagen y video mediante los tokens especiales de vision. Es relevante ahora porque permite probar capacidades de vision y conversacion multilingue en maquinas sin GPU de datacenter, con una licencia permisiva Apache 2.0.

La informacion publicada no detalla la longitud de contexto, los idiomas soportados ni datos de entrenamiento ni benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal imagen-texto a texto) |
| Parametros totales | 2,27B segun model card (1.942.653.248 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B-Base, con arquitectura Qwen3_5ForConditionalGeneration, orientada a tareas de imagen-texto a texto. El pipeline declarado en el Hub es image-text-to-text y la plantilla Jinja2 embebida en el GGUF contempla contenido multimodal: imagenes como `<|vision_start|><|image_pad|><|vision_end|>` y video como `<|vision_start|><|video_pad|><|vision_end|>`. Esta es una distribucion cuantizada, no un modelo entrenado de nuevo: ggufvault ha convertido los pesos originales con llama.cpp a cuantizaciones K-Quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M).

La model card indica que la calibracion para las cuantizaciones utiliza el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este mezcla estratificada busca preservar calidad en conversacion multi-turno, llamadas a funciones, razonamiento matematico de tipo cadena de pensamiento y codigo. No se aportan datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen (con soporte de "thinking-ready", es decir, etiquetas think).
- Procesamiento de imagenes en entradas de usuario mediante tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`).
- Soporte de video en la plantilla de chat mediante tokens de video (`<|video_pad|>`).
- Llamada a herramientas/funciones formateada con `<tools>` y `<tool_call>` con argumentos JSON.
- Razonamiento matemático de tipo cadena de pensamiento (el corpus de calibracion incluye GSM8K), aunque no se han publicado evaluaciones específicas.
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Capacidad multilingue: no detallada en la informacion disponible.

## Casos de uso

- Asistente local multimodal en escritorio: con cuantizacion Q4_K_M, el modelo puede ejecutarse en llama.cpp o LM Studio para conversaciones que combinan texto e imagenes (por ejemplo, describir capturas de pantalla o fotografias subidas por el usuario) sin salir del equipo.
- Transcripcion y resumen de imagenes en flujos administrativos: subir documentos escaneados o recibos y pedir extraccion de campos en texto mediante la plantilla ChatML.
- Atencion al cliente en dispositivos con recursos limitados: el tamano de 2B permite despliegue en portatiles y mini-PC; con Ollama se puede servir una API local compatible con el endpoint de chat de OpenAI.
- Automatizacion de agentes con tool calling: la plantilla de razonamiento con `<tools>` y `<tool_call>` permite integrar el modelo en agentes que invocan funciones como busquedas, APIs internas o calculadoras.
- Generacion y revision de codigo en entornos locales: util para autocompletar o comentar fragmentos Python en pipelines internos sin conexion, dado que el corpus de calibracion cubre codigo.
- Clasificacion y extraccion de informacion multimodal en investigacion: analisis de lotes pequenos de imagenes etiquetadas por texto para estudios que requieren reproducibilidad local y licencia permisiva.
- Prototipado de asistentes en movilidad:rutas de inferencia en CPU/GPU integrada gracias a las cuantizaciones Q4_K_M y Q5_K_M y al archivo mmproj para vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la composicion del corpus de calibracion, no metricas de evaluacion del modelo cuantizado ni del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (2,27B parametros, aproximacion orientativa):
  - Q6_K: ~1,8-2,2 GB de pesos, mas overhead de contexto.
  - Q5_K_M: ~1,6-1,9 GB.
  - Q4_K_M: ~1,3-1,5 GB.
  - Sumar memoria adicional para el proyector multimodal (mmproj) y KV cache según longitud de contexto.
- GPU recomendadas: cabe ampliamente en GPUs de consumo como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090; tambien en A100/H100 si se busca despliegue centralizado, aunque el modelo es de baja entidad computacional.
- CPU: viable en CPU moderna con llama.cpp, aunque lento para vision en lotes grandes.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card). El repositorio tambien usa `library_name: transformers`, aunque la ejecucion practica recomendada es GGUF.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, hardware y longitud de contexto. Para Q4_K_M en GPU de consumo se espera una velocidad de decodificacion de decenas de tokens por segundo, pero no hay cifras oficiales en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-GGUF (este repo) | 2,27B | no disponible | Si (imagen y video via tokens) | Apache 2.0 | GGUF, K-Quant Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3.5-2B-Base (original) | ~2,27B | no disponible | Si | Apache 2.0 | Safetensors (transformers) |
| ggufvault/Qwen3.5-2B-Base-i1-GGUF | ~2,27B | no disponible | Si | Apache 2.0 | GGUF, iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) |

Las alternativas de la misma categoria fuera de la familia Qwen3.5 no estan recogidas en la informacion proporcionada, por lo que no se puede completar la comparativa con modelos externos sin inventar datos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucionacion: propio de modelos de ~2B; no hay evaluación publicada en el repositorio que lo cuantifique.
- Contexto maximo e idiomas: no especificados; la plantilla ChatML asume instrucciones en ingles/espanol pero no se garantiza el comportamiento multilingue.
- Licencia Apache 2.0: permisiva para uso comercial, con obligacion de mantencion de aviso de licencia y atribucion al proyecto Qwen y al autor de la cuantizacion.
- Es un repositorio de terceros (ggufvault) sobre el modelo base oficial; la calidad de las cuantizaciones no esta avalada por Alibaba/Qwen.
- El pipeline es image-text-to-text, pero la model card no describe el procesador de imagenes ni el mmproj en detalle, por lo que puede requerir configuracion adicional en llama.cpp (flag `--mmproj`).
- Los parametros totales declarados en la model card (2,27B) y en los metadatos del Hub (1.942.653.248) difieren; conviene verificar la cifra en el config del modelo base antes de dimensionar hardware.
- El repositorio tiene una edicion "Static K-Quants"; las cuantizaciones iMatrix estan en otro repositorio, por lo que el conjunto completo de cuantizaciones no esta en este endpoint.
- No hay datos de benchmarks publicados; cualquier comparativa de rendimiento frente a otros modelos debe hacerse mediante evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Cuantizaciones iMatrix del mismo modelo: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
