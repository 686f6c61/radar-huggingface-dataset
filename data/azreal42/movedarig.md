# Azreal42/MoveDaRig

## Resumen

MoveDaRig es un modelo de estimación de pose 3D articulada y captura de movimiento para personajes 3D con esqueleto arbitrario ("rig-agnostic"), desarrollado por Azreal42. A diferencia de los sistemas tradicionales de motion capture que requieren plantillas esqueléticas fijas o entrenamiento por activo, MoveDaRig recupera animación esquelética 3D sobre personajes con rigging arbitrario a partir de vídeo calibrado estéreo o monoculares en régimen zero-shot, sin entrenamiento por activo ni plantillas de esqueleto predefinidas.

El modelo se construye sobre un backbone DINOv3 ViT-S/16 afinado progresivamente (inicializado desde `facebook/dinov3-vits16-pretrain-lvd1689m` de Meta AI) y combina dos cabeceras: `NocsPoseNet` para la predicción de pose en espacio NOCS y `RigAgnosticJointPrior` para el prior cinemático agnóstico al rig. El checkpoint recomendado `model_p4_mono.safetensors` integra estéreo y monocular en un único modelo de 56,89 M de parámetros en FP32, con un paso de IFT (implicit function theorem) y refinamiento temporal para sombras proyectadas y movimiento rápido.

La relevancia actual reside en su enfoque rig-agnostic: permite animar personajes con topologías esqueléticas no vistas durante el entrenamiento (bípedos, cuadrúpedos, criaturas aladas) sin reentrenamiento, lo que reduce drásticamente el coste de pipelines de animación y captura de movimiento. El runtime de inferencia está implementado en Rust puro con CUDA, y los pesos se distribuyen bajo la licencia DINOv3 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-S/16 afinado + cabeceras NocsPoseNet y RigAgnosticJointPrior; encoder temporal V-JEPA 2.1 ViT-B/16 congelado |
| Parametros totales | 56,89 M (FP32) en `model_p4_mono.safetensors`; 44,56 M en `model.safetensors` (estéreo sin prior monocular); 86,4 M en `vjepa21_vitb16.safetensors` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en FP32) |
| Idiomas soportados | No disponible (modelo de visión, no lingüístico) |
| Licencia | DINOv3 License (pesos MoveDaRig); MIT License para `vjepa21_vitb16.safetensors` |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MoveDaRig combina un backbone de visión DINOv3 ViT-S/16 (inicializado desde el checkpoint preentrenado de Meta y afinado progresivamente) con dos módulos de predicción: `NocsPoseNet`, que estima la pose en espacio NOCS (Normalized Object Coordinate Space), y `RigAgnosticJointPrior`, un prior cinemático que no depende de una plantilla esquelética concreta. El checkpoint `model_p4_mono.safetensors` unifica las rutas estéreo y monocular en un único modelo con un paso de IFT (implicit function theorem), y añade refinamiento temporal para rechazo de sombras proyectadas en estudio y consistencia en movimiento rápido. El encoder temporal V-JEPA 2.1 ViT-B/16 se incluye congelado (convertido desde el checkpoint `vjepa2_1_vitb_dist_vitG_384.pt` de Meta, rama `ema_encoder`).

El entrenamiento se realizó sobre un split sellado de validación y prueba (352 rigs no vistos, 5.632 poses) que nunca se tocó durante el entrenamiento ni la selección de modelo. La evaluación blind-test se ejecutó con los pesos v1 congelados y el solver v3. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de visión).

## Capacidades

- Estimación de pose 3D articulada rig-agnostic sobre personajes 3D con esqueleto arbitrario, en régimen zero-shot.
- Captura de movimiento desde vídeo calibrado estéreo (V = 2) o monocular (V = 1).
- Recuperación de animación esquelética sobre bípedos, cuadrúpedos y criaturas aladas (32 articulaciones) sin reentrenamiento.
- Predicción de pose en espacio NOCS y prior cinemático agnóstico al rig.
- Refinamiento temporal para consistencia en movimiento rápido y rechazo de sombras proyectadas.
- Inferencia mediante runtime propio en Rust puro con CUDA (CLI `movedarig`).
- Soporte de descarga reproducible con pinning de revisión y verificación SHA-256.
- No soporta tool calling, agentes, ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Animación de personajes en producción: dado un personaje 3D con rigging arbitrario y un vídeo de referencia, MoveDaRig recupera la animación esquelética sin necesidad de una plantilla esquelética fija, lo que elimina el paso de retargeting manual por activo.
- Captura de movimiento de bajo coste con cámara monocular: el checkpoint `model_p4_mono.safetensors` permite extraer movimiento desde un único vídeo calibrado, adecuado para estudios pequeños o creadores individuales sin equipos de captura profesionales.
- Captura estéreo de alta precisión: con dos vistas calibradas se obtiene un error J3D normalizado de 0,0290 y PCK@5% de 92,2%, apropiado para pipelines de animación que requieren fidelidad en la trayectoria de las articulaciones.
- Animación de criaturas no humanoides: el modelo maneja cuadrúpedos (22 articulaciones) y criaturas aladas (32 articulaciones) con resultados medidos (p. ej. 1,656 cm en estéreo para aladas), útil en videojuegos y cine con fauna o criaturas fantásticas.
- Previsualización rápida en pipelines de VFX: el runtime Rust + CUDA permite integrar la inferencia en herramientas de previsualización sin dependencias de Python, reduciendo la latencia de iteración.
- Reconstrucción de movimiento desde material de archivo: al ser rig-agnostic y funcionar en monocular, permite extraer animación de vídeos existentes para reutilizarla sobre nuevos personajes.
- Investigación en pose estimation: la separación entre backbone DINOv3 y cabeceras permite reutilizar el modelo como baseline para experimentos de pose 3D rig-agnostic.

## Benchmarks y rendimiento

Resultados de blind test sobre 352 rigs no vistos y 5.632 poses (pesos v1 congelados `8c62c4b5…`, solver v3):

| Configuracion | Mean J3D (norm) | Median J3D | Non-root Rot | Beat-Identity | Fg IoU | PCK@5% |
|---|---:|---:|---:|---:|---:|---:|
| Estéreo (V = 2) | 0,0290 | 0,0215 | 21,11° | 87,5% | 0,9916 | 92,2% |
| Monocular (V = 1, P1+P3+P4 + Aniso LM) | 0,0785 | 0,0620 | 22,70° | 88,9% | 0,9915 | 72,5% |
| Subconjunto bípedo no visto (23 rigs, estéreo / mono) | 0,0229 / 0,0725 | 0,0209 / 0,0659 | 20,30° / 22,32° | 100% / 100% | 0,9885 / 0,9883 | 94,4% / 72,5% |

Refinamientos del checkpoint actual `model_p4_mono.safetensors` (`bd9cda0f…`) sobre `val155[30:]` (125 rigs): estéreo J3D 0,02534 → 0,02514 y PCK@5% 93,63% → 93,90%; monocular 0,07320 → 0,07311. Criatura alada 32j en estéreo: 1,656 cm (cola −27,3%). Cuadrúpedo 22j monocular frontal: 7,44 → 7,33 cm (PCK@5cm +11,1%).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos suman aproximadamente 0,75 GB en FP32 (227,63 MB + 347,35 MB + 178,28 MB), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA; el runtime está implementado en Rust + CUDA. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño reducido de los pesos (menos de 1 GB en FP32).
- Opciones de despliegue: runtime propio en Rust puro con CUDA (CLI `movedarig`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos de pose estimation rig-agnostic. Como referencia de la categoría, el modelo se apoya en DINOv3 ViT-S/16 y V-JEPA 2.1 ViT-B/16 de Meta, pero no se ofrecen tablas comparativas frente a alternativas como SMPL-based pipelines u otros estimadores de pose 3D.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoveDaRig (`model_p4_mono`) | 56,89 M | No aplica | J3D estéreo 0,0290; mono 0,0785 | DINOv3 License | Hugging Face + Rust CLI |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere vídeo calibrado (cámaras con parámetros intrínsecos/extrínsecos conocidos) para el modo estéreo; el monocular tiene mayor error (J3D 0,0785 frente a 0,0290 en estéreo).
- El rendimiento en monocular cae notablemente en PCK@5% (72,5% frente a 92,2% en estéreo).
- El modelo está especializado en pose 3D y animación; no es un modelo de lenguaje y no soporta texto, tool calling ni agentes.
- Licencia DINOv3 License para los pesos MoveDaRig: es necesario revisar los términos de Meta antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El encoder V-JEPA 2.1 ViT-B/16 se distribuye bajo MIT, pero su uso conjunto con los pesos DINOv3 queda sujeto a la licencia DINOv3.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí existe riesgo de predicciones de pose incorrectas en oclusiones severas, movimientos muy rápidos o rigs con topologías muy alejadas de las vistas en entrenamiento.
- No se especifican sesgos demográficos ni de otro tipo en la información disponible.
- El recuento de parámetros del Hub está sin verificar; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El proyecto tiene pocas descargas (48) y 0 likes en el momento de la consulta, lo que sugiere adopción temprana y menor validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Azreal42/MoveDaRig
- Repositorio del runtime (Rust + CUDA): https://github.com/Azreal42/MoveDaRig
- Arquitectura técnica y benchmarks: https://azreal42.github.io/MoveDaRig/
- Demos zero-shot: https://azreal42.github.io/MoveDaRig/demos.html
- Modelo base DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Checkpoint V-JEPA 2.1 ViT-B/16 (Meta): https://dl.fbaipublicfiles.com/vjepa2/vjepa2_1_vitb_dist_vitG_384.pt
