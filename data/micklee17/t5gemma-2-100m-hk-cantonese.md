# micklee17/t5gemma-2-100m-hk-cantonese

## Resumen

t5gemma-2-100m-hk-cantonese es un modelo seq2seq de traducción y reescritura de texto desarrollado por el usuario de Hugging Face micklee17. Su función concreta es convertir chino estándar escrito (simplificado o tradicional) en cantonés coloquial de Hong Kong en caracteres tradicionales, resolviendo el paso de registro escrito a habla coloquial que los traductores genéricos no cubren bien.

El modelo es un T5Gemma-2 con arquitectura asimétrica de 12 capas de encoder y 4 de decoder, destilado por conocimiento desde micklee17/t5gemma-2-270m-hk-cantonese (a su vez derivado de google/t5gemma-2-270m-270m). Cuenta con 100,7 millones de parámetros únicos solo de texto y un vocabulario BPE podado sin pérdida de 262.144 a 18.048 tokens. Su relevancia está en el despliegue en el borde: el autor reporta 159 ms en escritorio y 188 ms en Android de gama alta con WASM SIMD de un hilo, lo que lo hace apto para navegador y móvil mediante ONNX Runtime Web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma2ForConditionalGeneration (seq2seq transformer asimétrico: 12 capas encoder, 4 capas decoder, hidden_size=640, 4 cabezas de atención, 1 cabeza KV, head_dim=256, sliding_window=512; torre de visión eliminada) |
| Parametros totales | 100.730.752 (11,6 M de embeddings + 89,2 M de cuerpo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 512 tokens en atención; longitud máxima total no disponible |
| Tipos de cuantizacion | FP16 (ONNX), BF16 (safetensors); el autor indica que no se usa cuantización MatMulNBits (INT4) |
| Idiomas soportados | zh (chino estándar, simplificado y tradicional) y yue (cantonés de Hong Kong) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (BF16) y ONNX (FP16: encoder_model_fp16.onnx, decoder_model_fp16.onnx) |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder asimétrico de la familia T5Gemma-2, con 12 capas en el encoder y 4 en el decoder. El encoder es bidireccional y precalcula las claves y valores de atención cruzada (cross_k_0..11 y cross_v_0..11); el decoder funciona en modo de un solo paso con caché KV. La atención emplea 4 cabezas de consulta y 1 de clave/valor con head_dim de 256 y ventana deslizante de 512. Los módulos de visión del checkpoint base se han eliminado, por lo que el checkpoint es exclusivamente de texto.

El entrenamiento combina destilación de conocimiento desde el modelo maestro de 270 M (micklee17/t5gemma-2-270m-hk-cantonese) con una pérdida de 0,5·CE + 0,5·KL a temperatura 2,0, conservando todas las capas de atención completa del maestro. El modelo card menciona además un ajuste con DPO (prueba de humo con 40 pares y 5 pasos en una A800, 6,3 s, 2,16× más rápida que la línea base de 270 M). El vocabulario se redujo de 262.144 a 18.048 tokens mediante poda BPE sin pérdida, manteniendo el respaldo de bytes UTF-8. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Reescritura y traducción de chino estándar escrito (simplificado o tradicional) a cantonés coloquial de Hong Kong en caracteres tradicionales.
- Conversión de registro escrito a habla coloquial (written-to-spoken) con vocabulario cantones de uso cotidiano.
- Generación condicional seq2seq con decodificación greedy o beam search y no_repeat_ngram_size.
- Inferencia en navegador mediante onnxruntime-web con WASM SIMD de un hilo y en dispositivos Android de gama alta.
- Ejecución en Python con transformers (T5Gemma2ForConditionalGeneration) en BF16, en CPU o CUDA.
- No incluye visión, ni tool calling, ni llamada a funciones, ni modo de razonamiento explícito; el pipeline declarado es únicamente translation.

## Casos de uso

- Localización de interfaces para el mercado de Hong Kong: convertir cadenas en chino estándar (avisos, botones, mensajes de error) a cantonés coloquial antes de mostrarlas, ejecutando el modelo en el propio navegador con ONNX Runtime Web sin enviar datos a un servidor.
- Subtitulado y doblaje: transformar guiones escritos en chino estándar a diálogo cantones natural para producción de vídeo, aprovechando la distinción escrita/hablada que el modelo trata de forma explícita.
- Asistentes de chat en móvil: reescritura de respuestas de un LLM general al registro cantones de Hong Kong; con 100,7 M de parámetros y FP16 de 239,1 MiB en ONNX, cabe en memoria de un móvil de gama alta (188 ms por petición en Android según el autor).
- Traducción en el borde sin conexión: aplicaciones PWA o extensiones de navegador que traducen contenido en chino estándar a cantonés en local, con carga en frío de 3,4 s reportada por el autor.
- Tecnologías del habla: generación de texto cantones para la entrada de un sistema TTS o para alineación con transcripciones; el modelo card menciona métricas de G2P (fallos 0 en el conjunto de evaluación) relacionadas con el pipeline de pronunciación.
- Corrección de estilo y coherencia de registro: normalizar documentación o contenido de comercio electrónico destinado a lectores de Hong Kong, comprobando la tasa de fuga de caracteres simplificados (0 en las evaluaciones reportadas).
- Procesamiento por lotes en servidor para moderación o enriquecimiento de contenido: con la variante FP16 y un único decoder de un paso, el modelo puede canalizarse en un servicio de traducción masiva de baja latencia sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | t5gemma-2-100m-hk-cantonese (v1.0.0) | 270m baseline (v1.0.0) |
|---|---:|---:|
| eval_mini Exact | 30,0 % | 24,0 % |
| eval_mini chrF++ | 66,84 | 65,19 |
| eval_mini Neg | 100,0 % | 100,0 % |
| Test(1000) chrF++ | 60,53 | 55,74 |
| inv112 chrF++ | 56,04 | 51,69 |
| Test(1000) Neg | 97,0 % | 96,5 % |
| Fuga de simplificado / fallo G2P / inversión de polaridad | 0 / 0 / 0 | 0 / 1 / 1 |
| Juez DeepSeek-V4.1-Flash-1214 Q8_0 en eval_mini | 94,0 % (4,32/5) | 88,0 % (4,16/5) |
| Juez DeepSeek-V4.1-Flash-1214 Q8_0 en inv112 | 65,18 % (3,60/5) | 63,39 % (3,46/5) |
| Paridad BF16 frente a FP16 ONNX (eval_mini, 65) | 63 / 65 | — |
| Velocidad de prueba DPO (40 pares / 5 pasos, A800) | 6,3 s (2,16×) | 13,6 s |

| Rendimiento WASM (1 hilo, SIMD) | Escritorio | Android |
|---|---:|---:|
| t5gemma-2-100m-hk-cantonese (FP16) | 159 ms (9,9 ms/token) | 188 ms (10,6 ms/token) |
| t5gemma-2-270m-hk-cantonese (INT4) | 2.507 ms (227,7 ms/token) | 4.452 ms (404,7 ms/token) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU) en la información disponible; todas las métricas anteriores proceden del model card del autor y se basan en conjuntos propios de evaluación.

## Requisitos de hardware

- VRAM o memoria para inferencia: el checkpoint BF16 ocupa 192,2 MB en safetensors; el ONNX FP16 pesa 152,4 MiB (encoder) + 86,7 MiB (decoder), es decir, 239,1 MiB en total en disco. En ejecución caben con holgura en 1-2 GB de memoria, incluyendo CPU.
- GPU recomendadas: no se requiere GPU para el uso previsto; con CUDA busca la A800 en el ajuste DPO. En una RTX 4090 o A100 el checkpoint cabe de forma trivial, pero el caso de uso declarado es CPU y dispositivo.
- GPU de consumo: cabe en cualquier GPU con más de 1 GB de VRAM; el despliegue del autor es WASM en CPU, con 159 ms en escritorio y 188 ms en Android de gama alta.
- Opciones de despliegue: transformers con T5Gemma2ForConditionalGeneration (BF16, attn_implementation="eager"), ONNX Runtime, onnxruntime-web con WASM SIMD de un hilo, e integración en navegador y móvil. No se documentan recetas de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: 9,9 ms/token en escritorio y 10,6 ms/token en Android con WASM de un hilo y SIMD; carga en frío de 3,4 s reportada. El autor afirma una mejora de 23,7× frente a la línea base de 270 M en INT4 en móvil. No hay datos de throughput en GPU.

## Comparativa con modelos similares

Dentro de la misma familia del autor:

| Modelo | Capas (E/D) | Parametros | Precision ONNX / Tamano | Juez eval_mini | Juez inv112 | Escritorio 1T WASM | Android 1T WASM | Uso recomendado |
|---|---:|---:|---|---:|---:|---:|---:|---|
| t5gemma-2-100m-hk-cantonese | 12 / 4 | 100,7 M | FP16 / 239,1 MiB | 94,0 % (4,32/5) | 65,18 % (3,60/5) | 159 ms | 188 ms | Web y móvil por defecto |
| t5gemma-2-145m-hk-cantonese | 18 / 6 | 145,3 M | FP16 / 325,5 MiB | 96,0 % (4,34/5) | 72,32 % (3,79/5) | 215 ms | 298 ms | Mejor precisión, escritorio y servidor |
| t5gemma-2-270m-hk-cantonese | 18 / 18 | 212,2 M | INT4 / 153,3 MiB | 88,0 % (4,16/5) | 63,39 % (3,46/5) | 2.507 ms | 4.452 ms | Profesor original, referencia |

Frente a modelos generales de traducción chino-cantonés no hay comparativa publicada en la información disponible. El modelo base google/t5gemma-2-270m-270m es multimodal y de propósito general, sin el ajuste específico al registro coloquial de Hong Kong.

## Limitaciones y advertencias

- Sesgos y cobertura lingüística: está especializado en cantonés de Hong Kong en caracteres tradicionales; no cubre otros dialectos yue (Taishanés, cantonés de Guangdong continental, Macao) ni registros formales en cantonés.
- Riesgo de alucinación y deriva semántica: las métricas del juez son propias y modestas en el conjunto inv112 (65,18 %, 3,60/5), lo que sugiere degradación en cláusulas complejas o invertidas; no se documentan evaluaciones con conjuntos externos ni BLEU/COMET.
- Longitud: la atención usa ventana deslizante de 512 tokens y el decoder un único paso por token; no es adecuado para documentos largos sin segmentación previa.
- Licencia: hereda la licencia gemma (Gemma Terms of Use), con obligaciones de uso y de redistribución; hay que revisar los términos antes de uso comercial.
- Madurez y trazabilidad: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado el 27 de diciembre de 2026, sin revisión de terceros; las cifras de rendimiento y evaluación provienen únicamente del autor.
- Restricciones técnicas: al ser un checkpoint solo de texto derivado de un modelo multimodal, el código de ejemplo requiere anular explícitamente vision_tower y multi_modal_projector; el vocabulario podado a 18.048 tokens puede limitar la cobertura de caracteres o términos fuera del dominio cantones.
- La cuantización MatMulNBits (INT4) no se recomienda en onnxruntime-web según el autor, porque la descompresión degrada el rendimiento; los despliegues deben usar FP16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micklee17/t5gemma-2-100m-hk-cantonese
- Demo interactiva: https://micklee17.github.io/cantonese-transliteration-app/
- Repositorio de GitHub: https://github.com/micklee17/cantonese-transliteration-app
- Modelo maestro (270 M): https://huggingface.co/micklee17/t5gemma-2-270m-hk-cantonese
- Modelo base original de Google: https://huggingface.co/google/t5gemma-2-270m-270m
