# GlucoseDao/kron-ppg-age

## Resumen

kron-ppg-age es un modelo de regresión tabular entrenado por GlucoseDAO que estima la edad cronológica de una persona a partir de su onda de pulso (PPG, fotopletismografía) captada por un reloj o un dedo. Se distribuye como grafo ONNX de 24 MB con 5,85 millones de parámetros, un tamaño que permite ejecutarlo en un teléfono Android o un reloj Wear OS sin conexión a la nube. El modelo se integra en GlucoWatch, la aplicación de código abierto de GlucoseDAO.

La arquitectura se basa en un codificador causal KronLSTM que procesa la señal en parches de 0,2 s a 25 Hz y mantiene su estado recurrente entre fragmentos, de modo que puede emitir una estimación de edad en cualquier momento de la grabación. Sobre el estado oculto medio del codificador se aplica una cabeza MLP de regresión. El modelo se entrenó desde cero: primero con un objetivo auto-supervisado (predicción del siguiente segundo de señal y contraste entre ventanas de la misma persona) y después con la cabeza de edad sobre el codificador congelado.

Su relevancia radica en que demuestra que un reloj de envejecimiento vascular puede ejecutarse en el dispositivo con un coste computacional mínimo, aunque el propio autor advierte que estima edad cronológica y no constituye una medida de salud. El error medio absoluto por persona es de 6,38 años en el conjunto de test de VitalDB, con una correlación de 0,84.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador KronLSTM causal (stateful, streaming) + cabeza MLP de regresión |
| Parámetros totales | 5,85 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | streaming continuo; entrada en fragmentos de 5 s (125 muestras a 25 Hz), ventanas de entrenamiento de 30 s |
| Tipos de cuantización | no disponible (se distribuye grafo ONNX en precisión original) |
| Idiomas soportados | no disponible (modelo sobre señal fisiológica, no textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/stream.onnx`), PyTorch (`model.pt`), JSON de configuración (`config.json`, `onnx/stream.json`) |

## Arquitectura y entrenamiento

El codificador es un KronLSTM causal que lee la PPG en parches de 0,2 s muestreados a 25 Hz y transporta su memoria de un fragmento al siguiente, lo que permite inferencia en streaming con estado gestionado por el llamador. La cabeza de edad es un MLP pequeño que opera sobre la media acumulada de los estados ocultos, de forma que la estimación mejora a medida que se procesan más fragmentos. El grafo ONNX recibe `samples` con forma `(batch, 125)` y una máscara booleana `valid` de forma `(batch, 25)` que indica qué parches contienen señal real; el estado recurrente (`pool_sum`, `pool_count` y estados internos) se inicializa a cero y se realimenta con las salidas `*_next`. La paridad entre ONNX y PyTorch es de 8e-6 años de diferencia máxima.

El preentrenamiento consistió en 160.000 pasos auto-supervisados sobre ventanas de 30 s de VitalDB y GalaxyPPG (ambos CC BY 4.0), con un objetivo de predicción del siguiente segundo de señal más un contraste entre dos ventanas de la misma persona, usando 4.086 personas. Después se entrenó la cabeza de edad sobre el codificador congelado con 4.071 personas de VitalDB con edad conocida (media 57,5 años, desviación típica 14,8) y se seleccionó el mejor paso sobre 912 personas de validación. El preprocesado exigido es estricto: filtro paso banda de 0,5 a 8 Hz, remuestreo a 25 Hz y escalado robusto por ventana de 30 s (resta de la mediana y división por IQR/1,349).

## Capacidades

- Estimación de edad cronológica a partir de PPG en bruto, con salida actualizada en cualquier punto de la grabación.
- Inferencia en streaming con estado recurrente persistente entre fragmentos de 5 s.
- Ejecución en dispositivo (teléfono y Wear OS) gracias al grafo ONNX de 24 MB y 5,85 M de parámetros.
- Entrada diseñada para PPG de dedo o de muñeca, con calibración necesaria en el caso de muñeca.
- Cálculo de brecha de edad (age gap) mediante la corrección de sesgo `a + b * age` de `config.json` cuando se conoce la edad real.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un regresor tabular sobre series temporales fisiológicas.

## Casos de uso

- Seguimiento de envejecimiento vascular en investigación: el modelo permite obtener una estimación de edad a partir de registros PPG existentes (VitalDB, GalaxyPPG) sin infraestructura de GPU, facilitando estudios retrospectivos a gran escala.
- Aplicaciones de bienestar en Wear OS: GlucoWatch puede mostrar una estimación de edad basada en el pulso directamente en el reloj, sin enviar señal fisiológica a servidores externos.
- Procesado en el borde en dispositivos con recursos limitados: los 24 MB del grafo ONNX y los 5,85 M de parámetros permiten ejecución en CPU móvil con latencia baja por fragmento de 5 s.
- Monitorización continua durante procedimientos: al ser stateful y causal, puede alimentarse con PPG en tiempo real y emitir una estimación acumulada conforme avanza la grabación.
- Investigación sobre relojes de envejecimiento: sirve como línea base reproducible (receta y código en kron-fm) para comparar arquitecturas recurrentes frente a transformers en tareas de edad a partir de PPG.
- Prototipado de pipelines de preprocesado PPG: el modelo impone un preprocesado concreto (0,5-8 Hz, 25 Hz, escalado robusto) que puede reutilizarse como referencia en el desarrollo de otros modelos de señal.

## Benchmarks y rendimiento

Evaluación sobre personas de VitalDB retenidas por individuo: 897 pacientes quirúrgicos, PPG de dedo a 25 Hz, edades desde la infancia hasta 94 años. El modelo promedia sus ventanas de 30 s para dar una edad por persona.

| Modelo | MAE de test (años) | r |
|---|---|---|
| kron-ppg-age (semilla 0) | 6,38 | 0,84 |
| Misma receta, semillas 0-2 | 6,41 ± 0,03 | 0,84 |
| Predicción de la mediana de edad | 11,74 | no disponible |
| Misma arquitectura entrenada desde cero | 7,76 | no disponible |

## Requisitos de hardware

- VRAM estimada: mínima; el grafo ONNX ocupa 24 MB y el modelo tiene 5,85 M de parámetros, por lo que cabe en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no requiere GPU; está pensado para CPU de teléfono o reloj. Una GPU solo tendría sentido para procesar lotes grandes en investigación.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque es innecesaria para el caso de uso previsto.
- Opciones de despliegue: ONNX Runtime (ejemplo incluido en la model card), PyTorch con `kron_ppg.train.load_clock`, e integración en GlucoWatch para Android y Wear OS.
- Latencia y throughput: no disponibles de forma explícita; la arquitectura procesa fragmentos de 5 s (125 muestras) de forma causal y stateful, lo que permite inferencia incremental.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrada | MAE (años) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kron-ppg-age | 5,85 M | Streaming, fragmentos de 5 s | 6,38 | AGPL-3.0 | Hugging Face, ONNX |
| Misma arquitectura desde cero (referencia del autor) | no disponible | Ventanas de 30 s | 7,76 | no disponible | Solo como resultado en la model card |
| Predicción de la mediana de edad (línea base) | 0 | no aplica | 11,74 | no aplica | Línea base estadística |

No se dispone de información sobre otros modelos públicos comparables de estimación de edad a partir de PPG en la documentación proporcionada.

## Limitaciones y advertencias

- Estima edad cronológica, no es una medida de salud: la brecha entre edad predicha y real no separa personas con hipertensión, diabetes o ASA ≥ 3 de las que no (AUC 0,49-0,56, con intervalos de confianza del 95 % que incluyen 0,5 en todos los casos).
- Entrenado con PPG de dedo de pacientes quirúrgicos: en pacientes de UCI de BIDMC no supera a la predicción de la mediana de edad.
- En PPG de muñeca requiere calibración por dispositivo y por persona; sin ella se esperan desviaciones de varios años.
- El error reportado es por persona promediando muchas ventanas; una sola ventana de 30 s es mucho más ruidosa.
- El preprocesado es obligatorio y específico (paso banda 0,5-8 Hz, 25 Hz, escalado robusto por ventana); desviarse de él degrada la salida.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft del software, incluida la distribución del código fuente de las obras derivadas.
- Riesgo de alucinación no aplica en el sentido textual, pero la salida puede ser errónea o engañosa si la señal es de baja calidad o el dispositivo no está calibrado.
- No se han documentado sesgos demográficos específicos más allá de la composición del conjunto de entrenamiento (pacientes quirúrgicos de VitalDB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/kron-ppg-age
- Dataset de entrenamiento: https://huggingface.co/datasets/GlucoseDao/ppg-windows
- Repositorio de código y receta de entrenamiento: https://github.com/antonkulaga/kron-fm
- Aplicación GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Última release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Instrucciones de instalación en teléfono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Colección GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
