# AbstractPowered/lucia-diffusion-chicken-run-768-edit

## Resumen

Lucia Diffusion Chicken-Run 768-edit es un modelo de edición de imagen basado en un Diffusion Transformer (DiT) con flujo rectificado (rectified flow), desarrollado por AbstractPowered. Se trata de un fine-tuning del modelo base `lucia-diffusion-chicken-run-768` (711,33 M de parámetros) al que se le añade un módulo de contexto de referencia (`RefContextEditOrgan`) de 6,3 M de parámetros y un controlador de cámara 5D continuo, alcanzando 717,6 M de parámetros totales. El modelo resuelve el problema de la edición localizada de escenas con preservación de identidad y control de cámara en 3D, usando un esquema de doble marco (dual-frame) con RoPE axial 2D que procesa conjuntamente la imagen objetivo y la imagen de referencia.

La relevancia de este checkpoint radica en que demuestra edición relacional dirigida de 4 vías con bloqueo quirúrgico de píxeles en segundo plano (L1 de fondo localizado de 0,0271 en validación) y generalización zero-shot a 768×768 pese a haberse entrenado a 512 px. Es un prototipo publicado "tal cual" (as-is) bajo licencia Apache 2.0, con transparencia explícita sobre sus regresiones conocidas: deriva en generación texto-a-imagen pura cuando no se pasa imagen de referencia, y eliminación incompleta de objetos dominantes en primer plano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flujo rectificado (rectified flow), doble marco (dual-frame) y RoPE axial 2D |
| Parametros totales | 717.635.097 (717,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (modelo de imagen; no hay datos de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lucia-diffusion-chicken-run-768` v1.1 (711,33 M de parámetros) y le añade un módulo `RefContextEditOrgan` de 6.305.792 parámetros (+0,89 %), junto con un controlador de cámara 5D continuo parametrizado como `[sin(az), cos(az), sin(el), cos(el), dist_factor]` y un esquema de RoPE axial 2D de doble marco (`[h_tgt; h_ref]`) sin latencia. La arquitectura es un Diffusion Transformer con flujo rectificado, orientado a edición de escena image-to-image con conciencia 3D.

El fine-tuning se realizó sin LoRA (pesos descongelados) sobre 44.802 pares de edición relacional dirigida de 4 vías, con licencia pura Apache y resolución 512 px multi-aspecto. Los datasets citados son `train-lucia-diffusion-chicken-run-512`, `train-lucia-diffusion-chicken-run-768` y `qwen-image-edit-extractions-prep`. El autor documenta 3.500 pasos de entrenamiento solo de edición sin replay en vivo de texto-a-imagen, lo que explica la deriva observada en T2I puro. No se documenta RLHF ni DPO (es un modelo de difusión, no un LLM).

## Capacidades

- Edición de imagen localizada con bloqueo quirúrgico de píxeles en segundo plano (L1 de fondo localizado de 0,0271; mejores filas entre 0,0163 y 0,0188).
- Edición relacional dirigida de 4 vías sobre pares de imágenes (imagen objetivo + imagen de referencia).
- Control de cámara 5D continuo: órbitas de cámara en 3D con azimut, elevación y factor de distancia (órbitas de +45°, 90°, 180° y vista de pájaro) preservando identidad del sujeto.
- Re-posicionamiento 3D de brazos y partes del cuerpo.
- Generalización zero-shot a 768×768 pese a entrenamiento a 512 px.
- Ruta de código T2I de un solo marco bit-exacta cuando `x_ref=None`.
- Corrige artefactos conocidos como manos flotantes extra y fugas de color selectivo (caso "Tri-X red-apple").
- Carga mediante `AutoModel` de transformers con `trust_remote_code=True`.
- No se documenta soporte de tool calling, agentes, multi-step reasoning ni capacidades multilingües (es un modelo de imagen).

## Casos de uso

- Edición de producto en comercio electrónico: sustituir el fondo o recolorear un objeto manteniendo el producto intacto, aprovechando el bloqueo de píxeles en segundo plano (L1 de 0,0271) para evitar cambios no deseados en la zona no editada.
- Rotación de cámara en previsualización 3D de personajes: generar vistas de un personaje desde ángulos de +45°, 90° o 180° mediante el controlador 5D, manteniendo la identidad del sujeto para fichas de producto o assets de videojuego.
- Corrección de artefactos en pipelines de generación: eliminar manos flotantes extra o fugas de color selectivo en imágenes ya generadas, usando el modelo como paso de post-procesado image-to-image.
- Edición relacional de escenas en flujos de trabajo creativos: aplicar instrucciones del tipo "mueve el objeto A junto al B" mediante pares de referencia, adecuado para herramientas de edición asistida en estudios de diseño.
- Re-posicionamiento de poses en animación: re-posicionar brazos o extremidades de un personaje en 3D preservando la identidad, útil para ajustes de keyframes en preproducción.
- Prototipado de edición a 768×768 sin reentrenamiento: aprovechar la generalización zero-shot a 768 px para generar variantes de mayor resolución en fase de exploración, aceptando las limitaciones documentadas.
- Investigación en modelos de difusión con control 3D: usar el checkpoint y su `anchor_pack/` (400 anclas estratificadas de edición dual-frame y cámara 5D) como banco de pruebas reproducible para experimentos de edición relacional.

## Benchmarks y rendimiento

Los únicos datos cuantitativos publicados en la información disponible son métricas internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a un modelo de imagen):

| Metrica | Valor |
|---|---|
| L1 de fondo localizado en validación (held-out) | 0,0271 |
| Mejores filas de L1 de fondo localizado | 0,0163–0,0188 |
| Pares de edición de entrenamiento | 44.802 |
| Pasos de entrenamiento solo de edición | 3.500 |
| Parámetros añadidos sobre el base | 6.305.792 (+0,89 %) |
| Resolución de entrenamiento | 512 px multi-aspecto |
| Resolución de generalización zero-shot | 768×768 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 717,6 M de parámetros en bfloat16 el peso ocupa aproximadamente 1,4 GB, más overhead de activaciones y el módulo de edición. El repo completo pesa 2,9 GB.
- GPU recomendadas: no documentadas por el autor. Por tamaño, el modelo cabe en GPUs consumer de gama media-alta (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en bfloat16, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: `AutoModel.from_pretrained(..., trust_remote_code=True)` de transformers con `dtype=torch.bfloat16` en CUDA; el autor proporciona `example_inference.py` y `GETTING_STARTED.md`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El autor referencia únicamente su modelo base `AbstractPowered/lucia-diffusion-chicken-run-768` (711,33 M de parámetros, T2I puro y generación 3D) como alternativa para generación texto-a-imagen sin edición. No se dispone de datos de otros modelos de edición de imagen comparables (parámetros, contexto, rendimiento, licencia) en la información proporcionada.

## Limitaciones y advertencias

- Deriva en T2I puro (`t2i_replay=OFF`): al entrenar 3.500 pasos solo de edición sin replay en vivo, la generación texto-a-imagen a 768 px sin imagen de referencia (`x_ref=None`) deriva hacia tonos más claros y pastel, y los blobs orgánicos 3D (gato, cachorro) adquieren artefactos de rejilla rosa. El autor recomienda usar el modelo base para T2I puro hasta que exista una versión `edit v1` con 25–30 % de replay.
- Eliminación de objetos dominantes en primer plano: la operación `spatial_remove` solo representó el 1,6 % de los pares brutos en `v0`, por lo que borrar un objeto héroe prominente (por ejemplo, "Remove ONLY the red apple") se queda corto (`dSrc = 0.025–0.036`).
- Órbitas extremas: las órbitas de 90° o +60° pueden comprimir brevemente proporciones estilizadas de anime o whimsical antes de la esfera de 18 ángulos de la Wave 4.
- Transferencia de estilo Claymation no anime: sutil antes del paquete de estilo de 24 arquetipos y 9 ejes de la Wave 5.
- Riesgo de alucinación visual y artefactos: el modelo se publica "as-is" sin garantía de ausencia de artefactos visuales; el autor declara explícitamente que no asume responsabilidad por daños derivados del uso.
- Licencia Apache 2.0: permite uso comercial, redistribución y fine-tuning, pero el autor descarga toda responsabilidad sobre el usuario, incluidas futuras versiones.
- Idiomas: no disponible; al ser un modelo de imagen no hay datos de cobertura lingüística para prompts de texto.
- Requiere `trust_remote_code=True` por tratarse de código personalizado (`custom_code`), lo que implica ejecutar código del autor en el entorno de inferencia.
- Sin datos de benchmarks estándar ni de cuantizaciones soportadas, lo que dificulta evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-768-edit
- Modelo base (T2I + 3D): https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-768
- Dataset de entrenamiento 512: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-512
- Dataset de entrenamiento 768: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-768
- Dataset de extracciones de edición: https://huggingface.co/datasets/AbstractPhil/qwen-image-edit-extractions-prep
- Documentación de inicio: `GETTING_STARTED.md` (en el repositorio del modelo)
- Documentación de entrenamiento: `TRAINING.md` (en el repositorio del modelo)
- Script de ejemplo: `example_inference.py` (en el repositorio del modelo)
- Anchor pack: `anchor_pack/` (en el repositorio del modelo)
