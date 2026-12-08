# max00700000/MiniMax-H3-Turbo-Lora

## Resumen

MiniMax-H3 Turbo LoRA es un adaptador de bajo rango (LoRA) para el modelo base MiniMax-H3 de Comfy-Org, orientado a la generación conjunta de vídeo y audio estéreo sincronizado a partir de texto. Lo publica el usuario max00700000 en Hugging Face bajo licencia Apache 2.0. Su aportación principal es reducir el número de pasos de muestreo necesarios de aproximadamente 20 a un rango útil de 4 a 8, lo que supone una aceleración de muestreo de en torno a 5 veces en el caso de 4 pasos.

El adaptador pesa unos 744 MB en bf16 y se aplica como una actualización de bajo rango convencional sobre los pesos del modelo base, con alpha igual al rango y sin escalado adicional. Está pensado para integrarse en ComfyUI mediante nodos personalizados, aunque también incluye un script autónomo (`generate.py`) que requiere un checkout de ComfyUI para las definiciones del modelo, VAE y codificador de texto.

Se trata de un artefacto en estado de vista previa: el autor indica que el entrenamiento continúa y que las áreas en mejora son el audio y el comportamiento bajo movimiento rápido e intenso. El repositorio ocupa 112,3 GB en total, aunque los pesos LoRA individuales son mucho más pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT del modelo base MiniMax-H3 (vídeo + audio) |
| Parametros totales | no disponible (pesos LoRA ~744 MB en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el LoRA; bases compatibles: bf16, int8_convrot, pruned_int8, pruned_fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre el transformer de difusión (DiT) de MiniMax-H3, que gestiona de forma conjunta la generación de vídeo y de audio estéreo sincronizado. La actualización sigue la formulación estándar de bajo rango `W_eff = W + lora_B @ lora_A`, con alpha igual al rango, por lo que no introduce escalado adicional. El adaptador funciona sobre cualquier base MiniMax-H3, incluidas las variantes completas (bf16, int8_convrot) y las podadas (pruned_int8, pruned_fp8); el nodo de ComfyUI detecta automáticamente una base podada y reinyecta el condicionamiento temporal en tiempo de ejecución, de modo que un único archivo LoRA cubre todas las bases.

El entrenamiento se organiza en varias iteraciones: la línea `v1` (checkpoints ~200, ~500 y ~850) y la línea actual `v4` (steps 150 y 600). La versión `v4` introduce una mejora de fotograma estático que beneficia al contenido con poco movimiento y mejora el microdetalle (rostros, dedos, texturas finas), resolviendo el aspecto sobresaturado y plástico de `v1`. El autor recomienda los archivos EMA sobre los no EMA. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio estéreo sincronizado.
- Generación de vídeo a partir de imagen (image-to-video), ya que el flujo oficial de MiniMax-H3 lo soporta.
- Generación de audio conjunta con el vídeo (text-to-audio y audio-video).
- Muestreo en pocos pasos: mínimo recomendado de 4 pasos, rango útil de 4 a 8, con rendimiento decreciente y artefactos de sobresaturación por encima de 8 pasos.
- Compatibilidad con bases completas y podadas mediante detección automática y reinyección del condicionamiento temporal.
- Modo `low_vram` que fusiona el LoRA en los pesos para reducir el pico de VRAM (algo más suave en bases cuantizadas).
- Adaptación automática al esquema de doble flujo (vídeo y audio) según la versión de ComfyUI, mediante `ModelSamplingAV` o lógica equivalente.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es generativo multimodal de vídeo y audio.

## Casos de uso

- Prototipado rápido de vídeo publicitario: con 4 a 6 pasos se pueden generar borradores de clips con audio sincronizado en una fracción del tiempo del muestreo completo, lo que permite iterar sobre el prompt antes de lanzar una generación final de mayor calidad.
- Generación de contenido para redes sociales: clips cortos con audio incorporado y movimiento moderado, donde la mejora de fotograma estático de `v4` mantiene nítidos los primeros planos y los rostros.
- Creación de vídeo a partir de imagen (image-to-video): animación de fotografías o ilustraciones manteniendo el encuadre original, útil para presentaciones o material editorial.
- Pruebas de concepto en investigación de modelos generativos: el LoRA permite estudiar el efecto de reducir pasos de muestreo sobre la calidad de vídeo y audio sin reentrenar el modelo base.
- Integración en pipelines de ComfyUI para producción de contenido: los nodos personalizados permiten encadenar el LoRA con el resto del grafo oficial y automatizar la generación por lotes.
- Evaluación comparativa de checkpoints: el repositorio incluye varias versiones (v1 y v4) que permiten comparar el equilibrio entre nitidez, microdetalle y manejo del movimiento para elegir la más adecuada a cada tipo de clip.
- Generación de audio sincronizado para vídeo mudo existente en flujos de posproducción, aprovechando la capacidad audio-video del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente cuantifica la aceleración de muestreo (de ~20 pasos a 4 pasos, en torno a 5 veces) y describe cualitativamente las diferencias entre checkpoints, sin métricas numéricas de calidad (FVD, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base MiniMax-H3 y de su variante (bf16, int8_convrot, pruned_int8, pruned_fp8). El modo `low_vram` reduce el pico de VRAM al fusionar el LoRA en los pesos.
- GPU recomendadas: no disponibles en la información proporcionada; el tamaño del modelo base (repo de 112,3 GB) sugiere GPUs de datacenter (A100, H100) para las variantes completas en bf16.
- Compatibilidad con GPU de consumo: no confirmada; las variantes podadas y cuantizadas (pruned_int8, pruned_fp8) y el modo `low_vram` están pensados para reducir requisitos, pero no se especifican cifras.
- Opciones de despliegue: ComfyUI con los nodos personalizados `Larryvrh/ComfyUI-MiniMax-H3-Turbo` (disponibles vía ComfyUI-Manager), o el script autónomo `generate.py` incluido en el repositorio, que requiere un checkout de ComfyUI para las definiciones de modelo, VAE y codificador de texto.
- Latencia y throughput: no disponibles; solo se indica la reducción de pasos de muestreo como proxy de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de muestreo | Audio sincronizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 Turbo LoRA (este) | LoRA sobre DiT | 4-8 (mín. 4) | Sí (estéreo) | Apache 2.0 | Hugging Face, ComfyUI |
| MiniMax-H3 base (Comfy-Org) | DiT vídeo+audio | ~20 | Sí | no disponible en esta ficha | Hugging Face, ComfyUI |
| Otros LoRA de aceleración de MiniMax-H3 | LoRA | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Estado de vista previa: el entrenamiento continúa y el autor reconoce que el audio y el comportamiento bajo movimiento rápido e intenso aún están en mejora.
- A 4 pasos con movimiento grande y rápido, la versión `v4` puede producir arrastre o ghosting por smear de movimiento; se recomienda subir a 6-8 pasos o usar `v1` (~850) en ese caso concreto.
- Por encima de 8 pasos no hay mejora y pueden aparecer artefactos de sobresaturación; el rango útil es 4-8.
- La fuerza debe mantenerse en 1.0; desviaciones solo para corregir clips específicos (subir a ~1.05-1.2 ante ghosting borroso, bajar a ~0.8-0.95 ante grano sobresaturado).
- El scheduler debe permanecer en `simple`.
- El LoRA no es un modelo autónomo: requiere el modelo base MiniMax-H3, sus VAE y el codificador de texto, lo que eleva considerablemente los requisitos de hardware frente al tamaño del adaptador.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base MiniMax-H3, que no se detalla en esta ficha.
- El nodo de ComfyUI evoluciona junto con los pesos; se recomienda mantenerlo actualizado para evitar incompatibilidades.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/max00700000/MiniMax-H3-Turbo-Lora
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Nodos de ComfyUI: https://github.com/Larryvrh/ComfyUI-MiniMax-H3-Turbo
- Flujos de ejemplo: https://github.com/Larryvrh/ComfyUI-MiniMax-H3-Turbo/tree/main/example_workflows
- Tutorial de MiniMax-H3 en ComfyUI: https://docs.comfy.org/tutorials/video/minimax/minimax-h3
- Repositorio de ComfyUI: https://github.com/comfyanonymous/ComfyUI
