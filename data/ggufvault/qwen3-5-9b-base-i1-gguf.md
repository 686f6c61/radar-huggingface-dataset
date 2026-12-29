# ggufvault/Qwen3.5-9B-Base-i1-GGUF

## Resumen
Qwen3.5-9B-Base-i1-GGUF es una reedición cuantizada del modelo base Qwen/Qwen3.5-9B-Base, publicada por ggufvault. El repositorio no contiene los pesos originales, sino ficheros compatibles con llama.cpp, junto con el proyecto de estándares multimodales correspondiente para visión e imagen-texto a texto. Su relevancia radica en permitir ejecutar un modelo de aproximadamente 9,65 mil millones de parámetros en local para aplicaciones de ciclo cerrado, conversación multimodal y despliegues restrictivos, donde la inferencia basada en servidores remotos no es viable o deseable. 

La cuantización se ha realizado con el método iMatrix Q-matrix ponderado para GGUF, preservando los tensores más sensibles y la calibración mediante el corpus bartowski_v6. Esto lo convierta en una opción orientada a desarrolladores que necesitan ejecutar inferencia residente en el dispositivo con Ollama, LM Studio o llama.cpp, manteniendo la licencia Apache 2.0 del modelo base. El proyecto está pensado para usos de imagen-texto a texto y chat, con posibilidades de tool-calling según las etiquetas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration; transformador multimodal con módulo de visión (mmproj) |
| Parametros totales | Aproximadamente 9,65B según model card; 9.197.093.888 según metadatos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (iMatrix GGUF); cuantizaciones estáticas K-Quants disponibles en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF para llama.cpp/Ollama/LM Studio; incluye mmproj para visión |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Qwen3.5 y está etiquetado como Qwen3_5ForConditionalGeneration, lo que corresponde a una arquitectura multimodal de tipo transformer con codificador de visión acoplado mediante ficheros mmproj. El repositorio cuantiza los pesos mediante llama.cpp con un perfil i1-GGUF basado en iMatrix ponderado, orientado a preservar las capas y tensores más sensibles. La calibración, heredada de la model card, usa el corpus GGUFVault v6 Hybrid combinando Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K y Python code instructions 18k Alpaca, mezclando conversación multiturno, tool-calling, razonamiento matemático y código. No se dispone de detalles sobre el número total de tokens de entrenamiento del modelo original, composición completa del dataset o si se aplicaron fases de RLHF o DPO.

## Capacidades
- Generación de texto conversacional en formato ChatML con soporte de niveles de razonamiento según la plantilla del modelo base.
- Comprensión multimodal de imagen-texto a texto: la plantilla incluye marcadores de visión como imagen y vídeo, con fichero mmproj.
- Soporte de tool-calling y function-calling mediante formato `<tools>` y `<tool_call>`, según la plantilla conversacional embebida.
- Capacidad de conversación multiturno con plantilla ChatML, etiquetas think e identificación de EOS como `<|im_end|>`.
- Razonamiento paso a paso y cadena de pensamiento (CoT) está contemplado en la calibración usada en la cuantización.
- Capacidad multilingüe no disponible en la información.
- Soporte de agentes y razonamiento multipaso no documentado explícitamente.
- Capacidad de audio no documentada.

## Casos de uso
- Ejecución local de un chatbot multimodal en portátil con GPU consumer: gracias al formato GGUF e IQ4, puede integrarse en Ollama o LM Studio para conversaciones de imagen-texto y texto rutinarias sin depender de servicios externos.
- Asistencia de accesibilidad y descripción de imágenes: el modelo recibe un texto y una imagen según la plantilla multimodal; útil en aplicaciones de escritorio donde se requiera describir capturas de pantalla o documentos escaneados localmente.
- Análisis de documentos con OCR visual en entornos privados: el binomio mmproj + modelo cuantizado permite procesar imágenes de formularios o tickets y darles salida estructurada sin enviar datos a un servidor.
- Asistente de programación sin conexión: soporta formatos ChatML e instrucciones de código; puede integrarse en editores o pipelines de CI/CD que usen llama.cpp como SDK local.
- Automatización de tareas con tool-calling en aplicaciones de escritorio: la plantilla define tools y tool_calls en texto estructurado, apto para lanzar funciones locales en aplicaciones Python y de escritorio.
- Agente de consulta sobre manuales técnicos con imágenes: útil para tutoriales industriales o documentación on-premise con inferencia restringida a red interna.
- Prototipado educativo de visión computacional: cuantización accesible y ejecutable en consumidor permite comparar calidad multimodal sin GPU de gama alta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: con cuantización IQ4_XS en ~4,8-5,5 GB para el modelo, más el fichero mmproj para visión; preset con overhead en torno a 6-7 GB en GPU. IQ4_NL se situa en un rango similar.
- GPU recomendadas: consumer RTX 3060 12 GB o RTX 4070 12 GB / RTX 4090 para holgura; profesionales A10G, L4, A100 o H100 para despliegues con más concurrencia.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más, preferiblemente con 12 GB para margen en contexto y multimodalidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio incluye compatibilidad con endpoints y plantilla Jinja.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-Base-i1-GGUF | Aproximadamente 9,65B | No disponible | GGUF iMatrix (IQ4_NL, IQ4_XS) + mmproj | Apache 2.0 | Hugging Face; cuantizaciones K-Quants en ggufvault/Qwen3.5-9B-Base-GGUF |
| Qwen/Qwen3.5-9B-Base | Aproximadamente 9,65B | No disponible | Peso original safetensors | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Base-GGUF estándar K-Quants | Aproximadamente 9,65B | No disponible | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- El modelo es una cuantización, no un ajuste nuevo; las limitaciones de sesgos y alucinaciones son las del modelo base Qwen3.5-9B-Base.
- La longitud de contexto y los idiomas soportados no están declarados en la información del repositorio; hay que verificarlos en el modelo base antes de usarlo en producción.
- La cuantización IQ4_NL e IQ4_XS introduce pérdida de precisión respecto a los pesos originales; conviene validar tareas sensibles a la calidad y a largas cadenas de razonamiento.
- El soporte multimodal depende de usar conjuntamente el fichero mmproj; cargar solo el GGUF y pretender imagen-texto produce errores.
- La plantilla exige ChatML y etiquetas específicas; sistemas que no respeten el formato pueden degradar la salida y el tool-calling.
- No hay resultados de benchmarks publicados en el repositorio; no es apropiado asumir cifras de rendimiento sin medir.
- Aunque la licencia es Apache 2.0, deben respetarse las tradiciones y condiciones del modelo base Qwen/Qwen3.5-9B-Base.
- El repositorio tiene pocas señales de adopción: 0 descargas y 0 likes en el momento de la recogida de información, lo que requiere cautela sobre el mantenimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Cuantizaciones estáticas K-Quants: https://huggingface.co/ggufvault/Qwen3.5-9B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
