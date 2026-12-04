# Bar4nis/kortu-modelos

## Resumen

`Bar4nis/kortu-modelos` no es un modelo de lenguaje único, sino un repositorio agregado que empaqueta los pesos de distintos modelos de terceros que el editor de vídeo Kortu descarga bajo demanda. El autor, Bar4nis, no entrena ni ajusta nada: toma los originales oficiales de cada proyecto (segmentación de imagen, matting de retrato, traducción automática, superresolución, reducción de ruido de audio y reconocimiento de voz) y los convierte a formatos ejecutables en CPU mediante CTranslate2 y ONNX. El repositorio ocupa 5,9 GB y se publica bajo una licencia paraguas `other` (etiquetada como "varias"), porque cada subcarpeta conserva la licencia de su proyecto de origen.

La relevancia práctica está en el despliegue: agrupa en un solo artefacto descargable un conjunto de utilidades de procesado multimedia listas para correr sin GPU, algo habitual en aplicaciones de escritorio de edición de vídeo. Incluye 34 pares de traducción basados en Helsinki-NLP/opus-mt, el modelo multilingüe facebook/m2m100_418M, cuatro variantes de OpenAI Whisper (tiny, base, small y medium), los segmentadores ISNet y MODNet, Real-ESRGAN para superresolución y RNNoise para supresión de ruido.

Conviene subrayar que no hay información sobre parámetros, contexto ni arquitectura propia más allá de la de cada modelo original, y que el repositorio no publica benchmarks ni model card técnica detallada. Es, en la práctica, un contenedor de dependencias convertidas, no un modelo evaluable de forma unitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado heterogéneo: transformers seq2seq (Opus-MT, M2M100), encoder-decoder tipo Whisper, CNN de segmentación (ISNet, MODNet), GAN de superresolución (Real-ESRGAN), red recurrente de audio (RNNoise) |
| Parametros totales | No disponible a nivel de repositorio; por componente: M2M100_418M tiene 418M, Whisper medium ~769M, Opus-MT ~74M-77M por par, ISNet ~44M, MODNet ~24M, Real-ESRGAN x4v3 ~1,2M, RNNoise ~85K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; Whisper medium admite 30 s de audio por ventana, Opus-MT ~512 tokens, M2M100 1024 tokens |
| Tipos de cuantizacion | Conversión a CTranslate2 (int8/int16/float32 según configuración) y ONNX; no se detallan variantes por carpeta |
| Idiomas soportados | Traducción: árabe, catalán, alemán, inglés, español, euskera, francés, gallego, hindi, italiano, japonés, coreano, neerlandés, polaco, portugués, rumano, ruso, turco, ucraniano, chino, más lenguas romances vía mt-romance-en y 100 idiomas vía M2M100; ASR: multilingüe en Whisper |
| Licencia | `other` (varias): Apache-2.0, MIT, CC-BY-4.0 y BSD-3-Clause según subcarpeta |
| Formato de pesos | ONNX y CTranslate2; cada carpeta incluye `archivos.json` con sha256 y `LICENCIA.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Cada carpeta contiene la conversión de un checkpoint oficial: los Opus-MT son transformers seq2seq de MarianNMT (~74M parámetros) entrenados por Helsinki-NLP sobre corpus paralelos; M2M100_418M es un encoder-decoder multilingüe de Facebook con 418M parámetros y cobertura de 100 idiomas; Whisper es un encoder-decoder con atención sobre audio de 30 s por ventana, en tamaños tiny (~39M), base (~74M), small (~244M) y medium (~769M). ISNet es una U-Net con attention para salient object detection; MODNet es una red de matting de retrato en tiempo real; Real-ESRGAN es una GAN de superresolución x4; RNNoise es una RNN pequeña para supresión de ruido.

La innovación técnica aquí no está en los modelos, sino en el pipeline de conversión: el autor transforma los pesos originales a CTranslate2 y ONNX para que corran en CPU sin GPU, y añade verificación de integridad mediante hashes sha256 en `archivos.json`. No hay información sobre datasets de entrenamiento propios, RLHF ni ajuste fino adicional; todo eso corresponde a los proyectos originales.

## Capacidades

- Traducción automática entre inglés y 20+ idiomas, más pares bidireccionales con catalán, euskera y gallego.
- Traducción multilingüe de 100 idiomas vía M2M100_418M.
- Reconocimiento automático de voz (ASR) multilingüe con Whisper en cuatro tamaños.
- Segmentación de objetos salientes en imágenes (ISNet).
- Matting de retrato en tiempo real (MODNet).
- Superresolución de imagen x4 (Real-ESRGAN).
- Supresión de ruido de audio (RNNoise).
- Ejecución en CPU sin GPU gracias a CTranslate2/ONNX.
- No soporta tool calling, agentes, razonamiento multi-step ni generación de texto libre: son modelos especializados, no LLM.

## Casos de uso

- Edición de vídeo con eliminación de fondo: Kortu usa ISNet y MODNet para separar al sujeto del fondo en cada fotograma, aprovechando que MODNet está optimizado para retratos y corre en tiempo real en CPU.
- Subtitulado automático de vídeos: Whisper tiny/base/small/medium permite transcribir audio en varios idiomas; el tamaño se elige según la CPU disponible y la precisión requerida.
- Traducción de subtítulos: los pares Opus-MT y M2M100 traducen las transcripciones a decenas de idiomas, integrándose en el mismo pipeline de subtitulado.
- Mejora de material de archivo: Real-ESRGAN x4v3 reescala metraje de baja resolución antes de exportar, útil para reutilizar clips antiguos en proyectos nuevos.
- Limpieza de pistas de audio: RNNoise elimina ruido de fondo en grabaciones de voz antes de mezclar, con coste computacional mínimo.
- Localización de contenido para audiencias regionales: los pares específicos catalán-inglés, euskera-inglés y gallego-inglés cubren lenguas cooficiales que a menudo faltan en pipelines comerciales.
- Preprocesado en aplicaciones de escritorio sin GPU: al estar en ONNX/CTranslate2, todo el conjunto puede empaquetarse en un instalador de escritorio y ejecutarse en portátiles sin tarjeta gráfica dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de BLEU, WER, mIoU ni PSNR para ninguno de los componentes, y el autor no aporta comparaciones con los originales.

## Requisitos de hardware

- VRAM: no aplica en la mayoría de componentes, ya que la conversión está pensada para CPU (CTranslate2/ONNX). En GPU, la huella sería modesta: Whisper medium ~3 GB en fp16, Opus-MT <500 MB, M2M100 ~1,7 GB en fp16, ISNet/MODNet <500 MB, Real-ESRGAN <1 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB basta para todos los componentes; A100/H100 no son necesarias.
- Consumer GPU: sí, cabe en GTX 1650, RTX 3050, RTX 4060 o superiores; también en CPU moderna con AVX2.
- Despliegue: CTranslate2 (nativo para los modelos de traducción y Whisper), ONNX Runtime para ISNet, MODNet, Real-ESRGAN y RNNoise; no se distribuyen pesos en formato GGUF ni se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen de la CPU y del componente. Whisper medium en CPU suele ser varias veces más lento que en tiempo real, mientras que RNNoise y MODNet están diseñados para tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bar4nis/kortu-modelos | Agregado ONNX/CTranslate2 | Variable por componente | Variable | Varias (Apache-2.0, MIT, CC-BY-4.0, BSD-3) | Hugging Face, 0 descargas |
| Helsinki-NLP/opus-mt-* | Traducción seq2seq | ~74M-77M por par | ~512 tokens | Apache-2.0 / CC-BY-4.0 | Hugging Face, ampliamente usado |
| openai/whisper-* | ASR encoder-decoder | 39M-769M | 30 s audio | Apache-2.0 | Hugging Face, muy extendido |
| facebook/m2m100_418M | Traducción multilingüe | 418M | 1024 tokens | MIT | Hugging Face |

La diferencia frente a los originales es el formato: los repositorios de Helsinki-NLP, OpenAI y Facebook distribuyen pesos PyTorch (safetensors/bin), mientras que este agregado ofrece conversiones listas para CPU. En rendimiento no hay datos comparativos publicados.

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto libre, no razona y no soporta tool calling; es un conjunto de utilidades especializadas.
- La licencia paraguas `other` obliga a revisar `LICENCIA.txt` de cada subcarpeta antes de uso comercial; hay componentes CC-BY-4.0 que exigen atribución y otros BSD-3-Clause con cláusulas propias.
- Algunos pares de traducción tienen nombres engañosos: `mt-en-pl` apunta a `opus-mt-en-zlw`, no a un modelo en-pl directo, lo que puede afectar a la calidad esperada.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de calidad de los componentes; se heredan los sesgos de los modelos originales.
- Whisper puede alucinar texto en segmentos silenciosos o con ruido, un problema documentado en el modelo original.
- Los modelos Opus-MT son pequeños y su calidad cae en dominios especializados o frases largas; para producción conviene validar con corpus propios.
- El repositorio tiene 0 descargas y 0 likes, sin historial de mantenimiento; la fecha de creación (2026-12-02) es futura respecto a la mayoría de referencias, lo que conviene verificar.
- No se publican métricas de latencia ni throughput, por lo que el dimensionado en producción debe medirse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bar4nis/kortu-modelos
- xuebinqin/DIS (ISNet): https://github.com/xuebinqin/DIS
- ZHKKKe/MODNet: https://github.com/ZHKKKe/MODNet
- Helsinki-NLP/opus-mt (familia): https://huggingface.co/Helsinki-NLP
- facebook/m2m100_418M: https://huggingface.co/facebook/m2m100_418M
- xinntao/Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- xiph/rnnoise: https://github.com/xiph/rnnoise
- openai/whisper: https://github.com/openai/whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- ONNX Runtime: https://onnxruntime.ai
