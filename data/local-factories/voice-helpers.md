# local-factories/voice-helpers

## Resumen

`local-factories/voice-helpers` no es un modelo entrenado, sino un repositorio espejo que agrupa copias byte a byte de cuatro modelos de audio publicados por terceros. El autor (local-factories) declara explícitamente que no ha reentrenado, convertido ni editado ningún archivo: cada peso conserva el mismo SHA-256 que el original. Su función es servir como punto de descarga alternativo para un pipeline de voz completo: representaciones acústicas, embeddings de hablante y vocoders neuronales.

El contenido cubre tres piezas técnicas: `w2v-bert-2.0` de Meta (encoder auto-supervisado de habla), `campplus` de FunASR/Alibaba (modelo de verificación de hablante) y dos variantes de `bigvgan_v2` de NVIDIA (vocoders generativos a 22 kHz y 44 kHz). Juntos permiten construir sistemas de reconocimiento, diarización o síntesis de voz sin depender de un único proveedor.

La relevancia es logística más que científica: al no haber pipeline declarado, idiomas ni métricas propias, el interés está en la disponibilidad de pesos verificables y en la claridad de las licencias por carpeta (MIT, Apache-2.0 y una licencia agregada "per-folder"). No debe confundirse con un modelo único evaluable de extremo a extremo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Repositorio agregado: W2v-BERT 2.0 (encoder conformer auto-supervisado), CAM++ (red de embeddings de hablante), BigVGAN v2 (vocoder GAN) |
| Parámetros totales | no disponible (no se publican recuentos por carpeta) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen pesos originales sin conversión) |
| Idiomas soportados | no disponible (los modelos subyacentes son multilingües en habla, pero el repositorio no lo declara) |
| Licencia | per-folder: MIT (w2v-bert-2.0, bigvgan v2 22 kHz, bigvgan v2 44 kHz), Apache-2.0 (campplus) |
| Formato de pesos | no disponible en la información proporcionada (copias idénticas a los originales) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: replica cuatro checkpoints. `w2v-bert-2.0` es un encoder de habla auto-supervisado de Meta basado en arquitectura conformer con preentrenamiento contrastivo sobre audio multilingüe; se usa habitualmente como extractor de características para ASR. `campplus` es un modelo de embeddings de hablante de la familia 3D-Speaker/FunASR, orientado a verificación y diarización. `bigvgan_v2_22khz_80band_256x` y `bigvgan_v2_44khz_128band_512x` son vocoders GAN de NVIDIA que convierten representaciones mel en forma de onda a 22 kHz y 44 kHz respectivamente.

No hay información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas propias, porque el autor no aporta nada nuevo: solo conserva revisiones concretas (por ejemplo, `da985ba0` para w2v-bert-2.0 o `633ff708` para el vocoder de 22 kHz) para garantizar reproducibilidad.

## Capacidades

- Extracción de representaciones acústicas de habla (w2v-bert-2.0) como base para ASR o clasificación de audio.
- Generación de embeddings de hablante para verificación, identificación y diarización (campplus).
- Síntesis de voz mediante vocoder: conversión de mel-espectrogramas a audio a 22 kHz y 44 kHz (bigvgan v2).
- Integración en pipelines de voz compuestos (ASR + diarización + TTS) al reunir las piezas en un solo repositorio.
- Verificación de integridad de pesos mediante SHA-256 idéntico al original.
- No incluye tool calling, agentes, razonamiento multi-paso, visión ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Transcripción de audio con encoder preentrenado: usar `w2v-bert-2.0` como extractor de características congelado y añadir una cabeza CTC o un decoder para ASR en dominios concretos.
- Diarización de reuniones: combinar `campplus` para separar hablantes con `w2v-bert-2.0` para las representaciones, útil en actas automáticas y análisis de llamadas.
- Verificación biométrica de voz: emplear los embeddings de `campplus` para autenticación de locutor en aplicaciones de control de acceso.
- Síntesis de voz de alta fidelidad: usar `bigvgan_v2_44khz_128band_512x` como vocoder en un sistema TTS para audio de calidad musical.
- Síntesis de voz de baja latencia: elegir `bigvgan_v2_22khz_80band_256x` en asistentes conversacionales donde el coste computacional importa más que el ancho de banda.
- Reproducibilidad en producción: fijar las revisiones exactas del repositorio espejo para garantizar que los pesos desplegados coinciden con los auditados.
- Entornos con restricciones de red: usar el espejo como fuente de descarga alternativa cuando el acceso a los repositorios originales está limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio es un espejo sin evaluación propia; las métricas de cada componente deben consultarse en las model cards originales de Meta, FunASR y NVIDIA.

## Requisitos de hardware

- VRAM estimada: no disponible (depende de cada componente; los vocoders BigVGAN son ligeros, mientras que w2v-bert-2.0 requiere más memoria).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; los vocoders suelen caber en GPUs de consumo, el encoder de habla puede requerir 8-16 GB según lote y precisión.
- Opciones de despliegue: no declaradas; al ser pesos originales, aplican las herramientas habituales de cada modelo (PyTorch, ONNX, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | voice-helpers (espejo) | w2v-bert-2.0 (original) | Whisper (OpenAI) | BigVGAN v2 (original) |
|---|---|---|---|---|
| Tipo | Repositorio agregado | Encoder de habla | Modelo ASR completo | Vocoder |
| Parámetros | no disponible | no disponible | ~39M-1.5B según variante | no disponible |
| Contexto | no disponible | no disponible | 30 s por ventana | no aplica |
| Licencia | per-folder (MIT/Apache-2.0) | MIT | MIT | MIT |
| Disponibilidad | Espejo en HF | HF oficial | HF oficial | HF oficial |

La comparación directa no es posible porque el repositorio agrupa modelos de categorías distintas; se ofrece como referencia de las alternativas originales.

## Limitaciones y advertencias

- No es un modelo entrenado ni evaluado: no hay métricas, idiomas declarados ni pipeline asignado.
- El autor no está afiliado a Meta, Alibaba/FunASR ni NVIDIA; no hay soporte oficial.
- La licencia "per-folder" obliga a revisar el archivo `LICENSES.md` y la licencia de cada carpeta antes de uso comercial.
- Algunos componentes (campplus) incluyen `MODEL_LICENSE` y `NOTICE` adicionales que deben respetarse.
- Riesgo de desactualización: si los originales publican nuevas revisiones, el espejo no se actualiza automáticamente.
- No apto para tareas de generación de texto, razonamiento o agentes.
- Posibles sesgos de los modelos subyacentes (habla, acento, idioma) no documentados en este repositorio.

## Enlaces

- Repositorio espejo: https://huggingface.co/local-factories/voice-helpers
- Licencias agregadas: https://huggingface.co/local-factories/voice-helpers/blob/main/LICENSES.md
- Original w2v-bert-2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Original campplus: https://huggingface.co/funasr/campplus
- Original BigVGAN v2 22 kHz: https://huggingface.co/nvidia/bigvgan_v2_22khz_80band_256x
- Original BigVGAN v2 44 kHz: https://huggingface.co/nvidia/bigvgan_v2_44khz_128band_512x
