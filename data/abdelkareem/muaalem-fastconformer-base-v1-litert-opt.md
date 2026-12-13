# Abdelkareem/muaalem-fastconformer-base-v1-litert-opt

## Resumen

Muaalem FastConformer base v1 en formato LiteRT es una exportación optimizada del modelo de reconocimiento automático de habla (ASR) `obadx/muaalem-fastconformer-base-v1`, especializado en recitación coránica en árabe. Lo publica el usuario Abdelkareem y deriva del trabajo original de obadx, que entrena un FastConformer para transcribir recitación del Corán a nivel de fonemas. Esta variante conserva únicamente la cabeza de fonemas del modelo original y se distribuye como ficheros TFLite (`.tflite`) listos para inferencia en streaming sobre LiteRT, con variantes INT8 e INT4.

El modelo resuelve un problema muy concreto: la verificación y transcripción fonética de recitación coránica en dispositivos con recursos limitados, incluyendo CPU ARM64 y móviles. La arquitectura subyacente es un FastConformer (transformer convolucional con atención, familia NeMo) adaptado a streaming mediante cachés de atención y convolución que se realimentan entre fragmentos de 57 frames mel. El resultado es un encoder de unos 118 MB en INT8 que procesa chunks de audio de forma incremental.

La relevancia actual reside en la combinación de un modelo de dominio muy específico con un formato de despliegue ligero (LiteRT/TFLite) y una verificación de paridad bit a bit frente a la exportación original. El autor documenta métricas de PER sobre QDAT (5,92 % greedy, 5,78 % beam-30) y tiempos de 6,76 ms por chunk en un Snapdragon X2 Elite, lo que lo hace viable para aplicaciones móviles de enseñanza y corrección de recitación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder transformer convolucional con atención, familia NeMo), exportado a LiteRT/TFLite para streaming |
| Parametros totales | no disponible (el encoder INT8 ocupa 118.438.272 bytes; el modelo base no publica recuento en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; procesa chunks de 57 frames mel en streaming con cachés de atención y convolución |
| Tipos de cuantizacion | INT8 (verificado con paridad frente al original), INT4 (variantes `*_int4.tflite`, sin paridad garantizada), proyección de entrada FP32 en el export INT8 |
| Idiomas soportados | árabe (recitación coránica); no se detallan otros idiomas |
| Licencia | QML-1.0 (Quran Muaalem License 1.0), licencia `other` con condiciones específicas |
| Formato de pesos | TFLite (LiteRT); ficheros de encoder y un procesador `processor_step4_f32.tflite` |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante de Conformer que reduce el coste computacional mediante subsampling y atención eficiente, orientada a ASR. La exportación LiteRT mantiene el encoder con 17 capas y añade un mecanismo de streaming basado en cachés: cada paso consume un chunk de 57 frames mel y devuelve logits de fonemas, longitud codificada y tensores de caché que deben realimentarse en orden y reiniciarse entre grabaciones. Las variantes KV reutilizan claves y valores ya proyectados en lugar de recalcular los 78 frames de historial en cada paso de 13 frames, y la variante "unstacked" evita concatenar las salidas de caché de las 17 capas.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el modelo original se entrenó para predicción de fonemas sobre recitación coránica. La innovación técnica destacable de esta exportación es la verificación de paridad: el procesador optimizado iguala bit a bit las features mel originales y los tres encoders INT8 corregidos igualan bit a bit los logits de fonemas del INT8 original sobre 2.928 chunks, con transcripciones idénticas en 159/159 grabaciones de QDAT. La revisión `fd81ccc` corrigió 19 transcripciones greedy y 13 beam-30 respecto al INT8 previo.

## Capacidades

- Reconocimiento de fonemas de recitación coránica en árabe a partir de audio mel.
- Inferencia en streaming por chunks de 57 frames con gestión explícita de cachés.
- Decodificación greedy y beam-30 (sin modelo de lenguaje en la variante documentada).
- Salida de logits de fonemas y longitud codificada, adecuada para pipelines de verificación fonética.
- Variantes INT8 e INT4 para distintos compromisos de tamaño y precisión.
- No soporta tool calling, agentes, visión, audio general ni modo thinking; es un ASR de dominio específico.
- Capacidades multilingües: solo árabe coránico según la información disponible.

## Casos de uso

- Aplicación móvil de corrección de recitación: el encoder INT8 de 118 MB y 6,76 ms por chunk en Snapdragon X2 Elite permite retroalimentación fonética en tiempo real en un teléfono, comparando la secuencia de fonemas producida con la referencia.
- Verificación de memorización (hifz): integrado en una app de estudio, el modelo transcribe la recitación del alumno por fragmentos y detecta desviaciones fonéticas respecto al texto esperado, gracias a la decodificación por chunks con cachés.
- Herramientas de escritorio en Linux ARM64: la variante unstacked INT8 fue la más rápida en la prueba de CPU Linux, adecuada para aplicaciones de escritorio o Raspberry Pi con LiteRT.
- Evaluación automática de calidad de recitación en plataformas educativas: el PER de 5,78 % con beam-30 sobre QDAT ofrece una base cuantitativa para puntuar grabaciones y priorizar revisión humana.
- Investigación en ASR de dominio específico: el modelo sirve como referencia reproducible para estudiar streaming con FastConformer y comparar estrategias de caché (dropin, KV, unstacked).
- Despliegue embebido sin GPU: al ser TFLite con XNNPACK, puede ejecutarse en entornos sin acelerador dedicado, útil para dispositivos de bajo consumo en aulas o kioscos.
- Pipeline de anotación fonética de corpus coránicos: la salida de logits y longitud permite generar alineamientos fonéticos para datasets de investigación.

## Benchmarks y rendimiento

Resultados sobre el split de entrenamiento completo de QDAT (159 grabaciones, 9.241 fonemas de referencia), según la model card:

| Decodificador | PER medio | PER micro | Ediciones vs referencia |
|---|---:|---:|---:|
| Greedy | 5,92 % | 5,72 % | 529 |
| Beam-30, sin modelo de lenguaje | 5,78 % | 5,59 % | 517 |

Rendimiento preliminar en un hilo XNNPACK sobre Snapdragon X2 Elite (mediana en caliente, incluyendo handoff de caché, tres grabaciones de QDAT, cinco repeticiones intercaladas, modo ahorro de energía):

| Encoder | Tiempo por chunk |
|---|---:|
| Unstacked INT8 | 6,76 ms |
| Original INT8 | 9,35 ms (1,38× más lento) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por no ser aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso típico; el encoder INT8 ocupa unos 118 MB en disco y puede ejecutarse en CPU. En GPU, el consumo de memoria sería del orden de cientos de MB, pero no se documenta.
- GPU recomendadas: no disponible; el modelo está orientado a CPU con XNNPACK y a LiteRT en dispositivos móviles.
- Cabe en GPU consumer: sí, por tamaño, aunque la información disponible no documenta despliegue en GPU.
- Opciones de despliegue: LiteRT/TFLite con XNNPACK; el runtime de streaming está en el PR #52 del repositorio `obadx/quran-muaalem`.
- Latencia y throughput: 6,76 ms por chunk de 57 frames en Snapdragon X2 Elite con un hilo (mediana en caliente, no latencia extremo a extremo); no se documentan cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muaalem FastConformer base v1 LiteRT (este) | no disponible (encoder INT8 ~118 MB) | streaming por chunks de 57 frames | PER 5,78 % (beam-30) en QDAT | QML-1.0 | Hugging Face, TFLite |
| obadx/muaalem-fastconformer-base-v1 (original) | no disponible | no disponible; exportaciones LiteRT derivadas | referencia de paridad del export | no disponible en la información | Hugging Face |
| Otros ASR árabes genéricos (p. ej. Whisper) | no disponible en la información | no streaming nativo | no comparable directamente (dominio general, no fonemas coránicos) | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo de asistencia y puede cometer errores; no sustituye a un profesor autorizado, ya que el Corán se transmite oralmente (mushafahah).
- El PER de 5,78 % implica errores fonéticos residuales; no es un modelo de error cero frente al dataset.
- Las variantes INT4 no están cubiertas por la paridad INT8 y pueden degradar la precisión.
- Los ficheros INT8 de la revisión `fd81ccc` deben sustituirse aunque los nombres coincidan; usar cachés obsoletas produce transcripciones distintas.
- Las cachés deben inicializarse a ceros con la forma y dtype correctos, realimentarse en orden y reiniciarse entre grabaciones; un mal uso rompe el streaming.
- Dominio e idioma muy restringidos: árabe coránico; no es un ASR general ni multilingüe.
- Licencia QML-1.0 con condiciones estrictas: obligación de mostrar el aviso de forma destacada antes del primer uso y mantenerlo accesible en el menú, About o Help, en árabe y en todos los idiomas de la interfaz; prohibición de publicidad y requisitos de acceso gratuito. Revisar LICENSE y NOTICE antes de uso comercial.
- Los tiempos de 6,76 ms por chunk son preliminares, en un dispositivo concreto y modo ahorro de energía; no deben extrapolarse a latencia extremo a extremo ni a otras plataformas.
- No se documentan sesgos específicos más allá de los propios del dominio y del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdelkareem/muaalem-fastconformer-base-v1-litert-opt
- Modelo base original: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Vocabulario original: https://huggingface.co/obadx/muaalem-fastconformer-base-v1/resolve/72a26d0765c70f8359b83972d034fbd11022acc8/vocab.json
- Runtime de streaming (PR #52): https://github.com/obadx/quran-muaalem/pull/52
- Comentario de comparación con métricas publicadas: https://github.com/obadx/quran-muaalem/pull/52#issuecomment-7637613108
- Dataset QDAT: https://huggingface.co/datasets/obadx/qdat_bench/tree/8003b22ece41b26ea65e0dd71843e5943686a4fa
- Test de paridad FastConformer LiteRT: https://github.com/obadx/prepare-quran-dataset/blob/4982f9584ae612717e972addcbd9530b9aefab1c/tests/test_fastconformer_litert_parity.py
- Licencia QML-1.0: https://huggingface.co/Abdelkareem/muaalem-fastconformer-base-v1-litert-opt/blob/main/LICENSE
