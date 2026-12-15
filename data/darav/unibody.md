# DaraV/UniBody

## Resumen

UniBody es un modelo de recuperación de malla humana 3D de cuerpo completo (incluidas manos y pies) a partir de una sola imagen, desarrollado por Dara Varam, Taraneh Aminosharieh Najafi y David Atienza en el Embedded Systems Laboratory (ESL) de la EPFL. Se construye sobre SAM 3D Body de Meta (encoder DINOv3 ViT-H+) y se destila a partir de Fast SAM 3D Body sobre imágenes sin etiquetar de COCO y MPII, con el objetivo de acelerar la inferencia sin pérdida apreciable de precisión.

La innovación principal es arquitectónica: SAM 3D Body codifica tres recortes de alta resolución por persona y ejecuta dos decodificadores (cuerpo y manos) que luego fusiona con una regla manual. UniBody mantiene un único decodificador que lee conjuntamente el recorte de cuerpo (448 px) y dos recortes de manos (160 px), reduciendo los tokens de visión de 3.072 a 984. El resultado es una inferencia 1,8× más rápida para una persona y 3,1× para 16 respecto a Fast SAM 3D Body, con un consumo energético de GPU entre 2,3× y 3,3× menor.

El checkpoint contiene 889 M de parámetros (880 M en encoder y decodificador más cabezas de predicción y embeddings) y se distribuye bajo la SAM License y la DINOv3 License, las mismas de las que derivan los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3 ViT-H+ y decodificador de cuerpo de SAM 3D Body (sin decodificador de manos ni fusión de muñecas); dos embeddings de escala aprendidos por región (~8 k pesos nuevos) |
| Parametros totales | 889 M en el checkpoint (880 M en encoder y decodificador; 920 M en SAM 3D Body) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; el paper usa bf16 en el decodificador con `--fast` |
| Idiomas soportados | No disponible (modelo de imagen a malla 3D) |
| Licencia | SAM License y DINOv3 License |
| Formato de pesos | `unibody.pt` (PyTorch); requiere además el checkpoint de `facebook/sam-3d-body-dinov3` |

## Arquitectura y entrenamiento

UniBody parte del encoder DINOv3 ViT-H+ y del decodificador de cuerpo de SAM 3D Body. Para cada persona detectada, el modelo recibe un recorte de cuerpo de 448 × 448 px y dos recortes de manos de 160 × 160 px, que se colocan mediante una caja de persona y keypoints de muñeca obtenidos por un detector de pose (YOLO11 pose en la demo). Todos los tokens de los tres recortes (984 en total, frente a los 3.072 del profesor) entran en el único decodificador de cuerpo, cuyas queries ya cubren las manos. Se eliminan así el segundo decodificador y la regla de fusión de muñecas. La única adición paramétrica son dos embeddings de escala aprendidos por región (cuerpo y manos), de unos 8 k pesos.

El entrenamiento es una autodestilación sin etiquetas desde Fast SAM 3D Body sobre imágenes de COCO y MPII sin usar sus anotaciones. Como el estudiante parte de los pesos del profesor, basta un ajuste fino corto sobre imágenes sin etiquetar para igualarlo. Según el paper, UniBody se mantiene dentro de un margen pequeño y fijo respecto a su profesor, o lo supera, en las 20 métricas evaluadas sobre cinco benchmarks. La salida por persona es una malla Momentum Human Rig (MHR) de 18.439 vértices en espacio de cámara y en metros, 70 keypoints 3D y 2D y la traslación de cámara.

## Capacidades

- Recuperación de malla humana 3D de cuerpo completo (cuerpo, manos y pies) a partir de una sola imagen.
- Procesamiento de todas las personas detectadas en una imagen en un solo lote.
- Salida de malla MHR (18.439 vértices, espacio de cámara, metros), 70 keypoints 3D y 2D y traslación de cámara.
- Estimación de pose de cuerpo completo y de manos integrada en el mismo decodificador.
- Inferencia acelerada: 1,8× más rápida que Fast SAM 3D Body para una persona y 3,1× para 16; 8,9× y 7,5× más rápida que SAM 3D Body.
- Modo `--fast` con compilación del modelo y decodificador en bf16; modo `--device cpu` para ejecución sin GPU.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente de imagen a 3D.

## Casos de uso

- Reconstrucción 3D de personas en fotografía de eventos y deportes: el modelo procesa todas las personas de una imagen en un solo lote y devuelve mallas MHR con manos incluidas, adecuado para generar avatares o análisis biomecánico a partir de una única foto.
- Captura de movimiento sin marcadores en vídeo: ejecutando UniBody fotograma a fotograma con el detector de pose, se obtienen keypoints 3D y mallas por persona; su velocidad (58 ms por persona en el modo del paper) permite pipelines casi en tiempo real.
- Telepresencia y avatares en tiempo real: la latencia reducida respecto a SAM 3D Body (58 ms frente a 490 ms por persona) y el menor consumo energético lo hacen viable en estaciones de trabajo con una sola GPU.
- Análisis ergonómico y de postura en entornos industriales: la malla de cuerpo completo con manos y pies permite medir ángulos articulares y detectar posturas de riesgo a partir de imágenes de cámara.
- Prueba virtual de ropa y accesorios: la malla MHR de 18.439 vértices en metros y espacio de cámara sirve como base para ajustar prendas o joyería sobre el cuerpo reconstruido.
- Investigación en visión por computador con recursos limitados: al requerir menos tokens de visión (984 frente a 3.072) y menos energía de GPU (2,3× a 3,3× menor), facilita experimentos de reconstrucción corporal en laboratorios con presupuesto de cómputo reducido.
- Generación de datos sintéticos para entrenamiento: las mallas y keypoints producidos sobre imágenes sin etiquetar de COCO y MPII pueden usarse como pseudoetiquetas para otros modelos de pose o de reconstrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper indica que UniBody se mantiene dentro de un margen pequeño y fijo respecto a Fast SAM 3D Body, o lo supera, en 20 métricas sobre cinco benchmarks, pero no se proporcionan los valores numéricos en la información disponible.

Sí se dispone de datos de latencia y eficiencia energética:

| Metrica | UniBody | Fast SAM 3D Body | SAM 3D Body |
|---|---|---|---|
| Latencia por persona | 58 ms | 106 ms | 490 ms |
| Aceleracion (1 persona) | 1,8× vs Fast | — | 8,9× vs SAM 3D Body |
| Aceleracion (16 personas) | 3,1× vs Fast | — | 7,5× vs SAM 3D Body |
| Energia de GPU | 2,3× a 3,3× menor | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 1,9 GB y el modelo base SAM 3D Body debe cargarse además, por lo que se recomienda una GPU con al menos 8-12 GB para inferencia en bf16 (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: no disponibles en la información; el paper reporta tiempos sobre GPU CUDA con el modo `--fast` (compilación y decodificador en bf16).
- Compatibilidad con GPU de consumo: no confirmada; el modelo requiere CUDA y funciona también en CPU (lento, según la model card).
- Opciones de despliegue: repositorio oficial de GitHub con `demo.py`, PyTorch y TorchVision; requiere además `facebook/sam-3d-body-dinov3` (checkpoint con acceso restringido) y el detector `yolo11m-pose.pt` de Ultralytics. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 58 ms por persona en el modo del paper (`--fast`, bf16); la primera llamada tarda aproximadamente un minuto por la compilación del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de vision | Latencia (1 persona) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniBody | 889 M | 984 | 58 ms | SAM License + DINOv3 License | Hugging Face (DaraV/UniBody) |
| Fast SAM 3D Body | No disponible | 3.072 | 106 ms | No disponible | GitHub (yangtiming/Fast-SAM-3D-Body) |
| SAM 3D Body | 920 M | 3.072 | 490 ms | SAM License + DINOv3 License | Hugging Face (facebook/sam-3d-body-dinov3, acceso restringido) |
| SMPLer-X-B | No disponible | No disponible | No disponible | No disponible | No disponible |

UniBody reduce los tokens de visión a aproximadamente un tercio respecto a Fast SAM 3D Body y SAM 3D Body, y es 1,8× y 8,9× más rápido que ellos respectivamente para una persona. Frente a SMPLer-X-B, mencionado en la animación comparativa de la model card, no se proporcionan datos de parámetros, licencia ni rendimiento en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre COCO y MPII, hereda la distribución y los sesgos de esas bases de datos.
- Riesgo de alucinación: no aplica en el sentido textual, pero la reconstrucción 3D puede ser inexacta en oclusiones, poses extremas o personas parcialmente visibles; el modelo se mantiene dentro de un margen fijo respecto a su profesor, no lo supera de forma general.
- Limitaciones de contexto o idioma: no es un modelo de texto; no tiene capacidades lingüísticas ni de contexto textual.
- Restricciones de licencia: se distribuye bajo la SAM License y la DINOv3 License, las mismas de SAM 3D Body y su encoder DINOv3; el uso comercial está sujeto a los términos de ambas licencias. Además, el checkpoint base `facebook/sam-3d-body-dinov3` está restringido y requiere aceptar su licencia en Hugging Face antes de descargarlo.
- Dependencias de producción: necesita el checkpoint de SAM 3D Body (que aporta el modelo de cuerpo MHR y los módulos no modificados), el detector de pose YOLO11 para localizar personas y muñecas, Python 3.12 y CUDA; en CPU funciona pero lentamente.
- La primera ejecución con `--fast` tarda aproximadamente un minuto por la compilación del modelo.
- El paper es un pre-print sin enlace publicado en el momento de la información disponible, y el modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que su validación por la comunidad es todavía incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/DaraV/UniBody
- Modelo base (SAM 3D Body, acceso restringido): https://huggingface.co/facebook/sam-3d-body-dinov3
- Codigo: https://github.com/DaraVaram/UniBody
- Pagina del proyecto: https://daravaram.github.io/UniBody/
- Fast SAM 3D Body: https://github.com/yangtiming/Fast-SAM-3D-Body
- Momentum Human Rig (MHR): https://github.com/facebookresearch/MHR
- Laboratorio: https://www.epfl.ch/labs/esl/
- Detector de pose YOLO11: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11m-pose.pt
