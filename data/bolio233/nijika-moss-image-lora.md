# bolio233/nijika-moss-image-lora

## Resumen

`bolio233/nijika-moss-image-lora` es un adaptador LoRA de tipo text-to-image para el modelo base `OpenMOSS-Team/MOSS-Image-Base`, entrenado para generar representaciones consistentes del personaje Ijichi Nijika de la serie *Bocchi the Rock!*. Lo publica el usuario `bolio233` en Hugging Face y su función es especializar un modelo de difusión de 5B parámetros (arquitectura DiT con flow-matching) en la identidad visual de un personaje de anime concreto, sin necesidad de reentrenar el modelo completo.

El adaptador se distribuye como un único fichero `nijika_v11.safetensors` de 297.387.688 bytes (unos 0,3 GB) con rango 32 y alpha 32, aplicado únicamente al UNet (el codificador de texto queda congelado). Está pensado para usarse con el modelo base MOSS-Image y no es compatible con SD1.5, SDXL ni Illustrious. Su relevancia radica en que demuestra el flujo de trabajo de fine-tuning ligero (LoRA) sobre arquitecturas DiT modernas con Flow-matching, y en que documenta de forma muy detallada el proceso de entrenamiento (dataset, hiperparámetros, tiempos, hardware) para un caso de uso de personaje fijo.

La ficha describe únicamente el adaptador LoRA; los datos del modelo base (tamaño de parámetros, contexto, licencia Apache-2.0, codificador de texto Qwen3.5-9B y VAE FLUX.2 small) provienen de la información declarada por el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (UNet-only) del modelo base MOSS-Image-Base; rango 32 / alpha 32 |
| Parametros totales | No disponible (el fichero LoRA pesa 297.387.688 bytes; el modelo base se describe como DiT de 5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión text-to-image, no de lenguaje) |
| Tipos de cuantizacion | No disponible para el LoRA; el base se menciona con pesos INT8 ConvRot |
| Idiomas soportados | zh, en |
| Licencia | other (la del modelo base es Apache-2.0; el autor restringe el LoRA a uso no comercial por derechos de personaje) |
| Formato de pesos | safetensors (`nijika_v11.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado exclusivamente al UNet del modelo base MOSS-Image-Base, un DiT de 5B parámetros con flow-matching, codificador de texto Qwen3.5-9B y VAE FLUX.2 small. El codificador de texto permanece congelado durante el entrenamiento, de modo que el LoRA aprende únicamente la identidad visual del personaje dentro del espacio latente del UNet.

El entrenamiento se realizó con el script `moss_image_train_network.py` de `kohya-ss/sd-scripts` (`networks.lora_generic`), sobre un dataset de 47 imágenes (35 de cuerpo entero o medio, con lado largo 1344 px, y 12 primeros planos a 1024²), con repeats 6/22 y captions en inglés de frase larga en lenguaje natural. Se usó learning rate constante de 2,5e-5, optimizador AdamW8bit, muestreo de timesteps `truncated_logit_normal` (mean -1,09, std 0,95) con `discrete_flow_shift` 1,0, resolución bucketed entre 768 y 1344 px (step 64), precisión bf16, gradient checkpointing y caché en disco de latents y salidas del codificador de texto. Se ejecutaron 4 epochs / 1896 steps con batch size 1, semilla 42, partiendo de los pesos de la versión anterior `nijika_v10`. El entrenamiento consumió aproximadamente 5 horas y 54 minutos (11,2 s/step) en una RTX 4060 de portátil con 8 GB de VRAM, usando `--blocks_to_swap 16` para caber en esa memoria; el loss final fue 0,329.

## Capacidades

- Generación text-to-image de un personaje de anime concreto (Ijichi Nijika) a partir de un prompt en lenguaje natural y el token disparador `njkchr`.
- Control de identidad mediante prompt en inglés de frase larga (descripción de pelo, ojos, ropa y contexto) en lugar de cadenas de tags.
- Soporte de composición y encuadre: la model card muestra cuatro ángulos y poses distintas (alto, lateral a 90°, espalda mirando atrás, sentada con rodillas).
- Estilo cel-shaded de anime japonés aprendido en el LoRA; mezclarlo con estilos realistas o 3D produce conflicto.
- Compatible con adaptadores de referencia de imagen (por ejemplo SnapRef con fidelity 0,7 y LoRA a 0,6) para reforzar la identidad en escenas complejas o planos lejanos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo (es un adaptador de difusión de imagen).
- Idiomas de prompt: chino e inglés (según los tags declarados).

## Casos de uso

- Generación de ilustraciones de personaje para proyectos de fan art: el LoRA permite obtener la identidad de Nijika con el token `njkchr` y un prompt descriptivo, manteniendo coherencia entre imágenes de una misma serie.
- Creación de material para cómic o webtoon amateur: con control de ángulo y pose (la model card documenta cuatro vistas) se pueden generar viñetas consistentes del personaje para un proyecto personal no comercial.
- Prototipado de escenas en ComfyUI: el flujo documentado (MOSS-Image-Base + LoRA a peso 0,85–0,95, Flow-matching Euler, 50 pasos, CFG 3, shift 5, resolución 1–1,3 MP) sirve como plantilla reproducible para otros LoRA de personaje sobre la misma arquitectura.
- Estudio de pipelines de entrenamiento ligero: el detalle de hiperparámetros (dim 32, lr 2,5e-5, AdamW8bit, `truncated_logit_normal`, `--blocks_to_swap 16`) permite replicar el entrenamiento en una GPU de consumo de 8 GB y validar técnicas de ahorro de memoria.
- Generación de imágenes de referencia para modelado 3D o diseño de personajes: las vistas multiángulo sirven como base de rotoscopia o referencia visual en un flujo de trabajo de ilustración.
- Demostración de adaptación de dominio sobre DiT: útil para investigadores que quieran evaluar cómo se comporta un LoRA UNet-only sobre un modelo de flow-matching con codificador de texto congelado frente a enfoques que también adaptan el text encoder.
- Integración en aplicaciones de generación de avatares o stickers de personaje con identidad fija, siempre que el uso sea personal y no comercial por la restricción de derechos de autor del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de entrenamiento (loss final 0,329, 1896 steps, 11,2 s/step) y comparativas visuales cualitativas entre `nijika_v11` y `nijika_v10`, sin métricas cuantitativas de calidad de imagen (FID, CLIP score, similitud de identidad, etc.).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el modelo base es un DiT de 5B con pesos INT8 ConvRot, por lo que se requiere una GPU con memoria suficiente para el UNet más el codificador de texto Qwen3.5-9B y el VAE. No se indica una cifra concreta.
- GPU recomendadas: no disponible. El autor solo documenta el entrenamiento en una RTX 4060 de portátil con 8 GB usando `--blocks_to_swap 16`.
- Cabe en GPU de consumo: el entrenamiento cupo en 8 GB con swap de bloques; para inferencia no se especifica, aunque el uso de INT8 en el base sugiere que puede ejecutarse en GPUs de gama media-alta.
- Opciones de despliegue: ComfyUI (flujo usado por el autor para las muestras); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. La model card indica 50 pasos de muestreo con Flow-matching Euler, CFG 3 y shift 5, pero no reporta tiempos por imagen.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de personaje sobre MOSS-Image u otras arquitecturas DiT) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa. Como referencia estructural, el propio autor señala que este LoRA no es compatible con SD1.5, SDXL ni Illustrious, lo que lo sitúa en una categoría distinta a los LoRA de personaje habituales para modelos SD.

## Limitaciones y advertencias

- Manos, acciones complejas e interacciones entre varios personajes siguen siendo débiles, porque el dataset de entrenamiento se compone principalmente de poses de pie y planos medios.
- Con peso ≥ 1,0 el flequillo puede abrirse por el centro y la cara alargarse verticalmente; con peso ≤ 0,70 la identidad del personaje se debilita notablemente. El rango recomendado es 0,85–0,95.
- El estilo aprendido es cel-shaded de anime japonés; mezclarlo con estilos realistas o 3D produce resultados incoherentes.
- Solo se ha validado en un único personaje; no hay evidencia de generalización a otros personajes ni de robustez fuera de la distribución del dataset.
- La licencia del LoRA es "other" y el autor restringe explícitamente el uso a fines de aprendizaje y personales no comerciales por los derechos de autor de *Bocchi the Rock!* (あfろ / 芳文社). No debe usarse comercialmente.
- El modelo base se distribuye bajo Apache-2.0, pero la restricción de derechos de personaje prevalece para el uso del LoRA.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar detalles anatómicos o de vestuario incorrectos, especialmente en manos y accesorios.
- El LoRA es UNet-only con el text encoder congelado; no se ha evaluado el impacto de esta decisión frente a adaptar también el codificador de texto.
- No hay benchmarks cuantitativos publicados que permitan estimar la calidad objetiva frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bolio233/nijika-moss-image-lora
- Peso directo: https://huggingface.co/bolio233/nijika-moss-image-lora/resolve/main/nijika_v11.safetensors
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Script de entrenamiento: https://github.com/kohya-ss/sd-scripts (fichero `moss_image_train_network.py`)
- Comando de descarga: `hf download bolio233/nijika-moss-image-lora nijika_v11.safetensors --local-dir .`
