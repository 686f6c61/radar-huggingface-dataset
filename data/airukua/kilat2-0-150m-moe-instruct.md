# AiRukua/Kilat2.0-150M-MoE-Instruct

## Resumen

Kilat2.0-150M-MoE-Instruct es un modelo de lenguaje de tipo instruct desarrollado por Abdul Wahid Rukua (AiRukua), publicado bajo licencia Apache 2.0. Se trata de la versión post-entrenada del modelo base AiRukua/Kilat2.0-150M-MoE-Base, que a su vez se pre-entrenó desde cero sobre 10.000 millones de tokens del dataset FineWeb-Edu. El modelo resuelve el problema de ofrecer capacidades conversacionales en un rango de tamaño muy reducido, activando solo 66,5 millones de parámetros por token gracias a su arquitectura MoE.

La arquitectura, denominada "Kilat v2.0 Macro-Synergy", combina tres innovaciones: un 50% de atención con decaimiento exponencial global de coste O(1), un 50% de atención latente (MLA) al estilo DeepSeek y una capa MoE con enrutamiento Top-2 de 8 expertos más uno compartido. El resultado es un modelo de 151,5 millones de parámetros totales que pesa aproximadamente 303 MB en BF16 y reduce el KV-cache 12 veces respecto a una atención multi-cabeza estándar.

Su relevancia radica en ser un ejemplo de modelo instructivo extremadamente compacto con arquitectura híbrida sub-cuadrática, pensado para entornos con recursos limitados. Está alineado mediante SFT con ChatML y NEFTune, seguido de un proceso RPO-DPO regularizado. El modelo solo declara soporte para inglés y, en el momento de la consulta, acumula 666 descargas y ningún "like" en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 50% atención de decaimiento exponencial global O(1) + 50% Latent MLA + MoE DeepSeek Top-2/8 + 1 experto compartido |
| Parametros totales | 151.467.204 (151,5 M) |
| Parametros activos | 66,5 M por token |
| Longitud de contexto | no disponible (la model card menciona KV-cache a N=2048, pero no declara longitud máxima) |
| Tipos de cuantizacion | no disponible (solo se documenta BF16 y FP32 en los ejemplos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que reparte la atención al 50% entre un mecanismo de decaimiento exponencial global con coste O(1) y una atención latente (MLA) comprimida, lo que da lugar a un esquema de atención sub-cuadrática. Sobre esa base se aplica una capa de mezcla de expertos al estilo DeepSeekMoE con enrutamiento Top-2 sobre 8 expertos más un experto compartido, de modo que solo se activan 66,5 M de los 151,5 M de parámetros por token. El KV-cache resultante es 12 veces menor que el de una atención multi-cabeza estándar (3,01 MB con N=2048, batch 1, BF16).

El pre-entrenamiento se realizó desde cero sobre 10.000 millones de tokens de FineWeb-Edu. La fase de post-entrenamiento combina SFT con formato ChatML y NEFTune, seguida de una alineación de preferencias RPO-DPO regularizada. Los datasets de instrucción y preferencias declarados son smol-smoltalk, everyday-conversations-llama3.1-2k y ultrafeedback-binarized. El token de fin de secuencia está configurado como `<|im_end|>` (id 50258).

## Capacidades

- Generación de texto conversacional multi-turno en inglés con formato ChatML.
- Razonamiento básico y respuesta a preguntas de conocimiento general (el ejemplo de la model card incluye explicar la gravedad).
- Identidad de asistente configurable mediante mensaje de sistema ("Kilat", creado por Abdul Wahid Rukua).
- Generación con streaming mediante `TextStreamer` y decodificación con caché activada.
- Soporte de plantilla de chat mediante `apply_chat_template`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Asistente conversacional ligero en dispositivos de borde: con 151,5 M de parámetros totales y 66,5 M activos, el modelo cabe en CPU y en GPUs integradas, lo que permite desplegar un chatbot local sin conexión.
- Prototipado rápido de interfaces de chat: el formato ChatML y la plantilla integrada permiten montar un front-end conversacional en pocas líneas de código con `transformers`.
- Educación y demostraciones de arquitecturas MoE: al ser un modelo pequeño con MoE, MLA y atención sub-cuadrática, sirve para estudiar y experimentar con estas técnicas en hardware modesto.
- Generación de texto en streaming de baja latencia: el KV-cache reducido (3,01 MB a N=2048) y el coste O(1) de la atención global favorecen la decodificación incremental en entornos con memoria limitada.
- Filtrado y clasificación de conversaciones: puede emplearse como generador de respuestas de referencia o etiquetador en pipelines de datos conversacionales en inglés.
- Pruebas de alineación y preferencias: al estar entrenado con SFT + RPO-DPO, resulta útil como banco de pruebas para comparar métodos de alineación en modelos de escala reducida.
- Investigación sobre eficiencia de atención: permite medir el impacto del decaimiento global y la atención latente en tareas de lenguaje con presupuesto de cómputo mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 303 MB en BF16 para los pesos; en FP32 rondaría los 600 MB. El KV-cache a N=2048 y batch 1 en BF16 es de 3,01 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (>= 4.46.0) con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kilat2.0-150M-MoE-Instruct | 151,5 M totales / 66,5 M activos | no disponible | Apache 2.0 | Hugging Face, transformers |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens (según su model card pública) | Apache 2.0 | Hugging Face, transformers, GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según su model card pública) | Apache 2.0 | Hugging Face, transformers, GGUF, vLLM |

La comparación se limita a parámetros, contexto y licencia; no se dispone de datos de rendimiento del modelo Kilat para contrastar benchmarks con las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre FineWeb-Edu y datasets conversacionales en inglés, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: alto en un modelo de 151,5 M de parámetros; no debe usarse como fuente factual sin verificación.
- Limitación de idioma: solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no declarada; el uso más allá de 2048 tokens no está documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar antes de usarlo en producción.
- No se documenta soporte de tool calling, agentes ni cuantización GGUF, lo que limita su integración en pipelines estándar de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo acumula muy poca adopción (666 descargas, 0 likes), por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/Kilat2.0-150M-MoE-Instruct
- Modelo base: https://huggingface.co/AiRukua/Kilat2.0-150M-MoE-Base
- Modelo base referenciado en la model card: https://huggingface.co/AiRukua/kilat-small-150M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset ultrafeedback-binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
