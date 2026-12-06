# HatemSaadallah/lpl-vgg11-cifar10

## Resumen

Este repositorio contiene los pesos finales de una red VGG-11 entrenada sobre CIFAR-10 mediante *Local Predictive Learning* (LPL), una regla de aprendizaje local que combina plasticidad hebbiana y predictiva. Es la reproducción del trabajo de Halvagal y Zenke publicado en *Nature Neuroscience* en 2023, realizada por Hatem Saadallah y Nour Jennane en el marco de un curso de Neurociencia Computacional de la Universidad Bocconi. No es un modelo de lenguaje ni un modelo generativo: es un artefacto de investigación en aprendizaje autosupervisado con reglas locales, orientado a reproducibilidad científica.

El interés del artefacto es metodológico. Demuestra que es posible entrenar una red convolucional profunda sin retropropagación entre bloques, usando únicamente señales locales por capa, y alcanzar un 59,7 % de precisión en CIFAR-10 con una readout lineal sobre las representaciones de la última capa. La red tiene ocho bloques convolucionales (de 64 a 512 canales, sin batch norm) y se entrenó durante 800 épocas con la pérdida propia de cada bloque calculada sobre su salida tras *global average pooling*.

El modelo se publica con pesos en formato PyTorch (`state_dict`) para cuatro semillas, junto con variantes ablacionadas que aíslan cada componente de la regla de aprendizaje. Es relevante ahora como referencia reproducible para quienes investigan alternativas a la retropropagación, aprendizaje biológicamente plausible y reglas locales en visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG-11 modificada: 8 bloques convolucionales (64→512 canales), sin batch norm, con global average pooling por bloque |
| Parametros totales | no disponible (no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 32×32×3) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin versiones cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`), un fichero por condición y semilla |
| Dataset de entrenamiento | CIFAR-10 (50.000 imágenes de entrenamiento, 10 clases) |
| Épocas de entrenamiento | 800 |
| Semillas publicadas | 0, 1, 2, 3 |
| Tamaño del repositorio | 1,0 GB |
| Hardware de entrenamiento | NVIDIA H200 (semillas 0–2) y A100 MIG (semilla 3) |

## Arquitectura y entrenamiento

La arquitectura es una VGG-11 adaptada a CIFAR-10: ocho bloques convolucionales con canales que van de 64 a 512, sin normalización por lotes, y una operación de *global average pooling* al final de cada bloque que produce la representación sobre la que se calcula la pérdida local. Cada bloque se entrena de forma independiente, sin gradiente que fluya entre bloques (aprendizaje capa-local). La pérdida de cada bloque combina tres términos: un término predictivo, un término hebbiano formulado como log-verosimilitud negativa de la varianza y un término de decorrelación.

El entrenamiento se realizó durante 800 épocas sobre CIFAR-10. La evaluación sigue el protocolo del artículo original: se ajusta una regresión logística (Adam con tasa 1e-3, 20 épocas, batch de 512) sobre las representaciones de la última capa extraídas del split de validación de 10.000 imágenes del conjunto de entrenamiento, y se puntúa sobre las 10.000 imágenes de test. Las entradas usan la normalización de CIFAR-10 de `pl_bolts`. El repositorio incluye además condiciones ablacionadas que permiten aislar la contribución de cada término de la pérdida.

## Capacidades

- Extracción de representaciones visuales invariantes de objetos a partir de imágenes de 32×32 píxeles (CIFAR-10).
- Clasificación de imágenes en 10 clases mediante una readout lineal ajustada sobre las representaciones de la última capa.
- Aprendizaje autosupervisado sin retropropagación entre bloques, útil como banco de pruebas para reglas de aprendizaje locales.
- Reproducción controlada de un resultado publicado, con cuatro semillas y seis condiciones ablacionadas.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incorpora modo de razonamiento explícito, visión general, audio ni ninguna capacidad multimodal más allá de la clasificación de imágenes.

## Casos de uso

- Reproducción y verificación científica: cargar los `state_dict` de cada semilla y replicar la tabla de precisión del artículo de Halvagal y Zenke para validar la implementación de LPL en un entorno independiente.
- Investigación en reglas de aprendizaje locales: usar las condiciones `pred_off`, `hebb_off`, `decorr_off` y `lpl_shuffled` como líneas base para comparar nuevas reglas biológicamente plausibles frente a las ablaciones del método original.
- Estudio de plausibilidad biológica: analizar las representaciones de cada bloque para comprobar si emergen invariancias similares a las de una red entrenada con retropropagación, sin necesidad de reentrenar.
- Docencia en neurociencia computacional: emplear el par de repositorios (pesos y dataset de ejecuciones) como material práctico para ilustrar aprendizaje hebbiano, plasticidad predictiva y decorrelación en redes profundas.
- Benchmark de eficiencia de entrenamiento: comparar el coste computacional de LPL (sin gradiente entre bloques, potencialmente paralelizable por capa) frente al entrenamiento supervisado capa-local, que actúa como techo de 82,0 % de precisión.
- Análisis de estabilidad entre semillas: estudiar la varianza entre las cuatro semillas publicadas (desviación típica de 0,6 puntos en la condición `lpl`) para evaluar la robustez del método ante inicializaciones distintas.

## Benchmarks y rendimiento

Resultados de la readout logística sobre el split de test de CIFAR-10 (media ± error típico, n = 4 semillas), comparados con los valores del artículo original:

| Condición | Descripción | Reproducción (n = 4) | Artículo |
|---|---|---|---|
| `lpl` | LPL completo: predictivo + hebbiano + decorrelación | 59,7 ± 0,6 % | 59,4 ± 0,4 % |
| `pred_off` | Sin término predictivo | 20,8 ± 0,2 % | ≈ 21 % |
| `hebb_off` | Sin término hebbiano (colapsa) | 10,0 % | ≈ 10 % |
| `decorr_off` | Sin decorrelación (unidimensional) | 19,8 ± 0,4 % | ≈ 21 % |
| `lpl_shuffled` | LPL sobre pares de imágenes no relacionadas | 35,4 ± 0,4 % | ≈ 36 % |
| `supervised` | Entropía cruzada capa-local (techo) | 82,0 ± 0,2 % | 81,7 ± 0,2 % |
| `random_init` | Red congelada sin entrenar (no está en el artículo) | 10,0 % (26–27 % en bloques 1–5) | – |

La reproducción ajusta los valores publicados dentro del margen de error en todas las condiciones. La condición `random_init` es un control adicional no presente en el artículo original.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; la red es una VGG-11 sin batch norm sobre entradas de 32×32, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más. El repositorio ocupa 1,0 GB por incluir múltiples semillas y condiciones.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060, RTX 4090, A100, H100). Para entrenamiento, el artículo usó H200 y A100 MIG.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 4 GB de VRAM para inferencia; el entrenamiento completo de 800 épocas requiere más recursos, pero sigue siendo asequible en una GPU de gama media.
- Opciones de despliegue: PyTorch nativo (carga directa del `state_dict`), exportación a TorchScript u ONNX para servir el extractor de características. No hay versiones GGUF ni integración con llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Dataset | Precisión (readout lineal) | Licencia |
|---|---|---|---|---|---|
| LPL VGG-11 (este) | Aprendizaje local autosupervisado | no disponible | CIFAR-10 | 59,7 % | MIT |
| VGG-11 supervisado capa-local (condición `supervised`) | Aprendizaje local supervisado | no disponible | CIFAR-10 | 82,0 % | MIT |
| VGG-11 con retropropagación estándar | Aprendizaje supervisado extremo a extremo | no disponible | CIFAR-10 | no disponible en la información proporcionada | no disponible |
| Redes con STDP o reglas hebbianas (literatura) | Aprendizaje local | no disponible | CIFAR-10 | no disponible en la información proporcionada | no disponible |

La comparación más directa disponible es interna al propio repositorio: la condición `supervised` capa-local (82,0 %) frente a LPL (59,7 %) cuantifica la brecha entre una regla local supervisada y una autosupervisada con plasticidad predictiva y hebbiana.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo clasifica imágenes de CIFAR-10 en 10 clases y no acepta entradas de otras resoluciones o dominios sin reentrenamiento.
- La precisión de 59,7 % está lejos del techo supervisado capa-local (82,0 %) y de una VGG-11 entrenada con retropropagación extremo a extremo; no es adecuado para producción en visión.
- La readout logística se ajusta sobre el split de validación del conjunto de entrenamiento, no sobre un conjunto de validación independiente del dominio; puede sobreestimar el rendimiento en distribución distinta.
- Riesgo de sobreajuste al protocolo de evaluación del artículo: los resultados son reproducibles en CIFAR-10, pero no se ha validado la generalización a otros datasets.
- La licencia MIT permite uso comercial, pero CIFAR-10 no se redistribuye con el modelo y debe obtenerse por separado respetando sus propios términos.
- El repositorio es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento, soporte ni actualizaciones.
- No se han documentado sesgos específicos, pero al entrenarse solo con CIFAR-10 hereda las limitaciones de representatividad de ese dataset (clases y distribución fijas).
- El código de carga depende del repositorio de GitHub del autor (`neuroscience_project.lpl.convnet`); sin él, el `state_dict` no es directamente utilizable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HatemSaadallah/lpl-vgg11-cifar10
- Dataset de ejecuciones y métricas: https://huggingface.co/datasets/HatemSaadallah/lpl-reproduction-runs
- Código y memoria del proyecto: https://github.com/HatemSaadallah/lpl-single-neuron-conv-net
- Artículo original: Halvagal, M. S. y Zenke, F. (2023). *The combination of Hebbian and predictive plasticity learns invariant object representations in deep sensory networks*. Nature Neuroscience 26, 1906–1915. https://doi.org/10.1038/s41593-023-01460-y
