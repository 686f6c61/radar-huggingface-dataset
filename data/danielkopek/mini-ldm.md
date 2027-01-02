# danielkopek/mini-ldm

## Resumen

Mini-LDM es un modelo de difusion latente (Latent Diffusion Model) entrenado desde cero en PyTorch para generacion de imagenes texto-a-imagen, publicado por el autor `danielkopek` y desarrollado originalmente por Rizal Dermawan (`dermawanw`). El modelo opera sobre imagenes RGB de 64×64 px que se comprimen a un espacio latente de 4×8×8 (factor de downsampling `f=8`) mediante un VAE de tipo AutoencoderKL con perdida perceptual basada en VGG16. Se entrenó de forma completa sobre el conjunto de datos Oxford-102 Flowers durante 300 epocas, condicionado mediante CLIP (`openai/clip-vit-base-patch32`) con atencion cruzada en el U-Net.

El modelo resuelve una tarea acotada: sintetizar imagenes de flores de baja resolucion (64×64) a partir de descripciones textuales, siendo un ejemplo didactico y reproducible de pipeline LDM completo (VAE + U-Net condicional + scheduler DDIM/DDPM). Su relevancia actual es limitada como modelo de produccion frente a difusores de gran escala, pero resulta util como referencia para investigacion, docencia y experimentacion con ensembles pequenos que caben en GPU de consumo. El repositorio de pesos ocupa aproximadamente 0.1 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent Diffusion Model: VAE (AutoencoderKL) + U-Net con atencion cruzada condicionada por CLIP ViT-B/32 |
| Parametros totales | no disponible (pesos: `vae.pt` 34.9 MB, `ldm.pt` 41.4 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; condicionamiento mediante CLIP ViT-B/32 con limite de 77 tokens) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch; no se han publicado variantes cuantizadas) |
| Idiomas soportados | no disponible (condicionamiento textual en ingles segun los ejemplos de la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): `vae.pt`, `ldm.pt` |

## Arquitectura y entrenamiento

Mini-LDM sigue la formulacion clasica de Latent Diffusion: un codificador VAE perceptual comprime imagenes RGB de 64×64 a latentes de 4×8×8 (`scale_factor=0.937740`), entrenado con una combinacion de perdida L1 de reconstruccion, perdida perceptual VGG16 y regularizacion KL. Sobre ese espacio latente opera un U-Net con bloques de atencion cruzada que procesan el embedding de texto generado por el codificador CLIP ViT-B/32 (`openai/clip-vit-base-patch32`). El repo publica los pesos EMA del U-Net tras 300 epocas de entrenamiento.

El dataset de entrenamiento es Oxford-102 Flowers, un conjunto de aproximadamente 8.189 imagenes de flores con 102 categorias y descripciones textuales por imagen. No se reportan en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento, la composicion completa del dataset, ni si hubo fases de ajuste fino con RLHF o DPO (no aplicables a un modelo de difusion). La innovacion tecnica es la simplicidad y reproducibilidad del pipeline completo entrenado desde cero en PyTorch, con soporte de samplers DDIM y DDPM en la evaluacion.

## Capacidades

- Generacion de imagenes de flores en resolucion 64×64 condicionada por prompt textual en ingles.
- Inferencia con guia libre de clasificador (CFG) mediante `cfg-scale` (valor recomendado 3.0).
- Muestreo con schedulers DDIM (25 y 50 pasos) y DDPM (1000 pasos), segun la evaluacion publicada.
- Compresion y reconstruccion de imagenes a traves del VAE perceptual.
- Condicionamiento textual via CLIP ViT-B/32; la longitud maxima del prompt viene limitada por el codificador CLIP.
- No soporta tool calling, function calling, agentes, vision de entrada, audio ni razonamiento multi-paso.
- Capacidad multilingue: no disponible; el condicionamiento se ha probado con prompts en ingles.

## Casos de uso

- Docencia y estudio de diffusion models: permite ejecutar un pipeline LDM completo (VAE, U-Net, scheduler) con pesos pequenos (~76 MB totales) para ilustrar cada etapa sin necesidad de recursos elevados.
- Investigacion comparativa de samplers: los checkpoints permiten reproducir la comparativa DDIM-25, DDIM-50 y DDPM-1000 y medir FID y CLIP Score de forma rapida en GPU modestas (6.4 ms/img en L4 para DDIM-25).
- Generacion de prototipos de ilustraciones florales de baja resolucion: util para pre-visualizacion rapida en cuadernos de campo botanico o interfaces de juego con estetica pixel-art.
- Aumentacion de datos para clasificadores de flores: generar imagenes sinteticas de Oxford-102 con etiquetas controladas por prompt para complementar datasets pequenos.
- Pruebas de robustez de pipelines de evaluacion FID/CLIP: el modelo publica una referencia consistente (FID ~114, CLIP Score ~29.5) util para validar implementaciones propias de metricas.
- Experimentos de decodificacion especulativa o caching de difusion: al ser un modelo pequeno y rapido (6.4 ms por imagen en L4), sirve como banco de pruebas para optimizaciones de inferencia.
- Integracion en trabajos academicos reproducibles: el codigo en GitHub, la licencia MIT y los pesos separados (VAE y LDM) facilitan la replicacion de resultados en articulos o practicas docentes.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre el split de validacion (N=1.020 imagenes, 3 seeds):

| Metodo | FID | CLIP Score | Latencia (L4) |
|---|---|---|---|
| DDIM-25 (w=3.0) | 114.20 ± 2.36 | 29.49 ± 0.10 | 6.4 ms/img |
| DDIM-50 (w=3.0) | 115.35 ± 2.63 | 29.48 ± 0.10 | 9.6 ms/img |
| DDPM-1000 (w=3.0) | 114.41 ± 1.05 | 29.47 ± 0.04 | 128.5 ms/img |
| Referencia real (val) | no disponible | 30.77 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de difusion).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (pesos totales ~76 MB), por lo que cabe en cualquier GPU moderna y tambien en CPU (con mayor latencia).
- GPU recomendadas: NVIDIA L4 (referencia reportada por el autor, 6.4 ms/img con DDIM-25), cualquier RTX de gama media-alta (RTX 3060 y superiores) y GPUs de datacenter como A100/H100, aunque son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, incluidas GTX/RTX con 4 GB de VRAM o menos, y en Apple Silicon via PyTorch MPS (no se reportan tiempos).
- Opciones de despliegue: script CLI `scripts/sample.py` distribuido en el repositorio de GitHub (`uv run python scripts/sample.py`); no se han publicado integraciones con vLLM, llama.cpp, Ollama o TGI (los difusores no usan estos runtimes). Notebook de Colab disponible en `notebooks/inference.ipynb`.
- Latencia y throughput estimados: 6.4 ms/img con DDIM-25 y 128.5 ms/img con DDPM-1000 sobre NVIDIA L4 (el throughput para DDIM-25 supera ampliamente las 100 imagenes por segundo en L4).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion | Contexto / prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mini-LDM | LDM from-scratch (U-Net + CLIP ViT-B/32) | no disponible (~76 MB en pesos) | 64×64 | CLIP ViT-B/32 (limite ~77 tokens) | MIT | Hugging Face + GitHub |
| Stable Diffusion 1.5 | LDM (U-Net + CLIP ViT-L/14) | ~860 M | 512×512 | CLIP ViT-L/14 (~77 tokens) | CreativeML Open RAIL-M | Hugging Face |
| CompVis class-conditional LDM (DDPM-LSUN) | LDM | ~274 M (U-Net) | 256×256 | Sin condicionamiento textual | MIT (mixed) | Hugging Face |
| Tiny-SD | LDM reducido entrenado en LAION | ~50 M | 64×64 | CLIP ViT-B/32 | MIT | Hugging Face |

La comparativa se basa en datos publicos de los modelos de referencia; no se han publicado resultados de benchmarks cruzados entre Mini-LDM y estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Sesgo y dominio cerrado: el modelo solo ha visto Oxford-102 Flowers, por lo que las salidas se restringen a flores y estilos compatibles con ese corpus; cualquier prompt fuera de dominio producira imagenes irrelevantes o degeneradas.
- Resolucion muy baja (64×64) y FID alto (~114), lo que indica una calidad visual inferior a difusores modernos; las imagenes no son aptas para produccion artistica real sin post-procesado o superresolucion.
- Riesgo de alucinacion visual: el conditioning CLIP es limitado y el modelo puede ignorar atributos finos del prompt (color preciso, especies especificas).
- El CLIP Score en validacion real es 30.77 frente a ~29.5 del modelo, lo que refleja una adherencia textual mejorable.
- Idiomas: no se han evaluado prompts fuera del ingles; el codificador CLIP ViT-B/32 tiene peor rendimiento en castellano y otros idiomas.
- Licencia MIT: uso comercial permitido, pero el autor no ofrece garantias sobre el rendimiento ni soporte; conviene revisar la licencia del codificador CLIP (`openai/clip-vit-base-patch32`, MIT) y la del dataset Oxford-102 Flowers (uso academico/investigacion) antes de productos comerciales.
- No se han publicado pesos cuantizados, versiones ONNX/TensorRT ni integraciones con runtimes de servido, por lo que el despliegue en produccion requiere trabajo adicional.
- Checkpoint solo de inferencia: no se distribuyen scripts de entrenamiento en el repo de Hugging Face; el codigo de training se encuentra en GitHub y puede no estar completo.
- No se han publicado evaluaciones de sesgo demografico ni de seguridad; al ser un modelo de dominio cerrado, el riesgo es bajo pero no medido.

## Enlaces

- Hugging Face: https://huggingface.co/danielkopek/mini-ldm
- Repositorio GitHub: https://github.com/dermawanw/mini-ldm
- Notebook de inferencia (Colab): https://colab.research.google.com/github/dermawanw/mini-ldm/blob/main/notebooks/inference.ipynb
- Licencia MIT: https://github.com/dermawanw/mini-ldm/blob/main/LICENSE
- Codificador CLIP ViT-B/32: https://huggingface.co/openai/clip-vit-base-patch32
- Dataset Oxford-102 Flowers: https://www.robots.ox.ac.uk/~vgg/data/flowers/102/
