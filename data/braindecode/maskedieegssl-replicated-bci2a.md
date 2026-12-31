# braindecode/maskedieegssl-replicated-bci2a

## Resumen
MaskediEEGSSL replicated on BCI Competition IV-2a es un checkpoint de replicación supervisada del modelo MaskediEEGSSL, desarrollado en el ecosistema Braindecode (referencia `braindecode/braindecode#2151`) y entrenado con el framework NeuralBench sobre el dataset BCI Competition IV-2a (Tangermann2012Review) para la tarea de motor imagery. El modelo pertenece a la categoría de modelos de decodificación de señales EEG, no a la de modelos de lenguaje: no procesa texto ni imágenes, sino ventanas temporales de EEG multicanal.

Se trata de un modelo pequeño, con 860.612 parámetros totales, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados), con una ventana de entrada de 3,0 s a 100 Hz y un protocolo de validación cruzada entre sujetos. Su relevancia radica en que documenta de forma reproducible un resultado de referencia en NeuralBench: sirve como línea base honesta y auditable para comparar futuros modelos de EEG, incluyendo el aviso explícito de que los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar en este protocolo.

El checkpoint subido corresponde a la semilla 33, la mejor de una ejecución con tres semillas (33, 34 y 35). La licencia es MIT y el repositorio ocupa 0,0 GB según la información disponible, con un único checkpoint de 3,46 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaskediEEGSSL (red neuronal para EEG; detalles internos no disponibles) |
| Parametros totales | 860.612 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 3,0 s a 100 Hz; inicio en 2,5 s) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 3,46 MB) más `config.yaml` |

## Arquitectura y entrenamiento
El modelo sigue la implementación MaskediEEGSSL del PR `braindecode/braindecode#2151`, aunque esta ficha corresponde a una replicación supervisada, no a un preentrenamiento auto-supervisado: el checkpoint se inicializa de forma aleatoria y no carga pesos preentrenados de ninguna fuente. El artículo de referencia es "Masked Self-Supervised Representation Learning for Label-Efficient Speech Decoding from Intracranial EEG" (repositorio de GitHub de 2026, no publicado), orientado a iEEG, mientras que esta replicación se evalúa sobre EEG de superficie de imaginación motora (BCI IV-2a).

El entrenamiento se realizó con NeuralBench y la librería `exca`, con un máximo de 40 épocas y parada temprana con paciencia de 10 sobre `val/bal_acc`. El split es entre sujetos (`SklearnSplit` por `subject`, con val=0,2 y test=0,2), con muestreo a `sfreq=100.0 Hz`, `start=2.5 s` y `duration=3.0 s`. La semilla subida es la 33, seleccionada como mejor checkpoint de la ejecución de tres semillas (33, 34, 35) en `wave2b/maskedieegssl_bci2a`. El código se apoya en los commits `a70d83f546228b706e474f8d3342e82c2894f63e` (neuralbench/neuraltrain) y `7b062b84f0b71730967f36e7dde620da3a297d75` (braindecode).

## Capacidades
- Clasificación de imaginación motora a partir de ventanas de EEG multicanal de 3,0 s muestreadas a 100 Hz.
- Evaluación estandarizada en NeuralBench bajo preprocesado común y splits entre sujetos.
- Métricas de clasificación multiclase: exactitud, exactitud balanceada, F1 macro y micro, AUROC, AUPRC y pérdida.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.
- Reproducibilidad completa: configuración `config.yaml`, semilla y hashes de checkpoint documentados.

## Casos de uso
- Línea base reproducible en investigación de BCI: sirve para fijar el punto de partida de referencia (exactitud de 0,3270 ± 0,0259 en tres semillas) frente al que medir mejoras de arquitecturas o preentrenamientos en BCI IV-2a bajo el protocolo NeuralBench.
- Validación de pipelines de evaluación entre sujetos: útil para comprobar que un flujo NeuralBench, un split `SklearnSplit` por sujeto y las métricas de salida funcionan de extremo a extremo antes de lanzar experimentos costosos.
- Depuración de preprocesado de EEG: al ser un modelo pequeño y entrenado desde cero, permite aislar errores en el recorte de ventanas (inicio 2,5 s, duración 3,0 s) y en el remuestreo a 100 Hz sin la variabilidad que introduciría un modelo grande.
- Estudio de la brecha entre entrenamiento desde cero y preentrenamiento: cuantifica cuánto rinde un modelo sin pesos preentrenados en un protocolo entre sujetos, como evidencia para justificar o descartar el uso de modelos fundacionales de EEG.
- Prototipado académico de interfaces cerebro-computador: base mínima para experimentar con clasificación de imaginación motora en entornos de laboratorio con datos BCI IV-2a.
- Auditoría de reproducibilidad en publicaciones: el repositorio incluye commits, semilla, hash SHA256 y configuración completa, lo que facilita replicar la cifra reportada en una revisión por pares o en un informe técnico.

## Benchmarks y rendimiento

Métricas obtenidas en NeuralBench para la semilla subida (33) y la media de tres semillas:

| Metrica | Semilla 33 | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,3568 | 0,3270 ± 0,0259 |
| `test/bal_acc` | 0,3568 | 0,3270 ± 0,0259 |
| `test/f1_score_macro` | 0,3563 | 0,3029 ± 0,0466 |
| `test/f1_score_micro` | 0,3568 | 0,3270 ± 0,0259 |
| `test/auroc` | 0,6635 | 0,6590 ± 0,0144 |
| `test/auprc` | 0,3887 | 0,3844 ± 0,0122 |
| `test/loss` | 1,3593 | 1,3711 ± 0,0481 |
| `val/bal_acc` | 0,5009 | 0,4821 ± 0,0235 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 3,46 MB y el modelo tiene 860.612 parámetros, por lo que cabe en cualquier GPU y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia y entrenamiento de este tamaño.
- Cabe en GPU consumer: sí, en cualquier modelo actual y en la mayoría de equipos sin GPU.
- Opciones de despliegue: PyTorch Lightning con `exca` y NeuralBench; no se documentan exportaciones a GGUF, ONNX ni soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de resultados comparativos con otros modelos en la información proporcionada. La model card advierte de que los resultados no son directamente comparables con configuraciones dentro del sujeto o dependientes del sujeto de los artículos originales, y que los modelos fundacionales entrenados desde cero sin pesos liberados suelen quedar cerca del azar en este protocolo.

## Limitaciones y advertencias
- Rendimiento cercano al azar: en un problema de cuatro clases (BCI IV-2a), la exactitud balanceada media es 0,3270 ± 0,0259, solo ligeramente por encima del 0,25 esperado por azar; el AUROC de 0,6590 indica una señal débil pero no nula.
- Entrenado desde cero sin pesos preentrenados: no debe interpretarse como una réplica del rendimiento del modelo MaskediEEGSSL original preentrenado.
- Protocolo entre sujetos: los resultados no son comparables con configuraciones dentro del sujeto o dependientes del sujeto, que son las habituales en la literatura de BCI.
- Modelo de una sola tarea: solo clasificación de imaginación motora en BCI IV-2a; no generaliza a otras tareas de EEG sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts de texto, ni tool calling, ni razonamiento multimodal; no debe evaluarse con benchmarks de NLP.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo pequeño entrenado con una única semilla subida, existe varianza entre semillas (desviación de 0,0259 en `test/bal_acc` y 0,0466 en F1 macro).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de sobreinterpretar predicciones de clase con baja fiabilidad (AUPRC de 0,3887).
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa del checkpoint a fecha de actualización.
- Tamaño del repositorio de 0,0 GB: el único artefacto pesado es `best.ckpt` (3,46 MB); no incluye datos de entrenamiento, por lo que la reproducción completa requiere descargar BCI Competition IV-2a por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/braindecode/maskedieegssl-replicated-bci2a
- Paper de referencia: https://github.com/malradhi/Masked-iEEG-SSL
- Implementación en Braindecode (PR): https://github.com/braindecode/braindecode/pull/2151
- Repositorio de Braindecode: https://github.com/braindecode/braindecode
- Ejecución de tres semillas: `wave2b/maskedieegssl_bci2a` (referencia citada en la model card, sin URL directa disponible)
