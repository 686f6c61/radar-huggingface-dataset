# ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-2B-abliterated-i1-GGUF es un paquete de cuantizaciones GGUF en formato IQ4_XS del modelo Huihui-Qwen3.5-2B-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) de Qwen3.5-2B de Qwen. Lo publica el usuario ggufvault, que actúa como cuantizador del modelo base de huihui-ai. El modelo original tiene 2.270 millones de parámetros y arquitectura Qwen3_5ForConditionalGeneration, con soporte aparente de entradas multimodales texto-imagen según las etiquetas y la plantilla de chat.

La relevancia de esta versión radica en que ofrece pesos cuantizados con cuantización no lineal IQ4_XS y protección Q8_0 en tensores de embedding y salida, calibrados con un corpus híbrido de chat, herramientas, código y cadenas de razonamiento (bartowski_v6). Esto permite ejecutar el modelo en equipos de consumo con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parametros totales | 2.27B (metadatos del Hub: 1.942.653.248) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix); los Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repo separado |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (IQ4_XS) |

## Arquitectura y entrenamiento

El modelo original es un transformer de la familia Qwen3.5 con la clase Qwen3_5ForConditionalGeneration y aproximadamente 2.270 millones de parámetros. La plantilla de chat incluida en el GGUF es ChatML de Qwen, preparada para modo de razonamiento con etiquetas think, y contempla contenido multimodal (imagen y vídeo) mediante tokens especiales de visión. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

La cuantización la realiza ggufvault con llama.cpp y una estrategia de cuantización no lineal IQ4_XS con protección Q8_0 en los tensores de embedding y salida. El perfil de cuantización se denomina kaggle_27b_q8 y usa como corpus de calibración bartowski_v6, una mezcla híbrida de chat, llamadas a herramientas, código y cadenas de razonamiento, construida a partir de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El modelo base "abliterated" de huihui-ai implica la supresión de los mecanismos de rechazo del modelo original, lo que altera el comportamiento de seguridad del modelo.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento con etiquetas think (la plantilla de chat está preparada para ello).
- Llamada a funciones y herramientas mediante el formato tool_call integrado en la plantilla.
- Capacidades multimodales de entrada texto-imagen y vídeo según la plantilla de chat y las etiquetas image-text-to-text (no confirmado en inferencia con el cuantizado).
- Generación de código y matemáticas, refuerzo de calibración con gsm8k y código Python.
- Comportamiento "uncensored" heredado del modelo abliterated: menor tendencia a rechazar peticiones.

## Casos de uso

- Asistente conversacional local en escritorio: con 2.27B parámetros en IQ4_XS cabe en memoria de equipos de consumo y se puede servir con Ollama o LM Studio como chatbot privado sin conexión.
- Agente con llamada a herramientas en local: la plantilla incluye soporte nativo de tool_call, lo que permite conectar el modelo a funciones locales en aplicaciones de escritorio o scripts.
- Generación de código en entornos con recursos limitados: útil para autocompletado o explicación de fragmentos en portátiles sin GPU dedicada.
- Prototipado de aplicaciones multimodal: si la capacidad de imagen funciona en el cuantizado, puede usarse para resumir capturas o describir imágenes en pruebas de concepto locales.
- Investigación sobre comportamiento sin rechazos: el linaje abliterated lo hace adecuado para estudiar los efectos de la supresión de mecanismos de seguridad en modelos pequeños.
- Razoning paso a paso en tareas de matemáticas básicas: el modo de razonamiento con etiquetas think permite cadenas de pensamiento visibles para depuración.
- Integración en Open WebUI o Jan: los GGUF son directamente compatibles con estas interfaces como backend de chat local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en IQ4_XS: aproximadamente 1,4 GB de pesos; con contexto y overhead de ejecución, en torno a 2-3 GB según la longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o más; funciona en RTX 3060, RTX 4090 o incluso iGPU con memoria compartida.
- Cabe en GPU de consumo: sí, en gamas medias y bajas; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated-i1-GGUF (este) | 2.27B | No disponible | Apache-2.0 | GGUF IQ4_XS |
| ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF | 2.27B | No disponible | Apache-2.0 | GGUF estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3.5-2B | ~2B | No disponible | No disponible | Original sin abliteración |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | ~2B | No disponible | Apache-2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- El linaje abliterated elimina o reduce los mecanismos de rechazo del modelo original, lo que puede producir contenido inapropiado o peligroso; no debe desplegarse en producción orientada a usuarios sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de 2B parámetros: no es fiable para tareas factuales críticas.
- La cuantización IQ4_XS introduce pérdida de precisión respecto a los pesos originales.
- No hay información sobre los idiomas soportados ni sobre la longitud de contexto real del modelo.
- La capacidad multimodal (imagen/vídeo) no está confirmada en esta cuantización GGUF.
- La licencia Apache-2.0 permite uso comercial, pero los comportamientos derivados de la abliteración son responsabilidad del usuario.
- No se han publicado benchmarks para esta cuantización, por lo que el rendimiento real es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF
- Repo de cuantizaciones estándar: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
