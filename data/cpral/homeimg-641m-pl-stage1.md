# cpral/HomeIMG-641M-PL-stage1

## Resumen

HomeIMG-641M-PL-stage1 es un modelo de generación de imágenes texto-a-imagen de 641,1 millones de parámetros desarrollado por el usuario cpral. Se trata del primer paso de un proyecto personal que entrena un generador de imágenes de 256×256 desde cero sobre 8 tarjetas gráficas domésticas (RTX 3090 Ti), sin partir de un modelo preentrenado de difusión. La relevancia de esta versión concreta radica en que introduce el bilingüismo polaco-inglés: el denoiser es idéntico al de la versión anterior (HomeIMG-641M-epoch15), pero se sustituye el codificador de texto por un modelo de lenguaje MoE polaco-inglés de 4B (Poziomka-Baza) congelado, al que se le añade un refiner de 72,1M entrenado desde cero.

El modelo emplea una arquitectura de transformer de difusión (DiT) con flow matching rectificado, 6 bloques de anchura 2560 y 20 cabezas de atención, con cross-attention hacia un espacio de texto de 1280 dimensiones. El decodificador VAE es el de FLUX.2 small, con latentes de 128×16×16. El contexto de prompt admite hasta 255 tokens y los idiomas soportados son polaco e inglés.

Esta es la etapa 1 de 2: solo se entrenó el refiner que traduce las representaciones de Poziomka al espacio que el denoiser congelado ya conocía, con un 50% de los prompts en polaco. La etapa 2 entrenará el modelo completo. La licencia es Apache 2.0 y el repositorio incluye todos los pesos necesarios para inferencia (unos 8 GB de VRAM).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching rectificado; text encoder MoE con refiner transformer |
| Parámetros totales | 641.104.896 (denoiser); refiner 72,1M; text encoder Poziomka-Baza 4B (congelado) |
| Parámetros activos | Aproximadamente 450M en el text encoder (8 de 32 expertos activos por token) |
| Longitud de contexto | Hasta 255 tokens de prompt |
| Tipos de cuantización | Pesos de expertos del text encoder en int8 (escala por experto y columna); resto en bf16 |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers) |
| Resolución de imagen | 256×256 |
| Bloques del denoiser | 6 bloques, anchura 2560, 20 cabezas, SwiGLU 6912, cross-attention a texto de 1280 |
| Refiner | 4 bloques transformer bidireccionales, anchura 1280, 20 cabezas q / 5 kv, RoPE 1D, SwiGLU 3456, RMSNorm |
| Decodificador | FLUX.2 small decoder, latentes 128×16×16 |
| Tamaño del repo | 7,7 GB |
| Descargas | 46 |
| Likes | 2 |

## Arquitectura y entrenamiento

El denoiser es un DiT de 641,1M parámetros con 6 bloques de anchura 2560, 20 cabezas de atención y SwiGLU de 6912, que atiende mediante cross-attention a un espacio de texto de 1280 dimensiones. En esta etapa permaneció congelado, usando los pesos EMA del paso 86.997 del entrenamiento de HomeIMG-641M-epoch15. El codificador de texto es Poziomka-Baza, un modelo de lenguaje MoE de tipo BailingMoeV2 con 16 capas de anchura 2048 y 128 expertos, del que se usan 8 de los 32 activos por token (aproximadamente 450M de parámetros activos en lugar de 1,16B); según el autor, esto mantiene un 68,3% en BLiMP frente al 68,5% con 32 expertos. Los pesos de los expertos se almacenan en int8 con escala por experto y columna, con multiplicaciones en bf16, reduciendo el tamaño de 7,7 GB a 4,2 GB. La representación textual es la salida de la última capa.

El refiner, entrenado desde cero, es una proyección 2048→1280 seguida de 4 bloques transformer bidireccionales de anchura 1280, 20 cabezas q y 5 kv, RoPE 1D, SwiGLU 3456, RMSNorm y un prompt vacío aprendido para CFG. El entrenamiento de esta etapa usó el dataset QLNI/FLUX-Reason-6M-flux2-latents (5,88 millones de imágenes), con un caption aleatorio por imagen y un 50% de los casos en polaco (traducciones de cpral/FLUX-Reason-6M-captions-pl generadas con Index-Translate-2B; el 0,3% marcado como defectuoso se sustituyó por el original inglés). Se completó 1 época en 5.743 pasos × 1024 = 5,88 millones de muestras (unos 2,9 millones de prompts polacos), con objetivo de rectified flow y un 10% de prompts sustituidos por vacío. Solo se entrenó el refiner con MuLoCo (promediado de 8 réplicas cada 64 pasos) y Muon (CMuon) con lr 3e-3, AdamW para el resto y sin REPA. El entrenamiento se ejecutó en 8× RTX 3090 Ti a unos 650 imágenes/s durante aproximadamente 2,5 horas, con agrupación de micro-batches por longitud de prompt y un kernel Triton único para los expertos MoE.

## Capacidades

- Generación de imágenes texto-a-imagen a 256×256 píxeles.
- Descripción de escenas, objetos, estilos artísticos (fotografía, acuarela, gráfica digital) y texto corto en la imagen (por ejemplo, un letrero con "OPEN").
- Bilingüe polaco-inglés: acepta prompts en ambos idiomas y produce resultados comparables con el mismo ruido inicial.
- Comprensión de prompts de hasta 255 tokens.
- No soporta tool calling ni function calling (es un modelo de difusión, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales de entrada.
- Generación determinista reproducible mediante semilla y configuraciones de CFG y pasos de muestreo.

## Casos de uso

- Generación de ilustraciones para prototipos de aplicaciones móviles: el modelo está integrado en la aplicación Nightmare Mobile para Android, lo que permite generar imágenes de 256×256 en el dispositivo o en servidor con unos 8 GB de VRAM, adecuado para maquetas y pruebas de concepto.
- Creación de contenido bilingüe para mercados polaco e inglés: al aceptar prompts en ambos idiomas con el mismo ruido inicial, un equipo puede producir pares de imágenes equivalentes para campañas localizadas sin reescribir los prompts.
- Generación de assets para videojuegos indie: sprites, fondos y elementos de interfaz a baja resolución (256×256) que luego se escalan o se usan directamente en juegos 2D, con la ventaja de que el modelo cabe en una GPU de consumo.
- Docencia e investigación sobre difusión: al ser un modelo pequeño (641M) entrenado desde cero y con código público en GitHub, sirve para estudiar flow matching, arquitecturas DiT y el efecto de cambiar el codificador de texto sin reentrenar el denoiser.
- Pruebas de concepto de generación de texto en imagen: el ejemplo del letrero "OPEN" en neón demuestra capacidad para renderizar texto corto, útil para prototipos de carteles o señalética.
- Experimentación con cuantización y eficiencia: la inclusión de expertos en int8 y el uso de 8 de 32 expertos activos permiten estudiar compromisos entre calidad y memoria en GPUs domésticas.
- Generación de imágenes para datasets sintéticos: a 256×256 y con licencia Apache 2.0, se pueden producir lotes de imágenes etiquetadas para entrenar otros modelos o para aumentar datos en tareas de visión.

## Benchmarks y rendimiento

El autor reporta únicamente la pérdida de validación (velocity MSE) sobre un conjunto reservado con captions en inglés, con ruido y t fijos, la misma evaluación que en los logs de entrenamiento. Menos es mejor.

| Modelo | Text encoder | val/loss |
|---|---|---|
| HomeIMG-641M-epoch15 (EMA, punto de partida) | Slayer149 + refiner 35,7M | 0,6304 |
| HomeIMG-641M-PL-EN-stage1 (EMA, este repo) | Poziomka-Baza + refiner 72,1M | 0,6316 |

El autor indica que la métrica FD-DINOv2 se medirá tras la etapa 2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de generación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB, según el autor.
- GPU recomendadas: RTX 3090 Ti (usada en el entrenamiento), así como cualquier GPU con 8 GB o más de VRAM; A100 y H100 son compatibles pero sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB (por ejemplo, RTX 3060 Ti 8 GB, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained` y `custom_pipeline`, requiriendo `AutoencoderKLFlux2`; el repositorio incluye el text encoder y el tokenizer. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. El entrenamiento reporta unos 650 imágenes/s en 8× RTX 3090 Ti, pero no se ofrecen cifras de inferencia.
- El repositorio ocupa 7,7 GB e incluye los pesos de Poziomka en bf16 con expertos en int8 (4,1 GB).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (generadores texto-a-imagen de ~641M parámetros entrenados desde cero y bilingües polaco-inglés) en la documentación proporcionada. El propio autor compara esta versión con su predecesora HomeIMG-641M-epoch15, cuyos datos se recogen en la tabla de benchmarks. Para el resto de alternativas, no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HomeIMG-641M-PL-stage1 | 641M (denoiser) + 72,1M (refiner) + 4B (text encoder congelado) | 255 tokens | Apache 2.0 | Hugging Face, 46 descargas |
| HomeIMG-641M-epoch15 | 641M (denoiser) + 35,7M (refiner) | no disponible | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resolución limitada a 256×256, insuficiente para producción de alta calidad sin upscaling posterior.
- Es la etapa 1 de 2: solo se entrenó el refiner, con el denoiser congelado; la calidad final puede mejorar en la etapa 2 y los resultados actuales no representan el modelo completo.
- El rendimiento bilingüe depende de traducciones automáticas (Index-Translate-2B) para el 50% de los captions en polaco, con un 0,3% marcado como defectuoso y sustituido por inglés, lo que puede introducir sesgos o artefactos en prompts polacos.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes, anatomías incorrectas o texto ilegible, especialmente en composiciones complejas.
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre FLUX-Reason-6M, puede heredar sesgos de ese dataset.
- Limitación de idioma: solo polaco e inglés; otros idiomas no están soportados oficialmente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Poziomka-Baza y el decodificador FLUX.2 small tienen sus propias licencias que deben verificarse; la model card no detalla sus términos.
- Requiere `trust_remote_code=True` y una versión de diffusers con `AutoencoderKLFlux2`, lo que implica revisar el código personalizado antes de usarlo en producción.
- No se han publicado métricas estándar de calidad de imagen (FID, FD-DINOv2) para esta versión; la única métrica es la pérdida de validación, que no mide calidad perceptual directamente.
- El modelo tiene pocas descargas (46) y likes (2), por lo que la validación por la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/cpral/HomeIMG-641M-PL-stage1
- Modelo base: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Versión previa: https://huggingface.co/cpral/HomeIMG-641M-epoch15
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- Aplicación Android: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
