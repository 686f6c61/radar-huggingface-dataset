# GlucoseDao/kron-ppg-age

## Resumen

`GlucoseDao/kron-ppg-age` es un modelo experimental de estimación de edad cronológica a partir de la forma de la onda de pulso (PPG, fotopletismografía), desarrollado por GlucoseDAO. Se enmarca en la colección GlucoSuite, orientada a modelos que se ejecutan en el propio dispositivo (teléfono o reloj inteligente). No es un modelo de lenguaje: es un regresor tabular/secuencial con 5,85 millones de parámetros y un grafo ONNX de 24 MB, diseñado para inferencia en streaming sobre señales de 25 Hz.

La arquitectura se basa en un codificador causal **KronLSTM** que procesa la señal en parches de 0,2 s y mantiene su estado recurrente entre fragmentos, de modo que el dispositivo puede emitir una estimación de edad en cualquier momento de una grabación. El modelo se entrenó desde cero en dos fases: preentrenamiento autosupervisado sobre ventanas de 30 s de VitalDB y GalaxyPPG, y posteriormente una cabeza de regresión de edad sobre el codificador congelado.

Su relevancia radica en que demuestra un pipeline completo de "reloj de envejecimiento" vascular ejecutable en wearable con licencia AGPL-3.0, pero el propio autor advierte que la precisión es limitada (MAE de 6,38 años en pacientes quirúrgicos con PPG de dedo) y que no constituye una medida de salud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KronLSTM causal (codificador recurrente en streaming) + cabeza MLP de regresión |
| Parametros totales | 5,85 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrenamiento de 30 s a 25 Hz (750 muestras), inferencia en fragmentos de 5 s (125 muestras) |
| Tipos de cuantizacion | no disponible (se distribuye grafo ONNX de 24 MB y pesos PyTorch) |
| Idiomas soportados | no aplica (modelo de señal, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/stream.onnx`, `onnx/stream.json`) y PyTorch (`model.pt`, `config.json`) |

## Arquitectura y entrenamiento

El modelo emplea un codificador **KronLSTM** causal que lee la señal PPG en parches de 0,2 s a 25 Hz y propaga su memoria recurrente de un fragmento al siguiente. Una cabeza de edad (MLP) opera sobre la media acumulada de los estados ocultos, lo que permite emitir una estimación parcial en cualquier punto de la grabación. La salida `age` corresponde a la estimación sobre todo lo leído hasta el momento, con el estado recurrente gestionado por el llamador (`pool_sum`, `pool_count` y estados `*_next` realimentados en cada llamada).

El entrenamiento consta de dos etapas. Primero, 160.000 pasos de preentrenamiento autosupervisado sobre ventanas de 30 s de VitalDB y GalaxyPPG (4.086 personas), con dos objetivos: predecir el siguiente segundo de señal y una pérdida de contraste entre dos ventanas de la misma persona. Después, se entrena la cabeza de edad (MLP) sobre el estado oculto medio del codificador congelado, usando 4.071 personas de VitalDB con edad conocida (media 57,5 años, desviación estándar 14,8); el mejor paso se selecciona sobre 912 personas de validación. El preprocesado obligatorio es: filtro paso banda 0,5–8 Hz, remuestreo a 25 Hz y escalado robusto por ventana de 30 s (restar mediana, dividir por IQR/1,349).

## Capacidades

- Regresión de edad cronológica a partir de PPG en bruto, en modo streaming con estado recurrente entre fragmentos.
- Procesamiento de señal en tiempo real: entrada de 5 s (125 muestras) por llamada, con máscara booleana `valid` de 25 parches para indicar señal real.
- Inferencia en dispositivo (on-device) mediante ONNX Runtime, con paridad verificada frente a PyTorch (diferencia máxima de 8e-6 años).
- Emisión de estimación acumulada en cualquier instante de la grabación gracias a la media móvil de estados ocultos.
- Corrección de sesgo opcional (`a + b * age` en `config.json`) para calcular la brecha de edad cuando se conoce la edad real; no se aplica a la salida `age`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo de señal especializado.

## Casos de uso

- Seguimiento de edad vascular en relojes Wear OS: el modelo puede ejecutarse en el propio dispositivo con el grafo ONNX de 24 MB, emitiendo una estimación acumulada mientras el usuario lleva el reloj, siempre que se use PPG de muñeca (para Galaxy Watch el autor recomienda `kron-ppg-wrist-age`).
- Investigación en envejecimiento cardiovascular: como línea base reproducible para estudiar la relación entre morfología de la onda de pulso y edad cronológica, con receta de entrenamiento y datos públicos disponibles.
- Integración en la app GlucoWatch: el modelo forma parte de la colección GlucoSuite y está pensado para el flujo "Any model → Add a model → On this phone"; requiere una entrada PPG que conserve estado entre ventanas (véase `anymodel.draft.json`).
- Prototipado de pipelines de preprocesado de PPG: sirve como referencia para validar cadenas de filtrado 0,5–8 Hz, remuestreo a 25 Hz y escalado robusto por ventana antes de entrenar modelos propios.
- Evaluación de despliegue ONNX en móvil: el par `onnx/stream.onnx` + `onnx/stream.json` permite medir latencia y consumo en Android/Wear OS con ONNX Runtime antes de invertir en modelos mayores.
- Docencia y reproducción científica: el código y la receta completos en `kron-fm` permiten reproducir el entrenamiento autosupervisado y la cabeza de regresión con datos públicos de VitalDB y GalaxyPPG.

## Benchmarks y rendimiento

Evaluación sobre personas de VitalDB retenidas por individuo: 897 pacientes quirúrgicos, PPG de dedo a 25 Hz, edades desde la infancia hasta 94 años. La predicción por persona promedia sus ventanas de 30 s.

| Modelo / referencia | MAE de test (años) | r |
|---|---|---|
| Este modelo (semilla 0) | 6,38 | 0,84 |
| Misma receta, semillas 0–2 | 6,41 ± 0,03 | 0,84 |
| Predicción de la edad mediana | 11,74 | – |
| Misma arquitectura entrenada desde cero | 7,76 | – |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el grafo ONNX ocupa 24 MB y el modelo tiene 5,85 M de parámetros, por lo que la huella de memoria es del orden de decenas de MB en float32.
- GPU recomendadas: no aplica; está diseñado para CPU móvil (teléfono Android y reloj Wear OS) mediante ONNX Runtime.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) con enorme margen, aunque no es su objetivo.
- Opciones de despliegue: ONNX Runtime (principal), PyTorch para carga de pesos con `kron_ppg.train.load_clock`; no se mencionan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el modelo procesa fragmentos de 5 s (125 muestras a 25 Hz) por llamada, con paridad PyTorch verificada (diferencia máxima de 8e-6 años).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (relojes de envejecimiento basados en PPG). Como referencias internas del propio autor, la model card cita `kron-ppg-wrist-age` (variante para PPG de muñeca en Galaxy Watch) y la misma arquitectura entrenada desde cero (MAE 7,76 frente a 6,38), pero no se ofrecen especificaciones completas de esos modelos.

## Limitaciones y advertencias

- Estima edad cronológica, no es una medida de salud: la brecha entre edad predicha y real no separa personas con hipertensión, diabetes o ASA ≥ 3 de las que no (AUC 0,49–0,56, con todos los intervalos de confianza al 95 % conteniendo 0,5), incluso en un reloj entrenado solo con personas sanas.
- Entrenado con PPG de dedo de pacientes quirúrgicos: en pacientes de UCI de BIDMC no supera a la predicción de la edad mediana.
- En PPG de muñeca requiere calibración por dispositivo y por persona; sin ella se esperan desviaciones de varios años.
- El error es por persona promediando muchas ventanas; una sola ventana de 30 s es mucho más ruidosa.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; revisar compatibilidad antes de uso comercial propietario.
- El modelo es experimental y, según la propia model card, aún no es ejecutable en la app GlucoWatch porque necesita una entrada PPG que conserve estado entre ventanas.
- No hay datos de sesgo demográfico más allá de la composición del conjunto de entrenamiento (pacientes quirúrgicos de VitalDB, edades de la infancia a 94 años).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/kron-ppg-age
- Dataset: https://huggingface.co/datasets/GlucoseDao/ppg-windows
- Código y receta de entrenamiento (kron-fm): https://github.com/antonkulaga/kron-fm
- App GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Última release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Instrucciones de instalación en teléfono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Colección GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
