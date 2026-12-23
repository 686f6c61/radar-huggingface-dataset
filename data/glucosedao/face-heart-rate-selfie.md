# GlucoseDao/face-heart-rate-selfie

## Resumen

GlucoseDao/face-heart-rate-selfie es un paquete de modelos ONNX desarrollado por GlucoseDAO que estima la frecuencia cardiaca a partir de un vídeo selfie de 30 segundos grabado con la cámara frontal del teléfono. El sistema combina tres componentes: un detector facial UltraFace RFB-320 (1,3 MB), el modelo de fotopletismografía remota ME-rPPG (2,5 MB, pesos sin modificar) y una compuerta de calidad propia de GlucoseDAO (1,6 MB) que decide si la lectura es fiable. No es un modelo de lenguaje ni un transformer generativo, sino una tubería de visión por computador orientada a inferencia en dispositivo.

La relevancia del paquete radica en su enfoque de fiabilidad: en lugar de devolver siempre una cifra, el sistema emite una puntuación de calidad entre 0 y 1 que representa la probabilidad de que la lectura esté a menos de 5 lpm del valor real. Según la model card, cuando el sistema acepta una lectura (umbral 0,7), el 90 % de las estimaciones quedan dentro de 5 lpm, frente al 67 % sin filtrado. Está diseñado para integrarse en GlucoWatch, la aplicación de código abierto de GlucoseDAO para Android y Wear OS, aunque en la versión actual todavía no es ejecutable en la app porque espera la entrada `face_video` (RM27).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tubería de tres modelos ONNX: ME-rPPG (estimación de onda de pulso) + UltraFace RFB-320 (detección facial) + compuerta logística de calidad |
| Parámetros totales | No disponible (pesos: 2,5 MB + 1,3 MB + 1,6 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: vídeo de 30 s; ventana de pulso de 900 valores a 30 Hz) |
| Tipos de cuantización | No disponible (pesos distribuidos en ONNX flotante) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, `face_detector.onnx`, `rppg_gate.onnx`) más `state.json` y `anymodel.json` |

## Arquitectura y entrenamiento

El paquete encadena tres etapas por fotograma y una etapa cada 30 segundos. Primero, UltraFace RFB-320 localiza la caja del rostro en fotogramas de 320 × 240 (si no encuentra rostro, conserva la última caja). Después se recorta el rostro, se redimensiona por promedio de área a 36 × 36 y se pasa a `model.onnx` (ME-rPPG) junto con el intervalo de tiempo desde el fotograma anterior y su memoria interna (36 tensores inicializados desde `state.json`). ME-rPPG devuelve un valor de pulso y la nueva memoria. Cada 30 s, los valores de pulso se colocan en una rejilla uniforme de 30 Hz (900 valores) y se introducen en `rppg_gate.onnx`, que emite la frecuencia cardiaca en lpm y la puntuación de calidad.

ME-rPPG (Wang et al., licencia MIT) fue entrenado por sus autores sobre RLAP y sus pesos no se han modificado; UltraFace también se distribuye sin cambios. La compuerta de calidad es un modelo logístico sobre tres características del espectro del pulso, entrenado por GlucoseDAO con el pulso generado por este modelo sobre MCD-rPPG, con validación por persona en 5 pliegues; la versión ONNX coincide con la implementación en NumPy con una diferencia máxima de 7e-7. El código de entrenamiento y evaluación está en `glucosuite-ml` (`scripts/score_rppg_mcd.py`, `scripts/rppg_quality.py`, `scripts/rppg_gate_onnx.py`, `scripts/rppg_face_package.py`).

## Capacidades

- Estimación de frecuencia cardiaca a partir de vídeo selfie de 30 segundos con la cámara frontal del teléfono.
- Detección facial en fotogramas de 320 × 240 mediante UltraFace RFB-320, con persistencia de la última caja cuando no se detecta rostro.
- Seguimiento fotograma a fotograma de las variaciones de color de la piel para construir una onda de pulso.
- Compuerta de calidad que devuelve una probabilidad (0 a 1) de que la lectura esté a menos de 5 lpm del valor real.
- Inferencia completamente en dispositivo mediante ONNX, sin dependencias de servidor.
- Integración prevista con GlucoWatch mediante la entrada `face_video` (todavía no ejecutable en la app en la versión RM27).
- No soporta generación de texto, código, tool calling, agentes ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Monitorización de frecuencia cardiaca en aplicaciones móviles de bienestar: el paquete procesa un vídeo selfie de 30 s en el propio teléfono y devuelve lpm junto con una puntuación de calidad, de modo que la app puede descartar lecturas poco fiables sin enviar datos a la nube.
- Integración en GlucoWatch (Android y Wear OS): la tubería está empaquetada con `anymodel.json` para conectarse a la entrada `face_video` de la app, lo que permite añadir la medición de pulso por cámara a un flujo de seguimiento metabólico existente.
- Telemedicina y cribado remoto de bajo coste: al no requerir hardware dedicado, un profesional puede pedir al paciente un vídeo selfie de 30 s y obtener una estimación con intervalo de confianza implícito (la compuerta de calidad), útil para triaje preliminar no diagnóstico.
- Investigación en rPPG: el paquete sirve como referencia reproducible (pesos ONNX, scripts de evaluación y registro de ejecuciones en `glucosuite-ml`) para comparar métodos de fotopletismografía remota sobre el conjunto MCD-rPPG.
- Aplicaciones de privacidad por diseño: al ejecutarse íntegramente en dispositivo, el vídeo facial nunca sale del teléfono, lo que facilita el cumplimiento de normativas de datos biométricos en productos de consumo.
- Prototipado rápido en wearables y dispositivos con recursos limitados: los tres modelos suman unos 5,4 MB en ONNX, por lo que caben en memoria de un reloj o un móvil de gama media y permiten experimentar con rPPG sin infraestructura de servidor.
- Control de calidad en capturas de vídeo: la compuerta de calidad puede reutilizarse para rechazar vídeos oscuros o con movimiento antes de ejecutar otros análisis faciales, ya que está entrenada para detectar lecturas poco fiables.

## Benchmarks y rendimiento

Evaluación sobre MCD-rPPG (200 personas filmadas con cámara de teléfono en laboratorio, antes y después de sentadillas, con sensor de pulso en el dedo como referencia; el modelo no entrenó con este conjunto). Una lectura equivale a 30 segundos. Intervalos del 95 % entre corchetes.

| Lecturas mostradas | Error medio | Dentro de 5 lpm | Desviación mayor de 10 lpm | Personas con lectura |
|---|---|---|---|---|
| Todas | 9,7 lpm [8,4; 11,1] | 67 % | 27 % | 200 de 200 |
| Calidad ≥ 0,7 (umbral de la app; 51 % de las lecturas) | 3,4 lpm | 90 % | 7 % | 190 de 200 |

La puntuación de calidad (0 a 1) representa la probabilidad de que la lectura esté dentro de 5 lpm. Sin la compuerta, una de cada cuatro lecturas se desvía más de 10 lpm, normalmente porque el modelo sigue otro ritmo distinto al del pulso. Con la compuerta, la app muestra aproximadamente la mitad de las lecturas y estas son fiables. El modelo tiende a infraestimar en promedio (−6,6 lpm antes de la compuerta).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tres modelos ONNX suman unos 5,4 MB, por lo que la huella de memoria es mínima y compatible con ejecución en CPU.
- GPU recomendadas: no aplica; el diseño es para ejecución en dispositivo (teléfono Android o Wear OS) mediante ONNX Runtime, sin requisitos de GPU dedicada.
- Cabe en GPU de consumo: sí, con margen amplio; también en CPU de móvil y en wearables.
- Opciones de despliegue: ONNX Runtime (entorno previsto por el autor), integración en GlucoWatch mediante `anymodel.json`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la entrada es un vídeo de 30 s con procesamiento por fotograma a 320 × 240 y una ejecución de la compuerta cada 30 s.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GlucoseDao/face-heart-rate-selfie | Tubería rPPG ONNX (ME-rPPG + UltraFace + compuerta) | ~5,4 MB en ONNX | Vídeo selfie de 30 s; ventana de pulso de 900 valores a 30 Hz | Error medio 3,4 lpm con calidad ≥ 0,7 (90 % dentro de 5 lpm) sobre MCD-rPPG | MIT | Hugging Face, repo de 0,0 GB, 0 descargas |
| ME-rPPG (Wang et al.) | Modelo rPPG original | 2,5 MB (pesos incluidos en este paquete) | Fotogramas de rostro 36 × 36 con memoria | No disponible en la información proporcionada | MIT | GitHub (KegangWangCCNU/ME-rPPG) |
| UltraFace RFB-320 (Linzaer) | Detector facial | 1,3 MB | Fotograma 320 × 240 | No disponible en la información proporcionada | MIT | GitHub (Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB) |
| Otros modelos rPPG de la colección GlucoSuite | Tuberías rPPG ONNX para móvil y reloj | No disponible | No disponible | No disponible | No disponible | Colección GlucoSuite en Hugging Face |

## Limitaciones y advertencias

- No es un dispositivo médico; la model card lo describe explícitamente como código de investigación.
- Sesgos conocidos: el rendimiento por tono de piel no se ha medido en MCD-rPPG; el modelo tiende a infraestimar en promedio (−6,6 lpm antes de la compuerta).
- Riesgo de lectura errónea: sin la compuerta, una de cada cuatro lecturas se desvía más de 10 lpm, normalmente por seguir un ritmo distinto al del pulso; se recomienda mostrar solo lecturas con calidad ≥ 0,7.
- Escenarios no validados: selfies sujetos con la mano, luz exterior o tenue, y teléfonos distintos al usado en el conjunto de datos.
- Cobertura de la compuerta: con el umbral 0,7 solo se muestran el 51 % de las lecturas; 10 de 200 personas no obtienen ninguna lectura válida y deben repetir la captura con luz estable y sin movimiento.
- Integración incompleta: en la versión actual el paquete no es ejecutable en GlucoWatch porque espera la entrada `face_video` (RM27).
- Licencia MIT: permite uso comercial y modificación, pero no exime de las advertencias de precisión ni de la necesidad de validación clínica si se usa en contextos de salud.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere un proyecto recién publicado y sin validación comunitaria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/face-heart-rate-selfie
- Colección GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Repositorio glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Registro de ejecuciones de glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml/blob/main/docs/RUN_LOG.md
- Aplicación GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Última release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Guía de instalación en teléfono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- ME-rPPG (código): https://github.com/KegangWangCCNU/ME-rPPG/tree/bec0855
- Artículo de ME-rPPG: https://rppgdemo.kegang.wang/merppg.pdf
- UltraFace RFB-320 (código): https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB/tree/dffdddda9794a50607cba8f318507a28c1c27cab
- Conjunto de datos MCD-rPPG: https://huggingface.co/datasets/kyegorov/mcd_rppg
