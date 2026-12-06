# Mariusescul/wjbox-jewelry-box-sdxl-lora

## Resumen

wjbox es un LoRA de bajo rango (rank 16) entrenado sobre Stable Diffusion XL 1.0 para enseñar al modelo un objeto físico concreto: una caja de joyas de madera oscura con cierre de latón. Lo desarrolla Mariusescul como proyecto de portafolio y demuestra un flujo de trabajo completo de DreamBooth de un solo objeto: preparación del dataset, entrenamiento, comparación de checkpoints y evaluación honesta frente al modelo base. El disparador es la palabra `wjbox`.

El modelo no pretende ser un generador de fotografía de producto genérico, sino un ejercicio reproducible de personalización. Se entrenó con 18 fotos propias (15 vistas completas recortadas sobre fondo blanco y 3 primeros planos del herraje) y se publica el checkpoint 600 como pesos finales. El repositorio ocupa 0,2 GB y se distribuye en formato diffusers y en formato kohya para ComfyUI.

Su relevancia es la de un caso de estudio: documenta con transparencia los aciertos y los fallos del LoRA (el mármol blanco confunde al modelo, el cierre varía de forma, la tapa a veces aparece desplazada) y ofrece scripts de entrenamiento y pruebas en un repositorio de GitHub. Es útil para quien quiera entender cómo se comporta un LoRA de objeto único sobre SDXL y qué límites tiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre UNet de Stable Diffusion XL 1.0; solo capas de atención del UNet, text encoders no entrenados |
| Parametros totales | no disponible (rank 16, alpha 16; el repositorio pesa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible; los pesos se publican en safetensors (fp16 en el ejemplo de uso) |
| Idiomas soportados | no disponible; las prompts de entrenamiento y prueba están en inglés |
| Licencia | openrail++ |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors` para diffusers y `wjbox_final_kohya.safetensors` en formato kohya para ComfyUI) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre `stabilityai/stable-diffusion-xl-base-1.0` con el VAE `madebyollin/sdxl-vae-fp16-fix`. Se entrenó con el script oficial `train_dreambooth_lora_sdxl.py` de diffusers v0.43.0, con captions por imagen del tipo `a photo of wjbox, a small wooden jewelry box, three-quarter view from above, lid open ..., on a plain white background, soft studio lighting`. La adaptación se limita a las capas de atención del UNet, con rank 16 y alpha 16; los text encoders no se entrenan.

Los hiperparámetros son: learning rate 1e-4 constante, precisión mixta fp16, gradient checkpointing, batch 1 con 4 pasos de acumulación, 600 pasos de optimizador, semilla 42, sin random flip y sin imágenes de preservación de prior. El entrenamiento se ejecutó en una RTX 4090 alquilada durante unos 55 minutos. El script agotó la memoria de la GPU en su última línea (el cast final a fp32), después de guardar el checkpoint 600, que es el que se publica. No hay RLHF ni DPO: es un ajuste supervisado de estilo DreamBooth sobre un dataset de 18 imágenes.

## Capacidades

- Generación de imágenes text-to-image de 1024x1024 condicionada por la palabra disparadora `wjbox`.
- Reproducción de un objeto concreto: caja de joyas de madera oscura con veta cepillada y cierre de latón, en escenas nuevas (ventana, estante, cómoda, mármol).
- El fondo sigue la prompt aunque todo el entrenamiento se hiciera sobre fondo blanco liso.
- Compatible con diffusers y con ComfyUI mediante el archivo en formato kohya.
- Ajuste de intensidad del LoRA (strength): a 0,6 y 0,8 reaparecen maderas claras y un espejo en la tapa; a 1,0 se obtiene la madera oscura cepillada del objeto real.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de lenguaje: es exclusivamente un adaptador de generación de imagen.

## Casos de uso

- Demostración de portafolio de un pipeline DreamBooth completo: sirve para mostrar a clientes o reclutadores el flujo dataset → entrenamiento → comparación de checkpoints → evaluación, con código y scripts publicados.
- Prototipado de fotografía de producto personalizada: permite generar variaciones de escena (ventana, estante, cómoda) de un objeto concreto sin sesión fotográfica, útil para maquetas de catálogo antes de invertir en producción real.
- Pruebas de concepto de personalización de SDXL: el LoRA sirve como referencia para medir cuántas imágenes y cuántos pasos hacen falta para fijar un objeto con una fidelidad aceptable (600 pasos con 18 fotos).
- Evaluación de la influencia del strength en ComfyUI: el repositorio incluye comparativas a 0, 0,6, 0,8 y 1,0 sobre una misma prompt y semilla, útiles para calibrar flujos de trabajo propios.
- Docencia y estudio de limitaciones de LoRA: los fallos documentados (mármol, cierre, tapa) son material didáctico para entender cómo generaliza (o no) un adaptador de bajo rango.
- Integración en ComfyUI para experimentos de composición: con 12,7 s por imagen en una RTX 5060 de 8 GB a 25 pasos y 1024x1024, es viable para iteración interactiva en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una evaluación cualitativa: 6 prompts y 2 semillas (12 imágenes por variante), juzgadas a ojo sin métrica de similitud. El checkpoint 600 reproduce mejor la madera oscura real; los pasos 150 a 450 tienden a maderas pálidas, beige o naranjas. En ComfyUI, 7 escenas con 2 imágenes cada una a strength 1,0: 11 de 14 se parecen a la caja real; fallan las dos de mármol y una de cómoda. En una RTX 5060 de 8 GB, una imagen tarda unos 12,7 s (25 pasos, 1024x1024).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 0,2 GB y se suma al peso de SDXL base 1.0 (unos 6,9 GB en fp16), por lo que la inferencia requiere el espacio del modelo base más el LoRA.
- GPU recomendadas: RTX 4090 para entrenamiento (55 minutos en el caso documentado); RTX 5060 de 8 GB validada para inferencia en ComfyUI (12,7 s por imagen).
- Cabe en GPU de consumo: sí, con 8 GB de VRAM en el caso probado (RTX 5060).
- Opciones de despliegue: diffusers (con `load_lora_weights`) y ComfyUI con el archivo kohya. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia: unos 12,7 s por imagen a 25 pasos y 1024x1024 en RTX 5060; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wjbox-jewelry-box-sdxl-lora | LoRA de objeto único | SDXL 1.0 | rank 16 (0,2 GB) | no aplica | openrail++ | Hugging Face y GitHub |
| SDXL 1.0 base | Modelo de difusión completo | — | no disponible | no aplica | openrail++ | Hugging Face |
| LoRA de objeto genérico (p. ej., cualquier DreamBooth LoRA de producto) | LoRA de objeto | SDXL 1.0 | variable | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a tipo, base, licencia y disponibilidad.

## Limitaciones y advertencias

- Las escenas de mármol blanco fallan: la caja adopta vetas o el color del mármol, tanto en diffusers como en ComfyUI.
- Los detalles no son fiables: la tapa a veces aparece desplazada, la forma del cierre varía y no siempre coincide con el herraje real; en los pasos 150 y 300 se dibujan tres cierres en una muestra de cómoda; en las muestras de mármol con semilla 22 aparecen vetas pálidas en la superficie interior.
- El LoRA contamina las prompts genéricas: sin la palabra `wjbox`, todos los checkpoints dibujan la caja oscura aprendida en lugar de la caja clara con compartimentos del modelo base. Debe usarse solo cuando se quiera este objeto.
- El collar de perlas se pierde en una de las muestras finales.
- En escenas de ventana y estante las imágenes del LoRA resultan más brumosas que las del modelo base, según el autor.
- Evaluación pequeña: 6 prompts, 2 semillas, juicio visual sin métrica de similitud; la elección del paso 600 es una decisión subjetiva.
- Un solo objeto y 18 fotos (15 recortes sobre blanco y 3 primeros planos del herraje; dos imágenes ligeramente recortadas por el encuadre). La iluminación y los reflejos de las escenas nuevas provienen del modelo base.
- Apenas probado con strengths distintos de 1,0, con prompts de estructura diferente a los captions de entrenamiento y con otros modelos base.
- Licencia openrail++: es un derivado de SDXL 1.0 y hereda sus restricciones de uso comercial; conviene revisar los términos antes de usarlo en producción.
- Riesgo de alucinación visual: al ser un modelo generativo, puede inventar detalles del objeto que no existen en la caja real.

## Enlaces

- Hugging Face: https://huggingface.co/Mariusescul/wjbox-jewelry-box-sdxl-lora
- Repositorio GitHub (código, dataset, entrenamiento y pruebas): https://github.com/Mariusescul/wjbox-product-lora
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE utilizado: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
