# Maxkuo/Qwen3-ASR-0.6B-zh-TW

## Resumen

Qwen3-ASR-0.6B-zh-TW es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán y en code-switching mandarín-inglés, obtenido mediante fine-tuning con LoRA del modelo base Qwen/Qwen3-ASR-0.6B. Lo publica el desarrollador Maxkuo bajo licencia CC-BY-SA-4.0 y está pensado para transcripción de audio en chino tradicional con mezcla de términos en inglés, un escenario habitual en reuniones, clases y medios taiwaneses.

El modelo mantiene exactamente el mismo tamaño, arquitectura y ruta de inferencia que el base, por lo que funciona como reemplazo directo en cualquier entorno donde ya corra Qwen3-ASR-0.6B (vLLM, qwen-asr). Frente al base, el autor reporta mejoras notables en conjuntos de prueba de mandarín taiwanés y una reducción de las alucinaciones en silencios: en 153 silencios reales no generó ninguna frase inventada en su servidor con vLLM en fp8, mientras que el base lo hizo en el 6,5 % de los casos.

Su relevancia actual radica en que cubre un nicho poco atendido (mandarín de Taiwán con code-switching) con un modelo pequeño de 0,6B parámetros, desplegable en GPU de consumo y con variantes cuantizadas (W4, MLX q8, GGUF) para Mac, Windows y Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer para reconocimiento del habla), misma que Qwen/Qwen3-ASR-0.6B |
| Parametros totales | 0,6B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (vLLM), 4-bit (W4), 8-bit MLX (q8), GGUF |
| Idiomas soportados | zh (mandarín de Taiwán, chino tradicional), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (repo principal); GGUF, W4 y MLX q8 en repos derivados |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen3-ASR-0.6B original mediante LoRA, según indican las etiquetas del repositorio. No se ha publicado en la información disponible el detalle de la arquitectura interna (número de capas, atención, codificador de audio), el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el tamaño, la arquitectura y la ruta de inferencia son idénticos a los del modelo base.

Los datos de entrenamiento y evaluación declarados incluyen Maxkuo/Qwen3-ASR-zh-TW-train, Common Voice 19 zh-TW, NTUML2021 (clases de machine learning de la Universidad Nacional de Taiwán), ASCEND (conversaciones code-switching de Hong Kong), TaiMECS, Common Voice 16 zh-CN y Taiwan-Tongues-ASR-CE-dataset-en-sample. Como innovación destacable, el autor reporta que el fine-tuning reduce las alucinaciones en silencios: en 153 silencios reales el modelo no generó ninguna frase inventada en vLLM con fp8, frente al 6,5 % del base en las mismas condiciones.

## Capacidades

- Reconocimiento automático del habla en mandarín de Taiwán con salida en chino tradicional.
- Code-switching mandarín-inglés: reconoce términos en inglés dentro de frases en chino.
- Transcripción de audio con la misma interfaz y ruta de inferencia que Qwen3-ASR-0.6B (vLLM, qwen-asr).
- Comportamiento conservador en silencios: no inventa frases en audio sin habla según las pruebas del autor.
- Soporte de cuantización a 4-bit, 8-bit MLX y GGUF para despliegue en hardware variado.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y clases en Taiwán: el modelo está ajustado con datos de NTUML2021 y mandarín taiwanés, por lo que transcribe grabaciones docentes y reuniones con términos técnicos en inglés mezclados con chino.
- Subtitulado de medios y pódcasts: con 0,6B parámetros y variantes GGUF/MLX, se puede ejecutar en local para generar subtítulos en chino tradicional, convirtiendo la salida con OpenCC (`s2tw`) si aparecen caracteres simplificados.
- Atención al cliente por voz: al ser un reemplazo directo de Qwen3-ASR-0.6B en vLLM, se integra en pipelines existentes de transcripción de llamadas en mandarín taiwanés sin cambiar la infraestructura.
- Evaluación de calidad de audio y silencios: su comportamiento sin alucinaciones en silencios lo hace adecuado para procesar grabaciones con pausas largas, como llamadas telefónicas o audios de campo.
- Investigación en ASR code-switching: el modelo sirve como punto de partida para experimentos con ASCEND y TaiMECS, y el repositorio de GitHub del autor incluye comandos para reproducir la evaluación y el fine-tuning.
- Despliegue en dispositivos sin GPU dedicada: las variantes GGUF (0,6 a 1,6 GB) y MLX q8 (0,8 GB) permiten transcripción local en Mac con Apple Silicon o en Windows/Linux con transcribe.cpp.
- Procesamiento por lotes de archivos de audio: con vLLM se puede servir el modelo vía API compatible con OpenAI y transcribir volúmenes grandes de grabaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (tasa de error en porcentaje, menor es mejor; chino por carácter, inglés por palabra):

| Conjunto de prueba | Este modelo | TEA-ASR-1.1-mini | Breeze-ASR-25 (1,5B) |
|---|---|---|---|
| Common Voice 19 zh-TW (5.013 enunciados) | 4,46 | 5,51 | 7,09 |
| NTUML2021 (subconjunto, 2.000 enunciados) | 5,78 | 8,72 | 8,66 |
| ASCEND (subconjunto, 439 enunciados) | 9,57 | 11,38 | 17,17 |
| GigaSpeechBench Mandarin (12 dominios) | 4,94 | 6,09 | 10,72 |
| Legislative Yuan IVOD (solo sustituciones y borrados) | 6,82 | 8,97 | 5,50 |

Los tres primeros resultados están declarados en el model-index con `verified: false`. El autor señala que Breeze-ASR-25 sigue siendo mejor en discurso legislativo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9 GB en el repo principal (safetensors), 1,3 GB en la variante W4, 0,8 GB en MLX q8 y entre 0,6 y 1,6 GB en GGUF, según los tamaños publicados por el autor.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de vLLM (por ejemplo, A100, H100, RTX 4090) para el despliegue en servidor; el modelo también corre en GPU de consumo por su tamaño reducido.
- Cabe en GPU de consumo: sí, con 0,6B parámetros y cuantizaciones de 0,6 a 1,9 GB es viable en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: vLLM (build con soporte Qwen3-ASR), paquete qwen-asr, mlx-qwen3-asr en Apple Silicon y transcribe.cpp con GGUF en Windows, Linux o Mac.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW (este) | 0,6B | ASR mandarín Taiwán + code-switching | cc-by-sa-4.0 | Hugging Face, variantes W4/MLX/GGUF |
| Qwen3-ASR-0.6B (base) | 0,6B | ASR general | no disponible en la información | Hugging Face |
| Qwen3-ASR-1.7B-zh-TW | 1,7B | ASR mandarín Taiwán, más preciso | cc-by-sa-4.0 (según el autor) | Hugging Face, 4,7 GB |
| Breeze-ASR-25 | 1,5B | ASR mandarín taiwanés | no disponible en la información | Hugging Face |
| TEA-ASR-1.1-mini | no disponible | ASR mandarín | no disponible en la información | no disponible |

Según los datos del autor, este modelo supera a TEA-ASR-1.1-mini y Breeze-ASR-25 en Common Voice 19 zh-TW, NTUML2021, ASCEND y GigaSpeechBench Mandarin, pero queda por detrás de Breeze-ASR-25 en Legislative Yuan IVOD (6,82 frente a 5,50). La versión de 1,7B del mismo autor es más precisa pero más pesada.

## Limitaciones y advertencias

- Puede emitir caracteres simplificados en algunas entradas; el autor recomienda convertir con OpenCC (`s2tw`) si se necesita chino tradicional.
- El comportamiento sin alucinaciones en silencios se probó solo con 153 silencios reales en vLLM fp8; no se evaluaron música, televisión ni voces de fondo.
- Breeze-ASR-25 obtiene mejor resultado en discurso legislativo (IVOD), por lo que este modelo no es la mejor opción para ese dominio.
- La licencia CC-BY-SA-4.0 impone atribución y compartir igual: el uso comercial es posible, pero los trabajos derivados deben distribuirse bajo la misma licencia.
- Los resultados de benchmarks están declarados por el autor con `verified: false`; no han sido verificados de forma independiente.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- No se documentan sesgos específicos ni límites de longitud de contexto en la información disponible.
- Es un modelo exclusivamente de ASR: no soporta generación de texto, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Versión 1.7B: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Versión W4: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4
- Versión MLX q8: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Versión GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Demo en navegador (versión 1.7B): https://huggingface.co/spaces/Maxkuo/taiwan-mandarin-asr-comparison
- Código en GitHub: https://github.com/maxkuo-gc/qwen3-asr-zh-tw
- README en chino tradicional del repo: https://github.com/maxkuo-gc/qwen3-asr-zh-tw/blob/main/README.zh-TW.md
- Paquete qwen-asr: https://github.com/QwenLM/Qwen3-ASR
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Discusiones del modelo: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW/discussions
