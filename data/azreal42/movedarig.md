# Azreal42/MoveDaRig

## Resumen

MoveDaRig es un modelo de estimación de pose 3D articulada agnóstica al rig, desarrollado por Azreal42 y construido sobre un backbone DINOv3 ViT-S/16. Su propósito no es generar texto, sino recuperar animación esquelética 3D sobre personajes 3D ya rigados a partir de vídeo estéreo calibrado o monoculo, en régimen zero-shot: no requiere entrenamiento por activo ni plantillas esqueléticas fijas. Resuelve el problema clásico de motion capture sobre mallas arbitrarias, donde cada personaje tiene una topología y un esqueleto distintos.

El repositorio contiene tres artefactos de pesos: el modelo estéreo base (`model.safetensors`, 44,56 M de parámetros en FP32), el modelo unificado estéreo + monocular recomendado (`model_p4_mono.safetensors`, 56,89 M en FP32) que añade un prior cinemático (`RigAgnosticJointPrior`) y decodificación en un paso vía IFT, y un codificador temporal V-JEPA 2.1 ViT-B/16 congelado (`vjepa21_vitb16.safetensors`, 86,4 M) convertido desde el checkpoint MIT de Meta.

La relevancia actual reside en que combina dos backbones de Meta (DINOv3 y V-JEPA 2.1) con un runtime de inferencia propio en Rust puro y CUDA, y publica resultados sobre un split ciego de 352 rigs no vistos y 5.632 poses. Es un modelo de nicho, con solo 2 descargas en el momento de la consulta, orientado a pipelines de animación y captura de movimiento, no a tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-S/16 fine-tuneado + cabeza `NocsPoseNet` + `RigAgnosticJointPrior`; codificador temporal V-JEPA 2.1 ViT-B/16 congelado |
| Parametros totales | 44,56 M (`model.safetensors`); 56,89 M (`model_p4_mono.safetensors`); 86,4 M (V-JEPA 2.1 ViT-B/16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión y pose, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP32 |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | DINOv3 License para los pesos MoveDaRig; MIT para `vjepa21_vitb16.safetensors` |
| Formato de pesos | safetensors + JSON de configuración |

## Arquitectura y entrenamiento

MoveDaRig parte de un DINOv3 ViT-S/16 inicializado desde `facebook/dinov3-vits16-pretrain-lvd1689m` y sometido a fine-tuning progresivo. Sobre ese backbone se monta `NocsPoseNet`, que predice representaciones NOCS (Normalized Object Coordinate Space) para localizar articulaciones en el espacio canónico del personaje, y un `RigAgnosticJointPrior` que aporta un prior cinemático para el caso monocular. La variante `model_p4_mono.safetensors` unifica estéreo y monocular y emplea decodificación en un paso mediante IFT (implicit function theorem), lo que evita iteraciones en el solver. El pipeline incorpora además un codificador temporal V-JEPA 2.1 ViT-B/16 congelado para la componente de vídeo.

El entrenamiento se realizó sobre un conjunto con split sellado de test (352 rigs no vistos, 5.632 poses) que el autor declara nunca tocado durante entrenamiento ni selección de modelo. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable a este tipo de modelo). La innovación destacable es la rig-agnosticidad zero-shot: el modelo generaliza a esqueletos arbitrarios sin plantilla fija ni entrenamiento por activo, apoyándose en NOCS y en el prior cinemático para el caso monocular.

## Capacidades

- Estimación de pose 3D articulada sobre personajes 3D rigados arbitrarios (rig-agnostic).
- Funcionamiento en estéreo calibrado (`V = 2`) y en monoculo (`V = 1`).
- Recuperación de animación esquelética directamente en formato de predicciones JSON exportables.
- Generalización zero-shot a rigs no vistos, incluidos bípedos no vistos.
- Predicción de coordenadas NOCS por articulación.
- Soporte de solver con decodificación en un paso (IFT) en la variante `p4_mono`.
- Codificador temporal V-JEPA 2.1 ViT-B/16 para la componente de vídeo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- Capacidades multilingües: no aplicable.

## Casos de uso

- Captura de movimiento sobre personajes existentes: dado un personaje 3D ya rigado y vídeo estéreo calibrado, MoveDaRig recupera la animación esquelética sin reentrenar por activo, gracias a su naturaleza rig-agnostic y a los 0,0290 de error J3D normalizado en estéreo.
- Animación desde vídeo monoculo: con la variante `model_p4_mono` y el prior cinemático, se puede animar un personaje a partir de una sola cámara, útil cuando no hay configuración estéreo disponible (J3D normalizado 0,0785).
- Previsualización rápida en pipelines de producción: el runtime en Rust + CUDA permite ejecutar `movedarig infer` sobre manifiestos de observaciones y obtener `predictions.json` para integrarlo en herramientas de DCC.
- Retargeting implícito entre personajes: al no depender de plantilla esquelética fija, el mismo modelo sirve para distintos rigs de un estudio sin ajuste por asset.
- Investigación en pose estimation: el split ciego y las métricas publicadas (J3D, rotación no-root, beat-identity, IoU, PCK@5%) permiten usarlo como baseline reproducible.
- Evaluación de generalización a bípedos no vistos: el subconjunto de 23 rigs bípedos con 100% de beat-identity en estéreo lo hace adecuado para validar robustez ante morfologías nuevas.
- Prototipado de motion capture de bajo coste: al caber en una sola GPU consumer por su tamaño (decenas de millones de parámetros), sirve para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados del split ciego (352 rigs no vistos, 5.632 poses, pesos v1 congelados, solver v3):

| Configuracion | J3D medio (norm) | J3D mediana | Rot no-root | Beat-identity | IoU primer plano | PCK@5% |
|---|---:|---:|---:|---:|---:|---:|
| Estéreo (V = 2) | 0,0290 | 0,0215 | 21,11° | 87,5% | 0,9916 | 92,2% |
| Monocular (V = 1) | 0,0785 | 0,0620 | 22,70° | 88,9% | 0,9915 | 72,5% |
| Bípedos no vistos, estéreo | 0,0229 | 0,0209 | 20,30° | 100% | 0,9885 | 94,4% |
| Bípedos no vistos, monocular | 0,0725 | 0,0659 | 22,32° | 100% | 0,9883 | 72,5% |

No se han publicado en la información disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K), por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos FP32 de 44,56 M a 86,4 M de parámetros, el modelo completo cabe holgadamente en GPUs consumer (del orden de pocos cientos de MB de pesos).
- GPU recomendadas: no especificadas por el autor; el runtime requiere CUDA, por lo que se necesita GPU NVIDIA.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; no se detallan modelos concretos.
- Opciones de despliegue: runtime propio en Rust + CUDA (`movedarig download` / `movedarig infer`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoveDaRig | 44,56 M / 56,89 M (+ V-JEPA 2.1 86,4 M) | no aplica | Pose 3D rig-agnostic zero-shot | DINOv3 License / MIT (V-JEPA) | Hugging Face + GitHub |
| Modelos de motion capture con plantilla esquelética fija | no disponible | no aplica | Pose con esqueleto predefinido | variable | no disponible |
| Estimadores de pose 2D/3D genéricos (p. ej. basados en ViT) | no disponible | no aplica | Keypoints humanos | variable | no disponible |

No se dispone en la información proporcionada de comparativas numéricas con alternativas concretas de la misma categoría; los datos de la tabla de benchmarks son internos al modelo.

## Limitaciones y advertencias

- Modelo de nicho con muy baja adopción (2 descargas, 0 likes en el momento de la consulta); no hay validación externa independiente.
- Requiere personaje 3D ya rigado y, en modo estéreo, calibración de cámara; el modo monocular degrada notablemente la precisión (J3D 0,0785 frente a 0,0290, PCK@5% 72,5% frente a 92,2%).
- Error de rotación no-root en torno a 21-23°, relevante para animación de alta fidelidad.
- Licencia DINOv3 License (Meta) para los pesos MoveDaRig: impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El codificador V-JEPA 2.1 se distribuye bajo MIT, pero su uso conjunto con los pesos DINOv3 queda sujeto a la licencia más restrictiva.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de predicciones plausibles pero incorrectas en rigs muy alejados de la distribución de entrenamiento.
- No se detalla la composición del dataset de entrenamiento ni posibles sesgos morfológicos; la generalización a rigs no bípedos o muy atípicos no está cuantificada.
- Dependencia de un runtime propio en Rust + CUDA; no hay integración con ecosistemas estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Azreal42/MoveDaRig
- Repositorio y runtime (Rust + CUDA): https://github.com/Azreal42/MoveDaRig
- Arquitectura técnica y benchmarks: https://azreal42.github.io/MoveDaRig/
- Demos zero-shot: https://azreal42.github.io/MoveDaRig/demos.html
- Modelo base DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Checkpoint original V-JEPA 2.1 ViT-B/16: https://dl.fbaipublicfiles.com/vjepa2/vjepa2_1_vitb_dist_vitG_384.pt
