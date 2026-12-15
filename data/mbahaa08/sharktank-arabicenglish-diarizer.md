# Mbahaa08/SharkTank-ArabicEnglish-Diarizer

## Resumen

SharkTank-ArabicEnglish-Diarizer es un sistema de diarización de hablantes (speaker diarization) publicado por Mohamed Bahaa y Shahd Rabie, orientado a diálogos de negocios en árabe egipcio con code-switching a inglés. El modelo parte del checkpoint `nvidia/Nemotron-3-Diarization` (papel arXiv:2611.12246, noviembre de 2026), que se mantiene congelado en su totalidad (99 226 504 parámetros), y sobre él se añade un adaptador temporal ligero (`TemporalResidualAdapter`, 6 098 parámetros) junto con una capa de decisión matemática y un preprocesado de audio específico.

El problema que resuelve es la degradación del rendimiento de un diarizador entrenado con datos mayoritariamente no árabes cuando se aplica a conversaciones naturales en árabe egipcio con alternancia de idioma. El modelo base cometía un 21,84 % de DER (tasa de error de diarización) en el conjunto de test de ArzEn, con un 19,06 % de habla perdida (missed speech) y una tendencia a predecir un cuarto hablante inexistente en 7 de 13 archivos. La propuesta reduce el DER a 9,14 % y corrige el número de hablantes.

Es relevante porque documenta de forma reproducible (10 experimentos, Exp 0 a Exp 10) cómo combinar preprocesado de señal, umbralización con histéresis, proyección de energía de canales fantasma y un adaptador convolucional dilatado de muy bajo coste computacional para adaptar un diarizador a un dominio lingüístico no visto, sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de diarización (Nemotron-3-Diarization) congelado + adaptador temporal de convoluciones 1D dilatadas multi-escala (`TemporalResidualAdapter`) |
| Parametros totales | 99 226 504 (modelo base congelado) + 6 098 (adaptador) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas de 10 ms; el adaptador cubre contexto temporal de hasta 1,0 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe egipcio e inglés (code-switching ArzEn); el resto no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | no disponible (el repositorio ocupa 0,0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

El sistema es un pipeline híbrido. El núcleo es `nvidia/Nemotron-3-Diarization`, que se ejecuta con sus pesos originales congelados al 100 % para preservar la capacidad de discriminación entre voces (la confusión entre hablantes del modelo base era de solo 0,64 %). Sobre las salidas de logits a resolución de 10 ms se aplica un `TemporalResidualAdapter` de 6 098 parámetros formado por convoluciones 1D dilatadas multi-escala con dilataciones 1, 5 y 25, que cubren un contexto temporal de hasta 1,0 s. El adaptador se entrenó durante 40 épocas con AdamW (lr = 3e-3) y una función de pérdida combinada de 0,6 BCE + 0,4 Dice, con objetivos derivados de ficheros RTTM del split DEV emparejados mediante Hungarian Matching; la pérdida bajó de 0,3033 a 0,0413. Las logits se combinan con las originales mediante un blending residual calibrado con lambda = 0,40.

Alrededor del modelo se añaden dos capas de procesamiento. La capa de audio aplica eliminación de DC offset, filtro paso banda Butterworth de orden 4 con fase cero (80–7600 Hz) mediante `sosfiltfilt` sin desplazamiento temporal, y AGC con puerta de ruido (ventana de 50 ms, ganancia 2,5x–3,0x sobre habla débil) más compresión soft-knee tanh. La capa de decisión matemática aplica histéresis con doble umbral (apertura 0,45 y cierre 0,25 tras calibración), dilatación de fronteras (0,16 s al inicio, 0,24 s al final), cierre morfológico temporal 1D para unir pausas de respiración de hasta 1,30 s, y proyección de energía de canales fantasma para eliminar hablantes espurios con menos de 15 s de habla total. Los parámetros se aprendieron por descenso de coordenadas sobre el split DEV (C03-R01, C03-R03, C03-R06), sin fuga de datos hacia TEST.

## Capacidades

- Diarización de hablantes en audio de 16 kHz mono WAV, con resolución temporal de 10 ms.
- Manejo de conversaciones con 2 a 3 hablantes, típicas de entrevistas y diálogos naturales.
- Soporte de code-switching árabe egipcio–inglés, con corrección explícita del artefacto de hablante fantasma que genera el cambio de idioma.
- Detección de actividad de voz con umbralización por histéresis y unión de pausas de respiración.
- Calibración automática de hiperparámetros sobre split de validación (descenso de coordenadas).
- Inferencia con el modelo base congelado más un adaptador entrenable de muy bajo coste.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio más allá de la diarización.

## Casos de uso

- Análisis de entrevistas y pitch de negocios: el sistema segmenta quién habla en cada momento en grabaciones de Shark Tank Egypt, permitiendo atribuir cada intervención a un inversor o emprendedor concreto con un DER de 9,14 % en test.
- Transcripción diarizada para reuniones bilingües: al separar hablantes en audio árabe egipcio con préstamos en inglés, se puede alimentar un ASR posterior con etiquetas de hablante para generar actas por participante.
- Investigación en code-switching: el pipeline corrige el cuarto hablante fantasma que aparece al cambiar de árabe a inglés, lo que lo hace adecuado para corpus lingüísticos donde la identidad del hablante debe ser estable entre idiomas.
- Análisis de inversión y due diligence: extraer métricas de participación por hablante (tiempo de habla, número de turnos) en grabaciones de negociación para estudiar dinámicas de negociación.
- Generación de datasets etiquetados: la capa de calibración automática sobre DEV permite reajustar umbrales a nuevos dominios de audio sin anotación manual extensa.
- Integración en pipelines de análisis de medios: al operar sobre WAV de 16 kHz mono y producir segmentos con marcas temporales, encaja en flujos de procesamiento por lotes de horas de audio.
- Evaluación comparativa de diarizadores: los 10 experimentos documentados sirven como referencia reproducible para medir el impacto de preprocesado y postprocesado sobre un modelo base congelado.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de ArzEn (13 archivos, más de 4 horas). Los valores de las dos primeras filas corresponden a dos muestras (C03-R04 y C03-R08); el resto, a los 13 archivos o a las muestras indicadas en la model card.

| Configuracion | DER 0,0 s | DER 0,25 s | Missed | False Alarm | Confusion | JER |
|---|---|---|---|---|---|---|
| Exp 0, modelo base (2 muestras) | 24,86 % | 22,43 % | 23,05 % | 1,74 % | 0,06 % | 20,98 % |
| Exp 0, modelo base (13 archivos) | 21,84 % | 19,72 % | 19,06 % | 2,14 % | 0,64 % | 20,72 % |
| Exp 1, solo preprocesado (2 muestras) | 22,76 % | no disponible | 20,73 % | no disponible | no disponible | 19,34 % |
| Exp 2, solo capa matematica (2 muestras) | 10,26 % | 8,66 % | 6,74 % | no disponible | no disponible | 9,94 % |
| Exp 3, preprocesado + matematica (2 muestras) | 9,98 % | 8,37 % | 5,97 % | no disponible | no disponible | no disponible |
| Exp 4, calibracion automatica en DEV (test) | 9,21 % | 7,57 % | 3,60 % | no disponible | no disponible | 9,76 % |
| Exp 5, adaptador temporal (test) | 9,14 % | 7,56 % | no disponible | no disponible | 0,31 % | 9,60 % |

El modelo base predijo 3,46 hablantes de media frente a 2,92 reales, con 7 de 13 archivos con un hablante de más; tras la capa matemática el número de hablantes se corrigió al 100 % en las muestras evaluadas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base tiene 99,2 millones de parámetros y el adaptador 6 098, lo que sugiere un requisito moderado, pero no se especifica el consumo real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del modelo base es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el pipeline requiere el modelo Nemotron-3-Diarization y el adaptador entrenado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DER en ArzEn test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SharkTank-ArabicEnglish-Diarizer (Exp 5) | 99,2 M + 6 098 | no disponible | 9,14 % (0,0 s) | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-3-Diarization (base) | 99,2 M | no disponible | 21,84 % (0,0 s) | no disponible | referencia en arXiv:2611.12246 |
| Otras alternativas de diarización | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base del que deriva. No se dispone de información sobre otros diarizadores comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face ocupa 0,0 GB en el momento de la consulta: no se confirma que los pesos estén publicados, por lo que la reproducibilidad depende de disponer del modelo base y del adaptador.
- Los resultados de Exp 1 a Exp 3 se midieron sobre dos muestras (C03-R04 y C03-R08), no sobre los 13 archivos de test; la comparación directa con Exp 0 en los 13 archivos no es homogénea.
- El ajuste de umbrales se calibró sobre tres archivos de DEV (C03-R01, C03-R03, C03-R06); puede no generalizar a otros dominios de audio, micrófonos o acentos.
- El sistema está especializado en árabe egipcio con code-switching a inglés y en conversaciones de 2 a 3 hablantes; su comportamiento fuera de ese dominio no está documentado.
- La capa de proyección de canales fantasma asume un umbral de 15 s de habla total por hablante; en grabaciones con intervenciones muy breves podría eliminar hablantes legítimos.
- Riesgo de alucinación no aplicable en el sentido habitual (no es un modelo generativo), pero sí existe riesgo de segmentación errónea en pasajes con solapamiento de voces o ruido de fondo.
- No se documentan sesgos demográficos ni evaluaciones de robustez frente a distintos acentos árabes.
- La licencia openmdw-1.1 debe revisarse para uso comercial; no se detallan restricciones en la información disponible.
- No se especifican requisitos de hardware ni latencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Mbahaa08/SharkTank-ArabicEnglish-Diarizer
- Modelo base citado: nvidia/Nemotron-3-Diarization (referencia en arXiv:2611.12246)
- Paper: arXiv:2611.12246 (noviembre de 2026)
