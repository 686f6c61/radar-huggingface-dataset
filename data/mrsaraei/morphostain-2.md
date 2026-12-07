# mrsaraei/MorphoStain

## Resumen

MorphoStain es un framework de aprendizaje profundo guiado por física para la descomposición (unmixing) de tinciones multiplex en imágenes de patología computacional, desarrollado por el autor mrsaraei. Aborda un problema matemáticamente mal condicionado: separar biomarcadores co-localizados con espectros cromogénicos idénticos, concretamente la tinción dual-DAB de placas de amiloide-beta (6E10) y ovillos de tau fosforilada (AT8) en imágenes de portaobjetos completos (WSI) de neuropatología de Alzheimer. El modelo combina un profesor de difusión latente guiado por física con un estudiante destilado ultraligero.

La arquitectura del profesor acopla una proyección analítica de densidad óptica (OD) según la ley de Beer-Lambert con un UNet latente condicional guiado por embeddings de patología auto-supervisados congelados del Vision Transformer Phikon. Mediante difusión inversa determinista de 5 pasos genera conjuntos de concentración multi-realización para cuantificar la incertidumbre epistémica de Monte Carlo a nivel de píxel. El estudiante `FastStudentUNet` comprime el pipeline de 169,67M de parámetros en solo 0,12M de parámetros, logrando inferencia clínica en tiempo real a 140,1 FPS.

El modelo es relevante por su enfoque de destilación extrema (más de 1.400× de compresión) manteniendo enrutamiento morfológico simétrico para desenredar la absorción compartida del DAB marrón en canales puros de amiloide-beta y tau, sin requerir anotaciones a nivel de píxel. Se distribuye con licencia MIT e incluye una GUI de escritorio PyQt6 para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente condicional (profesor, UNet latente) + destilacion a FastStudentUNet con convoluciones dilatadas multi-escala paralelas (d en {1, 2, 4, 8}) |
| Parametros totales | 169,67M (profesor); 0,12M (estudiante FastStudentUNet) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision para patologia) |
| Licencia | MIT |
| Formato de pesos | checkpoints .pth (PyTorch); latentes y features cacheados en .h5 |

## Arquitectura y entrenamiento

El profesor es un UNet latente condicional que integra una proyección analítica de densidad óptica derivada de la ley de Beer-Lambert (matriz S_AD de dimensión 3×2) con embeddings de patología auto-supervisados congelados extraídos por el Vision Transformer Phikon. Sobre esta base, la difusión inversa determinista de 5 pasos sintetiza conjuntos de concentración multi-realización que permiten cuantificar la ambigüedad de descomposición píxel a píxel (u_var). El entrenamiento es no supervisado y no requiere anotaciones a nivel de píxel.

El estudiante `FastStudentUNet` se obtiene por destilación a partir de las pseudo-etiquetas y objetivos de incertidumbre generados por Monte Carlo del profesor. Incorpora un enrutamiento morfológico simétrico (M_attn) con puertas de selectividad cromática y suavizado gaussiano espacial (15×15, sigma=3,5) para desenredar dinámicamente la absorción compartida del DAB marrón en canales puros de amiloide-beta y tau. El pipeline de datos descarga WSIs del proyecto SEA-AD desde un bucket público de AWS S3, aplica patchificación de nivel 0 en teselas de 512×512 con calibración de fondo flat-field y realiza una división estricta por donante (train/val/test) para evitar fuga de datos.

## Capacidades

- Descomposición de tinciones multiplex en patología: separación de amiloide-beta (6E10) y tau fosforilada (AT8) en tinciones dual-DAB.
- Cuantificación de incertidumbre epistémica de Monte Carlo a nivel de píxel mediante conjuntos de difusión inversa.
- Inferencia clínica en tiempo real con el estudiante ultraligero (140,1 FPS).
- Enrutamiento morfológico simétrico para desenredar absorción cromogénica compartida sin anotaciones de píxel.
- Evaluación de calibración empírica de incertidumbre (diagramas de fiabilidad, ECE).
- Transferencia zero-shot a otros tejidos (validación cruzada en HER2 IHC de cáncer de mama).
- Análisis de robustez frente a ruido gaussiano aditivo y cambios de dominio (iluminación de escáner, gamma).
- Stitching de WSIs gigapíxel y mapeo de incertidumbre a macro-escala.
- GUI interactiva PyQt6 con ejecución asíncrona en GPU/MPS/CPU.

## Casos de uso

- Descomposición de biomarcadores en neuropatología de Alzheimer: el modelo separa placas de amiloide-beta y ovillos de tau en WSIs dual-DAB donde los espectros cromogénicos son idénticos, un problema que los métodos lineales clásicos no resuelven.
- Investigación clínica a gran escala: el pipeline permite procesar cohortes completas del SEA-AD con división estricta por donante, generando mapas de concentración cuantitativos por biomarcador.
- Cuantificación de carga patológica con incertidumbre: el módulo de Monte Carlo proporciona mapas de ambigüedad píxel a píxel que permiten al patólogo priorizar regiones dudosas.
- Despliegue en tiempo real en laboratorio: el estudiante de 0,12M de parámetros a 140,1 FPS permite inferencia interactiva en estaciones de trabajo clínicas sin GPU de gama alta.
- Validación cruzada entre tejidos: la evaluación zero-shot en HER2 IHC de mama permite reutilizar el framework en otras tinciones multiplex sin reentrenamiento.
- Análisis de robustez pre-producción: los scripts de perturbación de ruido y cambio de dominio (iluminación, gamma) permiten evaluar la estabilidad del modelo antes de desplegarlo en distintos escáneres.
- Control de calidad de tinción: la calibración flat-field y la cuantificación de incertidumbre sirven para detectar teselas mal teñidas o artefactos en flujos de patología digital.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks (PSNR, SSIM, ECE, etc.) en la informacion disponible. La model card menciona la existencia de scripts de evaluacion sobre 9.908 teselas de test con 8 metodos, estudios de ablacion arquitectonica (M1-M4), analisis de subgrupos por carga patologica, tests estadisticos pareados (t-test, Wilcoxon, Mann-Whitney U, Cohen's d) y diagramas de fiabilidad, pero no incluye las cifras resultantes.

| Metrica | Valor |
|---|---|
| Throughput del estudiante | 140,1 FPS |
| Factor de compresion (profesor a estudiante) | >1.400x |
| Parametros del profesor | 169,67M |
| Parametros del estudiante | 0,12M |
| Pasos de difusion inversa | 5 |
| Teselas de test | 9.908 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el estudiante de 0,12M de parametros es extremadamente ligero y cabe con holgura en cualquier GPU consumer.
- El profesor de 169,67M de parametros requiere una GPU con suficiente VRAM para el UNet latente y el VAE de SD; no se especifica la cifra exacta.
- GPU recomendadas: no disponible; la GUI soporta ejecucion asincrona en GPU, MPS (Apple Silicon) y CPU.
- Cabe en GPU consumer: si, especialmente el estudiante; el profesor es de tamano moderado y deberia caber en GPUs consumer de gama media-alta.
- Opciones de despliegue: scripts PyTorch nativos del repositorio, GUI PyQt6; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 140,1 FPS para el estudiante en inferencia clinica; latencia del profesor no disponible.
- Dependencias: Python 3.9+, PyTorch 2.0+, CUDA 11.8 (referencia), numpy, pandas, scipy, scikit-image, opencv-python-headless, matplotlib, seaborn.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| MorphoStain | 169,67M (profesor) / 0,12M (estudiante) | Difusion latente guiada por fisica + destilacion | MIT | Hugging Face |
| InverseAE (MIDL) | no disponible | Autoencoder inverso no supervisado (baseline incluido en el repo) | no disponible | Referencia en el repositorio |
| Metodos lineales de unmixing (Beer-Lambert) | no aplica | Proyeccion analitica de densidad optica | no disponible | Estandar en patologia computacional |

El repositorio incluye el baseline InverseAE (MIDL) y compara contra 8 metodos en 9.908 teselas, pero no se proporcionan cifras comparativas en la informacion disponible. Para alternativas de tincion multiplex fuera de este framework no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision especializado en patologia; no es un modelo de lenguaje y no genera texto ni codigo.
- Entrenado principalmente en WSIs de neuropatologia de Alzheimer (SEA-AD); el rendimiento fuera de ese dominio depende de la validacion zero-shot, cuyos resultados numericos no se detallan.
- La descomposicion de espectros cromogenicos identicos es intrinsecamente ambigua; el modelo cuantifica esa ambiguedad pero no la elimina, por lo que las salidas deben interpretarse con los mapas de incertidumbre.
- Riesgo de fallo en subgrupos con carga patologica extrema o baja; el repositorio incluye analisis de fallos pero no se reportan tasas concretas.
- Sensibilidad a cambios de dominio (iluminacion de escaner, gamma) y a ruido de sensor; se ofrecen scripts de robustez pero sin cifras publicadas.
- Licencia MIT permite uso comercial, pero se recomienda validacion local antes de uso clinico real; no se indica certificacion regulatoria alguna.
- No se especifican sesgos demograficos ni composicion del dataset mas alla de la procedencia SEA-AD.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrsaraei/MorphoStain
- Demo en video: https://huggingface.co/mrsaraei/morphoStain/resolve/main/morphostain_demo.mp4
- Repositorio clonable: https://huggingface.co/mrsaraei/morphoStain
- Proyecto SEA-AD (origen de datos): no disponible enlace directo en la informacion proporcionada
- Vision Transformer Phikon (embeddings de patologia): no disponible enlace directo en la informacion proporcionada
- Baseline InverseAE (MIDL): no disponible enlace directo en la informacion proporcionada
