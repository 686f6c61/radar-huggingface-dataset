# CAPTAIN-RSLM/KnowChange-M2I

## Resumen

KnowChange-M2I es un conjunto de checkpoints de tipo mask-to-image (M2I) desarrollado por el grupo CAPTAIN-RSLM para la síntesis de datos de cambio en teledetección, presentado en el artículo "Real-World Knowledge-Guided Change Data Synthesis for Remote Sensing" (AAAI 2027). Forma parte del framework KnowChange, que combina razonamiento guiado por conocimiento visión-lenguaje con dos etapas generativas: layout-to-mask (L2M) y mask-to-image (M2I), de modo que a partir de una imagen pre-cambio, una máscara semántica y tipos de cambio deseados se generan máscaras e imágenes post-cambio plausibles.

El repositorio contiene dos componentes: un `UNet2DConditionModel` ajustado con entrada de inpainting de 9 canales (aproximadamente 3,46 GB) y un `ControlTextNetModel` personalizado con condicionamiento textual (aproximadamente 1,46 GB), sumando unos 865,9 millones de parámetros en formato safetensors dentro de un repo de 5,3 GB. Es relevante porque aborda la escasez de datos etiquetados de cambio en escenarios reales de teledetección, un cuello de botella habitual en el entrenamiento de modelos de detección de cambios binarios (BCD).

Conviene subrayar que estos checkpoints no constituyen un pipeline autónomo: requieren el código de KnowChange, un parche específico de Diffusers, un modelo base de inpainting (HySCDG) y el checkpoint complementario KnowChange-L2M, además de un backend VLM para la fase de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente con UNet2DConditionModel (inpainting de 9 canales) y ControlTextNetModel personalizado con condicionamiento textual |
| Parámetros totales | 865.925.124 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (las licencias del modelo base y de los datos de origen aplican por separado) |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`), librería `diffusers` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión latente. El componente principal es un `UNet2DConditionModel` ajustado para aceptar una entrada de inpainting de 9 canales, lo que permite condicionar la generación sobre una imagen pre-cambio y una máscara. El segundo componente es un `ControlTextNetModel`, un ControlNet específico del proyecto con condicionamiento textual que no es intercambiable con un ControlNet estándar condicionado por imagen; su uso exige el parche de Diffusers incluido en el repositorio de KnowChange.

El entrenamiento se enmarca en el framework KnowChange, donde un modelo de visión-lenguaje razona sobre los cambios plausibles a partir de conocimiento semántico y genera primero una máscara post-cambio (etapa L2M) que después se convierte en imagen (etapa M2I). El repositorio no incluye estados de optimizador ni de scheduler de learning rate, por lo que no es un estado de entrenamiento reanudable. No se han publicado en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de difusión). El artículo asociado es arXiv:2608.24263.

## Capacidades

- Generación de imágenes condicionada por máscara (mask-to-image) en el dominio de teledetección.
- Inpainting con entrada de 9 canales sobre imagen pre-cambio y máscara semántica.
- Condicionamiento textual mediante el componente ControlTextNetModel personalizado.
- Síntesis de cambios guiada por conocimiento visión-lenguaje cuando se combina con la etapa L2M y un backend VLM (Qwen, MIMO, Doubao o GLM, según los entry points del repositorio).
- Generación de pares imagen pre-cambio / imagen post-cambio para aumento de datos.
- Soporte multilingüe: no disponible (etiquetado únicamente en inglés).
- Tool calling, agentes y razonamiento multi-paso: no aplica (es un modelo generativo de imágenes, no un LLM).
- Modo de razonamiento explícito (etiquetas think): no aplica.

## Casos de uso

- Aumento de datos para detección de cambios binarios (BCD): generar pares sintéticos pre/post-cambio con máscaras controladas para equilibrar clases poco representadas en datasets reales de teledetección.
- Simulación de escenarios de cambio urbano: a partir de una imagen satelital y una máscara de zonas candidatas, sintetizar nuevas construcciones o infraestructuras para evaluar la robustez de modelos BCD frente a cambios no vistos.
- Simulación de cambios agrícolas y de cobertura del suelo: generar transiciones entre cultivos, barbechos o zonas forestales para entrenar clasificadores de uso del suelo más resistentes a variaciones estacionales.
- Evaluación de modelos de detección de cambios en condiciones controladas: crear conjuntos de prueba con cambios conocidos y localizados para medir precisión y falsos positivos de forma reproducible.
- Generación de datos para planificación y análisis de riesgos: sintetizar escenarios de cambio (por ejemplo, expansión de zonas inundadas o deforestación) a partir de máscaras semánticas para estudios de impacto.
- Investigación en modelos de difusión condicionada: usar los checkpoints como base para experimentar con inpainting de 9 canales y condicionamiento textual en el dominio de la teledetección.
- Construcción de pipelines de datos sintéticos en producción: integrar la etapa M2I con la etapa L2M y un backend VLM para generar lotes de imágenes post-cambio de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos suman aproximadamente 4,9 GB (3,46 GB de UNet más 1,46 GB de ControlNet), por lo que se requiere al menos esa cantidad de VRAM más el modelo base de inpainting HySCDG, el VAE, el text encoder y el backend VLM, lo que eleva considerablemente el requisito total.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de los componentes y el pipeline completo con VLM, se recomienda una GPU con al menos 24 GB de VRAM, aunque el dato no está confirmado por el autor.
- ¿Cabe en GPU de consumo? No disponible; los checkpoints M2I por sí solos podrían caber en GPUs de consumo de gama alta, pero el pipeline completo con el modelo base y el VLM no está documentado.
- Opciones de despliegue: el repositorio usa Python 3.10.20, PyTorch 2.4.0 y CUDA 12.1, con un parche personalizado de Diffusers (`python diffusers_patch/apply_patch.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no aplicables aquí).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, los modelos de difusión condicionada por máscara para teledetección (por ejemplo, variantes de Stable Diffusion con ControlNet o inpainting) comparten arquitectura UNet, pero no se han aportado datos de parámetros, contexto ni rendimiento de alternativas concretas en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowChange-M2I | 865,9 M | No aplica | No disponible | MIT | Hugging Face (CAPTAIN-RSLM) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un pipeline completo: el repositorio no incluye modelo base de inpainting, tokenizer, text encoder, VAE ni configuración de scheduler; hay que obtenerlos por separado (HySCDG Inpainting) y configurarlos manualmente.
- El ControlTextNetModel es específico del proyecto y no es un ControlNet estándar condicionado por imagen; requiere el parche de Diffusers del repositorio y dependencias compatibles (Python 3.10.20, PyTorch 2.4.0, CUDA 12.1).
- Para la generación completa es necesario el checkpoint KnowChange-L2M y un backend VLM (Qwen, MIMO, Doubao o GLM), lo que añade complejidad y requisitos de hardware.
- No es un modelo de detección de cambios autónomo: genera datos sintéticos, no detecta cambios por sí mismo.
- No incluye estado de optimizador ni de scheduler de learning rate; no es reanudable para entrenamiento.
- Licencia MIT para los checkpoints, pero las licencias del modelo base y los términos de los datos de origen aplican por separado y deben respetarse.
- El modelo está etiquetado únicamente en inglés y orientado a teledetección; el rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación visual: como modelo generativo, puede producir cambios poco realistas o inconsistentes con la máscara si la condición textual o la máscara son ambiguas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio muestra 0 descargas y 0 likes, lo que indica que es un lanzamiento reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/CAPTAIN-RSLM/KnowChange-M2I
- Checkpoint complementario L2M: https://huggingface.co/CAPTAIN-RSLM/KnowChange-L2M
- Dataset: https://huggingface.co/datasets/CAPTAIN-RSLM/Know-BCD-SEC-HR
- Código: https://github.com/LINGQI711/KnowChange
- Código de inferencia: https://github.com/LINGQI711/KnowChange/tree/main/Inference
- Código de entrenamiento: https://github.com/LINGQI711/KnowChange/tree/main/Train_M2I
- Entry point Qwen: https://github.com/LINGQI711/KnowChange/blob/main/Inference/scripts/KnowChange_qwen.py
- Paper: https://arxiv.org/abs/2608.24263
- Página del proyecto: https://knowchange.vercel.app/
