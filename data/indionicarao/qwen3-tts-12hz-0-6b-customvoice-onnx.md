# iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX es una exportación cuantizada a ONNX Runtime del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice de Qwen (Alibaba). El paquete, mantenido por el usuario iNdioNicarao bajo licencia Apache-2.0, ofrece inferencia de texto a voz completamente local y sin dependencia de PyTorch, pensada para ejecutarse en CPU x64 y ARM64 (incluido Snapdragon X Elite).

El modelo base es un LM de voz discreto a 12 Hz con 0,6 mil millones de parámetros, capaz de generar voz en diez idiomas (inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) con nueve voces predefinidas. La exportación aplica cuantización híbrida: pesos Q8 (MatMulNBits, block_size=128, accuracy_level=4) en el Talker de 28 capas y el Code Predictor de 5 capas, mientras que las fronteras acústicas (RMSNorms, codec_head, decoder_12hz y encoders) permanecen en FP32 exacto.

Su relevancia radica en que reduce el coste computacional y de memoria de forma drástica: según el autor, logra un 2,80× de aceleración en CPU x64 y un 4,53× en Snapdragon X Elite ARM64 frente a PyTorch FP32, con un 0,00 % de pérdida de WER y menos de 2,0 GiB de RAM pico, lo que habilita TTS de calidad en portátiles y dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM de voz discreto a 12 Hz (Talker de 28 capas + Code Predictor de 5 capas), exportado a ONNX Runtime |
| Parametros totales | 0,6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 weight-only MatMulNBits (block_size=128, accuracy_level=4) híbrido con FP32 en fronteras acústicas |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (Q8 MatMulNBits + FP32), tokenizer.json, text_embed_bf16.npy (uint16 BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un LM de voz discreto que opera a 12 Hz, compuesto por un Talker de 28 capas y un Code Predictor de 5 capas que predicen tokens de código acústico (RVQ). La exportación ONNX reorganiza esta arquitectura en varios componentes: pesos Q8 MatMulNBits para el Talker y el Code Predictor, cabezas del Code Predictor separadas en 15 sesiones planas (`cp_heads/head_{0..14}_q8.onnx`) para eliminar la sobrecarga de subgrafos `If` de ONNX, y un decoder de 12 Hz en FP32 exacto junto con los RMSNorms y el codec_head.

La cuantización emplea kernels dinámicos INT8×INT8 de MLAS (`MlasDynamicQGemm` con AVX2/VNNI en x64 y sdot NEON en ARM64), lo que según el autor es 75× más rápido que la ruta de dequantización por defecto de ONNX Runtime (`accuracy_level=0`). Además, el embedding de texto BF16 (622 MB) se carga con `mmap_mode="r"` (menos de 1 MB de RSS) y se acompaña de un `tokenizer.json` independiente (Rust `tokenizers`), eliminando por completo la dependencia de `torch`. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en diez idiomas: inglés, chino, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Nueve voces integradas: `vivian`, `serena`, `ryan`, `aiden`, `eric`, `dylan`, `uncle_fu`, `ono_anna` y `sohee`.
- Salida de audio a 24 kHz.
- Inferencia 100 % local y offline, sin dependencia de PyTorch ni de servicios en la nube.
- Ejecución en CPU x64 (Windows 11) y ARM64 (Snapdragon X Elite).
- Script autónomo `run_onnx.py` (~300 líneas) basado en `numpy`, `onnxruntime`, `tokenizers` y `scipy`.
- El modelo base admite, según la model card del pack, diseño de voz, clonación de voz zero-shot y multi-expresión (utilizados por la aplicación QWEN TTS Studio).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM conversacional).

## Casos de uso

- Audiolibros locales: el modelo sintetiza capítulos completos de EPUB o PDF a M4B con voces estables y menos de 2 GiB de RAM, lo que permite generar audiolibros en un portátil sin GPU ni conexión a internet.
- Atención al cliente con voces predefinidas: las nueve voces integradas y el soporte de diez idiomas permiten generar respuestas de voz en español, inglés o francés desde un servidor CPU, sin coste de API externa.
- Doblaje automático de vídeo: la aplicación QWEN TTS Studio usa el pack para auto-doblaje; el modelo sintetiza pistas de voz por idioma y se sincronizan con el vídeo en un flujo offline.
- Asistentes de accesibilidad en dispositivos ARM64: en equipos Snapdragon X Elite el RTF de 1,09× permite lectura de pantalla y notificaciones por voz en tiempo casi real sin GPU.
- Prototipado de interfaces de voz en CI/CD: al no requerir PyTorch y usar solo `onnxruntime`, el modelo se integra en contenedores ligeros para pruebas de regresión de audio.
- Generación de avisos y anuncios multilingües: un mismo script puede producir locuciones en los diez idiomas soportados cambiando el parámetro `--language`, útil para sistemas de megafonía o notificaciones de producto.
- Investigación en TTS en CPU: el pack sirve como referencia reproducible para comparar cuantización Q8 frente a FP32 con WER medido por `whisper-large-v3-turbo`.

## Benchmarks y rendimiento

Datos publicados por el autor (20 frases en EN/RU/ES/FR/ZH, WER medido con `whisper-large-v3-turbo`):

| Plataforma | RTF PyTorch FP32 | RTF ONNX Q8 | Aceleración | WER | RAM pico |
|---|---|---|---|---|---|
| Windows 11 x64 (`onnxruntime 1.24.4`) | 5,60× | 2,00× | 2,80× | 0,00 % (0/249) | 1,99 GiB (vs. 7,73 GiB PT) |
| Snapdragon X Elite ARM64 (`X1E80100`, `onnxruntime 1.25.1`) | 4,95× | 1,09× | 4,53× | 0,00 % (0/249) | 2,03 GiB (vs. 5,43 GiB PT) |

- Estabilidad: 0/20 de run-ons por EOS hasta el máximo de tokens, 0/20 de formas de onda degeneradas y 0/20 de alucinaciones finales en x64 y ARM64.

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible; al tratarse de un modelo TTS, esos benchmarks no aplican.

## Requisitos de hardware

- VRAM: no aplica; el pack está diseñado para CPU. RAM pico medida de 1,99 GiB en x64 y 2,03 GiB en ARM64.
- GPU recomendadas: no disponibles; el pack está orientado a CPU (`onnxruntime` con kernels MLAS AVX2/VNNI y sdot NEON).
- Cabe en cualquier portátil con 4 GiB de RAM libre, incluidos equipos ARM64 con Snapdragon X Elite.
- Opciones de despliegue: `onnxruntime` (CPU) con el script `run_onnx.py`; la aplicación de escritorio QWEN TTS Studio para Windows 11 (x64 y ARM64). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no para este pack TTS).
- Latencia y throughput: RTF de 2,00× en x64 y 1,09× en Snapdragon X Elite ARM64 (valores inferiores a 1 indican síntesis más rápida que tiempo real; 1,09× en ARM64 significa ligeramente más lento que tiempo real).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX (este) | 0,6B | no disponible | RTF 2,00× (x64), 1,09× (ARM64), WER 0,00 % | Apache-2.0 | Hugging Face, app Windows |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | no disponible | RTF 5,60× (x64), 4,95× (ARM64), WER 0,00 % | Apache-2.0 | Hugging Face |
| Exportaciones FP32 ONNX del mismo modelo | 0,6B | no disponible | no disponible (el autor cita 5,3+ GB de tamaño) | Apache-2.0 | no disponible |
| Exportaciones 4-bit RTN del mismo modelo | 0,6B | no disponible | no disponible (el autor indica degradación de prosodia, WER y similitud de hablante) | Apache-2.0 | no disponible |

La comparativa se limita a variantes del mismo modelo base, ya que no se han encontrado en la información disponible otros modelos TTS comparables con datos de rendimiento verificables.

## Limitaciones y advertencias

- El pack es una exportación de terceros (usuario iNdioNicarao), no oficial de Qwen; la calidad y el mantenimiento dependen del autor.
- La cuantización Q8 MatMulNBits es weight-only; el autor advierte que exportaciones 4-bit RTN degradan prosodia, WER y similitud de hablante en LMs de voz discretos a 12 Hz, por lo que no se recomienda cuantizar más agresivamente.
- El RTF de 1,09× en Snapdragon X Elite ARM64 implica síntesis ligeramente más lenta que tiempo real en ese hardware.
- El modelo base no documenta datos de entrenamiento, sesgos ni composición del dataset; existe riesgo de sesgos de voz y de pronunciación en idiomas con menos datos.
- Riesgo de alucinación de audio: el autor reporta 0/20 alucinaciones finales en sus pruebas, pero no hay garantía en textos largos o fuera de dominio.
- La licencia Apache-2.0 permite uso comercial, pero la aplicación QWEN TTS Studio tiene un nivel gratuito y otro de pago; verificar los términos de la app si se usa en producción.
- No se documenta soporte de clonación de voz en este pack concreto (el pack base de clonación es otro); las capacidades de clonación citadas corresponden a la aplicación de escritorio.
- No hay información sobre longitud máxima de texto de entrada ni sobre el comportamiento con entradas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Aplicación QWEN TTS Studio (Microsoft Store): https://apps.microsoft.com/detail/9NGTVKWXGGVB
- Script de inferencia: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX/resolve/main/run_onnx.py
- Muestras de audio: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX/resolve/main/samples/en_vivian.wav
