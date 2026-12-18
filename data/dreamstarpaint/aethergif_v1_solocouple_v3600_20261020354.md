# DreamStarPaint/AetherGIF_V1_SoloCouple_v3600_20261020354

## Resumen

AetherGIF v3600 es un modelo generativo experimental desarrollado por DreamStarPaint que propone una arquitectura de síntesis de GIF y vídeo corto basada exclusivamente en física de osciladores acoplados, sin bloques Transformer ni mecanismos de self-attention. Concretamente, sustituye la atención por sincronización de Kuramoto, el FFN por una capa de ondas estacionarias resonantes y el apilamiento de capas por un campo temporal donde la profundidad equivale a tiempo físico, complementado con annealing termodinámico y un campo de deriva (*drift field*) como única vía de información objetivo.

El modelo tiene 2.022.232 parámetros entrenables (checkpoint slim, excluyendo el codificador de texto congelado Qwen2.5-0.5B) y un códec de espectro completo con anchura D=125 (rfft2 sin truncamiento). Se entrenó de extremo a extremo sobre un único clip GIF de 3 segundos (un avatar de estilo anime) durante 2.500 pasos, alcanzando un PSNR de 19,84 dB frente al techo del códec, un coseno de fase ponderado por potencia de 0,9991 y un coseno de perfil espectral de 0,9967.

Su relevancia es estrictamente investigadora: valida de extremo a extremo una vía de generación física (ruido → osciladores → píxeles) como alternativa conceptual a la arquitectura Transformer. No es un producto text-to-GIF ni un modelo de vídeo de propósito general; la generalización entre clips distintos queda como línea abierta de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de osciladores acoplados (Kuramoto) con campo de deriva, ondas estacionarias resonantes y annealing termodinámico; sin Transformer ni self-attention |
| Parametros totales | 2.022.232 entrenables (checkpoint slim, excluye el codificador Qwen congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint PyTorch (`overfit_ckpt.pt`) |

## Arquitectura y entrenamiento

El núcleo físico (`PhysicsBlock` + `PMNNCore`) se compone de cuatro piezas: `KuramotoSync`, que realiza sincronización de fase en lugar de atención; `StandingWaveFFN`, una capa de resonancia/onda estacionaria que reemplaza al FFN; `TimeField`, donde la profundidad de la red equivale a tiempo físico; y `DriftField`, la única vía por la que entra información del objetivo. El códec GIF (`gif_codec.py`) es determinista y sin parámetros, y mapea entre GIF y campo de osciladores usando el espectro rfft2 completo con D=125. La configuración Plan D emplea una γ aprendible única, μ por bloque y por canal, y una recursión de amplitud OU en dominio logarítmico. El campo de deriva usa logsumexp por chunks y gradient checkpointing para que N=6.144 osciladores quepan en 4 GB de VRAM.

El entrenamiento es un sobreajuste de un solo ejemplo: 2.500 pasos sobre el clip `3D87B14FBB731ED3A948AC6DD9EA6EBC.gif`, con un log de smoke test de 150 pasos. Respecto a v2500, v3600 es una ablación limpia: solo cambia la anchura del códec de D=64 (espectro truncado) a D=125 (espectro completo), manteniendo idéntico el resto del código físico, la pérdida y el schedule del optimizador. El codificador de texto Qwen2.5-0.5B está congelado y es opcional; las ejecuciones reportadas lo omiten. No se documenta RLHF, DPO ni datos de entrenamiento más allá del clip único.

## Capacidades

- Reconstrucción de un clip GIF de 3 segundos mediante generación física desde ruido hasta píxeles.
- Tareas declaradas en la model card: image-to-video e image-to-image.
- Salida en formato GIF y vídeo corto mediante el códec determinista sin parámetros.
- Condicionamiento por texto opcional a través de un codificador Qwen2.5-0.5B congelado (no usado en los resultados reportados).
- Diagnóstico termodinámico interno (U, S, F, r) sin gradientes.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Validación de arquitecturas alternativas a Transformer: el modelo sirve como banco de pruebas reproducible para comprobar si una pila de osciladores acoplados puede aprender una trayectoria de generación completa sin atención, usando el checkpoint de 2.022.232 parámetros como ancla de reproducibilidad.
- Estudio de truncamiento espectral en códecs: los scripts `verify_dmodel_ceiling.py` y `diag_grid_source.py` permiten comparar D=64, D=100 y D=125 y localizar artefactos de rejilla LED atribuidos al truncamiento del espectro.
- Investigación en sincronización de Kuramoto aplicada a generación: el módulo `kuramoto_sync.py` puede aislarse para experimentos de sincronización de fase como sustituto de atención en tareas de menor escala.
- Reproducción académica en hardware modesto: todo el pipeline de entrenamiento (2.500 pasos) y evaluación cabe en una GPU de portátil con 4 GB de VRAM (RTX 3050), lo que facilita la replicación en entornos docentes o de laboratorio.
- Evaluación en dominio espacial: `eval_generalize.py` calcula métricas de desviación estándar, frontera, Sobel y PSNR para analizar la fidelidad de la reconstrucción frente al techo del códec.
- Prototipado de códecs GIF deterministas: `gif_codec.py` es un códec sin parámetros que puede reutilizarse para convertir GIF a campo de osciladores y viceversa en experimentos de compresión o análisis espectral.

## Benchmarks y rendimiento

| Metrica | Valor (2.500 pasos) |
|---|---|
| Loss | 0,0041 |
| Coseno de fase | 0,9885 |
| Coseno de fase ponderado por potencia (wcos) | 0,9991 |
| cos_eff | 0,9985 |
| Coseno de perfil espectral (profile_cos) | 0,9967 |
| PSNR (criterio clamp) | 19,84 dB frente al techo del códec |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: entrenado y evaluado en una RTX 3050 con 4 GB; el logsumexp por chunks y el gradient checkpointing del campo de deriva permiten encajar N=6.144 osciladores en 4 GB.
- GPU recomendadas: RTX 3050 (4 GB) como mínimo documentado; cualquier GPU consumer con 4 GB o más es suficiente para inferencia y entrenamiento de este tamaño.
- Inferencia en CPU: funciona, pero es lenta según la model card.
- Despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la ejecución es mediante scripts PyTorch (`python scripts/overfit.py 2500`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (generación física basada en osciladores sin Transformer) en la información disponible.

## Limitaciones y advertencias

- Es un experimento de sobreajuste de un único ejemplo: no generaliza entre clips distintos, y la generalización queda explícitamente como línea abierta de investigación.
- No es un producto text-to-GIF ni un modelo de vídeo de propósito general.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta; el checkpoint reportado es el archivo `overfit_ckpt.pt`.
- Los scripts `verify_dmodel_ceiling.py` y `eval_generalize.py` contienen rutas de dataset codificadas (`D:/AetherGIF-V1/...`), lo que requiere ajuste manual para usuarios externos.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está validado para producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; el entrenamiento con un solo clip implica un sesgo extremo hacia ese contenido.
- El etiquetado de la model card mezcla `domain: nlp` con tareas de imagen y vídeo, lo que puede inducir a confusión sobre su ámbito real.
- Longitud de contexto e idiomas soportados no están disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherGIF_V1_SoloCouple_v3600_20261020354
