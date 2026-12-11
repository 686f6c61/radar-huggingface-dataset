# KirkHaskell/magnetic-skin-calibration

## Resumen

Magnetic skin calibration es un conjunto de pesos entrenados para el trabajo "Calibrate, Don't Fabricate: Few-Shot Calibration of Cheap Hand-Built Magnetic Tactile Skins with a Physics Simulator of Manufacturing Variation" (Kirk Haskell, 2026). No es un modelo de lenguaje, sino una red neuronal de calibración basada en atención, de aproximadamente 459.000 parámetros, que resuelve un problema concreto de robótica táctil: estimar la posición de contacto (x, y) y la fuerza ejercida sobre una piel magnética táctil de fabricación casera a partir de las lecturas de cinco magnetómetros.

El modelo recibe el campo magnético en reposo de una piel física nueva y un pequeño conjunto de pulsaciones etiquetadas (típicamente cinco), y aprende a corregir la variabilidad de fabricación entre copias. La innovación central es el uso de un simulador físico de variación de fabricación durante el entrenamiento, que permite generalizar a copias físicas no vistas. Con solo cinco pulsaciones de calibración, el mejor modelo alcanza 0,58 mm de error RMS de localización y el 93% de las pulsaciones dentro de 1 mm en copias físicas no vistas.

El repositorio tiene un tamaño de 0,1 GB y contiene múltiples variantes de pesos: el modelo principal (`night/headlong_*`), el modelo base y varias ablaciones (`bench/abl_*`), además de un estudio de escalado. Está pensado para investigadores y desarrolladores de robótica que trabajen con sensores táctiles de bajo coste y necesiten un método de calibración rápida sin instrumentación de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de calibración basada en atención (attention-based calibration network) |
| Parametros totales | ~459.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 5 magnetómetros + pulsaciones de calibración) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es una red de calibración basada en atención de unos 459.000 parámetros. Toma como entrada el campo magnético en reposo de una piel física nueva junto con un conjunto reducido de pulsaciones etiquetadas, y predice la localización del contacto (x, y) y la fuerza a partir de las cinco señales de magnetómetros. La card menciona variantes con encoder de mean-pool y ablaciones que eliminan el simulador, los pole flips o el campo en reposo, lo que indica que el diseño incorpora mecanismos específicos para modelar la variación de fabricación.

El entrenamiento combina pieles reales con un simulador físico de variación de fabricación. El modelo principal (`night/headlong_*`) se entrena con pieles reales, otras copias cuidadosas y el simulador, con tres repeticiones de entrenamiento (una copia retenida por nombre de fichero). Existen además un modelo base (pieles reales I, J, I75a, I75b más simulador), ablaciones sin simulador, sin pole flips, sin campo en reposo y con encoder de mean-pool, y un estudio de escalado sobre el número de pieles reales con y sin simulador. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset más allá de las pulsaciones etiquetadas.

## Capacidades

- Estimación de localización de contacto (x, y) sobre piel táctil magnética a partir de cinco magnetómetros.
- Estimación de fuerza de contacto.
- Calibración few-shot: generaliza a copias físicas nuevas con solo cinco pulsaciones etiquetadas.
- Aprovechamiento del campo magnético en reposo de la piel para corregir la variabilidad de fabricación.
- Variantes ablacionadas para estudiar la contribución del simulador, los pole flips, el campo en reposo y el tipo de encoder.
- Estudio de escalado con distinto número de pieles reales de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de regresión específico de robótica táctil.

## Casos de uso

- Calibración rápida de pieles táctiles caseras: un laboratorio con pieles magnéticas de bajo coste puede calibrar cada unidad nueva con cinco pulsaciones etiquetadas en lugar de instrumentación de precisión, usando `demo/live_skin.py` sobre los pesos del repositorio.
- Prototipado de manos robóticas con sensores magnéticos: el modelo predice posición y fuerza de contacto para integrarse en bucles de control táctil en robots manipuladores.
- Investigación en sensado táctil de bajo coste: las ablaciones (`bench/abl_*`) permiten estudiar el impacto del simulador de fabricación, los pole flips y el campo en reposo en el error de calibración.
- Reproducción de resultados del paper: los ficheros `night/headlong_*` y `bench/abl_full_*` permiten replicar las cifras reportadas (0,58 mm RMS, 93% dentro de 1 mm) sobre copias físicas no vistas.
- Estudio de escalado de datos reales: los ficheros `bench/scale_n*_*` permiten analizar cómo varía el rendimiento con el número de pieles reales de entrenamiento, con y sin simulador.
- Despliegue en sistemas embebidos o de laboratorio: con ~459.000 parámetros y pesos PyTorch, el modelo es ligero y puede ejecutarse en CPU o GPU modesta dentro de un pipeline de adquisición de sensores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error RMS de localización (copias físicas no vistas, 5 pulsaciones) | 0,58 mm |
| Pulsaciones dentro de 1 mm (copias físicas no vistas, 5 pulsaciones) | 93% |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) porque no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~459.000 parámetros y pesos PyTorch, el modelo ocupa del orden de unos pocos MB en memoria, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la CPU es viable para inferencia en tiempo real de sensado.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante `load_model()` en `ml/overnight.py` y `demo/live_skin.py` del repositorio de GitHub; no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de calibración de pieles táctiles magnéticas ni resultados frente a alternativas.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo predice localización y fuerza en pieles táctiles magnéticas con cinco magnetómetros; no es un modelo de propósito general.
- Depende de la configuración física: los pesos están entrenados para el hardware y la geometría de las pieles descritas en el paper; su uso con otro número de magnetómetros o disposición puede degradar el rendimiento.
- Requiere pulsaciones etiquetadas: la calibración few-shot necesita un conjunto mínimo de pulsaciones con posición y fuerza conocidas.
- Riesgo de generalización limitada: aunque el simulador mejora la transferencia a copias no vistas, no se documentan garantías fuera de la distribución de fabricación estudiada.
- Licencia CC BY 4.0: permite uso comercial con atribución; no se indican restricciones adicionales, pero conviene revisar los términos exactos de la licencia.
- Sin datos de sesgos, alucinación o idioma: no aplican en el sentido habitual, pero no se documentan análisis de robustez ante ruido de sensores, temperatura o envejecimiento del material.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/KirkHaskell/magnetic-skin-calibration
- Dataset: https://huggingface.co/datasets/KirkHaskell/magnetic-skin-presses
- Código y paper: https://github.com/KirkEHaskell/magnetic-skin-calibration
