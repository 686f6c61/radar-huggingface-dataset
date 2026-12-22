# HuginnAI/PornMaster-Krea2-V3.1-by-iamddtla

## Resumen

PornMaster Krea2 V3.1 es un fine-tune del modelo de difusion de imagenes Krea-2-Turbo, orientado a la generacion de contenido para adultos sin censura. Lo publica el usuario HuginnAI en Hugging Face a partir de un checkpoint original alojado en CivitAI, y el repositorio distribuye unicamente los pesos del DiT (transformer de difusion), en formatos safetensors y GGUF, sin modificar los pesos respecto al original.

El modelo pertenece a la familia de modelos de difusion de tipo DiT (Diffusion Transformer) con aproximadamente 12.800 millones de parametros, segun los metadatos del Hub. Su proposito es generar imagenes a partir de texto en ingles con estetica y anatomia ajustadas para contenido NSFW, manteniendo compatibilidad con LoRAs y con el estilo base del modelo original. Requiere modulos externos (VAE y codificador de texto) para la inferencia.

Es relevante ahora porque el ecosistema de modelos de difusion abiertos permite fine-tunes especializados que se despliegan localmente con ComfyUI y cuantizaciones GGUF, aunque su uso conlleva restricciones legales y eticas importantes que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), fine-tune de krea/Krea-2-Turbo |
| Parametros totales | 12.820.073.036 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | GGUF (cuantizaciones del repositorio) y safetensors BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | other (licencia personalizada del autor; ver limitaciones) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Krea-2-Turbo, un modelo de difusion de imagenes basado en arquitectura DiT. El repositorio contiene exclusivamente los pesos del DiT; la inferencia requiere cargar por separado el VAE (disponible en el repositorio de Comfy-Org) y un codificador de texto (el autor recomienda la version abliterated de Qwen 3 VL 4B de DreamFast).

Segun la nota del autor, el entrenamiento se ha orientado a reforzar la anatomia genital y los elementos NSFW minimizando el impacto sobre el estilo por defecto y los rasgos faciales del modelo base, con el objetivo de mantener compatibilidad con LoRAs. El autor indica que las versiones v2.5, v3.1, v4 y v5 difieren en las imagenes de entrenamiento y en los LoRAs fusionados en cada una; en concreto, v3.1 y v4 ofrecen mas poses sexuales sin LoRAs que v5. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en ingles.
- Generacion de contenido NSFW sin censura, con anatomia ajustada.
- Compatibilidad con LoRAs y con flujos de trabajo de ComfyUI.
- Flujos image-to-image (i2i) documentados por el autor.
- Control de estilos mediante nodos externos (ComfyUI-NO8D-controls).
- Control de encuadre y zoom mediante prompts de texto.
- No dispone de capacidades de lenguaje, razonamiento, codigo ni tool calling, al ser un modelo de difusion de imagenes.

## Casos de uso

- Generacion de ilustraciones para adultos en produccion local: el modelo puede integrarse en ComfyUI con el runtime ComfyUI-GGUF para generar imagenes a partir de prompts en ingles, aprovechando las cuantizaciones GGUF para reducir requisitos de VRAM.
- Creacion de personajes consistentes con LoRAs: el autor disena el checkpoint para mantener compatibilidad con LoRAs, lo que permite combinar el modelo con LoRAs de personaje para mantener coherencia visual entre imagenes.
- Flujos image-to-image: el autor publica un workflow i2i especifico que permite transformar imagenes existentes manteniendo la composicion y el estilo.
- Control de encuadre y composicion: mediante prompts de texto y nodos de control (ComfyUI-NO8D-controls) se puede dirigir el zoom y el estilo de la imagen generada.
- Investigacion sobre fine-tuning de modelos de difusion: el repositorio documenta la metodologia de fusion de LoRAs y las diferencias entre versiones (v2.5, v3.1, v4, v5), util para estudiar tecnicas de especializacion de DiT.
- Evaluacion de cuantizaciones GGUF en modelos de difusion: el repositorio distribuye cuantizaciones GGUF del DiT, lo que permite comparar calidad y rendimiento frente a BF16 en distintos niveles de cuantizacion.
- Generacion de arte conceptual para proyectos creativos con clasificacion de edad: en entornos controlados y con cumplimiento legal, el modelo puede producir material visual para proyectos de ficcion para adultos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 12.800 millones de parametros en BF16 los pesos del DiT ocupan aproximadamente 25,6 GB, por lo que se requiere mas de 24 GB de VRAM en precision completa.
- Las cuantizaciones GGUF del repositorio permiten reducir el consumo de VRAM, aunque no se especifican los niveles de cuantizacion ni sus tamanos exactos.
- GPU recomendadas: no disponible; por tamano de pesos, GPUs de gama profesional (A100, H100) o consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) son las candidatas razonables en BF16.
- Opciones de despliegue: ComfyUI con el runtime ComfyUI-GGUF (City96), segun indica el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PornMaster Krea2 V3.1 | 12.820.073.036 | no aplica (text-to-image) | sin benchmarks publicados | other | Hugging Face y CivitAI |
| Krea-2-Turbo (base) | no disponible | no aplica (text-to-image) | no disponible | no disponible | Hugging Face (krea/Krea-2-Turbo) |
| PornMaster Krea2 V4 | no disponible | no aplica (text-to-image) | no disponible | other | Hugging Face (HuginnAI/PornMaster-Krea2-V4-by-iamddtla) |
| PornMaster Krea2 V5 | no disponible | no aplica (text-to-image) | no disponible | other | CivitAI (segun la model card) |

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como nsfw, uncensored y not-for-all-audiences; su uso debe restringirse a entornos legales y con verificacion de edad.
- Riesgo legal: la generacion y distribucion de contenido sexual puede estar regulada o prohibida segun la jurisdiccion; el usuario es responsable del cumplimiento normativo.
- Licencia "other": la licencia es personalizada y no se detallan en la informacion disponible los terminos exactos para uso comercial; es necesario revisar la licencia del modelo base krea/Krea-2-Turbo y la del checkpoint original en CivitAI antes de cualquier uso comercial.
- Solo ingles: los prompts deben escribirse en ingles; no hay soporte multilingue documentado.
- Dependencias externas: el repositorio solo contiene los pesos del DiT; sin el VAE y el codificador de texto adecuados el modelo no puede ejecutarse.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar artefactos anatomicos o composiciones incoherentes, especialmente en cuantizaciones agresivas.
- Sesgos: no se documentan sesgos conocidos, pero el fine-tune esta orientado a un estilo y anatomia concretos, lo que puede limitar la diversidad de resultados.
- Versionado: el autor indica diferencias significativas entre versiones (v2.5, v3.1, v4, v5) en poses, compatibilidad con LoRAs y aparicion de liquido; v3.1 no es la version mas reciente ni la de mejor compatibilidad con LoRAs.

## Enlaces

- Hugging Face: https://huggingface.co/HuginnAI/PornMaster-Krea2-V3.1-by-iamddtla
- Modelo original en CivitAI: https://civitai.red/models/2735032/pornmaster-krea2?modelVersionId=3248918
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2/tree/main/vae
- Codificador de texto (Qwen 3 VL 4B Heretic): https://huggingface.co/DreamFast/Qwen3-VL-4b-Heretic-ComfyUI/tree/main
- Runtime ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Workflow T2I: https://civitai.red/models/2755986/pornmaster-krea2-turbo-t2i-workflow?modelVersionId=3101062
- Workflow i2i: https://civitai.red/models/2787374/pornmaster-krea2-i2i-workflow
- Controles de estilo (ComfyUI-NO8D-controls): https://github.com/no8d/ComfyUI-NO8D-controls
- Articulo sobre control de zoom: https://civitai.red/articles/32410/controlling-zoom-with-words-alone
- Version V4: https://huggingface.co/HuginnAI/PornMaster-Krea2-V4-by-iamddtla
