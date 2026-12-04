# 0yuv/eegnet-bci4-2a

## Resumen

eegnet-bci4-2a es una implementación en PyTorch del clasificador EEGNet (Lawhern et al., 2018) entrenada para decodificación de imaginación motora de cuatro clases sobre el conjunto de datos 2a de la BCI Competition IV. Lo desarrolla el usuario 0yuv y se publica como demostración de investigación, no como dispositivo médico ni herramienta diagnóstica. El modelo clasifica señales EEG de 22 canales en cuatro clases: mano izquierda, mano derecha, ambos pies y lengua, con un nivel de azar del 25 %.

La relevancia del artefacto no está en su tamaño (apenas 3.444 parámetros) sino en la reproducibilidad: el autor documenta resultados con semillas fijas, entorno fijado y reproducción en un solo comando, y compara contra una línea base clásica de CSP+LDA. Bajo validación cruzada dejando un sujeto fuera (LOSO), el modelo alcanza 0,466 ± 0,150 de precisión frente a 0,391 ± 0,103 del CSP+LDA, lo que supone una mejora notable en el escenario más difícil, el transfer entre sujetos.

Se trata de un modelo de señal, no de lenguaje: no genera texto, no tiene ventana de contexto en tokens ni capacidades conversacionales. Su interés para desarrolladores e investigadores está en el pipeline de preprocesado, el entrenamiento y la evaluación de decodificadores de imaginación motora en EEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EEGNet (Lawhern et al., 2018), implementación desde cero en PyTorch |
| Parametros totales | ~3.444 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de señal EEG; ventana de época de 4,0 s: cue + 2,0 s a cue + 6,0 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos PyTorch; la model card no especifica el formato de fichero) |

## Arquitectura y entrenamiento

EEGNet es una red convolucional compacta diseñada específicamente para EEG. Combina una convolución temporal seguida de una convolución espacial de profundidad (depthwise) que actúa como filtro espacial aprendido, análoga a los patrones de Common Spatial Patterns, y una convolución separable en profundidad para reducir parámetros. La implementación de este repositorio parte de cero en PyTorch y totaliza unos 3.444 parámetros, lo que la hace entrenable en CPU o en GPU de consumo en cuestión de minutos.

El preprocesado es parte central del pipeline: filtro paso banda de 4–40 Hz con Butterworth de fase cero, decimación a 125 Hz, normalización z-score por canal usando únicamente estadísticas del conjunto de entrenamiento y ventana de época desde cue + 2,0 s hasta cue + 6,0 s. Los datos provienen del conjunto 2a de la BCI Competition IV (distribución oficial TU Graz / BBCI), con nueve sujetos y 22 canales. La model card no detalla el número de épocas de entrenamiento para el protocolo intra-sujeto, pero indica un presupuesto reducido con parada temprana y 15 épocas para LOSO, lo que el propio autor señala como posible causa de infraentrenamiento.

## Capacidades

- Clasificación de imaginación motora en cuatro clases (mano izquierda, mano derecha, ambos pies, lengua) a partir de EEG de 22 canales.
- Decodificación intra-sujeto (sesión 1 a sesión 2) y evaluación cross-subject (leave-one-subject-out).
- Pipeline de preprocesado reproducible: filtrado, decimación, normalización por canal y segmentación por épocas.
- Entrenamiento y evaluación reproducibles con semillas fijas y entorno fijado (reproducción en un comando).
- Comparación integrada contra línea base CSP+LDA.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Investigación en interfaces cerebro-computadora: servir como línea base reproducible de EEGNet para comparar nuevas arquitecturas o preprocesados sobre el mismo conjunto 2a, gracias a las semillas fijas y al entorno fijado.
- Prototipado de decodificadores de imaginación motora: usar los pesos y el pipeline como punto de partida para experimentar con sujetos nuevos o variantes de preprocesado, dado el bajo coste computacional (3.444 parámetros).
- Docencia y formación: ilustrar el flujo completo de un experimento de BCI (filtrado, normalización, segmentación, entrenamiento, validación cruzada) con un modelo que se entrena en minutos en hardware de consumo.
- Evaluación de transferencia entre sujetos: emplear el resultado LOSO (0,466) como referencia para estudiar técnicas de adaptación de dominio en EEG, donde el autor documenta que la transferencia es difícil.
- Reproducción de resultados publicados: verificar los números de EEGNet frente a CSP+LDA en el conjunto 2a, con código de entrenamiento y resultados por sujeto publicados en GitHub.
- Análisis de sujetos problemáticos: los sujetos 2, 5 y 6 quedan cerca del azar en ambos métodos, lo que permite estudiar casos de baja decodificabilidad y estrategias de mitigación.
- Integración en pipelines de investigación de neurotecnología: como componente de clasificación dentro de un sistema mayor de adquisición y procesado de EEG en laboratorio.

## Benchmarks y rendimiento

Resultados publicados en la model card (nueve sujetos, 22 canales, cuatro clases, azar 25 %):

| Protocolo | CSP+LDA (línea base) | EEGNet (este modelo) |
|---|---|---|
| Intra-sujeto (sesión 1 → sesión 2) | 0,563 ± 0,134 | 0,586 ± 0,159 |
| Leave-one-subject-out | 0,391 ± 0,103 | 0,466 ± 0,150 |

El modelo supera a la línea base en ambos protocolos y con mayor margen en el escenario cross-subject. Los sujetos 2, 5 y 6 quedan cerca del azar en ambos métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 3.444 parámetros el modelo ocupa unos pocos kilobytes en memoria, muy por debajo de 1 GB.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, GTX 1060, RTX 3060, RTX 4090) es más que suficiente, e incluso CPU es viable.
- Cabe en cualquier GPU de consumo y en CPU.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de señal).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia por época es del orden de milisegundos en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| eegnet-bci4-2a | ~3.444 | Imaginación motora 4 clases, BCI IV 2a | Ventana de 4,0 s | Intra-sujeto 0,586; LOSO 0,466 | MIT | Hugging Face + GitHub |
| CSP+LDA (línea base clásica) | no aplica (método estadístico) | Imaginación motora 4 clases, BCI IV 2a | Ventana de 4,0 s | Intra-sujeto 0,563; LOSO 0,391 | no disponible | Implementación propia del autor |
| Otras implementaciones de EEGNet | ~2.500–5.000 (según variante) | Imaginación motora | Variable | no disponible en la información proporcionada | variable | Repositorios públicos |

No se dispone de datos de benchmarks de otras implementaciones de EEGNet en la información proporcionada para una comparación numérica rigurosa.

## Limitaciones y advertencias

- Un solo conjunto de datos y nueve sujetos; alta varianza por sujeto (desviación típica de 0,150–0,159).
- Presupuesto de entrenamiento reducido (parada temprana, 15 épocas para LOSO); el autor reconoce posible infraentrenamiento y que una ejecución más larga podría mejorar la precisión intra-sujeto.
- Los sujetos 2, 5 y 6 quedan cerca del azar; la transferencia cross-subject en EEG es deficiente en general.
- Solo investigación: no es un dispositivo médico ni una herramienta diagnóstica; no debe usarse en contextos clínicos.
- No se redistribuye el EEG crudo; solo se publican pesos y código, sujetos a los términos de la distribución oficial TU Graz / BBCI.
- Licencia MIT para el código y los pesos, lo que permite uso comercial del artefacto, pero el uso clínico queda explícitamente excluido por la naturaleza del modelo.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto; cualquier expectativa en ese sentido es un error de categoría.
- El formato exacto de los ficheros de pesos no se especifica en la model card; conviene inspeccionar el repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0yuv/eegnet-bci4-2a
- Código de entrenamiento y resultados por sujeto: https://github.com/0yuv/eeg-motor-imagery
- Paper de EEGNet: Lawhern et al., 2018 (referencia citada en la model card)
- Paper de Common Spatial Patterns: Ramoser et al., 2000 (referencia citada en la model card)
- Conjunto de datos: BCI Competition IV, dataset 2a, distribución oficial TU Graz / BBCI (no se redistribuye en el repositorio)
