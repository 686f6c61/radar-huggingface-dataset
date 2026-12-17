# jeoncwcw/MoCA4D

## Resumen

MoCA4D es un sistema de visión por computador para el seguimiento de objetos 3D en vídeo monoculo, desarrollado por Changwoo Jeon y Jongyoo Kim (Universidad de Yonsei). El modelo estima el movimiento de la cámara y de los objetos a partir de un vídeo RGB y devuelve cajas 3D métricas (ocho esquinas en coordenadas de cámara, con distancias en metros) para cada objeto detectado. Requiere como entrada la calibración de la cámara por fotograma y cajas 2D asociadas a cada objeto.

A diferencia de los modelos de lenguaje, MoCA4D es un sistema de dos ramas: una rama de observación (entrenada sobre Omni3D) y una rama de movimiento (entrenada sobre MOVi-F), ambas con pesos EMA en PyTorch. El conjunto completo pesa unos 0,4 GB y depende de un codificador congelado externo (DA3-Large-1.1 de Depth Anything). El modelo se distribuye bajo licencia MIT y está orientado a investigación en levantamiento monocular de cajas 3D y seguimiento de objetos rígidos.

Su relevancia radica en que aborda un problema clásico y difícil (la reconstrucción 3D métrica a partir de un único vídeo sin sensores de profundidad) combinando movimiento de cámara y de objeto, con resultados reportados en conjuntos de conducción autónoma (Argoverse 2) y de interacción humana (Aria Digital Twin).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de dos ramas (observación + movimiento) sobre codificador congelado DA3-Large-1.1; red neuronal en PyTorch |
| Parametros totales | No disponible (el repositorio contiene dos checkpoints: 227.224.895 bytes y 140.841.169 bytes; no se indica el recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa vídeo; ventana temporal no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta `en`; el modelo no procesa lenguaje, la etiqueta es documental) |
| Licencia | MIT (solo los dos checkpoints EMA; el codificador DA3 y los datasets mantienen sus propios términos) |
| Formato de pesos | PyTorch state dictionaries (`.pt`, EMA); sin estado de optimizador |

## Arquitectura y entrenamiento

MoCA4D se compone de dos ramas entrenadas de forma separada. La rama de observación (`ema_18535.pt`, 227,2 MB) se preentrenó sobre Omni3D y se adaptó en el paso 18.535; la rama de movimiento (`ema_05000.pt`, 140,8 MB) se preentrenó sobre MOVi-F y se adaptó en el paso 5.000. Ambas dependen de un codificador congelado externo, DA3-Large-1.1 (Depth Anything 3), que no se incluye en el repositorio y debe descargarse por separado.

La adaptación combinó los conjuntos HOT3D, HOI4D, Argoverse 2 y Virtual KITTI 2, con *replay* de los datasets de preentrenamiento respectivos. Aria Digital Twin se mantuvo fuera del entrenamiento de las ramas y se usó como conjunto de evaluación. El paper describe el uso de cajas pseudoetiquetadas generadas con SAM 2 para Argoverse 2. El modelo opera en modo "Star" por defecto: recibe una nueva observación cada dos fotogramas y devuelve la primera caja de historia completa en el séptimo fotograma; el modo `--dense` incluye estados de calentamiento y estimaciones de movimiento intermedias. Existe además un filtro temporal experimental (`dynamic-kf-size`) para visualización.

## Capacidades

- Estimación de movimiento de cámara y de objetos a partir de vídeo RGB monoculo.
- Levantamiento de cajas 3D métricas (ocho esquinas en coordenadas de cámara: x derecha, y abajo, z adelante; distancias en metros).
- Seguimiento de objetos rígidos a lo largo del vídeo con identidad asociada.
- Integración con cajas 2D externas (el modelo no detecta objetos por sí mismo; requiere prompts 2D y calibración de cámara).
- Modos de inferencia "Star" (por defecto) y `--dense` (estados intermedios).
- Filtro temporal opcional (`dynamic-kf-size`) para suavizado en visualización.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multimodalidad texto-imagen.

## Casos de uso

- **Seguimiento de objetos en conducción autónoma**: con cajas 2D y calibración de cámara, MoCA4D estima la trayectoria 3D métrica de vehículos y peatones en vídeo monoculo, útil para percepción de bajo coste en vehículos sin LiDAR. Los resultados reportados en Argoverse 2 (19,528 % 3D IoU y 6,381 m de error de centro en el subconjunto dinámico) indican que es adecuado para investigación y prototipado, no para producción safety-critical.
- **Análisis de interacción humano-objeto (HOI)**: entrenado con HOI4D y HOT3D, permite reconstruir la posición 3D de manos y objetos manipulados en vídeos de egocentría, aplicable a robótica de imitación y análisis de manipulación.
- **Reconstrucción 3D para realidad aumentada**: a partir de un vídeo monoculo con cámara calibrada, el modelo devuelve cajas 3D métricas que pueden anclarse en escenas AR para colocar objetos virtuales con escala real.
- **Anotación automática de datasets 3D**: el sistema puede generar cajas 3D pseudoetiquetadas a partir de vídeos con cajas 2D existentes (como se hizo con SAM 2 en AV2), acelerando la creación de datasets de percepción 3D.
- **Evaluación de algoritmos de tracking**: el repositorio incluye comandos `moca4d infer` y `moca4d evaluate` que permiten reproducir las métricas del paper sobre clips propios, útil como banco de pruebas para comparar métodos de seguimiento monocular.
- **Monitorización de escenas con cámara fija o móvil**: en entornos industriales o de vigilancia con cámara calibrada, el modelo puede estimar la posición 3D de objetos rígidos en movimiento a lo largo del tiempo, siempre que las detecciones 2D sean fiables.
- **Investigación en percepción monocular**: como referencia reproducible (licencia MIT, checksums SHA-256 y código público) para estudiar el efecto del movimiento de cámara y objeto en el levantamiento de cajas 3D.

## Benchmarks y rendimiento

Resultados reportados en el paper sobre los conjuntos de evaluación fijos (modo Star):

| Conjunto | Metrica | Valor |
|---|---|---|
| Argoverse 2 (subconjunto dinamico) | 3D IoU | 19,528 % |
| Argoverse 2 (subconjunto dinamico) | Error de centro | 6,381 m |
| Aria Digital Twin (subconjunto dinamico) | 3D IoU | 2,784 % |
| Aria Digital Twin (subconjunto dinamico) | Error de centro | 0,612 m |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo). El clip incluido en el repositorio (`assets/hot3d`) es una comprobación de instalación, no una evaluación de precisión.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Los dos checkpoints suman unos 368 MB en precisión de entrenamiento; junto con el codificador DA3-Large-1.1 congelado y las activaciones de vídeo, se estima un consumo de varios GB, pero el autor no publica cifras.
- **GPU recomendadas**: no disponible. El código usa PyTorch y el extra `[video]`; se espera ejecución en GPU NVIDIA con CUDA, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- **Compatibilidad con GPU de consumo**: no confirmada en la información disponible; el tamaño reducido de los checkpoints sugiere que podría caber en GPU de consumo, pero no hay datos publicados.
- **Opciones de despliegue**: el flujo oficial es el paquete Python `moca4d` (Python 3.11, `pip install -e '.[video]'`), con comandos `moca4d weights fetch`, `moca4d weights encoder`, `moca4d infer` y `moca4d evaluate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, el propio paper cita como dependencias y trabajos relacionados MoCA3D, Depth Anything 3, SAM 3 y WildDet3D (créditos en `NOTICES.md`), pero no se ofrecen tablas comparativas de rendimiento frente a ellos en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoCA4D | No disponible (2 checkpoints, 368 MB) | No disponible | 19,528 % 3D IoU en AV2 dinámico | MIT (checkpoints) | Hugging Face + GitHub |
| MoCA3D | No disponible | No disponible | No disponible | No disponible | Citado en NOTICES.md |
| Depth Anything 3 (DA3-Large-1.1) | No disponible | No disponible | No disponible | Términos propios | Hugging Face (depth-anything) |
| WildDet3D | No disponible | No disponible | No disponible | No disponible | Citado en NOTICES.md |

## Limitaciones y advertencias

- **Dependencia de prompts y calibración**: el modelo no detecta objetos; requiere cajas 2D por fotograma e intrínsecos de cámara. Detecciones perdidas o calibración imprecisa degradan la estimación.
- **Errores de identidad**: pueden producirse intercambios de identidad (*identity switches*) en seguimientos largos.
- **Oclusiones y movimiento no rígido**: el modelo asume objetos rígidos; el movimiento no rígido y las oclusiones prolongadas degradan la precisión.
- **Aproximación cuboide**: la salida es una caja 3D (cuboide), no una malla o forma detallada.
- **Precisión limitada**: los valores reportados (19,528 % 3D IoU en AV2; 2,784 % en ADT) son bajos en términos absolutos; el modelo es de investigación, no apto para aplicaciones safety-critical.
- **Sin verdad 3D en el vídeo de ejemplo**: el clip del perro corriendo incluido en el repositorio no tiene ground truth 3D y solo ilustra el método.
- **Licencia**: los checkpoints son MIT, pero el codificador DA3 congelado, los datasets de entrenamiento y el software de terceros (MoCA3D, Depth Anything 3, SAM 3, WildDet3D) mantienen sus propios términos; es necesario revisar `NOTICES.md` antes de uso comercial.
- **Idioma**: la etiqueta `en` es documental; el modelo no procesa texto.
- **Fecha del paper**: el arXiv 2611.34370 y la fecha de creación del repositorio (2026-12-17) son posteriores a la fecha actual; verificar la disponibilidad real de los enlaces antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/jeoncwcw/MoCA4D
- Paper (arXiv): https://arxiv.org/abs/2611.34370
- Código y demos (GitHub): https://github.com/jeoncwcw/MoCA4D
- Checksums SHA-256: https://huggingface.co/jeoncwcw/MoCA4D/blob/main/SHA256SUMS
- Licencia MIT: https://huggingface.co/jeoncwcw/MoCA4D/blob/main/LICENSE
- Avisos de implementación y créditos: https://github.com/jeoncwcw/MoCA4D/blob/main/NOTICES.md
- Codificador DA3-Large-1.1 (dependencia): https://huggingface.co/depth-anything/DA3-LARGE-1.1/tree/0e109ae307c5982f319a67cf6f9f99ccdc0ec97c
