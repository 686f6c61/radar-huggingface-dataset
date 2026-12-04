# mrsaraei/morphoStain

## Resumen

MorphoStain es un framework de aprendizaje profundo no supervisado, guiado por física, para la descomposición de tinciones multiplex en imágenes de patología computacional. Lo desarrolla el autor identificado como mrsaraei y aborda un problema matemáticamente mal condicionado: separar biomarcadores co-localizados con espectros cromogénicos idénticos, concretamente la doble tinción DAB de placas de amiloide beta (6E10) y ovillos de tau fosforilada (AT8) en imágenes de portaobjetos completos (WSI) de Alzheimer.

El sistema combina un profesor de difusión latente condicionado por embeddings de patología auto-supervisados de Phikon con un estudiante destilado extremadamente compacto (0,12M de parámetros) que alcanza 140,1 FPS. La propuesta es relevante porque evita la necesidad de anotaciones a nivel de píxel y añade cuantificación de incertidumbre epistémica mediante Monte Carlo, algo poco habitual en pipelines de desmezcla de tinciones.

No se trata de un modelo de lenguaje: es un modelo de visión por computador especializado, empaquetado como repositorio PyTorch con scripts de entrenamiento, evaluación y una interfaz gráfica de escritorio. El repositorio tiene 0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente condicional (profesor) con UNet latente + destilación a FastStudentUNet con convoluciones dilatadas multi-escala |
| Parámetros totales | 169,67M en el pipeline profesor; 0,12M en el estudiante |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; parches de 512x512 píxeles) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.pth) según la estructura del repositorio |

## Arquitectura y entrenamiento

El profesor es un modelo de difusión latente condicional que acopla una proyección analítica de densidad óptica según la ley de Beer-Lambert (matriz S_AD de 3x2) con un UNet latente condicional guiado por embeddings congelados del Vision Transformer Phikon, preentrenado de forma auto-supervisada en patología. Sobre esta base se generan pseudo-etiquetas y objetivos de incertidumbre mediante difusión inversa determinista de 5 pasos con múltiples realizaciones Monte Carlo, que producen una estimación de ambigüedad por píxel (u_var).

El estudiante FastStudentUNet se entrena por destilación con enrutamiento morfológico simétrico (M_attn): puertas de selectividad cromática y suavizado gaussiano espacial (15x15, sigma = 3,5) que separan la absorción marrón compartida del DAB en canales puros de amiloide beta y tau sin anotaciones a nivel de píxel. La compresión respecto al profesor supera 1.400x. El pipeline de datos incluye descarga de WSI del bucket público AWS S3 de SEA-AD, troceado a nivel 0 en parches de 512x512, calibración de fondo de campo plano y partición estricta por donante para evitar fuga de información entre train, validación y test.

## Capacidades

- Desmezcla de tinciones multiplex en imágenes histopatológicas, separando amiloide beta y tau en doble tinción DAB.
- Cuantificación de incertidumbre epistémica por píxel mediante ensembles Monte Carlo.
- Inferencia en tiempo real con el estudiante destilado (140,1 FPS) sin artefactos de enrejado.
- Generalización zero-shot a otros tejidos y tinciones (validación cruzada en HER2 IHC de cáncer de mama).
- Robustez frente a ruido gaussiano aditivo de sensor y cambios de dominio por iluminación y gamma de escáner.
- Análisis de subgrupos por carga patológica y evaluación de cohorte balanceada.
- Interfaz gráfica PyQt6 con ejecución asíncrona en GPU, MPS o CPU y calibración dinámica del rango de incertidumbre.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Cuantificación de carga amiloide y tau en estudios de Alzheimer: el modelo separa ambos biomarcadores en WSI de SEA-AD sin anotaciones de píxel, permitiendo medir área y densidad de placas y ovillos por región anatómica.
- Investigación neuropatológica a gran escala: el pipeline de stitching macro de WSI gigapíxel y mapeo de incertidumbre permite procesar cohorts completas y priorizar revisiones manuales en las zonas de mayor ambigüedad.
- Control de calidad en laboratorio de patología digital: la incertidumbre calibrada (diagrama de fiabilidad con ECE) sirve para detectar parches mal teñidos o con artefactos antes de incluirlos en análisis cuantitativos.
- Transferencia a otros tejidos y tinciones: la validación zero-shot en HER2 IHC de mama indica que puede reutilizarse para desmezcla en inmunohistoquímica oncológica sin reentrenamiento completo.
- Despliegue clínico en tiempo real: el estudiante de 0,12M de parámetros a 140,1 FPS permite integrar la desmezcla en visores de patología o flujos de adquisición en directo.
- Evaluación de robustez frente a escáneres: el benchmark de cambio de dominio por iluminación y gamma ayuda a decidir si un modelo es estable entre distintos equipos de digitalización.
- Docencia y demostración interactiva: la GUI PyQt6 facilita explorar la separación de canales y la incertidumbre sin escribir código.

## Benchmarks y rendimiento

La model card menciona una evaluación completa sobre 9.908 parches de test con 8 métodos, estudios de ablación arquitectónica (profesores M1-M4 frente al estudiante), pruebas estadísticas pareadas (t-test, Wilcoxon, Mann-Whitney U, Cohen's d) y análisis de calibración de incertidumbre, pero no incluye cifras concretas de PSNR, SSIM ni otras métricas en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el estudiante de 0,12M de parámetros es apto para GPU de consumo e incluso CPU o Apple MPS según la GUI.
- El profesor de 169,67M de parámetros requiere GPU dedicada para entrenamiento y generación Monte Carlo; no se especifica VRAM mínima.
- GPU recomendadas: no disponibles en la información proporcionada; la instalación sugiere CUDA 11.8 como referencia.
- Cabe en GPU de consumo en su variante estudiante; el profesor probablemente también, pero sin cifras confirmadas.
- Opciones de despliegue: scripts PyTorch nativos, GUI PyQt6 con backend asíncrono GPU/MPS/CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Throughput: 140,1 FPS con FastStudentUNet según la model card. Latencia del profesor no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MorphoStain | 169,67M profesor / 0,12M estudiante | Parches 512x512 | Difusión latente + destilación | MIT | Hugging Face |
| InverseAE (MIDL) | No disponible | Parches histológicos | Autoencoder inverso no supervisado | No disponible | Usado como baseline en el repo |
| Phikon | No disponible | Parches histológicos | ViT auto-supervisado | No disponible | Usado como extractor congelado |

La información disponible solo identifica InverseAE como baseline SOTA y Phikon como extractor de features; no se aportan parámetros, contexto ni licencias de estos modelos comparables, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo especializado en desmezcla de tinciones histopatológicas; no es un modelo de lenguaje ni sirve para tareas generales de texto.
- La validación se centra en doble tinción DAB de amiloide beta y tau en Alzheimer; la generalización a otros pares de biomarcadores requiere validación adicional.
- El repositorio no incluye pesos publicados en la información disponible (tamaño 0,0 GB); es necesario entrenar o generar los checkpoints con los scripts.
- Sin descargas ni likes registrados, lo que implica ausencia de validación comunitaria independiente.
- La incertidumbre Monte Carlo se basa en 5 pasos de difusión inversa; un número mayor podría alterar la calibración.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí existe riesgo de desmezcla incorrecta en parches con artefactos, tejido necrótico o tinción deficiente; el mapa de incertidumbre debe usarse como filtro.
- Licencia MIT permite uso comercial, pero el uso clínico real exigiría validación regulatoria adicional no cubierta por el repositorio.
- No se detallan sesgos demográficos ni de adquisición más allá del análisis de cambio de dominio por escáner.

## Enlaces

- Hugging Face: https://huggingface.co/mrsaraei/morphoStain
- Demo en vídeo: https://huggingface.co/mrsaraei/morphoStain/resolve/main/morphostain_demo.mp4
- PyTorch: https://pytorch.org/
- Licencia MIT: https://opensource.org/licenses/MIT
