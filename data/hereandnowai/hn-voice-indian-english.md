# hereandnowai/hn-voice-indian-english

## Resumen

HN Voice, Indian English es un adaptador LoRA para el modelo de síntesis de voz Maya 2 Native, desarrollado por HERE AND NOW AI (hereandnowai). Su función concreta es enseñar al modelo base a leer correctamente cantidades, fechas y códigos en formato indio a partir de texto crudo con dígitos: por ejemplo, que "₹2,50,000" se pronuncie como "two lakh fifty thousand rupees". El adaptador no modifica el códec de audio ni el decodificador de profundidad del modelo base; solo ajusta las tablas de atención del backbone lingüístico.

El modelo base Maya 2 Native tiene 2.500 millones de parámetros y el adaptador entrena 34.865.152 parámetros (un 1,4% del total) mediante LoRA de rango 32 sobre 196 tablas de las 28 capas del backbone. El adaptador pesa 139,5 MB en un único fichero safetensors y se ejecuta exclusivamente con MLX en Macs con Apple Silicon, lo que limita mucho su despliegue fuera del ecosistema Apple.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de destilación de contexto aplicada a TTS para normalización de texto numérico; por otro, sus propios resultados muestran que el adaptador mejora mucho el texto crudo (del 15,4% al 84,8% de acierto) pero no supera a un buen paso de normalización de texto previo, lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre el backbone lingüístico de Maya 2 Native (transformer de 28 capas con decodificador de profundidad y códec de audio) |
| Parametros totales | 2.500 millones en el modelo base; 34.865.152 parámetros entrenados en el adaptador (1,4%) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors de precisión completa; el modelo base se descarga aparte) |
| Idiomas soportados | en (inglés, variante indian english) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_5000.safetensors`, 139,5 MB, 392 tensores) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Maya 2 Native, un modelo TTS de 2.500 millones de parámetros con un backbone lingüístico de 28 capas, un decodificador de profundidad y un códec de audio. El LoRA de rango 32 y alpha 32 se inserta en 196 tablas del backbone; el decodificador de profundidad y el códec quedan intactos. El fichero contiene 392 tensores y se entrenó sobre la revisión `87a83efdd6551e038246b6b37836a6264713eec3` del modelo base.

El método es destilación de contexto: el profesor es el modelo base (sin adaptador) leyendo la frase escrita con palabras, y el estudiante es el mismo modelo con el adaptador leyendo la frase escrita con dígitos, compartiendo ambos el mismo historial de audio. El estudiante minimiza la divergencia KL respecto a la distribución del profesor sobre el primer codebook en cada frame, además de igualar el estado oculto. Los datos son 20.760 clips (unas 26 horas) en 17 voces integradas, todos generados por el modelo base a partir de frases inventadas y filtrados con dos reconocedores de voz (Whisper large-v3-turbo y el reconocedor indio en dispositivo de Apple); se descartaron 1.640 clips. No hay grabaciones de personas reales. El entrenamiento fue de 5.000 pasos y el checkpoint elegido (paso 5.000) se seleccionó sobre un conjunto de práctica de 200 frases.

## Capacidades

- Síntesis de voz en inglés con acento indio a partir de texto, sobre el modelo base Maya 2 Native.
- Lectura correcta de cantidades en formato indio: lakh, crore, rupias con paise, rangos, porcentajes y formas abreviadas ("2.5 lakh", "1.2 Cr").
- Lectura de fechas, plazos, edades y términos financieros con cifras (EMI, SIP y similares).
- Lectura de números de teléfono, números de cuenta, números de póliza y códigos alfanuméricos (PAN, GSTIN, IFSC).
- Cuatro voces integradas: Vaidehi, Nivedita, Siddhant y Abhay.
- Generación de audio sintético en formato WAV mediante el script `speak.py` del repositorio.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura de importes financieros en asistentes de voz bancarios: el adaptador convierte "₹2,50,000" en "two lakh fifty thousand rupees" sin un paso previo de normalización, lo que simplifica el pipeline en entornos donde no se quiere añadir un componente de texto.
- Avisos de primas y pólizas de seguros: los resultados por tipo de frase muestran 38 de 38 aciertos en fechas y 36 de 38 en porcentajes, adecuado para mensajes automatizados con fechas de vencimiento y porcentajes de cobertura.
- Recordatorios de pago con EMI y plazos: 20 de 24 aciertos en plazos y 30 de 34 en términos financieros con cifras, suficiente para notificaciones de cuotas mensuales.
- Locución de extractos y resúmenes de cuenta: 14 de 18 en números de cuenta y 18 de 18 en números de póliza con el paso de texto propio, útil para lectura de identificadores en atención telefónica.
- Generación de audiolibros o material divulgativo con cifras: 86 de 95 aciertos en cantidades y 13 de 14 en rangos, apropiado para contenido donde los importes aparecen de forma ocasional.
- Pruebas de concepto de TTS en Apple Silicon: el adaptador se ejecuta con MLX en Macs, lo que permite prototipar voces indias sin infraestructura GPU dedicada.
- Investigación sobre destilación de contexto en TTS: el repositorio y la model card documentan el método y los conjuntos de evaluación, útil como referencia metodológica.

## Benchmarks y rendimiento

Evaluación final sobre 600 frases congeladas antes del entrenamiento (525 con números), cuatro voces alternando, con acierto solo si dos reconocedores independientes oyen exactamente lo esperado:

| Configuracion | Aciertos (de 525) | Intervalo 95% | Aciertos, ambas formulaciones de año | Rechazos de ambos jueces |
|---|---:|---:|---:|---:|
| Modelo base, texto crudo | 81 (15,4%) | 12,6-18,8 | 85 (16,2%) | 375 |
| Modelo base + su normalizador de texto | 402 (76,6%) | 72,8-80,0 | 442 (84,2%) | 15 |
| Modelo base + paso de texto propio | 477 (90,9%) | 88,1-93,0 | 477 (90,9%) | 10 |
| Modelo base + adaptador, texto crudo | 445 (84,8%) | 81,4-87,6 | 445 (84,8%) | 37 |
| Modelo base + adaptador + paso de texto propio | 482 (91,8%) | 89,1-93,9 | 482 (91,8%) | 6 |

Comparaciones pareadas (test de signos): base crudo frente a adaptador crudo, 375 ganados y 11 perdidos (p < 0,001); base con normalizador frente a adaptador crudo con ambas formulaciones de año, 52 ganados y 49 perdidos (p = 0,84, sin diferencia clara); base con paso de texto propio frente a adaptador crudo, 26 ganados y 58 perdidos (p < 0,001, el paso de texto es mejor).

Desglose por tipo de frase (primer criterio de puntuación):

| Tipo | Frases | Base crudo | Adaptador crudo | Adaptador + paso de texto |
|---|---:|---:|---:|---:|
| Cantidades | 95 | 1 | 86 | 90 |
| Cantidades límite (99.999, 1,00.000, ...) | 52 | 2 | 43 | 50 |
| Formas abreviadas (2.5 lakh, 1.2 Cr) | 55 | 4 | 52 | 54 |
| Cantidades con paise | 30 | 0 | 25 | 27 |
| Rangos | 14 | 0 | 13 | 14 |
| Porcentajes | 38 | 6 | 36 | 37 |
| Fechas | 38 | 5 | 38 | 38 |
| Plazos | 24 | 8 | 20 | 21 |
| Edades | 20 | 3 | 18 | 20 |
| Términos con cifras (EMI, SIP, ...) | 34 | 6 | 30 | 29 |
| Tipos mixtos en una frase | 33 | 0 | 20 | 26 |
| Teléfonos | 18 | 0 | 9 | 14 |
| Números de cuenta | 18 | 9 | 14 | 15 |
| Números de póliza | 18 | 13 | 14 | 18 |
| Contraseñas de un solo uso | 18 | 17 | 17 | 17 |
| Códigos con letras y números (PAN, GSTIN, IFSC) | 20 | 7 | 10 | 12 |

Frases ordinarias sin números: el modelo base acierta 73 de 75; con el adaptador y texto crudo, 69 de 75. La muestra es pequeña y la caída podría ser azar, pero hay un fallo relevante: ambos jueces oyeron "deaths" donde el texto decía "debts" (sin verificar por oído humano).

Conjunto de práctica (200 frases, cuatro voces, usado para desarrollo): con texto crudo, el modelo base acierta 126 de 700 (18,0%) y el adaptador en el paso 5.000 acierta 625 de 700 (89,3%); con el paso de texto propio, 668 (95,4%) y 670 (95,7%), sin ganancia medible.

## Requisitos de hardware

- Ejecución exclusiva con MLX en Macs con Apple Silicon; no funciona con `transformers`, PEFT ni los cargadores de `mlx_lm` por sí solos.
- El adaptador ocupa 139,5 MB; el modelo base Maya 2 Native (2.500 millones de parámetros) se descarga aparte y no está incluido.
- VRAM o memoria unificada estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el autor solo documenta Apple Silicon.
- No hay soporte documentado para GPU de NVIDIA (A100, H100, RTX 4090) ni para CUDA.
- Opciones de despliegue: scripts propios del repositorio de GitHub (`hnvoice/lora.py` para cargar el adaptador y `hnvoice/engine.py` para ejecutar el modelo), invocados mediante `speak.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HN Voice, Indian English (este) | 34,9 M entrenados sobre base de 2.500 M | no disponible | LoRA TTS para normalización numérica india | apache-2.0 | Hugging Face + GitHub, solo MLX |
| Maya 2 Native (modelo base) | 2.500 M | no disponible | TTS completo | no disponible en la información | Hugging Face (maya-research) |
| Modelo base + su normalizador de texto | 2.500 M | no disponible | TTS con paso de normalización previo | la del modelo base | según el modelo base |
| Modelo base + paso de texto propio del autor | 2.500 M | no disponible | TTS con normalización previa propia | la del modelo base | repositorio del autor |

No se dispone de datos de benchmarks de otros modelos TTS comparables en la información proporcionada, por lo que la comparación se limita a las configuraciones evaluadas por el propio autor.

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas ni variantes regionales distintas del indian english.
- Solo se ejecuta en Macs con Apple Silicon mediante MLX; no hay soporte para CUDA, ROCm ni otros entornos.
- El propio autor advierte de que no es 100% preciso: en el conjunto final, 37 de 525 frases con números fueron rechazadas por ambos jueces con texto crudo.
- El adaptador no supera a un buen paso de normalización de texto: con el paso propio del autor, el modelo base alcanza 477 de 525 frente a 445 del adaptador con texto crudo, y la comparación pareada es significativa a favor del paso de texto (p < 0,001).
- Caída en frases ordinarias sin números: 69 de 75 frente a 73 de 75 del modelo base, con un caso de confusión entre "debts" y "deaths" sin verificar por oído humano.
- Rendimiento flojo en códigos alfanuméricos (10 de 20 en PAN, GSTIN, IFSC con texto crudo) y en contraseñas de un solo uso (17 de 18 en ambos casos).
- El fichero no se carga con `transformers`, PEFT ni `mlx_lm`; requiere el código del repositorio de GitHub, lo que añade dependencia de un proyecto externo.
- El modelo base no está incluido y debe descargarse por separado desde Maya Research; su licencia y condiciones no se detallan en la información disponible.
- Riesgo de alucinación en la pronunciación de cifras atípicas o combinaciones no vistas durante el entrenamiento, dado que los datos son sintéticos y generados por el propio modelo base.
- Sesgos: los datos de entrenamiento son voces sintéticas del modelo base, sin grabaciones reales, lo que puede limitar la naturalidad y la diversidad de acentos dentro del indian english.
- No hay resultados publicados de latencia, throughput ni consumo de memoria, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hereandnowai/hn-voice-indian-english
- Repositorio GitHub: https://github.com/hereandnowai/hn-voice-indian-english
- Cargador del adaptador: https://github.com/hereandnowai/hn-voice-indian-english/blob/main/hnvoice/lora.py
- Motor de inferencia: https://github.com/hereandnowai/hn-voice-indian-english/blob/main/hnvoice/engine.py
- Modelo base Maya 2 Native: https://huggingface.co/maya-research/maya2-native
