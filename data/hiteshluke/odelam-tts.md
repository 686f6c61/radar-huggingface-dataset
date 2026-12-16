# hiteshluke/odelam-tts

## Resumen

Odelam TTS es un modelo de síntesis de voz (text-to-speech) publicado por hiteshluke bajo la marca Zyot Lab. Se trata de una versión destilada de Supertonic 3, el modelo TTS de Supertone Inc., que reduce el estimador vectorial a 2 o 4 pasos de inferencia y añade 9 voces nuevas a las 10 originales de Supertonic, para un total de 19 estilos de voz.

El modelo se distribuye en formato ONNX (0,3 GB de repositorio) y se integra sustituyendo el fichero `onnx/vector_estimator.onnx` de Supertonic 3 por `odelam_vector_estimator_2_4step.onnx`, que mantiene las mismas entradas y salidas. Soporta 32 idiomas, entre ellos español, inglés, alemán, francés, japonés, coreano, árabe, hindi y la mayoría de lenguas europeas.

Su relevancia radica en que permite ejecutar TTS multilingüe con solo 2 o 4 pasos de muestreo, lo que reduce el coste computacional frente al modelo base, y en que las voces adicionales provienen de grabaciones de dominio público (CC0 y LibriVox). No obstante, es un derivado modificado, no un modelo entrenado desde cero, y su licencia impone restricciones comerciales por encima de 100.000 clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion/flow matching para TTS (estimador vectorial ONNX), derivado de Supertonic 3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el modelo base es cuantizado segun los tags) |
| Idiomas soportados | 32: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | odelam-openrail-m (BigScience Open RAIL-M + terminos adicionales de Odelam) |
| Formato de pesos | ONNX (`odelam_vector_estimator_2_4step.onnx`) y estilos de voz en `voice_styles/` |

## Arquitectura y entrenamiento

Odelam TTS no entrena un modelo nuevo: es una destilación del estimador vectorial de Supertonic 3. El pipeline completo requiere descargar Supertonic 3 y sustituir su `onnx/vector_estimator.onnx` por el fichero destilado de Odelam, que conserva las mismas interfaces de entrada y salida. La inferencia se ejecuta con 2 pasos (modo velocidad) o 4 pasos (modo calidad), lo que reduce el número de evaluaciones del estimador respecto al modelo original.

Las 9 voces nuevas se construyeron a partir de grabaciones reales liberadas como dominio público o CC0 (una grabación CC0 y ocho de LibriVox). Las 10 voces originales de Supertonic 3 se mantienen sin cambios y siguen bajo Open RAIL-M de Supertone Inc. No se dispone de información sobre el número de tokens, la composición del dataset de destilación ni si se emplearon técnicas de RLHF o DPO; la model card solo indica que el resto de idiomas se usó en entrenamiento pero no se evaluó en esta release.

## Capacidades

- Síntesis de voz multilingüe en 32 idiomas, con estilos de voz diferenciados por género (femenino y masculino).
- Control de calidad frente a velocidad mediante el número de pasos del estimador vectorial: 4 pasos para mayor calidad, 2 pasos para menor latencia.
- 19 voces disponibles: 9 nuevas de Odelam (1 femenina CC0, 1 femenina LibriVox y 7 masculinas LibriVox) y 10 originales de Supertonic 3 (F1-F5 y M1-M5).
- Ejecución en formato ONNX, compatible con runtimes ONNX en CPU y GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento: es exclusivamente un modelo text-to-speech.

## Casos de uso

- Audiolibros y narración de contenido largo: el modelo permite generar voz en 32 idiomas con 19 estilos; las voces derivadas de LibriVox encajan en narración literaria y el modo de 4 pasos prioriza calidad sobre latencia.
- Atención al cliente con respuestas de voz: al ejecutarse en ONNX con 2 pasos, puede integrarse en servicios de IVR o asistentes telefónicos donde la latencia importa más que la fidelidad máxima.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para usuarios con discapacidad visual en aplicaciones web o de escritorio, aprovechando el soporte multilingüe para interfaces localizadas.
- Localización de productos y e-learning: generación de pistas de audio para cursos, tutoriales o vídeos en varios idiomas sin depender de un servicio en la nube, siempre que se divulgue que el audio es generado por IA.
- Prototipado de asistentes de voz y agentes conversacionales: sustitución del estimador de Supertonic 3 por el de Odelam para reducir el coste de inferencia en entornos de desarrollo y pruebas.
- Generación de avisos y locuciones para sistemas embebidos o aplicaciones de escritorio: el tamaño de 0,3 GB y el formato ONNX facilitan el despliegue local sin GPU dedicada.
- Contenido de accesibilidad en administraciones públicas: publicación de información en audio en múltiples lenguas oficiales, con la advertencia de que el uso comercial por encima de 100.000 clientes requiere licencia de pago.

## Benchmarks y rendimiento

La model card publica tasas de error de palabra (WER) medidas con reconocimiento de voz Whisper-small sobre 12 frases reservadas por idioma. Son muestras pequeñas y el propio autor las califica de indicativas.

| Idioma | 2 pasos | 4 pasos |
|---|---|---|
| Alemán | 0,209 | 0,196 |
| Francés | 0,558 (una frase atípica) | 0,146 |
| Vietnamita | 0,353 | 0,226 |
| Ucraniano | 0,145 | 0,163 |
| Esloveno | 0,323 | 0,235 |
| Eslovaco | 0,372 | 0,268 |
| Letón (el más débil) | 0,568 | 0,524 |
| Japonés + coreano + español (ja/ko por carácter) | 0,135 | 0,102 |

El resto de idiomas se usó en entrenamiento pero no se evaluó en esta release. La velocidad de inferencia no se ha medido ni publicado. No hay comparación directa con Supertonic 3 ni con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB en ONNX, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponibles; al ejecutarse en ONNX puede correr en CPU y en GPU con runtime ONNX (CUDA, DirectML, CoreML según el entorno).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del fichero ONNX, aunque no hay datos oficiales de consumo de VRAM.
- Opciones de despliegue: runtime ONNX (onnxruntime) sobre el pipeline de Supertonic 3; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS en ONNX.
- Latencia y throughput: no disponibles; la model card indica explícitamente que la velocidad no se ha benchmarkeado.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Odelam TTS | TTS destilado de Supertonic 3 (ONNX) | 32 | 19 | odelam-openrail-m (límite 100.000 clientes) | Hugging Face |
| Supertonic 3 | TTS base (ONNX) | 32 (según herencia) | 10 | Open RAIL-M | Hugging Face (Supertone/supertonic-3) |
| Otros TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

Odelam TTS se diferencia de Supertonic 3 por el estimador destilado a 2 o 4 pasos y por las 9 voces adicionales; comparte con él el resto del pipeline y el soporte de idiomas. No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado modificado de Supertonic 3, no un modelo entrenado desde cero; su calidad depende del modelo base y del proceso de destilación.
- Las métricas de calidad se basan en 12 frases por idioma con Whisper-small, por lo que son indicativas y no concluyentes; el letón es el idioma con peor WER (0,568 en 2 pasos, 0,524 en 4 pasos) y el francés en 2 pasos presenta una frase atípica que infla el error.
- La velocidad de inferencia no está medida; no hay garantías de latencia en producción.
- Las voces nuevas provienen de grabaciones de personas reales de dominio público o CC0; no deben presentarse como esas personas ni sugerir su respaldo.
- Licencia: BigScience Open RAIL-M más términos adicionales de Odelam; uso comercial gratuito hasta 100.000 clientes (incluida publicidad), y por encima requiere licencia de pago. La salida de voz debe declararse como generada por IA.
- Las 10 voces originales de Supertonic 3 no están sujetas a los términos adicionales de Odelam, pero el motor Odelam sí lo está independientemente de la voz usada.
- No está respaldado por Supertone Inc.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo TTS, el riesgo principal es de pronunciación incorrecta o prosodia deficiente en idiomas con poca cobertura de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/hiteshluke/odelam-tts
- Modelo base Supertonic 3: https://huggingface.co/Supertone/supertonic-3
- Licencia Odelam: https://huggingface.co/hiteshluke/odelam-tts/blob/main/ODELAM_LICENSE.md
- Licencia Open RAIL-M: https://huggingface.co/hiteshluke/odelam-tts/blob/main/LICENSE
