# iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX es una exportación a ONNX Runtime del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, realizada por el usuario iNdioNicarao. Se trata de un paquete de inferencia en CPU con cuantización híbrida INT8 (MatMulNBits) más capas críticas en FP32, pensado para ejecutar TTS expresivo sin PyTorch y con requisitos de memoria muy reducidos.

El modelo base es un sistema text-to-speech de 1.7B parámetros con un Talker de 28 capas y un Code Predictor de 5 capas que genera tokens discretos a 12 Hz, decodificados a audio PCM de 24 kHz. La exportación ONNX incluye 9 voces predefinidas, soporte de instrucciones en lenguaje natural para control de emoción y estilo, y cobertura de 10 idiomas (inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano).

Su relevancia radica en que reduce el consumo de RAM de 11.14 GiB a 2.58 GiB y acelera la inferencia 2.97× respecto a PyTorch FP32 en CPU, manteniendo un 0.00% de pérdida de WER según las mediciones del autor, lo que permite ejecutar TTS de calidad en portátiles de 8 GB y en dispositivos ARM64 como Snapdragon X Elite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Talker de 28 capas y Code Predictor de 5 capas; tokens discretos a 12 Hz |
| Parametros totales | 1.7B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 weight-only MatMulNBits (block_size=128, accuracy_level=4) con capas críticas en FP32; embeddings en BF16 mapeados en memoria |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (talker_q8.onnx, cp_backbone_q8.onnx, cp_heads/head_{0..14}_q8.onnx, decoder_12hz_fp32.onnx) + .npy BF16 y .npz |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice es un modelo de lenguaje de voz discreto: un Talker de 28 capas y 1.7B parámetros genera tokens de código a 12 Hz, que un Code Predictor de 5 capas (con proyección small_to_mtp de 2048 a 1024) refina mediante 15 cabezas LM planas. Un decoder de 12 Hz en FP32 convierte esos tokens en audio PCM a 24 kHz. La exportación ONNX mantiene en FP32 todos los RMSNorms, el codec_head, el decoder y (en los packs de clonación) los encoders de hablante y de voz, para preservar el 100% de acuerdo con el codebook RVQ.

La cuantización aplicada es MatMulNBits Q8 con block_size=128 y accuracy_level=4, que activa los kernels dinámicos INT8×INT8 de MLAS (AVX2/VNNI en x64, sdot NEON en ARM64). El autor reporta que esta ruta es 75× más rápida que el camino de dequantización por defecto de ONNX Runtime (accuracy_level=0). Las 15 cabezas del Code Predictor se separaron de los subgrafos If de ONNX en sesiones planas de una operación, reduciendo su sobrecoste de 100.9 ms/frame a 3.35 ms/frame. Los embeddings de texto (622 MB) y de código (125.8 MB) se almacenan en BF16 y se mapean en memoria con mmap, eliminando la dependencia de PyTorch en tiempo de ejecución. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de RLHF o DPO del modelo base.

## Capacidades

- Síntesis de voz expresiva con instrucciones en lenguaje natural para controlar emoción, tono y estilo de actuación.
- 9 voces integradas: vivian, serena, ryan, aiden, eric, dylan, uncle_fu, ono_anna y sohee.
- Soporte multilingüe en 10 idiomas: inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Generación de audio PCM a 24 kHz mediante decoder dinámico de 12 Hz.
- Inferencia 100% en CPU sin PyTorch, usando numpy, onnxruntime, tokenizers y scipy.
- Optimización específica para ARM64 multi-clúster (Snapdragon X Elite) y para x64 con AVX2/VNNI.
- En los packs de clonación del mismo autor se incluyen capacidades de clonación de voz zero-shot y Voice Design, aunque este pack concreto es CustomVoice.
- No se indica soporte de tool calling, function calling ni razonamiento multi-paso, por tratarse de un modelo TTS.

## Casos de uso

- Audiolibros locales: el modelo convierte capítulos de EPUB o PDF a audio M4B en un portátil de 8 GB, usando las instrucciones de estilo para asignar tono narrativo por personaje y las 9 voces integradas para diferenciar diálogos.
- Doblaje automático de vídeo: con 10 idiomas soportados y control de emoción, se puede generar pista de voz en español, francés o alemán sincronizada con el guion original, ejecutándose íntegramente en local sin subir contenido a la nube.
- Asistentes de voz offline en dispositivos ARM64: el pack está optimizado para Snapdragon X Elite con hilos intra-op de 2 a 4, lo que permite integrar TTS en aplicaciones de escritorio Windows sin conexión.
- Locución publicitaria y radio: las instrucciones de actuación en lenguaje natural permiten generar variantes de una misma frase con distintos estilos (por ejemplo, "voz cálida de locutor nocturno") para pruebas A/B de creatividades.
- Accesibilidad y lectura de pantalla: la baja huella de memoria (2.58 GiB de pico) permite ejecutar TTS en equipos modestos para leer notificaciones, correos o documentos en tiempo real.
- Generación de contenido para videojuegos: las 9 voces predefinidas y el control de emoción sirven para prototipar diálogos de NPC en fases de preproducción sin coste de API externa.
- Sistemas de atención al cliente con voz: integrado en pipelines de IVR, el modelo puede sintetizar respuestas en varios idiomas con latencia de CPU razonable (RTF medio de 2.35×), aunque requiere hardware moderado para tiempo real.

## Benchmarks y rendimiento

El autor publica mediciones comparativas entre PyTorch FP32 en CPU y la exportación ONNX Q8, evaluadas con whisper-large-v3-turbo para el WER:

| Metrica | PyTorch FP32 CPU | ONNX Q8 (MatMulNBits) | Mejora |
|---|---|---|---|
| Tamano de descarga | 4.52 GB | 2.87 GB (2.67 GiB) | 36% menor |
| RTF medio (EN/RU/ES/FR/ZH + prompts de actuación) | 6.98× | 2.35× | 2.97× más rápido |
| RAM pico (working set) | 11,403 MiB (11.14 GiB) | 2,641 MiB (2.58 GiB) | 4.32× menos |
| WER (whisper-large-v3-turbo) | 0.00% (0/80) | 0.00% (0/80) | +0.00 pp |
| Degeneraciones / EOS run-ons | 0/7 | 0/7 | Sin cambios |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo TTS y no de un LLM generalista.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2.58 GiB de working set pico en CPU según el autor; no requiere GPU.
- GPU recomendadas: no aplica, el pack está orientado a CPU. No se proporcionan datos para ejecución en GPU.
- Cabe en portátiles de 8 GB de RAM según el autor.
- Optimizado para ARM64 Snapdragon X Elite (clústeres Oryon de 4 núcleos) y para x64 con AVX2/VNNI.
- Opciones de despliegue: onnxruntime con numpy, tokenizers y scipy; el repositorio incluye run_onnx.py como script de inferencia autónomo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF medio de 2.35× en CPU x64 con onnxruntime 1.24.4; en Snapdragon X Elite, con 2 a 4 hilos intra-op, el autor reporta casi 2× más rápido que con 12 hilos.
- Tamaño del repositorio: 2.9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX (este) | 1.7B | No disponible | RTF 2.35× en CPU, WER 0.00% | Apache-2.0 | ONNX en Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1.7B | No disponible | RTF 6.98× en CPU FP32, RAM 11.14 GiB | Apache-2.0 | PyTorch en Hugging Face |
| Otros packs Qwen3-TTS ONNX Q8 del mismo autor | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (suite de 5 variantes) |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS como XTTS, Bark o F5-TTS en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una exportación de terceros (iNdioNicarao), no oficial de Qwen; la reproducibilidad depende de los scripts y calibración del autor.
- El pack está orientado a CPU; no se garantiza rendimiento en GPU ni se proporcionan métricas para CUDA.
- La cuantización INT8 puede introducir degradaciones en prosodia o similitud de hablante en casos no cubiertos por las pruebas del autor (solo se reportan 80 muestras de WER).
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos de los 10 declarados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también las condiciones del modelo original de Qwen.
- El repositorio incluye promoción de una aplicación de terceros (QWEN TTS Studio) en la model card; no forma parte del modelo y debe evaluarse por separado.
- No se especifica la longitud máxima de texto de entrada ni el contexto del Talker, lo que limita el dimensionado de producciones largas sin pruebas previas.
- El autor reporta 0 degeneraciones en 7 pruebas; no hay garantía de estabilidad en entradas muy largas o con caracteres especiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Aplicación QWEN TTS Studio en Microsoft Store: https://apps.microsoft.com/detail/9NGTVKWXGGVB
- Script de inferencia: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX/blob/main/run_onnx.py
