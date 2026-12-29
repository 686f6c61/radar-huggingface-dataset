# AlbyteECO/OmniEco-ctc-300M-ForceAligner

## Resumen

OmniEco-ctc-300M-ForceAligner es un modelo de alineamiento forzado (forced alignment) multilingüe basado en CTC, desarrollado por AlbyteECO como un fine-tuning de Cis-Labs/omniasr-ctc-300m-forced-aligner, que a su vez deriva de Meta facebook/omniASR-CTC-300M. El modelo toma audio y una transcripción y devuelve las marcas temporales (inicio y fin) de cada unidad —palabra, fonema o carácter—, que es la tarea que se conoce como forzado de alineamiento: sincronizar texto con audio cuando ya se dispone del texto.

Arquitectura Wav2Vec2ForCTC con 24 capas Transformer y 7 capas convolucionales, 325.997.245 parámetros y un vocabulario de 10.301 tokens. El modelo base cubre más de 1.600 lenguas; este fine-tuning refuerza 45 idiomas objetivo, con especial atención a indonesio, javanés, sundanés, malayo, CJK y tailandés, y añade 12 tokens al vocabulario (3 vocales tailandesas y 9 signos de puntuación expresiva) para eliminar OOV en esas lenguas y en pruebas conversacionales.

Su relevancia práctica está en que el autor publica artefactos ONNX optimizados (FP16 de 622,3 MB e INT8 de 312,6 MB) junto con un wrapper de emisión por subconjunto de columnas que reduce el uso de RAM de 7.073,1 MB a 13,0 MB al emitir una hora de audio en FP32, lo que facilita el despliegue en CPU para pipelines de subtitulado y etiquetado a escala. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC: 24 capas Transformer + 7 capas CNN; stride de frame de 20 ms (conv_stride [5,2,2,2,2,2,2] a 16 kHz mono) |
| Parametros totales | 325.997.245 (325.983.920 segun la model card; 4.210.176 en el encoder CNN, descongelado en la etapa 3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa audio a 16 kHz mono con frames de 20 ms y no emplea ventana de tokens autoregresiva |
| Tipos de cuantizacion | FP32, FP16 y INT8 (artefactos ONNX: FP16 622,3 MB, INT8 312,6 MB) |
| Idiomas soportados | 45 idiomas objetivo: id, jv, ms, su, en, es, pt, fr, de, it, nl, pl, ru, uk, sv, nb, da, fi, ro, cs, el, zh, yue, ja, ko, vi, th, tl, ceb, hi, bn, ur, pa, mr, te, ta, gu, ar, tr, fa, he, sw, ha, yo, af, uz; el modelo base declara cobertura nativa de más de 1.600 lenguas |
| Licencia | Apache-2.0 (con LICENSE y NOTICE de atribución de datasets) |
| Formato de pesos | safetensors, ONNX (FP32/FP16/INT8), transformers, fp16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2ForCTC del backbone de Meta: un extractor convolucional de 7 capas que aplica el stride [5,2,2,2,2,2,2] sobre audio de 16 kHz mono, generando representaciones cada 20 ms, seguido de 24 capas Transformer y una cabeza lineal CTC sobre un vocabulario de 10.301 tokens (pad/blank = 0, eos = 2, unk = 3, separador de palabra = 4, do_lower_case = false). Frente al modelo de Cis-Labs, el vocabulario pasa de 10.288 a 10.301 tokens: se añaden las vocales tailandesas ิ, ุ y ๊ y nueve signos de puntuación expresiva (‚, ‛, 『, 〖, 〗, ⟨, ⟩, ‽, ⁇) para evitar OOV en tailandés y en probetas de diálogo.

El entrenamiento se hizo con 46,76 GB de audio FLAC a 16 kHz mono procedente de google/fleurs (45 idiomas), OpenSLR SLR44 (sundanés), OpenSLR SLR35 (javanés) y SLR36 (sundanés), facebook/multilingual_librispeech (7 lenguas europeas) y facebook/omnilingual-asr-corpus (22 lenguas y dialectos regionales). Se aplicó un filtrado estricto de calidad de audio y texto (solo clips Diamond 90-100 y Gold 75-89, con 227.076 clips Silver y Bronze descartados) y un particionado determinista agrupado por frases con hash SHA-256 que garantizó 0 fugas entre particiones. De los 380.412 clips conservados, se entrenó en dos partes (140.525 y 239.887 clips únicos) sobre 2× Tesla T4 con DDP, LR diferencial (0,2× CNN / 1,0× cuerpo / 3,0× cabeza), barrido previo de LR que seleccionó 2e-5, DynamicDurationBatchSampler (máximo 50 s por lote y 16 elementos), gradient_as_bucket_view, fp16_compress_hook, AdamW fusionado, autocast fp16 y SDPA. La validación descendió de forma monótona en ambos tramos: en la parte 1, de 0,4156 a 0,1986; en la parte 2, de 0,2593 a 0,1903 en 13 evaluaciones consecutivas. La aumentación de datos fue 70 % audio limpio y 30 % ruido gaussiano en línea con SNR de 10 a 20 dB más jitter de ganancia de 0,85× a 1,15×. No se documenta uso de RLHF ni DPO; es un fine-tuning supervisado de CTC.

## Capacidades

- Alineamiento forzado multimodal: dada una transcripción y su audio, devuelve marcas temporales de inicio y fin con resolución de frame de 20 ms.
- Reconocimiento de voz CTC: la cabeza CTC permite además transcripción directa sobre el mismo modelo.
- Cobertura multilingüe de 45 idiomas objetivo con 0 OOV verificado, incluyendo escrituras latina, cirílica, griega, árabe, hebrea, devanagari, tailandesa, han, kana y hangul.
- Robustez frente a ruido: mejora de CER entre el 7,1 % y el 23,6 % relativo frente al modelo base en 7 condiciones de SNR de 30 dB a 5 dB.
- Salida en tres formatos optimizados: FP32 (referencia), FP16 (sin deriva de fronteras) e INT8 (deriva de fronteras de 2,68 ms).
- Wrapper de emisión por subconjunto de columnas para alinear horas de audio con huella de memoria mínima (reducción del 99,82 % de RAM).
- Compatible con la librería transformers y con endpoints de Inferencia.
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de visión o audio generativo.

## Casos de uso

- Subtitulado automático con marcas temporales exactas: el flujo ASR transcribe y, después, este modelo alinea la transcripción con el audio para obtener timestamps por palabra y por línea, necesarios para exportar SRT/VTT con precisión de 20 ms de frame.
- Karaoke y letras sincronizadas: el modelo recibe la letra conocida y devuelve el instante exacto de cada sílaba o palabra, lo que permite resaltar la canción en tiempo real sin depender de la transcripción del ASR.
- Etiquetado de corpus de habla para investigación: alinear horas de audio con transcripciones ya disponibles permite segmentar automáticamente datasets de entrenamiento de modelos ASR o de sistemas de diarización.
- Subtitulado y doblaje en producción audiovisual: el wrapper de emisión por subconjunto de columnas procesa una hora de audio con 13,0 MB de RAM en FP32 (frente a 7.073,1 MB), lo que permite integrarlo en servidores de CPU sin GPU.
- Verificación de locución y control de calidad en medios: dado un guion y el audio emitido, el modelo detecta omisiones, ad-libs o desviaciones del texto y localiza en qué milisegundo se producen.
- Evaluación de pronunciación en la enseñanza de idiomas: alinear la transcripción esperada con la producción del alumno y analizar las duraciones de fonema o palabra para señalar palabras problemáticas.
- Procesamiento de lenguas oceánicas y minoritarias: la cobertura de javanés, sundanés y malayo se refuerza con clips de OpenSLR filtrados por calidad, útil en proyectos de documentación lingüística y archivo.
- Pipelines de targets para modelos de habla: los timestamps de este alineador sirven como etiquetas para entrenar o evaluar modelos de ASR, traducción de voz o TTS con duraciones reales.
- Inglés y alemán en entornos con ruido: al mantener la mejora de CER en QA hasta 5 dB de SNR, es adecuado para grabaciones de campo, llamadas o entrevistas con ruido de fondo.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación en T4 fp16, 0 % de fuga con el entrenamiento):

| Metrica | Cis-Labs Base | OmniEco-FA-Part2-v2 |
|---|---|---|
| CER medio en 45 lenguas de holdout (limpio) | 0,1099 | 0,0921 (-16,2 %) |
| CER medio en suite core de 12 lenguas | 0,1224 | 0,0882 (-27,9 %) |
| CER en la escalera de 7 niveles de SNR (30 dB a 5 dB) | referencia | reducción del 7,1 % al 23,6 % relativo |
| Deriva de fronteras ONNX FP16 vs FP32 | no disponible | 0,00 ms |
| Deriva de fronteras ONNX INT8 vs FP32 | no disponible | 2,68 ms |
| Velocidad ONNX FP16 en CPU | 1,0× | 1,20× |
| CER ONNX INT8 frente a Base | referencia | -27,2 % |
| Diff máximo absoluto del wrapper FP32 (1 h) | no disponible | 1,91e-06 |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, porque el modelo no cubre esa tarea. Los datos de pérdida de validación por etapa figuran en la sección de arquitectura y entrenamiento.

## Requisitos de hardware

- VRAM aproximada en FP32: 325,99 M de parámetros × 4 bytes ≈ 1,30 GB de pesos más activaciones y KV de CTC; en la práctica, entre 2 y 3 GB con audio de decenas de segundos.
- VRAM en FP16/ONNX FP16: 622,3 MB de artefacto; cabe en cualquier GPU orientada a inferencia y en CPU.
- VRAM en ONNX INT8: 312,6 MB; apto para dispositivos de borde y servidores sin GPU.
- GPU recomendadas: el propio autor entrenó en 2× Tesla T4 con DDP fp16; para inferencia, una T4, una L4, una RTX 4090 o incluso una RTX 3060 de 12 GB son suficientes.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 4 GB de VRAM en FP16, e incluso en equipos solo-CPU.
- Despliegue: transformers con Wav2Vec2ForCTC y torchaudio, o bien los artefactos ONNX (FP32/FP16/INT8) con onnxruntime; el wrapper omnieco_align_wrapper.py reduce la emisión a subconjuntos de columnas.
- Latencia y throughput: no se publican cifras absolutas; sí se documenta una mejora de velocidad de 1,20× en CPU para ONNX FP16 frente al modelo base en PyTorch. El entrenamiento reporta 0,206 steps/s (parte 1) y 0,183 steps/s (parte 2) en 2× T4, pero eso mide el entrenamiento, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | CER holdout 45 lenguas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEco-ctc-300M-ForceAligner | 325.997.245 | frames de 20 ms, sin ventana de tokens | 0,0921 | Apache-2.0 | Hugging Face, ONNX FP16/INT8, 188 descargas |
| Cis-Labs/omniasr-ctc-300m-forced-aligner (base) | ~325,98 M | igual | 0,1099 | no disponible en la informacion | Hugging Face |
| facebook/omniASR-CTC-300M | ~300 M | igual | no disponible | Apache-2.0 (segun la model card del derivado) | Hugging Face |
| Alternativas de alineamiento multilingüe (MMS-aligner, torchaudio forced alignment) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

Frente a su modelo base, la mejora es de 16,2 puntos relativos de CER en 45 lenguas y de 27,9 puntos relativos en el núcleo de 12, con robustez superior en 7 niveles de ruido y artefactos más pequeños; no hay comparación publicada contra otros alineadores fuera de esta familia.

## Limitaciones y advertencias

- Es un modelo discriminatorio: no genera texto libre ni resuelve tareas de razonamiento o agentes; soportar tool calling o visión está fuera de su ámbito.
- El alineamiento forzado exige que la transcripción coincida con el audio. Ante errores de transcripción, omisiones, insertiones o cambios de guion, el alineamiento puede degradarse y devolver marcas temporales desplazadas.
- La cobertura documentada se centra en 45 idiomas objetivo. Para lenguas fuera de ese conjunto, el modelo hereda la cobertura del base, pero no hay métricas específicas publicadas en la información disponible.
- La deriva de fronteras en INT8 es de 2,68 ms: aceptable para subtitulado, pero conviene validar antes de usarla en tareas que requieran resolución subdecamétrica sistemática.
- El filtrado de calidad descarta 227.076 clips Silver y Bronze; efectos de sesgo derivados de ese subconjunto de dominios (FLEURS, OpenSLR, MLS, corpus de Meta) no están cuantificados.
- No se documentan sesgos por acento, género o dialecto más allá de los datos de entrenamiento, ni evaluaciones de robustez a música o solapamiento de hablantes.
- La licencia Apache-2.0 permite uso comercial, pero la model card remite a LICENSE y NOTICE por las atribuciones de datasets CC-BY-4.0 y CC-BY-SA-4.0, que conviene revisar antes de redistribuir.
- No se publica el detalle de la composición exacta por idioma de cada partición ni el tamaño de la cuota de FLAC por shard en la información disponible; los totales son por bloque, no por lengua.

## Enlaces

- Hugging Face: https://huggingface.co/AlbyteECO/OmniEco-ctc-300M-ForceAligner
- Modelo base en el Hub: https://huggingface.co/Cis-Labs/omniasr-ctc-300m-forced-aligner
- Backbone original: https://huggingface.co/facebook/omniASR-CTC-300M
- Datasets utilizados: https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/openslr/openslr, https://huggingface.co/datasets/facebook/multilingual_librispeech, https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Repositorios de referencia de OpenSLR: https://www.openslr.org/35/ (javanés), https://www.openslr.org/36/ (sundanés), https://www.openslr.org/44/ (sundanés)
- Papers, blogs, repos de código y demos: no disponibles en la informacion proporcionada.
