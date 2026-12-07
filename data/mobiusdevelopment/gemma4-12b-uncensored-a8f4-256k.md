# MobiusDevelopment/Gemma4-12B-Uncensored-A8F4-256K

## Resumen

Gemma4-12B-Uncensored-A8F4-256K es una cuantización mixta de precisión del modelo Gemma 4 12B instruido de Google, publicada por el usuario MobiusDevelopment. Parte de los pesos QAT (quantization-aware training) de Google y de una versión previa descensurada con la herramienta Heretic v1.2.0, que eliminó los rechazos del modelo original modificando únicamente la proyección de salida de atención (`attn.o_proj`) de las capas 24 a 35. El resultado se distribuye en formato GGUF y está pensado para ejecutarse íntegramente en GPU con llama.cpp u Ollama.

La innovación principal es el esquema de cuantización A8F4: atención (q, k, v, output) y embeddings se mantienen en Q8_0, mientras que solo la FFN se cuantiza con la mezcla estándar Q4_K_M. Según el autor, esto reduce la divergencia KL frente a BF16 a 0,038 (frente a 0,058 de un Q4_K_M convencional) y limita el incremento de perplejidad a un 5,7 % (frente al 19,0 %). El archivo pesa 8,79 GB y, con caché KV en q8_0 y flash attention, permite mantener los 256K tokens de contexto completos en unos 10 GB de VRAM.

El modelo conserva las capacidades multimodales del original (visión, con un proyector Q8_0 de 0,16 GB) y el modo de razonamiento activado por defecto. Está liberado bajo licencia Apache 2.0. Es relevante para quienes necesitan un modelo de 12B con contexto muy largo, capacidades de imagen y sin filtros de rechazo, ejecutable en una GPU de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), multimodal image-text-to-text |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | GGUF mixta A8F4: atención y embeddings Q8_0; FFN Q4_K_M (ffn_gate y ffn_up Q4_K; ffn_down mitad Q6_K, mitad Q4_K); proyector de visión Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | GGUF (archivo principal de 8,79 GB más proyector mmproj Q8_0 de 0,16 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer Gemma 4 de 12B parámetros con capacidad multimodal (entrada de imagen y texto). No se ha reentrenado desde cero: la cadena de derivación parte de `google/gemma-4-12B-it-qat-q4_0-unquantized`, pesos con entrenamiento consciente de cuantización de Google. Sobre esa base, el usuario llmfan46 aplicó Heretic v1.2.0, una técnica de edición que elimina los comportamientos de rechazo modificando únicamente la proyección de salida de atención de las capas 24 a 35; el resto de tensores permanece intacto respecto a los pesos de Google.

La cuantización A8F4 se generó con `llama-quantize` (llama.cpp b13032) sin imatrix, partiendo de la conversión a BF16. La lógica es mantener en Q8_0 los tensores que se aplican a cada token (atención y embeddings, donde además reside la edición de Heretic) y comprimir a 4 bits la FFN, que concentra aproximadamente dos tercios de los pesos y tolera mejor la pérdida de precisión. El autor reporta, medido sobre 60 KB de código Python (32 fragmentos de 512 tokens) frente a BF16: divergencia KL mediana de 0,038, incremento de perplejidad del 5,7 % y coincidencia del token superior del 83,6 %. Una variante con FFN íntegramente en Q4_0 obtuvo una KL equivalente pero resultó un 15 % más lenta, por lo que no se publicó.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Modo de razonamiento (thinking) activado por defecto y separable de la respuesta final; se desactiva con `"think": false` en Ollama o `chat_template_kwargs: {"enable_thinking": false}` en llama.cpp.
- Comprensión de imágenes (pipeline image-text-to-text) mediante proyector Q8_0.
- Recuperación de información en contextos muy largos: el autor verifica recuperación correcta de código a 24K, 126K y 259K tokens.
- Comportamiento descensurado: responde a peticiones que el modelo original rechaza (el autor reporta 0 rechazos en 20 peticiones límite, frente a 9 del QAT Q4_0 de Google).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Idiomas soportados: no disponibles.
- Entrada de audio: el proyector incluye audio, pero el autor indica que no se probó.

## Casos de uso

- Análisis de repositorios completos: con 256K tokens de contexto se puede cargar un proyecto de código entero (el autor demuestra recuperación correcta a 259K tokens) y hacer preguntas de arquitectura, refactorización o localización de bugs sin trocear el código.
- Procesamiento de documentos extensos: contratos, expedientes o informes de cientos de páginas caben en una sola ventana, lo que permite resúmenes y extracción de datos con visión global del documento.
- Atención al cliente con historial largo: conversaciones multi-turno que acumulan mucho contexto sin perder información previa, gracias a la ventana de 256K y a la caché KV en q8_0.
- Análisis de imágenes en pipelines de documentos: extracción de información de capturas, escaneos o gráficos combinando el proyector de visión con el razonamiento del modelo.
- Generación de contenido sin filtros para entornos controlados: redacción de ficción gráfica, material de formación en seguridad ofensiva o pruebas de robustez, donde el modelo original rechazaría la petición.
- Despliegue local en estación de trabajo: con una RTX 3090 Ti (24 GB) el modelo corre al 100 % en GPU con los 256K completos en 10 GB de VRAM, lo que permite prototipado offline sin dependencia de API.
- Evaluación de robustez y red teaming: al ser un modelo descensurado, sirve para medir qué respuestas produce un modelo sin alineación y comparar con la versión original.

## Benchmarks y rendimiento

El autor no ha medido benchmarks estándar (MMLU-Pro, GSM8K, HumanEval+). Los datos publicados son métricas de fidelidad de cuantización y de velocidad.

| Metrica (vs BF16, corpus Python) | A8F4 | Q4_K_M |
|---|---|---|
| Divergencia KL mediana | 0,038 | 0,058 |
| Cambio de perplejidad | +5,7 % | +19,0 % |
| Coincidencia del token superior | 83,6 % | 81,2 % |

| Contexto | VRAM | Recuperación | Prompt processing | Generación |
|---|---|---|---|---|
| 32K | 9,5 GB | código a 24K tokens: correcto | 24K tokens en 9 s | 70 tok/s |
| 128K | 9,9 GB | código a 126K tokens: correcto | 126K tokens en 93 s | 39 tok/s |
| 256K | 10,0 GB | código a 259K tokens: correcto | 259K tokens en 306 s | 31 tok/s |

Medido en RTX 3090 Ti 24 GB con Ollama 0.40.21, flash attention activado y caché KV en q8_0. Con prompts cortos: 66-71 tok/s en llama.cpp b13032 y Ollama. El autor indica que la perplejidad absoluta es alta (aproximadamente 17) porque el corpus de código no es representativo del entrenamiento instruido; deben compararse las columnas, no los valores absolutos.

## Requisitos de hardware

- VRAM: 9,5 GB con 32K de contexto; 9,9 GB con 128K; 10,0 GB con 256K (flash attention y KV en q8_0). El autor recomienda 12 GB de VRAM para el contexto completo.
- GPU recomendadas: RTX 3090 Ti (medida por el autor), RTX 4090, RTX 4080, A100 o H100. Cabe en GPUs de consumo con al menos 12 GB de VRAM.
- Configuración de Ollama necesaria para las cifras: `OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0`. En tarjetas con menos VRAM, reducir `num_ctx`.
- Despliegue: Ollama 0.40.21 o superior (arquitectura gemma4) y llama.cpp (b13032 o posterior) con `--mmproj` para visión, `--jinja`, `-fa on`, `-ngl 99` y `-c 0`.
- Endpoint compatible con OpenAI en `http://localhost:11434/v1`.
- Rendimiento: 66-71 tok/s en prompts cortos; 70 tok/s a 32K; 39 tok/s a 128K; 31 tok/s a 256K. El prompt processing escala de 9 s (24K tokens) a 306 s (259K tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-12B-Uncensored-A8F4-256K | 12B | 256K | GGUF A8F4 (8,79 GB) | Apache 2.0 | Descensurado con Heretic; visión; no benchmarks estándar |
| llmfan46/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic | 12B | 256K (heredado) | safetensors BF16 | Apache 2.0 | Misma edición Heretic, sin cuantizar; requiere mucha más VRAM |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | 256K | QAT Q4_0 | Apache 2.0 | Modelo original con filtros de rechazo; el autor reporta 99/100 rechazos |
| Q4_K_M convencional del mismo modelo | 12B | 256K | GGUF Q4_K_M | Apache 2.0 | Peor fidelidad (KL 0,058, perplejidad +19 %) que A8F4 |

## Limitaciones y advertencias

- Modelo descensurado: responde a peticiones que el original rechaza (armas, phishing, contenido gráfico, sustancias peligrosas). El autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- No se han publicado benchmarks estándar (MMLU-Pro, GSM8K, HumanEval+); no hay evidencia medida de calidad en tareas de razonamiento, matemáticas o código más allá de la recuperación en contexto largo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha caracterizado específicamente para esta versión.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Entrada de audio no probada, aunque el proyector la incluye.
- La edición de Heretic solo afecta a `attn.o_proj` de las capas 24-35; el resto del comportamiento alineado del original puede persistir o degradarse de forma no uniforme.
- La perplejidad absoluta medida es alta (aproximadamente 17) por el corpus de evaluación; no debe interpretarse como indicador de calidad conversacional.
- Requiere Ollama 0.40.21 o posterior y llama.cpp reciente; versiones antiguas no soportan la arquitectura gemma4.
- Licencia Apache 2.0 heredada de Gemma 4: verificar los términos de uso de Gemma antes de un despliegue comercial, ya que la cadena de derivación incluye pesos de Google.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las cifras del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusDevelopment/Gemma4-12B-Uncensored-A8F4-256K
- Modelo base (Heretic): https://huggingface.co/llmfan46/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
