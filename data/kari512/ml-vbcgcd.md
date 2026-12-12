# kari512/ML-VBCGCD

## Resumen

R-VBCGCD (Region-based VB-CGCD) es un método de descubrimiento de categorías generalizado y continuo (Continual Generalized Category Discovery, C-GCD) para clasificación multi-etiqueta de imágenes, desarrollado por Thanh Vo y Quang Khai Le en la Facultad de Ciencias de la Computación e Ingeniería de la HCMUT (Universidad de Tecnología de Ciudad Ho Chi Minh). El repositorio `kari512/ML-VBCGCD` no contiene un modelo generativo al uso, sino un conjunto de artefactos de investigación: características de región preextraídas con un backbone DINO ViT-B/16 congelado, metadatos de propuestas y los parámetros de un modelo de mezcla gaussiana bayesiana (mngmm) entrenado por sesiones incrementales.

El problema que aborda es el descubrimiento de clases nuevas en flujos de datos continuos donde las imágenes pueden tener varias etiquetas simultáneas. Frente a los enfoques C-GCD clásicos, que operan sobre una única etiqueta por imagen, este trabajo extiende VB-CGCD a nivel de región: cada propuesta de objeto se codifica por separado mediante el token [CLS] de un recorte (Crop [CLS]) y se agrega después a nivel de imagen para predecir el conjunto de etiquetas presentes. El protocolo experimental es el B10-Inc2 (10 clases base más 5 sesiones incrementales de 2 clases), sobre 20 clases de PASCAL VOC.

Es relevante ahora porque el descubrimiento continuo de categorías con supervisión débil y etiquetas múltiples es un escenario poco cubierto en la literatura, y porque el repositorio publica no solo los resultados sino también las matrices de características y los parámetros de las gaussianas por sesión, lo que permite reproducir y auditar el pipeline sin reentrenar el backbone. El tamaño del repositorio (2,1 GB) corresponde fundamentalmente a esas matrices de características en float32 de dimensión 768.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINO ViT-B/16 congelado (extracción de características) + clasificador de mezcla gaussiana bayesiana (mngmm) sobre características de región |
| Parametros totales | no disponible (el backbone ViT-B/16 tiene aproximadamente 86 M de parámetros; el clasificador gaussiano se define por medias y covarianzas por clase) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; no procesa secuencias de texto) |
| Tipos de cuantizacion | no disponible (artefactos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | Matrices NumPy `.npy` (medias y covarianzas por clase y sesión) y características `.npy` en float32 de dimensión 768; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El pipeline parte de un ViT-B/16 preentrenado con DINO y congelado. Sobre las propuestas de objeto generadas por MaskCut se aplican dos estrategias de codificación: Key Pooling (agregación de los tokens de parche contenidos en la máscara) y Crop [CLS] (recorte de la región y paso por el encoder para tomar el token [CLS]). La variante R-VBCGCD que da nombre al repositorio usa Crop [CLS], mientras que las variantes Global [CLS] y GT Box se incluyen como baselines y diagnósticos. Cada región queda representada por un vector de 768 dimensiones.

El clasificador no es una red neuronal entrenada de extremo a extremo, sino un modelo de mezcla gaussiana bayesiana cuyos parámetros (vector de medias y matriz de covarianzas por clase) se estiman de forma incremental sesión a sesión. En la sesión base S0 se dispone de 600 muestras etiquetadas; en cada sesión incremental se añaden 100 muestras de clases nuevas y 10 de clases conocidas, con 20 clases totales. Los hiperparámetros documentados incluyen 1000 épocas, tasa de aprendizaje 4e-6, tamaño de lote 128, dimensión reducida de 384 y umbral multi-etiqueta de 0,2. El entrenamiento se repite con tres semillas (0, 1 y 2) para reportar medias agregadas.

## Capacidades

- Extracción de características de imagen a nivel de región y de imagen completa mediante DINO ViT-B/16.
- Clasificación multi-etiqueta a nivel de imagen agregando predicciones por región.
- Descubrimiento de categorías nuevas (novel classes) sin etiquetar durante sesiones incrementales.
- Aprendizaje continuo sin olvido catastrófico explícito, gracias a la estimación incremental de gaussianas por clase.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (modelo puramente visual).
- Capacidades especiales: modo de diagnóstico con cajas ground-truth (GT Box) y con pooling por máscara (Key Pooling) para comparar estrategias de codificación.

## Casos de uso

- Reproducción de experimentos de C-GCD multi-etiqueta: descargar las matrices de características y los parámetros gaussianos por sesión y ejecutar `main.py` con las semillas 0, 1 y 2 para validar los resultados publicados en PASCAL VOC 2007 y 2012.
- Investigación en aprendizaje continuo: usar los checkpoints por sesión (S0 a S5) para estudiar la deriva de las medias y covarianzas de clase a medida que se añaden categorías nuevas, sin necesidad de reentrenar el backbone.
- Evaluación de estrategias de codificación de regiones: comparar Crop [CLS] frente a Key Pooling y Global [CLS] sobre las mismas propuestas, ya que el repositorio incluye las tres matrices de características alineadas.
- Prototipado de sistemas de anotación semiautomática: el modelo puede proponer etiquetas múltiples para imágenes no vistas y señalar regiones candidatas, útil para priorizar el etiquetado humano en flujos de datos grandes.
- Catalogación de imágenes con clases que evolucionan: en escenarios donde aparecen categorías nuevas con el tiempo (por ejemplo, inventarios visuales o datasets científicos), el esquema incremental permite incorporarlas sin reentrenar desde cero.
- Benchmarking de métodos de descubrimiento de categorías: servir de línea base regional reproducible para comparar futuros métodos de C-GCD multi-etiqueta sobre PASCAL VOC.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) para R-VBCGCD con encoder Crop [CLS], protocolo B10-Inc2 sobre PASCAL VOC:

| Dataset | Tarea | Micro-F1 | Macro-F1 | AP |
|---|---|---|---|---|
| PASCAL VOC 2007 | Multi-label C-GCD | 67,37 | 68,81 | 66,49 |
| PASCAL VOC 2012 | Multi-label C-GCD | 65,80 | 68,38 | 65,93 |

No se han publicado en la información disponible resultados comparativos con otros métodos en las mismas condiciones, ni desgloses por sesión incremental más allá de los ficheros `session_00_metrics.json` a `session_05_metrics.json` que el repositorio incluye pero cuya contenido numérico no se detalla.

## Requisitos de hardware

- VRAM para inferencia: el backbone ViT-B/16 en float32 requiere aproximadamente 350 MB de pesos; el clasificador gaussiano añade un coste despreciable (medias y covarianzas de 768 dimensiones por clase). El repositorio de 2,1 GB corresponde a características preextraídas, no a pesos del modelo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para extraer características con ViT-B/16; para el entrenamiento incremental documentado se usa una única GPU (el script fija `CUDA_VISIBLE_DEVICES=0`).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: PyTorch para el backbone y NumPy/JAX para los parámetros gaussianos; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Backbone | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R-VBCGCD (este) | C-GCD multi-etiqueta por región con gaussianas bayesianas | DINO ViT-B/16 congelado | Imágenes con propuestas de región | MIT | Hugging Face y GitHub |
| VB-CGCD (base) | C-GCD de etiqueta única con gaussianas bayesianas | DINO ViT-B/16 congelado | Imágenes completas | no disponible | no disponible en esta búsqueda |
| GCD clásico (por ejemplo, SimGCD) | Descubrimiento de categorías no continuo | ViT / ResNet | Imágenes completas | no disponible | no disponible en esta búsqueda |

No se dispone en la información proporcionada de cifras comparativas verificadas frente a estos métodos; la comparación se limita a la formulación y al backbone.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- El repositorio contiene artefactos de investigación (características y parámetros gaussianos), no un modelo listo para producción; no hay pesos en safetensors ni pipeline de inferencia empaquetado.
- El modelo está entrenado y evaluado exclusivamente sobre PASCAL VOC (20 clases); la generalización a otros dominios visuales no está documentada.
- No hay información sobre sesgos de género, raza u otros atributos, ni sobre el impacto de las propuestas de MaskCut en imágenes con objetos pequeños u ocluidos.
- El umbral multi-etiqueta de 0,2 es un hiperparámetro fijado en los scripts; su sensibilidad no se documenta.
- Licencia MIT: permite uso comercial, pero al tratarse de un trabajo de curso académico conviene citar el repositorio original y verificar la licencia del backbone DINO subyacente.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kari512/ML-VBCGCD
- Repositorio GitHub: https://github.com/lqk0512/ML-VBCGCD
- DINO (backbone): https://github.com/facebookresearch/dino
- PASCAL VOC: http://host.robots.ox.ac.uk/pascal/VOC/
