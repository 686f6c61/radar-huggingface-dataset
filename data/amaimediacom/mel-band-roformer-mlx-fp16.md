# AMAImediacom/Mel-Band-RoFormer-MLX-fp16

## Resumen

Mel-Band-RoFormer-MLX-fp16 es una conversión a formato MLX en precisión FP16 del checkpoint de separación de voces Mel-Band RoFormer (configuración `kim_vocal_2`), publicada por AMAImediacom como parte de su plataforma NOESIS de doblaje multilingüe. No es un modelo de lenguaje, sino un modelo de separación de fuentes de audio (source separation) que aísla la pista vocal de una mezcla musical. La conversión está pensada para ejecutarse en Apple Silicon mediante MLX y Metal, con un tamaño de repositorio de 0,5 GB y un único shard de safetensors en FP16 (708 tensores en `F16` según las cabeceras del archivo).

El modelo original proviene del repositorio `becruily/mel-band-roformer-vocals` (publicado el 27 de diciembre de 2024). La versión aquí descrita es una conversión independiente de AMAImedia, no una release oficial del autor original, y conserva las claves y formas de los tensores upstream. Su relevancia radica en permitir inferencia local de separación vocal en memoria unificada de chips M-series con menor huella de memoria que una build BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atención rotatoria aplicada a bandas mel) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | FP16 (MLX); el autor menciona también una variante FP16 4-bit en los créditos, no incluida en este repo |
| Idiomas soportados | no disponible (procesamiento de audio, independiente del idioma) |
| Licencia | no disponible en la model card; se remite al archivo `LICENSE` incluido y a la licencia del repositorio upstream |
| Formato de pesos | safetensors (1 shard: `mel_band_roformer_vocals_becruily.a0596131.float16.safetensors`) |

## Arquitectura y entrenamiento

Mel-Band RoFormer es una arquitectura de separación de fuentes basada en transformer con atención rotatoria (RoPE) operando sobre representaciones en bandas mel. El checkpoint corresponde a la configuración `kim_vocal_2`, orientada a la extracción de la pista vocal de una mezcla musical. La conversión a MLX mantiene las claves y formas de tensor del modelo original, almacenando los tensores de punto flotante en FP16 (`F16`, 708 tensores verificados en las cabeceras de safetensors) para reducir el consumo de memoria en memoria unificada de Apple Silicon.

No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste posteriores (RLHF, DPO u otras). Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura Mel-Band RoFormer y la conversión a MLX/Metal.

## Capacidades

- Separación de fuentes de audio: extracción de la pista vocal a partir de una mezcla musical (configuración `kim_vocal_2`).
- Inferencia local en macOS sobre Apple Silicon mediante MLX y Metal.
- Ejecución con menor huella de memoria gracias al almacenamiento en FP16.
- Carga directa del directorio con el runtime MLX correspondiente (`mlx_lm`, `mlx_audio` o el loader local compatible con arquitecturas de voz/TTS/aligner), sin necesidad de GGUF ni de una segunda copia del modelo.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código, tool calling ni capacidades multilingües de texto.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Doblaje y localización: la separación vocal permite aislar la voz original de una mezcla para su sustitución o procesamiento posterior en pipelines de doblaje multilingüe, que es el contexto para el que AMAImedia empaqueta esta conversión dentro de su plataforma NOESIS.
- Karaoke y pistas instrumentales: generar versiones sin voz a partir de canciones para uso recreativo o producción de contenido.
- Remezcla y producción musical: obtener stems vocales limpios para recompensar, aplicar efectos o integrar en sesiones de DAW.
- Limpieza de audio para transcripción: separar la voz del fondo musical antes de pasar el audio a un sistema ASR, mejorando la relación señal-ruido de la entrada.
- Investigación en procesamiento de audio: disponer de un checkpoint de referencia en formato MLX para experimentar con separación de fuentes en hardware Apple Silicon sin depender de CUDA.
- Prototipado en local en portátiles Mac: ejecutar separación vocal en un M1 Max u otros chips M-series con memoria unificada, sin requerir GPU dedicada ni servicios en la nube.
- Preprocesado en pipelines de datos de audio: aislar voces de grandes colecciones musicales para construir datasets de voz o evaluar calidad de grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,5 GB y el paquete local 435 MB; en FP16 la huella de memoria en inferencia es del orden de cientos de MB, adecuada para memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon M-series (M1 Max y superiores mencionados por el autor); el runtime objetivo es MLX sobre Metal en macOS.
- Compatibilidad con GPU consumer: sí, en chips Apple M-series; no está pensado para GPUs NVIDIA (formato MLX, no CUDA).
- Opciones de despliegue: runtime MLX (`mlx_lm`, `mlx_audio` o el loader local correspondiente a arquitecturas de voz/TTS/aligner); no se distribuye en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Precisión | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mel-Band-RoFormer-MLX-fp16 (este) | MLX safetensors | FP16 | Apple Silicon (MLX/Metal) | no disponible (ver `LICENSE` incluido) | Hugging Face, repo de 0,5 GB |
| becruily/mel-band-roformer-vocals (upstream) | safetensors original | no disponible | PyTorch/CUDA y otros | no disponible (ver model card upstream) | Hugging Face |
| Otras conversiones MLX del mismo checkpoint | MLX | no disponible | Apple Silicon | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de separación de audio, no un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K, etc.).
- La licencia no está indicada en la model card; el uso comercial queda sujeto al archivo `LICENSE` incluido y a la licencia del repositorio upstream `becruily/mel-band-roformer-vocals`. Los autores originales retienen todos los derechos sobre los pesos y la arquitectura originales.
- Es una conversión independiente de AMAImedia, no una release oficial del autor upstream; la calidad y el soporte dependen del empaquetado de terceros.
- El `config.json` incluido es una configuración de checkpoint, no una configuración de model card de Hugging Face; la precisión se verificó directamente en las cabeceras de safetensors.
- La conversión está orientada exclusivamente a macOS/Apple Silicon con MLX; no es directamente utilizable en entornos CUDA o Linux sin reconversión.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma (el procesamiento de audio es independiente del idioma), pero tampoco se aportan métricas de calidad de separación (SDR, SIR, SAR) para esta conversión concreta.
- El tamaño del repositorio (0,5 GB) y el número de descargas (0) y likes (0) indican un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/Mel-Band-RoFormer-MLX-fp16
- Repositorio upstream: https://huggingface.co/becruily/mel-band-roformer-vocals
- Organización: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Boosty: https://boosty.to/amaimediacom
- DonateX: https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- DonationAlerts: https://www.donationalerts.com/r/djbionicl
