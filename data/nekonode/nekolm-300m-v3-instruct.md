# nekonode/NekoLM-300M-V3-Instruct

## Resumen

NekoLM-300M-V3-Instruct es la variante ajustada para chat e instrucciones de la familia NekoLM-300M-V3, un modelo de lenguaje denso bilingüe (ruso e inglés) de aproximadamente 303 millones de parámetros entrenado desde cero por el desarrollador independiente nekonode. Se trata de un experimento open source de presupuesto reducido, orientado al trasteo local y al estudio del comportamiento de modelos pequeños a lo largo de las fases de preentrenamiento, SFT y trazas de razonamiento.

El checkpoint parte de NekoLM-300M-V3-Base y se ha afinado sobre diálogos en ruso e inglés, incluyendo una plantilla de chat (`chat_template.jinja`) para responder directamente en formato conversacional. Emplea una arquitectura transformer de tipo Llama con pesos en safetensors y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada y honesta: no compite con asistentes de producción de 7B o más, sino que sirve como banco de pruebas accesible para quienes quieren experimentar con modelos pequeños, cuantización y despliegue local en hardware modesto. El autor advierte explícitamente de que cometerá errores factuales y tendrá dificultades con código complejo o cadenas de razonamiento largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo Llama) |
| Parámetros totales | 303.350.784 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF disponible en repo separado (variantes concretas no especificadas) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), GGUF (repo aparte) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de arquitectura tipo Llama, con 303,35 millones de parámetros, entrenado desde cero por un autor independiente con un presupuesto de cómputo de aficionado. La variante Instruct parte del checkpoint Base y se afina mediante SFT sobre diálogos en ruso e inglés, adoptando el formato de chat definido en la plantilla jinja incluida en el repositorio.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La familia V3 incluye variantes adicionales (Thinking, Looped y Vision) que sugieren experimentación con trazas de razonamiento, capas recurrentes y capacidades multimodales, aunque esta ficha se limita al checkpoint Instruct. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con formato de chat mediante plantilla integrada.
- Respuesta a instrucciones directas en modo chat.
- Soporte bilingüe ru/en, con especial énfasis en el ruso según los tags del repositorio.
- Capacidad limitada de razonamiento y matemáticas, propia de un modelo de 300M parámetros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de visión ni audio en este checkpoint (existen variantes separadas Vision y Omni en la familia).
- No se documenta modo thinking en esta variante concreta (existe un checkpoint Thinking aparte).

## Casos de uso

- Experimentación educativa con modelos pequeños: sirve para estudiar el efecto del SFT sobre un modelo base de 300M y comparar el comportamiento base frente a instruct en tareas controladas.
- Despliegue local en hardware de gama baja: al ser un modelo de 303M parámetros, cabe en CPU y en GPUs de consumo con pocos GB de VRAM, lo que permite probar pipelines de inferencia sin infraestructura dedicada.
- Prototipado rápido de chatbots bilingües ru/en: la plantilla de chat incluida permite montar un asistente conversacional básico para demos internas o pruebas de concepto.
- Evaluación de cuantización GGUF: el repo GGUF asociado facilita medir cómo degrada la precisión un modelo pequeño al cuantizarlo en distintos formatos.
- Generación de texto asistida en ruso: útil para tareas de reescritura o respuesta breve en contextos donde no se requiere alta fiabilidad factual.
- Base para fine-tuning posterior: al ser Apache 2.0 y ligero, sirve como punto de partida para ajustes específicos de dominio con recursos limitados.
- Docencia e investigación sobre alineación: permite ilustrar de forma práctica las limitaciones de los modelos pequeños en razonamiento y fidelidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,6 GB solo para pesos, más overhead de activaciones y caché KV (típicamente por debajo de 1,5 GB en total).
- VRAM estimada en cuantización de 8 bits: en torno a 0,3-0,4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 0,2 GB para pesos.
- GPU recomendadas: cualquier GPU moderna con 2 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema; también es viable en CPU.
- Cabe holgadamente en GPU de consumo, incluidas integradas con memoria compartida suficiente.
- Opciones de despliegue: transformers (según el ejemplo de la model card), llama.cpp y Ollama mediante el repo GGUF; vLLM y TGI son compatibles en teoría pero no se documentan explícitamente.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera alta velocidad en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NekoLM-300M-V3-Instruct | 303M | no disponible | ru, en | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen2.5-0.5B-Instruct | ~500M | 32K (según versión) | multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | ~360M | 8K (según versión) | inglés principalmente | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | ~1,1B | 2K | inglés | Apache 2.0 | Hugging Face |

Los modelos comparables de la misma categoría (Qwen2.5-0.5B, SmolLM2-360M, TinyLlama) cuentan con documentación de benchmarks y contextos definidos, mientras que NekoLM-300M-V3-Instruct no publica métricas ni longitud de contexto. La ventaja diferencial de NekoLM es su enfoque bilingüe ru/en y su naturaleza de experimento desde cero; la desventaja es la ausencia de datos de rendimiento verificables.

## Limitaciones y advertencias

- Modelo de 300M parámetros entrenado con presupuesto de aficionado: cometerá errores factuales con frecuencia y fallará en tareas de código complejo o razonamiento encadenado largo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- Sesgos conocidos: no documentados, pero previsiblemente heredados de los datos de entrenamiento bilingües ru/en, con posible sesgo cultural y lingüístico.
- Riesgo elevado de alucinación en preguntas factuales, agravado por el tamaño reducido del modelo.
- Longitud de contexto no especificada: no se debe asumir una ventana amplia en producción.
- Cobertura idiomática limitada a ruso e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor desaconseja explícitamente su uso como sustituto de asistentes de 7B o superiores en producción.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct
- Repositorio GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct-GGUF
- Modelo base: https://huggingface.co/nekonode/NekoLM-300M-V3-Base
- Variante Thinking: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking
- GGUF de Thinking: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking-GGUF
- Variante Looped: https://huggingface.co/nekonode/NekoLM-300M-V3-Looped
- Variante Vision: https://huggingface.co/nekonode/NekoLM-300M-V3-Vision
- Familia V4 (1B MoE Omni): https://huggingface.co/nekonode/NekoLM-1B-V4-Omni-Instruct
