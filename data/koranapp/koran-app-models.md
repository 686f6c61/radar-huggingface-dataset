# KoranApp/koran-app-models

## Resumen

KoranApp/koran-app-models es un repositorio de modelos de reconocimiento automático del habla (ASR) en árabe orientados a una aplicación de aprendizaje del Corán. El repositorio lo publica el usuario KoranApp y agrupa varios artefactos en formato ONNX, además de dos binarios heredados en formato GGML para whisper.cpp. El modelo principal es `quran-letters-int8-v1.onnx` (174 MB), una copia sin modificar del `model_int8.onnx` de mrmuminov/quran-fastconformer-ctc-ar, que a su vez deriva de NVIDIA stt_ar_fastconformer_hybrid_large_pcd_v1.0.

Además del modelo principal de transcripción, el repositorio incluye tres modelos complementarios de pronunciación —Muaalem (126 MB), Tilawa (26 MB) y Tajweed (26 MB)— que permiten evaluar la recitación a nivel de letras, fluidez y reglas de tartil. La propuesta es un conjunto de modelos ligeros y cuantizados a int8 que se descargan una sola vez y se ejecutan completamente en el dispositivo, sin depender de servicios en la nube.

La relevancia del repositorio es de nicho pero muy específica: cubre un caso de uso religioso y educativo en árabe clásico coránico, un dominio con muy pocas herramientas abiertas. La licencia del modelo principal es CC BY 4.0, y el repositorio convive con licencias heterogéneas (MIT, Apache-2.0 y Quran Muaalem License 1.1) en los modelos de pronunciación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer CTC (híbrido, según la base NVIDIA stt_ar_fastconformer_hybrid_large_pcd_v1.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX); en los binarios heredados GGML: q5_0 y q8_0 |
| Idiomas soportados | árabe (ar), orientado a árabe coránico |
| Licencia | CC BY 4.0 (modelo principal); MIT, Apache-2.0 y Quran Muaalem License 1.1 en modelos secundarios |
| Formato de pesos | ONNX (principal y modelos de pronunciación); GGML (binarios heredados) |

## Arquitectura y entrenamiento

El modelo principal es un FastConformer con cabeza CTC, tomado tal cual del export ONNX int8 publicado por mrmuminov, derivado de NVIDIA stt_ar_fastconformer_hybrid_large_pcd_v1.0. FastConformer es una variante de Conformer que reduce la complejidad de atención y el coste computacional frente a Conformer clásico, lo que lo hace apto para inferencia en dispositivo. El modelo original de NVIDIA se entrenó con datos de habla árabe de dominio amplio; el ajuste/filtrado para recitación coránica corresponde a la versión de mrmuminov, aunque el repositorio no detalla el dataset, el número de tokens ni si hubo etapas de ajuste fino adicionales.

Los tres modelos de pronunciación tienen orígenes distintos y sus modificaciones están documentadas en la model card: Muaalem FastConformer base v1 (obadx) se convirtió a ONNX con salida por letra y se redondeó a int8; Tilawa v6 (yazinsai) se adaptó envolviendo el paso de streaming en un bucle para procesar la grabación completa en una sola llamada; y HisnLabs Tajweed v2 se reexportó desde pesos fp32 a ONNX e int8. Para Tajweed se aplica además la Quran Muaalem License 1.1 porque el modelo original se entrenó a partir de Muaalem v3.2. No hay información sobre datos de entrenamiento, número de parámetros exactos ni proceso de alineación forzada.

## Capacidades

- Reconocimiento automático de voz en árabe, con especialización en recitación coránica.
- Salida a nivel de letras (modelo Muaalem) para verificar la pronunciación fonética.
- Detección de fluidez en la recitación (modelo Tilawa).
- Evaluación de reglas de tartil y tajweed (modelo Tajweed).
- Ejecución local en dispositivo tras una descarga única, sin llamadas a la red.
- Inferencia por lotes sobre una grabación completa en un único paso (Tilawa y Muaalem modificados para ello).
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- Monolingüe en árabe; no se anuncia cobertura multilingüe.

## Casos de uso

- Corrección de recitación en una app móvil de aprendizaje: la app descarga `quran-letters-int8-v1.onnx` y transcribe la recitación del usuario en local; el modelo de letras (Muaalem) permite señalar errores de pronunciación sobre la transcripción previa y evitar enviar audio a servidores.
- Evaluación de tajweed en tiempo real: combinando el modelo Tajweed con la transcripción principal se pueden marcar pasajes donde no se aplican las reglas de prolongación o de articulación, útil para un módulo de retroalimentación automática dentro de la app.
- Detección de fluidez y cortes: el modelo Tilawa, empaquetado como escaneo de la grabación completa en una sola llamada, sirve para puntuar continuidad y pausas en la recitación de un versículo.
- Verificación de memorización (hikmah): el usuario recita un pasaje de memoria y la app compara la salida CTC con el texto esperado; los errores de palabra detectados alimentan un informe de repetición.
- Investigación sobre habla árabe coránica: los modelos y sus SHA-256 documentados permiten reproducir experimentos sobre ASR en árabe clásico con una línea base pequeña (174 MB en int8) que se ejecuta en portátil o móvil.
- Integración en una aplicación offline en dispositivos con recursos limitados: los artefactos ONNX int8 (174, 126, 26 y 26 MB) caben en el almacenamiento de un smartphone y permiten inferencia local sin GPU dedicada.
- Retroalimentación educativa multi-señal: el sistema puede combinar las salidas de los cuatro modelos sobre la misma grabación para emitir una evaluación en tres niveles (letras, fluidez, tajweed) sobre una única pasada de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye WER, CER ni comparativas numéricas frente a otros modelos.

## Requisitos de hardware

- El modelo principal pesa 174 MB en int8, lo que implica un consumo de VRAM/RAM inferior a 1 GB durante la inferencia; ejecuta en CPU y en móvil sin GPU dedicada.
- Los modelos de pronunciación añaden 126 MB (Muaalem), 26 MB (Tilawa) y 26 MB (Tajweed) en int8; el conjunto completo ronda los 350 MB en disco.
- GPU recomendadas: no disponible (no se documentan requisitos específicos). Dado el tamaño, cualquier GPU consumer reciente es suficiente si se ejecuta con una rubrica ONNX Runtime.
- Cabe sin problema en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y superiores, así como en CPUs de portátil con cuantización int8.
- Opciones de despliegue: ONNX Runtime (formato nativo de los modelos principales y de pronunciación) y whisper.cpp para los binarios heredados GGML `quran-turbo-q5_0-v1.bin` y `quran-small-q8_0-v1.bin`.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la inferencia corre completamente en dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KoranApp/koran-app-models | FastConformer CTC + 3 modelos auxiliares | no disponible | no disponible | sin benchmarks publicados | CC BY 4.0 / mixta | Hugging Face (0 descargas, 0 likes) |
| mrmuminov/quran-fastconformer-ctc-ar | FastConformer CTC | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| NVIDIA stt_ar_fastconformer_hybrid_large_pcd_v1.0 | FastConformer híbrido | large (no se indica cifra exacta) | no disponible | no disponible en esta ficha | CC BY 4.0 | Hugging Face |
| OpenAI Whisper large-v3-turbo (base de `quran-turbo`) | Encoder-decoder transformer | 809 M (versión estándar) | 30 s de audio | no disponible para la versión coránica | MIT | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte explícitamente de que el modelo puede cometer errores y no sustituye a un profesor autorizado; el Corán se transmite por vía oral (mushafahah) y la salida automática debe tratarse solo como apoyo.
- El modelo está ajustado al árabe coránico; su rendimiento en árabe dialectal, MSA general o habla con ruido de fondo no está documentado.
- No hay benchmarks publicados, por lo que no se puede comparar objetivamente su precisión con alternativas como Whisper o los modelos base de NVIDIA y obadx.
- El repositorio mezcla licencias: CC BY 4.0 para `quran-letters-int8-v1.onnx`, MIT para Tilawa, Apache-2.0 (con obligación adicional de Quran Muaalem License 1.1) para Tajweed y Apache-2.0 para los binarios GGML heredados. Cualquier uso comercial debe revisar cada fichero por separado y cumplir la licencia más restrictiva aplicable.
- El repositorio no documenta la versión del commit de origen de todos los modelos (solo se cita `8610bef` para el modelo principal), lo que dificulta la trazabilidad completa de las adaptaciones.
- Los binarios GGML están marcados como obsoletos y no se recomienda su uso en nuevos desarrollos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.
- No se indican parámetros exactos, ventana de audio soportada ni requisitos de muestreo, por lo que la integración requiere probar y validar el pipeline ASR completo antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KoranApp/koran-app-models
- Modelo base principal: https://huggingface.co/mrmuminov/quran-fastconformer-ctc-ar
- Modelo base de NVIDIA: https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0
- Muaalem FastConformer base v1: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Muaalem v3.2: https://huggingface.co/obadx/muaalem-model-v3_2
- Tilawa v6: https://github.com/yazinsai/tilawa
- HisnLabs Tajweed v2: https://huggingface.co/Hisnlabs/tajweed-v2
- Whisper Turbo Quran: https://huggingface.co/baristiran/whisper-turbo-quran
- Whisper Small Arabic Quran mix norm: https://huggingface.co/deepdml/whisper-small-ar-quran-mix-norm
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
