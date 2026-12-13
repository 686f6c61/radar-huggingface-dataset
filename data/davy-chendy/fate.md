# Davy-Chendy/FATE

## Resumen

FATE (Finetuning Vision Foundation Models to Unleash the Unified Test-Time Learning Ability) es una coleccion de checkpoints fuente publicada por Davy-Chendy, fruto del trabajo de Deyu Chen, Guohao Chen, Shuaicheng Niu, Qing Du y Mingkui Tan, aceptado en AAAI-27. No es un modelo generativo de lenguaje, sino un conjunto de pesos de vision por computador orientados a la adaptacion en tiempo de test (test-time adaptation, TTA). Cada checkpoint contiene un backbone de vision preentrenado (DINOv3, DINOv2, BEiT o iBOT) junto con su cabeza de tarea, tras un ajuste fino supervisado sobre un dominio fuente concreto.

El repositorio cubre cinco tareas y dominios fuente: clasificacion de imagenes (ImageNet-1K), segmentacion semantica (Cityscapes), estimacion de profundidad en interior (NYUv2), estimacion de profundidad en exterior (KITTI Eigen) y deteccion de objetos (COCO 2017). Para cada tarea se distribuyen cuatro variantes de backbone en formato `.pth` de PyTorch. El objetivo es servir de punto de partida reproducible para experimentos de adaptacion a dominios corruptos o desplazados (ImageNet-C/R/A, ACDC, Cityscapes-C, WildDash2, NYU-C, KITTI-C, COCO-C/O, Pascal-C).

Su relevancia actual reside en que unifica bajo una misma receta de ajuste fino varios backbones de fundacion visual y multiples tareas densas, algo poco habitual en los repositorios de TTA, que suelen centrarse en clasificacion. El repositorio ocupa 7,6 GB y esta etiquetado como `depth-estimation` en el pipeline de Hugging Face, aunque en la practica abarca clasificacion, segmentacion, profundidad y deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones transformer de vision (DINOv3, DINOv2, BEiT, iBOT) con cabeza de tarea especifica |
| Parametros totales | no disponible (depende del backbone; el autor no publica el desglose) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en punto flotante `.pth`) |
| Idiomas soportados | no aplica (vision por computador; sin capacidades linguisticas) |
| Licencia | no disponible a nivel de repo; los derivados de DINOv3 se rigen por la DINOv3 License y el resto por las condiciones upstream de cada familia |
| Formato de pesos | `.pth` de PyTorch (`torch.load` con `weights_only=True`) |

## Arquitectura y entrenamiento

Cada archivo contiene un backbone de vision transformer y su cabeza de tarea tras un ajuste fino supervisado sobre el dominio fuente correspondiente. Las cuatro familias de backbone son DINOv3, DINOv2, BEiT e iBOT, todas arquitecturas transformer de vision preentrenadas de forma autosupervisada por sus autores originales (Meta para DINOv2/DINOv3, Microsoft para BEiT, ByteDance para iBOT). FATE no reentrena estos backbones desde cero: parte de los pesos preentrenados y los adapta a cada tarea y dominio fuente.

La contribucion metodologica del paper es una receta de ajuste fino que busca desbloquear una capacidad de aprendizaje en tiempo de test unificada a traves de backbones y tareas. El repositorio incluye un checkpoint de control (`control/dinov3.pth`), que es el DINOv3-B/16 entrenado sobre ImageNet-1K con stochastic depth fijado a cero, util para aislar el efecto de esa tecnica de regularizacion. No se detallan en la model card el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon tecnicas de RLHF/DPO (no aplicables en vision). El autor remite al repositorio de GitHub para las recetas de codigo y evaluacion.

## Capacidades

- Clasificacion de imagenes: checkpoints ajustados sobre ImageNet-1K, evaluables en ImageNet-C, ImageNet-R e ImageNet-A.
- Segmentacion semantica: checkpoints ajustados sobre Cityscapes, evaluables en ACDC, Cityscapes-C y WildDash2.
- Estimacion de profundidad en interiores: ajuste sobre NYUv2, evaluacion en NYU-C.
- Estimacion de profundidad en exteriores: ajuste sobre KITTI Eigen, evaluacion en KITTI-C.
- Deteccion de objetos: ajuste sobre COCO 2017, evaluacion en COCO-C, COCO-O y Pascal-C.
- Adaptacion en tiempo de test: los checkpoints estan pensados como punto de partida para metodos TTA sobre streams de dominio objetivo.
- Cuatro variantes de backbone por tarea (DINOv3, DINOv2, BEiT, iBOT), lo que permite comparar familias arquitectonicas bajo una misma receta.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Investigacion en test-time adaptation: usar los checkpoints fuente como linea base reproducible para comparar metodos TTA en clasificacion, segmentacion, profundidad y deteccion, aprovechando que el repositorio ya cubre las cinco tareas con cuatro backbones.
- Robustez ante corrupciones de imagen: evaluar la degradacion de un detector o segmentador en COCO-C o Cityscapes-C partiendo del checkpoint fuente correspondiente, sin tener que reentrenar el backbone desde cero.
- Segmentacion en conduccion autonoma: partir de los pesos de Cityscapes y adaptarlos a ACDC o WildDash2 para estudiar la transferencia a condiciones adversas de iluminacion y clima.
- Estimacion de profundidad monocular en robotica movil: usar los checkpoints de NYUv2 o KITTI Eigen como inicializacion para ajuste a sensores o entornos nuevos, con evaluacion en NYU-C y KITTI-C.
- Deteccion de objetos en dominios desplazados: inicializar un detector sobre COCO 2017 y medir su comportamiento en COCO-O (objetos fuera de distribucion) o Pascal-C como paso previo a un pipeline de adaptacion.
- Estudio comparativo de backbones de fundacion visual: al compartir receta de ajuste fino, los cuatro backbones por tarea permiten aislar el efecto de la arquitectura (DINOv3 frente a DINOv2, BEiT o iBOT) en cada tarea densa.
- Analisis de la influencia de stochastic depth: el checkpoint `control/dinov3.pth` permite comparar el efecto de fijar stochastic depth a cero en el ajuste fino sobre ImageNet-1K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona conjuntos de evaluacion (ImageNet-C/R/A, ACDC, Cityscapes-C, WildDash2, NYU-C, KITTI-C, COCO-C/O, Pascal-C) y remite a la tabla 1 del paper, pero no incluye cifras numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del backbone (DINOv3-B/16, DINOv2, BEiT, iBOT) y de la tarea; el repositorio pesa 7,6 GB en total, pero no se publica el tamano por checkpoint.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tipo de backbone (ViT de escala base) es razonable esperar que quepan en GPUs de consumo, pero el autor no lo confirma.
- Compatibilidad con GPU de consumo: no confirmada por el autor.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load(..., weights_only=True)`; el autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de TTA unificada con los que contrastar parametros, contexto o rendimiento. Como referencia estructural, los backbones subyacentes (DINOv2, DINOv3, BEiT, iBOT) si tienen comparativas publicas en sus propios repositorios, pero FATE no aporta cifras propias en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes. Cualquier uso en esos escenarios es inadecuado.
- Los checkpoints son especificos de tarea y dominio fuente; usarlos fuera de su tarea (por ejemplo, un checkpoint de segmentacion para clasificar) no esta soportado.
- No se publican cifras de rendimiento en la model card, por lo que no es posible validar la calidad de los pesos sin ejecutar la evaluacion del repositorio de GitHub.
- Licencia no disponible a nivel de repositorio. Los derivados de DINOv3 estan sujetos a la DINOv3 License, y el resto a las condiciones upstream de DINOv2, BEiT e iBOT; es imprescindible revisarlas antes de cualquier uso comercial.
- Riesgo de sesgo: al estar ajustados sobre ImageNet-1K, Cityscapes, NYUv2, KITTI y COCO 2017, los checkpoints heredan los sesgos de esos datasets (geograficos, demograficos, de condiciones de captura).
- Riesgo de alucinacion en sentido estricto no aplica, pero si el de predicciones erroneas con alta confianza en dominios muy desplazados, especialmente en profundidad y deteccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni de validacion independiente.
- El pipeline declarado en Hugging Face (`depth-estimation`) no refleja la totalidad del contenido, que abarca cuatro tareas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davy-Chendy/FATE
- Codigo y recetas de evaluacion: https://github.com/Davy-Chendy/FATE
- DINOv3: https://github.com/facebookresearch/dinov3
- DINOv2: https://github.com/facebookresearch/dinov2
- BEiT: https://github.com/microsoft/unilm/tree/master/beit
- iBOT: https://github.com/bytedance/ibot
- Licencia DINOv3 (referenciada en el repo): licenses/DINOv3.md
