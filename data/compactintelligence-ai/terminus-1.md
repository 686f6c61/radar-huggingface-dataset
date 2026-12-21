# compactintelligence-ai/Terminus-1

## Resumen

Terminus 1 es un modelo de lenguaje multilingüe de pesos abiertos desarrollado por Compact Intelligence, orientado a inferencia eficiente en dispositivo (on-device) en inglés y siete idiomas indios (hindi, bengalí, tamil, telugu, maratí, guyaratí y canarés). Es un transformer decoder-only denso de aproximadamente 1,71B parámetros almacenados (1,57B entrenables en la configuración de investigación), afinado a partir del checkpoint base XHToken/Spark-X2.5-1.7B.

El modelo combina reconstrucción de vocabulario, preentrenamiento continuo multilingüe y destilación on-policy, con modos de razonamiento seleccionables (directo, esfuerzo bajo y esfuerzo alto). Su principal reclamo técnico es la eficiencia de tokenización en lenguas índicas: frente al tokenizador del modelo base Spark, reduce entre un 24,7% y un 41,9% los tokens necesarios en hindi, bengalí, tamil, telugu, maratí, guyaratí y canarés, con solo un 0,9% de aumento en inglés.

Es relevante ahora porque demuestra que un modelo compacto (~1,7B) puede competir en benchmarks índicos con modelos de 12B y 17B cuando se activa el modo de razonamiento, y porque ofrece despliegue práctico en CPU, móvil Android, Apple Silicon (MLX) y formatos GGUF/ONNX, con un peso Q4_K_M de solo 1,30 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | Aproximadamente 1,71B almacenados (1,57B entrenables en la configuración de investigación) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; la model card recomienda empezar con 8.192 tokens en escritorio y ampliar según memoria |
| Tipos de cuantizacion | BF16 (principal); GGUF Q4_K_M (1,30 GB), Q4_0 (1,22 GB), Q8_0 (1,94 GB); MLX 4-bit; ONNX |
| Idiomas soportados | Inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés (y hinglish como tag) |
| Licencia | compact-open-model-license-v1.0 (etiquetada como "other") |
| Formato de pesos | Safetensors (BF16); también GGUF, MLX y ONNX en repositorios derivados |
| Vocabulario | 65.536 tokens |
| Entradas / salidas | Texto / texto |
| Modos de razonamiento | Directo (sin thinking), thinking con esfuerzo bajo, thinking con esfuerzo alto |
| Modelo base | XHToken/Spark-X2.5-1.7B |
| Librería | transformers (requiere código personalizado y transformers==5.19.0) |

## Arquitectura y entrenamiento

Terminus 1 es un transformer decoder-only denso construido sobre el checkpoint Spark-X2.5-1.7B. El entrenamiento se organiza en tres fases descritas por el autor: reconstrucción de vocabulario (tokenizador ampliado a 65.536 tokens con mejor cobertura de lenguas índicas), preentrenamiento continuo multilingüe (CPT) y destilación on-policy para producir el asistente final. El checkpoint base de adaptación es Terminus-1-Base, correspondiente a la actualización CPT 720, y los resultados de benchmarks de asistente aplican únicamente al modelo post-entrenado.

La innovación técnica destacable es la eficiencia del tokenizador en escrituras índicas: en Belebele se observan reducciones de tokens del 41,9% en telugu, 34,2% en tamil, 32,2% en canarés, 28,7% en maratí, 28,6% en bengalí, 27,0% en guyaratí y 24,7% en hindi respecto al tokenizador base Spark, con un incremento del 0,9% en inglés. El modelo incorpora además un mecanismo de esfuerzo de razonamiento seleccionable mediante los parámetros `enable_thinking` y `reasoning_effort` en la plantilla de chat (etiquetas think internas para el modo de razonamiento). No se han publicado en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y siete idiomas indios, con soporte de hinglish.
- Razonamiento en tres modos: directo (non-thinking), esfuerzo bajo y esfuerzo alto.
- Capacidad declarada de superar a modelos de 12B y 17B (Krutrim-2 12B, Param2 17B) en cinco benchmarks índicos cuando el modo de razonamiento está activado.
- Eficiencia de tokenización en lenguas índicas, que reduce coste y latencia en inferencia.
- Ejecución en dispositivo: CPU, Android (app Compact Intelligence), Apple Silicon vía MLX 4-bit, y despliegue en Ollama y LM Studio.
- Plantilla de chat embebida con controles de razonamiento.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en hindi y otras lenguas índicas en dispositivos de gama media: con pesos Q4_K_M de 1,30 GB y ejecución en CPU, el modelo puede atender chat multi-turno localmente sin GPU, lo que lo hace adecuado para apps Android o escritorio con recursos limitados.
- Atención al cliente multilingüe en India: el modelo cubre inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí y canarés, y la reducción de tokens en escrituras índicas abarata las conversaciones largas en esos idiomas.
- Generación de contenido educativo en lenguas regionales: los ejemplos de la model card (explicar la fotosíntesis en bengalí, contar una historia en telugu) muestran uso para materiales didácticos y resúmenes en idiomas con poca cobertura en modelos abiertos.
- Razonamiento asistido en modo thinking para tareas de varios pasos: activando `reasoning_effort` alto, el modelo puede abordar problemas que requieren cadena de razonamiento, con la advertencia de que consume más presupuesto de salida.
- Prototipado e investigación en NLP índico: al publicar el checkpoint base (Terminus-1-Base, actualización CPT 720), el modelo sirve como punto de partida para adaptaciones posteriores (fine-tuning) en lenguas índicas.
- Despliegue embebido en aplicaciones de escritorio con Ollama o LM Studio: el comando `ollama run compactintelligence/terminus-1 --think=false` permite integrar el modelo en flujos locales de productividad sin infraestructura cloud.
- Evaluación comparativa de tokenizadores: la eficiencia medida en Belebele lo convierte en referencia práctica para estudiar el impacto de la tokenización en coste de inferencia multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks detallados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo afirma cualitativamente que el modelo lidera todos los modelos comparados de hasta 2,5B parámetros en cinco benchmarks de lenguas índicas, en modos thinking y non-thinking, y que con thinking supera a Krutrim-2 12B y Param2 17B en esos cinco benchmarks. También reporta las cifras de eficiencia de tokenización en Belebele citadas en la sección de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 3,4 GB de pesos (tamaño del repo 3,4 GB); Q8_0 ocupa 1,94 GB; Q4_K_M ocupa 1,30 GB; Q4_0 ocupa 1,22 GB; MLX 4-bit disponible para Apple Silicon.
- GPU recomendadas: no se especifican GPU concretas en la información disponible; por tamaño, cabe en GPUs consumer con 4-8 GB de VRAM en cuantización 4-bit y en GPUs de datacenter (A100, H100) sin problema en BF16.
- Cabe en GPU consumer: sí, en tarjetas con al menos ~4 GB de VRAM usando cuantizaciones Q4; también en CPU y en Android.
- Opciones de despliegue: transformers (con `trust_remote_code=True` y transformers==5.19.0), Ollama, LM Studio, MLX (Apple Silicon), ONNX, y GGUF para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card recomienda iniciar con contexto de 8.192 tokens y aumentarlo según memoria; advierte de que el esfuerzo de razonamiento alto puede agotar el presupuesto de salida.
- Requisitos de software: Python ≥ 3.10 y transformers==5.19.0; transformers 4.x no carga el tokenizador `TokenizersBackend` y 5.27.x genera resultados incorrectos según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus 1 | ~1,71B almacenados (1,57B entrenables) | No disponible (recomendado iniciar en 8.192) | Lidera modelos hasta 2,5B en 5 benchmarks índicos; con thinking supera a Krutrim-2 12B y Param2 17B | compact-open-model-license-v1.0 | Hugging Face (BF16, GGUF, MLX, ONNX), Ollama, LM Studio, app Android |
| Spark-X2.5-1.7B (modelo base) | ~1,7B | No disponible | Base del que deriva Terminus 1; tokenizador menos eficiente en lenguas índicas | No disponible | Hugging Face (XHToken/Spark-X2.5-1.7B) |
| Krutrim-2 12B | 12B | No disponible | Superado por Terminus 1 en 5 benchmarks índicos con thinking | No disponible | No disponible |
| Param2 17B | 17B | No disponible | Superado por Terminus 1 en 5 benchmarks índicos con thinking | No disponible | No disponible |

Los datos de Krutrim-2 y Param2 provienen únicamente de las afirmaciones de la model card de Terminus 1; no se han verificado de forma independiente en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado sobre datos web multilingües, cabe esperar sesgos propios de esos corpus.
- Riesgo de alucinación: no se cuantifica; el modo thinking con esfuerzo alto puede consumir el presupuesto de salida y producir respuestas truncadas o incompletas si no se ajusta `max_new_tokens`.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; la model card sugiere empezar en 8.192 tokens. La cobertura se limita a inglés y siete lenguas índicas (más hinglish); no hay soporte declarado para otras lenguas.
- Restricciones de licencia: la licencia es compact-open-model-license-v1.0 (etiquetada como "other"); no se detallan en la información disponible las condiciones de uso comercial, por lo que debe revisarse el archivo LICENSE antes de un despliegue en producción.
- Caveats de producción: el repositorio incluye código personalizado (`custom_code`) y requiere `trust_remote_code=True`, lo que implica revisar el código antes de habilitar ejecución remota. La versión de transformers es crítica: 4.x no carga el tokenizador y 5.27.x genera basura según la model card; solo 5.19.0 está verificada.
- Los benchmarks de asistente aplican al modelo post-entrenado, no al checkpoint base Terminus-1-Base (actualización CPT 720), que tiene sus propias limitaciones de procedencia.
- No se menciona soporte de tool calling, agentes, visión ni audio, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1
- Checkpoint base de adaptación: https://huggingface.co/compactintelligence-ai/Terminus-1-Base
- GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- MLX 4-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Modelo base Spark-X2.5-1.7B: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Blog de investigación: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
- Página del producto/app: https://compactintelligence.in/terminus
