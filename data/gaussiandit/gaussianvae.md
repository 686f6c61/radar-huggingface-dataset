# GaussianDiT/GaussianVAE

## Resumen

GaussianVAE es el autoencoder de escenas del proyecto GaussianDiT (*GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion*), desarrollado por el grupo GaussianDiT. No es un modelo de lenguaje, sino un VAE para representaciones 3D basadas en Gaussian Splatting (3DGS): codifica una escena interior completa de 3DGS en un latente de 512 dimensiones por celda de 32 cm y lo decodifica de vuelta a gaussianas 3D. Resuelve el problema de disponer de un espacio latente compacto y espacialmente alineado sobre el que poder entrenar generadores por difusión.

El modelo tiene 249.615.705 parámetros (pesos completos según metadatos del Hub, en float32) y se publica bajo licencia MIT. Su relevancia actual radica en que habilita la generación de escenas 3D completas mediante difusión en espacio latente: los generadores GaussianDiT-B y GaussianDiT-L producen estos latentes y GaussianVAE los decodifica a nubes de gaussianas. El decodificador emplea una predicción jerárquica de ocupación (8 cm, luego 4 cm) y asigna hasta 16 gaussianas por celda de 4 cm según el contenido de cada región.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional (VAE) sobre 3D Gaussian Splatting; encoder basado en Chorus (backbone PTv3, fine-tuned) más gaussianas crudas, agrupadas en rejilla densa de 32 cm; decoder jerárquico de ocupación (8 cm → 4 cm → hasta 16 gaussianas por celda de 4 cm) |
| Parametros totales | 249.615.705 (metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica (modelo 3D, no de texto); latente de 512 dimensiones por celda de 32 cm |
| Tipos de cuantizacion | No disponible; pesos publicados en float32 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, float32) + `config.json` |

## Arquitectura y entrenamiento

GaussianVAE es un autoencoder variacional para escenas 3DGS. El encoder combina el modelo fundacional Chorus (backbone PTv3, fine-tuned) con todas las gaussianas crudas, y agrupa el resultado en una rejilla densa de 32 cm, produciendo un latente de 512 dimensiones por celda. El decoder predice primero ocupación a 8 cm, después a 4 cm, y finalmente hasta 16 gaussianas por celda de 4 cm, de modo que cada región recibe tantas primitivas como su contenido requiere (representación adaptativa a la densidad). El modelo se carga con pesos EMA en modo evaluación.

El entrenamiento empleó 6.367 escenas interiores de 3DGS procedentes de ARKitScenes, Hypersim, InteriorGS, Matterport3D, Replica, ScanNet y ScanNet++ (split full_A). El schedule fue de 350K actualizaciones en 4 GPUs (una unidad de escena por GPU y actualización), aproximadamente 640 horas-GPU en H200. Chorus permanece congelado durante las primeras 20K actualizaciones y luego se fine-tunea a 0,1× la tasa de aprendizaje; todas las tasas caen a ×0,1 en las últimas 60K actualizaciones. Optimizador AdamW con lr 2e-4, betas (0.9, 0.999), weight decay 0.01 y EMA 0.999.

## Capacidades

- Codificación de escenas interiores 3DGS a latentes espaciales de 512 dimensiones por celda de 32 cm.
- Decodificación de latentes a gaussianas 3D (medias, escalas, cuaterniones, colores y opacidades).
- Reconstrucción adaptativa a la densidad: asignación variable de hasta 16 gaussianas por celda de 4 cm.
- Exportación de latentes de un dataset completo para entrenamiento de DiT (`scripts/export_latents.py`).
- Evaluación reproducible de reconstrucción (`scripts/eval_vae.py`).
- No dispone de generación de texto, tool calling, agentes, visión 2D ni capacidades multilingües: es un componente de un pipeline de generación 3D.

## Casos de uso

- Generación de escenas 3D interiores: integrado con GaussianDiT-B o GaussianDiT-L, el VAE decodifica los latentes producidos por el generador de difusión a escenas 3DGS completas.
- Compresión de escenas 3DGS para almacenamiento o transmisión: una escena se representa como latentes de 512 dimensiones por celda de 32 cm en lugar de almacenar todas las gaussianas originales.
- Reconstrucción y limpieza de capturas: `reconstruct_source` codifica y decodifica una escena del almacén de gaussianas en mosaico, útil para normalizar o densificar capturas de ARKitScenes, ScanNet o Matterport3D.
- Preprocesado de datasets para investigación en generación 3D: `scripts/export_latents.py` codifica un dataset completo para entrenar modelos de difusión en espacio latente.
- Evaluación comparativa de autoencoders 3D: `scripts/eval_vae.py` reproduce la tabla de reconstrucción (PSNR, SSIM, LPIPS, Chamfer) frente a alternativas como GaussianGPT.
- Investigación en representaciones latentes espaciales: el latente alineado a rejilla de 32 cm sirve como espacio de trabajo para tareas condicionadas por layout o por texto en escenas interiores.

## Benchmarks y rendimiento

Reconstrucción sobre 934 escenas de test, renderizadas en 8 vistas fijas a altura de ojo (384 × 288) contra las gaussianas fuente. CD es la distancia de Chamfer entre centros de gaussianas (m²).

| Metodo | PSNR ↑ | SSIM ↑ | LPIPS ↓ | CD ×10³ ↓ |
|---|---|---|---|---|
| GaussianGPT (VQ-VAE) | 16.86 | 0.562 | 0.481 | 13.85 |
| GaussianVAE | 19.55 | 0.635 | 0.452 | 0.39 |

## Requisitos de hardware

- Pesos en float32 de 249,6 M de parámetros; el repo ocupa 1,0 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos en float32, el modelo requiere del orden de 1 GB solo para pesos, más memoria para la escena y las operaciones del backbone PTv3.
- GPU recomendadas: no disponible; el entrenamiento se realizó en H200 (640 horas-GPU en 4 GPUs).
- Compatibilidad con GPU de consumo: no disponible; el código de ejemplo usa `"cuda"`.
- Opciones de despliegue: requiere el repositorio de GaussianDiT y un checkout de Chorus en el commit `ba0cee2c` (ver `INSTALL.md`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / latente | PSNR ↑ | SSIM ↑ | LPIPS ↓ | CD ×10³ ↓ | Licencia |
|---|---|---|---|---|---|---|---|---|
| GaussianVAE | VAE 3DGS | 249,6 M | 512-d por celda de 32 cm | 19.55 | 0.635 | 0.452 | 0.39 |
| GaussianGPT | VQ-VAE 3DGS | no disponible | no disponible | 16.86 | 0.562 | 0.481 | 13.85 |

No se dispone de datos de otros autoencoders 3DGS comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente con escenas interiores de 7 datasets (ARKitScenes, Hypersim, InteriorGS, Matterport3D, Replica, ScanNet, ScanNet++); el rendimiento en exteriores u otros dominios no está documentado.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni generación de texto; debe combinarse con un generador como GaussianDiT-B/L para generar escenas.
- Dependencia de software: requiere el repositorio GaussianDiT y un checkout concreto de Chorus (`ba0cee2c`), lo que añade fricción de instalación y reproducibilidad.
- Pesos en float32: no se publican versiones cuantizadas; el consumo de memoria y el coste de inferencia no están optimizados para hardware de consumo.
- Sesgos: no disponibles en la información proporcionada; al entrenar con datasets de captura real, hereda sus sesgos de distribución (tipos de vivienda, iluminación, mobiliario).
- Riesgo de artefactos de reconstrucción: la decodificación jerárquica de ocupación puede generar gaussianas espurias o perder detalle fino en regiones de baja densidad.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero no se especifican términos adicionales sobre los datasets de entrenamiento ni sobre Chorus.
- El identificador arXiv (2612.02454) y las fechas de creación (2026) indican una publicación muy reciente; el ecosistema y la validación externa son limitados (221 descargas, 3 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/GaussianDiT/GaussianVAE
- Página del proyecto: https://gaussiandit.github.io/
- Paper: https://arxiv.org/abs/2612.02454
- Código: https://github.com/GaussianDiT/GaussianDiT
- Vídeo: https://www.youtube.com/watch?v=bdCAz1tl5cI
- Chorus (encoder base): https://github.com/GaussianWorld/Chorus
- GaussianDiT-B: https://huggingface.co/GaussianDiT/GaussianDiT-B
- GaussianDiT-L: https://huggingface.co/GaussianDiT/GaussianDiT-L
