# EXAiStudio/EX-AI-3.4B-Ministral3

## Resumen

EX-AI-3.4B-Ministral3 es un ajuste fino mediante LoRA del modelo mistralai/Ministral-3-3B-Instruct-2512, desarrollado por EXAiStudio y publicado bajo licencia Apache 2.0. Su objetivo es mejorar el rendimiento en conversación coloquial en persa (farsi), respuestas directas, resumen, seguimiento de instrucciones, conversación multiturno y conocimiento general. El modelo conserva la arquitectura decoder-only Transformer de Ministral 3 y una ventana de contexto de hasta 262.144 tokens heredada del modelo base.

El repositorio se distribuye en formato GGUF (cuantización Q4_K_M) y está pensado para despliegue local mediante llama.cpp, Ollama o LM Studio, incluyendo hardware de consumo de gama media y Apple Silicon. Aunque la etiqueta del pipeline es image-text-to-text y se incluye un archivo mmproj experimental, la propia model card lo describe como un modelo principalmente de texto.

Con aproximadamente 3.429 millones de parámetros, el modelo busca un equilibrio entre calidad de respuesta y requisitos computacionales, siendo relevante como alternativa ligera y de baja huella para asistentes conversacionales en persa y tareas generales de lenguaje en entornos locales u offline.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Ministral 3) |
| Parametros totales | 3.429.006.336 (aproximadamente 3,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | fa (foco principal), en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Transformer causal decoder-only de la familia Ministral 3, con 3,4 mil millones de parámetros de lenguaje. Se obtuvo mediante ajuste fino LoRA sobre mistralai/Ministral-3-3B-Instruct-2512, utilizando un dataset propio (propietario) desarrollado por EXAiStudio. No se ha publicado el detalle de hiperparámetros ni la composición del conjunto de datos.

El entrenamiento se realizó con una única NVIDIA Tesla T4 en Google Colab (16 GB de VRAM) durante aproximadamente 2 horas. Los ejes del ajuste fueron la conversación coloquial en persa, respuestas más directas, resumen, seguimiento de instrucciones, conversación multiturno y preservación del conocimiento general heredado del modelo base. No se menciona uso de RLHF, DPO ni innovaciones técnicas adicionales. Se incluye un adaptador de proyección visual (mmproj) experimental y opcional, sin que el modelo se presente como un sistema multimodal principal.

## Capacidades

- Generación de texto y conversación multiturno en persa coloquial y en idiomas heredados del modelo base.
- Respuestas directas a preguntas, seguimiento de instrucciones estructuradas y resumen de contenido.
- Generación y reescritura de contenido en persa.
- Conocimiento general heredado de Ministral 3.
- Soporte experimental y opcional de entrada imagen-texto mediante archivo mmproj (no recomendado como caso de uso principal).
- No se documenta soporte específico de tool calling, function calling, agentes ni modo de razonamiento con etiquetas think en la información disponible.
- Capacidad multilingüe heredada, con calidad variable según idioma, dialecto y tarea.

## Casos de uso

- Asistente conversacional en persa coloquial: el modelo está ajustado específicamente para diálogo cotidiano y multiturno, por lo que resulta adecuado para aplicaciones de chat en persa desplegadas localmente con Ollama o llama.cpp.
- Resumen de documentos en persa y otros idiomas soportados: el ajuste incluye tareas de summarization, aprovechable para condensar actas, correos o artículos sin depender de servicios en la nube.
- Respuesta directa a preguntas frecuentes: su orientación a respuestas directas y seguimiento de instrucciones lo hace útil para bases de conocimiento ligeras en entornos offline.
- Generación y reescritura de contenido editorial en persa: redacción de textos breves, adaptación de tono y corrección de estilo en un contexto local.
- Prototipado de asistentes multiturno con contexto largo: gracias a la ventana de 262.144 tokens heredada, permite mantener conversaciones extensas o procesar documentos largos en una sola sesión con hardware moderado.
- Evaluación e investigación de ajustes LoRA en modelos pequeños: sirve como referencia reproducible de un fine-tuning ligero sobre Ministral 3 para estudiar efectos del ajuste en idiomas de bajos recursos.
- Despliegue offline en equipos de gama media: con cuantización Q4_K_M puede ejecutarse en GPUs de consumo y Apple Silicon, útil para entornos sin conexión o con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M, aproximadamente 2 a 3 GB de VRAM para los pesos, más overhead de contexto (variable según longitud de contexto y backend).
- GPU recomendadas: apto para GPUs de consumo de gama media; el entrenamiento se realizó en una NVIDIA Tesla T4 de 16 GB, lo que da una referencia de que cabe holgadamente en ese perfil. También se menciona compatibilidad con Apple Silicon.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M, en modelos con al menos 4 GB de VRAM práctica.
- Opciones de despliegue: llama.cpp (llama serve -hf), Ollama (ollama run hf.co/EXAiStudio/EX-AI-3.4B-Ministral3:Q4_K_M), LM Studio, y otros compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| EX-AI-3.4B-Ministral3 | ~3,4 B | 262.144 tokens | Apache 2.0 | GGUF (Q4_K_M) | Hugging Face, Ollama, llama.cpp |
| mistralai/Ministral-3-3B-Instruct-2512 (base) | ~3 B (modelo base) | 262.144 tokens | no disponible en la información | safetensors (modelo original) | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo puede generar información incorrecta o no respaldada; la model card advierte explícitamente contra tratar las respuestas como hechos garantizados.
- Calidad desigual entre idiomas: aunque hereda cobertura multilingüe, el rendimiento varía por idioma, dialecto, sistema de escritura y tarea; el foco real es el persa.
- Persa coloquial: las respuestas cotidianas pueden resultar ocasionalmente poco naturales o gramaticalmente imperfectas.
- Usos fuera de alcance: no se recomienda para matemáticas avanzadas o cálculo simbólico sin verificación, consejo médico, legal, financiero o psicológico no verificado, toma de decisiones automatizada de alto riesgo ni sistemas críticos de seguridad.
- Capacidad visual experimental: el archivo mmproj es opcional y experimental; la versión está orientada principalmente a texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos propietarios de ajuste.
- Hiperparámetros y dataset de entrenamiento no divulgados, lo que dificulta la reproducibilidad completa.
- Conviene evaluar el modelo de forma independiente antes de desplegarlo en producción, especialmente en precisión factual, fiabilidad multilingüe y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-3.4B-Ministral3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
