# compactintelligence-ai/Terminus-1

## Resumen

Terminus 1 es un modelo de lenguaje multilingue de pesos abiertos desarrollado por Compact Intelligence, derivado del modelo base Spark-X2.5-1.7B mediante reconstruccion de vocabulario, preentrenamiento continuado multilingue y destilacion on-policy. Se trata de un transformer decoder-only denso de aproximadamente 1.57B parametros entrenables y 1.71B parametros almacenados en el checkpoint, con un vocabulario de 65.536 tokens.

Su principal propuesta de valor es el rendimiento en lenguas indicas: cubre ingles, hindi, bengali, tamil, telugu, marathi, gujarati y kannada, y en las evaluaciones publicadas por el autor supera a modelos de hasta 2.5B parametros en cinco benchmarks de lenguas indicas, tanto en modo thinking como en modo directo. Ademas, con razonamiento activado, el autor reporta resultados superiores a Krutrim-2 12B y Param2 17B en los cinco benchmarks indicos comparados.

El modelo incorpora un mecanismo de esfuerzo de razonamiento seleccionable (directo, bajo y alto) y una tokenizacion reconstruida que reduce en un 37.5% el numero de tokens indicos en Belebele respecto al tokenizador del modelo base, con un incremento del 0.9% en ingles. Su relevancia actual radica en ofrecer una alternativa compacta y eficiente para despliegue en entornos con recursos limitados que necesitan cobertura de lenguas indicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | Aproximadamente 1.71B (checkpoint almacenado); 1.707.657.216 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF, MLX y ONNX disponibles en repositorios separados |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, marathi, gujarati y kannada |
| Licencia | compact-open-model-license-v1.0 |
| Formato de pesos | Safetensors (BF16); variantes GGUF, MLX y ONNX |
| Vocabulario | 65.536 tokens |
| Modelo base | XHToken/Spark-X2.5-1.7B |
| Modos de razonamiento | Directo, low effort y high effort |
| Entradas / salidas | Texto / texto |
| Libreria | Transformers 5.19.0 (version verificada) |

## Arquitectura y entrenamiento

Terminus 1 es un transformer decoder-only denso construido sobre el backbone Spark-X2.5-1.7B. El proceso de adaptacion consta de cuatro fases: reconstruccion de vocabulario y alineacion de embeddings, preentrenamiento continuado multilingue, ajuste fino supervisado (SFT) y destilacion on-policy desde Spark-X2.6-4B. El vocabulario reconstruido conserva 44.224 piezas originales e introduce 21.312 piezas nuevas, lo que permite reducir el coste de tokenizacion en lenguas indicas.

El entrenamiento se ejecuto en aceleradores AMD Instinct MI300X con precision mixta FP8, BF16 y FP32. El modelo incluye codigo personalizado (custom_code) en el repositorio, por lo que es necesario revisarlo antes de habilitar la ejecucion remota. La configuracion de razonamiento se controla mediante los parametros `enable_thinking` y `reasoning_effort` pasados a `apply_chat_template`, con etiquetas think internas para los modos de razonamiento.

## Capacidades

- Generacion de texto en ingles y siete lenguas indicas (hindi, bengali, tamil, telugu, marathi, gujarati y kannada).
- Razonamiento con esfuerzo seleccionable: modo directo (sin thinking), thinking de bajo esfuerzo y thinking de alto esfuerzo.
- Razonamiento matematico, evaluado en Indic-GSM8K.
- Comprension lectora y conocimiento multilingue, evaluado en MILU, Indic-MMLU-Pro, Indic-ARC y Belebele.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Tokenizacion eficiente para lenguas indicas gracias al vocabulario reconstruido.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en lenguas indicas: el modelo puede gestionar conversaciones multi-turno en hindi, bengali, tamil, telugu, marathi, gujarati y kannada, con la ventaja de una tokenizacion un 37.5% mas eficiente en indico que reduce el coste por consulta.
- Razonamiento matematico en contextos educativos: con el modo thinking de alto esfuerzo, el modelo obtiene 76.0 en Indic-GSM8K, lo que lo hace adecuado para tutoria y resolucion de problemas en lenguas indicas.
- Clasificacion y respuesta a preguntas en indico: los resultados en Indic-MMLU-Pro (45.6) e Indic-ARC (84.0) en modo thinking lo hacen util para sistemas de QA y evaluacion de conocimiento en esos idiomas.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 1.7B parametros con variantes GGUF, MLX y ONNX, puede ejecutarse en portatiles, Apple Silicon y entornos de borde.
- Procesamiento de documentos multilingues: la reduccion de tokens indicos abarata el procesamiento de corpus en hindi, bengali, tamil, etc., en pipelines de analisis y resumen.
- Sistemas de traduccion y normalizacion de texto: el modelo puede emplearse como componente de traduccion o reformulacion entre ingles y las siete lenguas indicas soportadas.
- Investigacion en eficiencia de tokenizacion: el vocabulario reconstruido (44.224 piezas originales + 21.312 nuevas) sirve como referencia para estudios de compresion de tokens en lenguas de bajos recursos.

## Benchmarks y rendimiento

Comparativa publicada por el autor (puntuaciones en %, mayor es mejor; thinking con esfuerzo alto):

| Modelo | MILU | Indic-MMLU-Pro | Indic-ARC | Belebele | English MMLU | Indic-GSM8K |
|---|---:|---:|---:|---:|---:|---:|
| Terminus 1 (thinking) | 55.3 | 45.6 | 84.0 | 74.2 | 65.5 | 76.0 |
| Terminus 1 (non-thinking) | 45.9 | 34.7 | 68.0 | 65.9 | 63.1 | 67.7 |
| Dhir-2B | 42.3 | 25.1 | 48.4 | 55.8 | 47.6 | 56.7 |
| Qwen3.5-2B | 39.7 | 26.2 | 53.6 | 52.8 | 64.1 | 34.7 |
| IndicGemma-2B | 24.7 | 11.0 | 24.5 | 23.0 | — | 4.9 |
| Sarvam-1 2.5B | 37.1 | 16.0 | 51.0 | 45.4 | — | 8.2 |
| Dhir-5B | 43.5 | 29.2 | 57.1 | 63.0 | 47.2 | 68.6 |
| Krutrim-2 12B | 54.5 | 29.0 | 68.9 | 67.1 | 36.0 | 62.4 |
| Param2 17B | 49.4 | 22.6 | 65.2 | 58.1 | 39.2 | 69.7 |

Notas del autor: las comparaciones no estan igualadas por computo de inferencia; las mediciones de investigacion son distintas de la evaluacion del checkpoint BF16. La model card menciona una tabla adicional de evaluacion del checkpoint BF16 (greedy, dataset completo) con columnas de thinking off y thinking high, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3.4 GB de pesos mas overhead de activaciones y KV cache; el tamano del repositorio es de 3.4 GB.
- Cuantizaciones disponibles en GGUF, MLX y ONNX permiten reducir el consumo de memoria por debajo de los 3.4 GB en funcion del nivel de cuantizacion.
- GPU recomendadas: el autor no especifica GPU concretas; el entrenamiento se realizo en AMD Instinct MI300X.
- Compatibilidad con GPU de consumo: por tamano (1.7B parametros), es viable en GPU consumer como RTX 4090, RTX 3090 o inferiores con cuantizacion, aunque no hay datos oficiales de latencia.
- Opciones de despliegue: Transformers 5.19.0 (version verificada; 4.x no carga el tokenizador TokenizersBackend y 5.27.x genera salida incorrecta), llama.cpp/Ollama mediante GGUF, MLX en Apple Silicon y ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento indico (MILU / Belebele) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus 1 | ~1.71B | No disponible | 55.3 / 74.2 (thinking) | compact-open-model-license-v1.0 | Hugging Face (BF16, GGUF, MLX, ONNX) |
| Dhir-2B | ~2B | No disponible | 42.3 / 55.8 | No disponible | Hugging Face |
| Qwen3.5-2B | ~2B | No disponible | 39.7 / 52.8 | No disponible | Hugging Face |
| Dhir-5B | ~5B | No disponible | 43.5 / 63.0 | No disponible | Hugging Face |
| Krutrim-2 12B | ~12B | No disponible | 54.5 / 67.1 | No disponible | Hugging Face |
| Param2 17B | ~17B | No disponible | 49.4 / 58.1 | No disponible | Hugging Face |

Terminus 1 destaca por superar en MILU y Belebele a modelos de mayor tamano como Krutrim-2 12B y Param2 17B en modo thinking, y por ofrecer variantes cuantizadas (GGUF, MLX, ONNX) para despliegue local.

## Limitaciones y advertencias

- La licencia compact-open-model-license-v1.0 es una licencia "other"; deben revisarse sus terminos antes de uso comercial.
- El modelo requiere codigo personalizado (`trust_remote_code=True`); es necesario auditar el codigo antes de habilitar la ejecucion remota.
- Solo funciona correctamente con Transformers 5.19.0: las versiones 4.x no cargan el tokenizador TokenizersBackend y la 5.27.x genera salida incorrecta.
- La longitud de contexto no esta documentada en la informacion disponible.
- Los resultados de benchmarks son mediciones de investigacion del autor y no estan igualados por computo de inferencia; pueden no ser directamente comparables.
- Las mediciones del checkpoint BF16 no estan completas en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; aplican las precauciones habituales en modelos de 1.7B.
- Sesgos conocidos: no documentados en la informacion disponible.
- Cobertura limitada a ingles y siete lenguas indicas; no se menciona soporte de otras lenguas.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1
- Variante GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Variante MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Variante ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Demo (Space): https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
