# braindecode/rgnn-replicated-faced

## Resumen

RGNN replicated on FACED (Chen2023Large) es un checkpoint de replicación supervisada del modelo RGNN (Regularized Graph Neural Network) del repositorio Braindecode, entrenado con el framework NeuralBench sobre el conjunto de datos de EEG FACED para la tarea de reconocimiento de emociones. Lo desarrolla la comunidad Braindecode, con el PR `braindecode/braindecode#1993` como referencia de implementación del modelo.

El modelo resuelve un problema muy concreto: proporcionar una línea base reproducible y verificable de RGNN sobre FACED bajo un protocolo estandarizado de preprocesado y división de datos, de modo que otros investigadores puedan comparar sus resultados con una referencia pública. Tiene apenas 39.577 parámetros totales, una ventana de entrada de 5,0 segundos a 120 Hz y entrena desde cero sin pesos preentrenados.

Su relevancia es metodológica más que de rendimiento: los resultados obtenidos son prácticamente de azar (exactitud de 0,1178 en el seed subido y 0,1096 ± 0,0090 en la media de 3 seeds, con AUROC de 0,5048). Sirve como advertencia de que el entrenamiento desde cero sobre EEG con divisiones cross-subject no produce por sí solo modelos útiles, y como punto de partida para experimentos reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RGNN (Regularized Graph Neural Network); detalles de capas no disponibles |
| Parametros totales | 39.577 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 5,0 s a 120 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (señal EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`best.ckpt`, 0,17 MB) |

## Arquitectura y entrenamiento

RGNN es una red neuronal regularizada basada en grafos, descrita en el artículo *EEG-Based Emotion Recognition Using Regularized Graph Neural Networks* (IEEE Transactions on Affective Computing, 13(3), 1290-1301, 2022). El checkpoint replica esa arquitectura con 39.577 parámetros totales e inicialización aleatoria, sin cargar pesos preentrenados de ningún modelo previo.

El entrenamiento se realizó con NeuralBench sobre FACED (Chen2023Large) para la tarea `emotion`, usando la división predefinida train/val/test del estudio, con señal remuestreada a 120 Hz, inicio en 0,0 s y ventanas de 5,0 s. Se optimizó durante un máximo de 50 épocas con parada temprana de paciencia 10 sobre `val/bal_acc`, y se subió el mejor checkpoint de una ejecución de 3 seeds (33, 34, 35) dentro del experimento `wave2b-fix2/rgnn_faced`, correspondiente al seed 33. El autor no documenta detalles de composición del dataset, número de tokens ni técnicas de alineación por preferencias, porque no aplican a este dominio.

## Capacidades

- Clasificación de emociones a partir de señales EEG segmentadas en ventanas de 5,0 s a 120 Hz.
- Extracción de representaciones sobre grafos de canales EEG mediante regularización de grafo.
- Inferencia de baja huella: 39.577 parámetros y checkpoint de 0,17 MB, apto para entornos muy limitados.
- Reproducibilidad: configuración completa incluida (`config.yaml`) y commits exactos de `neuralbench`/`neuraltrain` (`a70d83f546228b706e474f8d3342e82c2894f63e`) y `braindecode` (`7b062b84f0b71730967f36e7dde620da3a297d75`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe: es un clasificador de señal especializado.
- No se documenta modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Reproducción de la línea base de RGNN sobre FACED: utilidad directa para validar que el pipeline de NeuralBench ejecuta correctamente antes de probar arquitecturas mayores, gracias al checkpoint y la configuración pública.
- Comparación experimental en investigación de BCI: permite contrastar nuevas arquitecturas frente a una referencia estandarizada bajo el mismo preprocesado y las mismas divisiones.
- Análisis de sensibilidad al seed: la ejecución de 3 seeds documentada (33, 34, 35) sirve para estudiar la varianza del entrenamiento con inicialización aleatoria en EEG.
- Docencia y formación en aprendizaje profundo aplicado a EEG: el tamaño reducido (39.577 parámetros) hace que el entrenamiento sea viable en hardware modesto para demostraciones prácticas.
- Auditoría de pipelines de evaluación: los resultados cercanos al azar permiten ilustrar el impacto de las divisiones cross-subject frente a los esquemas within-subject del artículo original.
- Integración en suites de regresión de Braindecode: el checkpoint actúa como test de humo para detectar cambios que alteren métricas o la serialización de checkpoints de PyTorch Lightning.

## Benchmarks y rendimiento

| Metrica | Seed subido (33) | Media 3 seeds ± std |
|---|---:|---:|
| test/acc | 0,1178 | 0,1096 ± 0,0090 |
| test/bal_acc | 0,1178 | 0,1096 ± 0,0090 |
| test/f1_score_macro | 0,1045 | 0,1041 ± 0,0051 |
| test/f1_score_micro | 0,1178 | 0,1096 ± 0,0090 |
| test/auroc | 0,5048 | 0,5038 ± 0,0018 |
| test/auprc | 0,1166 | 0,1156 ± 0,0025 |
| test/loss | 2,2062 | 2,2301 ± 0,0404 |
| val/bal_acc | 0,1399 | 0,1384 ± 0,0119 |

Los valores del artículo original para SEED y SEED-IV se listan en la model card sin cifras asociadas, por lo que no se pueden reproducir aquí. El autor advierte de que NeuralBench evalúa con preprocesado estandarizado y divisiones cross-subject o predefinidas por el estudio, por lo que las cifras no son comparables con configuraciones within-subject o dependientes del sujeto del artículo.

## Requisitos de hardware

- El checkpoint ocupa 0,17 MB y el modelo tiene 39.577 parámetros: la inferencia cabe en CPU sin dificultad y cabe en cualquier GPU consumer, incluidas RTX 3060, RTX 4070 o GTX 1650.
- VRAM estimada para inferencia: por debajo de 1 GB con cualquier precisión; el factor limitante es el tamaño del lote de ventanas EEG, no el modelo.
- Entrenamiento desde cero completamente viable en GPU consumer (memoria muy inferior a 8 GB para lotes habituales) o incluso en CPU con paciencia.
- Despliegue: el artefacto es un checkpoint de PyTorch Lightning, por lo que la carga natural es un script de PyTorch/Braindecode. No se documenta soporte empaquetado en vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada / contexto | Rendimiento en FACED | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| RGNN replicated (este) | 39.577 | Ventana 5,0 s a 120 Hz | test/acc 0,1178 (seed 33); 0,1096 ± 0,0090 (3 seeds) | MIT | Hugging Face, 0 descargas, 0 likes |
| RGNN original (paper, Chen et al.) | no disponible | 5 bandas DE, ventanas de 1 s (SEED) y 4 s (SEED-IV) | Cifras del paper no incluidas en la model card | No disponible | Implementación en Braindecode, sin pesos publicados en esta ficha |
| Otros modelos de NeuralBench sobre EEG | no disponible | no disponible | no disponible | no disponible | Repositorio `braindecode` |

No se dispone de comparativas numéricas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento prácticamente de azar: AUROC de 0,5048 y exactitud balanceada de 0,1178, coherente con un clasificador que no aprende señal útil bajo el protocolo NeuralBench.
- Entrenado desde cero y sin pesos preentrenados: el propio autor advierte de que los modelos entrenados así, sin pesos liberados, suelen rendir cerca del azar.
- Resultados dependientes del seed y de la división: la desviación estándar de 0,0090 en exactitud y el rango de seeds 33-35 indican alta variabilidad.
- No comparable con los números del artículo original: el protocolo NeuralBench usa preprocesado estandarizado y divisiones cross-subject, mientras que el paper emplea configuraciones within-subject o subject-dependent.
- Sesgos: no disponibles. No hay documentación sobre sesgos por sujeto, género, edad o dispositivo de adquisición.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de sobreinterpretar las predicciones del clasificador como emociones reales.
- Idiomas: no aplica; el modelo opera sobre señal EEG, no sobre texto.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el rendimiento del checkpoint lo hace no apto para producción clínica o de detección de emociones real.
- Repo de 0,0 GB y 0 descargas: disponibilidad frágil y sin evidencia de uso ampliado en la comunidad.
- El contenido de la model card omite la arquitectura detallada, el número de canales y la composición del dataset, lo que limita la reproducción independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/rgnn-replicated-faced
- Pull request de RGNN en Braindecode: https://github.com/braindecode/braindecode/pull/1993
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Repositorio NeuralBench: no disponible (no se proporciona URL; el autor cita commit `a70d83f546228b706e474f8d3342e82c2894f63e`)
- Artículo RGNN (original): https://doi.org/10.1109/TAFFC.2020.2994159
- Dataset FACED (Chen2023Large): no se proporciona URL en la información disponible.
