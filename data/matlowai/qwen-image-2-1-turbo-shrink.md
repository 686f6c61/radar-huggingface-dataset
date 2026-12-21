# MATLOWAI/qwen-image-2.1-turbo-shrink

## Resumen

Qwen-Image 2.1 Turbo Shrink es un paquete de adaptadores LoRA y "basins" de reducción de ruido publicados por el usuario MATLOWAI sobre el modelo base Qwen-Image 2.1, un modelo de difusión texto-a-imagen de arquitectura transformer con 32 bloques Pre-Norm. El repositorio no contiene pesos completos del modelo, sino un conjunto de ficheros de adaptación muy pequeños (385 KiB los LoRA principales, 4,78 MiB los atlas espaciales) que modifican el comportamiento del modelo base sin necesidad de hooks personalizados en ComfyUI.

La propuesta técnica del autor es que estos LoRA "Zero-Hook DeTangle" superan a los hooks explícitos de su propio rack (MAIDialBasinRack) entre 1,4× y 6,0× en métricas DINO y LumD sobre seeds bloqueadas, y corrigen errores tipográficos del modelo base (por ejemplo, "BOULANGEERIE" a "BOULANGERIE 1924") en prompts OOD no vistos. El paquete se distribuye como parte de la colección Turbo Shrink, que agrupa adaptadores análogos para otras familias de modelos generativos.

Es relevante ahora porque propone una vía de ajuste fino extremadamente ligera (menos de 0,5 MB) que evita reentrenar el modelo base y que se aplica con nodos estándar de ComfyUI (`LoraLoaderModelOnly`), lo que reduce el coste de despliegue y la complejidad de integración en pipelines de generación de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA / adaptadores sobre Qwen-Image 2.1 (transformer de difusión, 32 bloques Pre-Norm) |
| Parámetros totales | No disponible (adaptadores de 385,1 KiB y 4,78 MiB; el modelo base no se incluye en el repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los ficheros LoRA se distribuyen en fp32 según el nombre de fichero) |
| Idiomas soportados | No disponible |
| Licencia | `other` — hereda la licencia del modelo base y del adaptador upstream |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete se compone de dos tipos de artefactos. Por un lado, tres LoRA Kohya de 385,1 KiB (`qwen21_detangle_basin_1_r2_fp32.safetensors`, `_2_` y `_3_`) denominados "Zero-Hook DeTangle Basins", con un ajuste reportado de R² 0,996 y SNR 15,8× sobre seeds bloqueadas. Por otro, dos atlas espaciales `4×4` de 4,78 MiB (`qwen21_early_spatial.basin.safetensors` y `qwen21_late_spatial.basin.safetensors`) que se aplican mediante el nodo `MAIDialBasinRack` con `space=spatial`, `strength=1.5` y `gate_steps=1`.

El autor atribuye la ventaja de los LoRA Zero-Hook frente a los hooks explícitos a que Qwen-Image 2.1 emplea bloques Pre-Norm limpios, sin `ffn_norm2` RMSNorm posterior al MLP, lo que permite que la perturbación del adaptador se propague sin la "clamp" que introduciría un hook. Los atlas espaciales separan la profundidad temprana y tardía del modelo (se reporta una separación Early/Late de 3,36×) y se apilan para obtener rejillas 2D y corrección de tipografía OOD. No se detallan en la información disponible el dataset de entrenamiento, el número de tokens ni si hubo RLHF/DPO, dado que se trata de adaptadores y no de un modelo entrenado desde cero.

## Capacidades

- Generación de imagen texto-a-imagen sobre el modelo base Qwen-Image 2.1.
- Ajuste de "basins" de ruido mediante LoRA aplicables con `LoraLoaderModelOnly` estándar de ComfyUI, sin hooks personalizados.
- Control espacial 2D mediante atlas `4×4` de profundidad temprana y tardía.
- Corrección de errores tipográficos del modelo base en prompts OOD (ejemplo reportado: "BOULANGEERIE" → "BOULANGERIE 1924").
- Escalado a resoluciones `1024px`, `16:9` y `2K` con ganancias reportadas de 2,05× en DINO y 4,9× en LumD frente a hooks explícitos.
- Soporte de workflows ComfyUI listos para arrastrar (grafos JSON incluidos en el repo).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Generación de carteles y rótulos con texto legible: el adaptador corrige errores tipográficos del modelo base en prompts no vistos, lo que resulta adecuado para piezas publicitarias donde el texto debe ser exacto.
- Producción de imágenes en ComfyUI con nodos estándar: al aplicarse con `LoraLoaderModelOnly`, se integra en grafos existentes sin instalar hooks ni nodos personalizados, reduciendo el coste de mantenimiento.
- Iteración rápida con seeds bloqueadas: el autor reporta velocidad estable de 4,32 s cuando se mantienen fijas las fuerzas del LoRA entre seeds, lo que permite comparar variaciones controladas sin re-patchear el modelo completo.
- Generación a `16:9` y `2K` para fondos de escritorio, banners y material editorial: los atlas espaciales aportan ganancias de DINO y LumD específicas en esas resoluciones.
- Rejillas 2D de profundidad para composición espacial: apilando los atlas Early y Late se obtienen rejillas `4×4` útiles para controlar la distribución de elementos en la escena.
- Evaluación comparativa de adaptadores: el repositorio incluye enlaces a spaces interactivos con sliders A/B y vídeo HD, útiles para inspeccionar píxeles antes de descargar y para validar el adaptador frente a alternativas.

## Benchmarks y rendimiento

Los datos disponibles provienen del autor y no han sido verificados de forma independiente. Se presentan tal como aparecen en la model card.

| Métrica | Resultado reportado |
|---|---|
| R² del ajuste LoRA | 0,996 |
| SNR | 15,8× |
| Mejora frente a hooks explícitos (8-corner, seeds bloqueadas) | 1,4×–6,0× |
| DINO a `16:9` | 6,73 (vs 5,16 con hooks) |
| DINO a `2K` | 2,05× frente a hooks |
| LumD a `2K` | 4,9× frente a hooks |
| Recortes `1:1` sin defectos | 20/20 |
| CLIP OOD (20 prompts no vistos) | 29,81 (máximo de la comparativa del autor) |
| Velocidad de inferencia (fuerzas LoRA fijas) | 4,32 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de generación de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Qwen-Image 2.1, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (nodos `LoraLoaderModelOnly` y `MAIDialBasinRack`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: el autor reporta 4,32 s por imagen cuando las fuerzas del LoRA se mantienen fijas entre seeds; advierte de que aleatorizar las fuerzas en cada seed provoca un re-patch completo del modelo en ComfyUI.

## Comparativa con modelos similares

La colección Turbo Shrink del mismo autor incluye adaptadores análogos para otras familias. La comparativa se limita a los datos publicados en la model card.

| Modelo base | Adaptador destacado | Tamaño | Métrica clave reportada |
|---|---|---|---|
| Qwen-Image 2.1 (32 bloques Pre-Norm) | Zero-Hook DeTangle Basins (este repo) | 385 KiB | CLIP OOD 29,81; 1,4×–6,0× frente a hooks |
| FLUX.2-Klein (9B, 8D+24S) | Zero-Hook DeTangle Basins | 481 KiB | CLIP OOD 29,83; 1,6×–6,6× frente a hooks |
| Z-Image (6,15B Zero-Shift) | Zero-Hook Basins | 331 KiB | CLIP 29,39 |
| MOSS-Image (5B DiT) | Zero-Hook DeTangle Basins | 265 KiB | Recupera 82% del DINO del teacher de 25 s |
| Krea 2 (13B Full-Weight) | Zero-Hook Basins | 529 KiB | 2,08× DINO OOD |
| Ideogram 4.6 (9,3B Zero-Shift) | Zero-Hook Basins | 820 KiB | 1.033× más pequeño que el original |
| LTX-2.5 (22B Audio-Visual) | Acoustic Dial | 148 KiB | 3,52 dB de steering de audio con seed bloqueada |

No se dispone de comparativas con adaptadores LoRA de terceros ni con modelos de generación de imagen de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other` que hereda la del modelo base y la del adaptador upstream: es necesario revisar ambas antes de cualquier uso comercial.
- Los resultados de benchmarks son autoinformados por el autor y no se ha encontrado validación independiente.
- Los adaptadores solo funcionan sobre Qwen-Image 2.1; no son transferibles a otras arquitecturas.
- El repositorio no incluye el modelo base ni pesos completos, por lo que el usuario debe obtener Qwen-Image 2.1 por su cuenta.
- Aleatorizar las fuerzas del LoRA entre seeds provoca re-patcheo completo del modelo en ComfyUI y degrada la latencia; se recomienda fijar las fuerzas.
- El espacio de búsqueda de fuerzas recomendado (`-1.5 .. +1.5`) es amplio y puede producir artefactos fuera de ese rango.
- No se documentan sesgos conocidos, comportamiento multilingüe ni riesgos de alucinación específicos del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.
- El tamaño del repo se reporta como 0,0 GB, lo que sugiere que los ficheros pueden no estar completamente subidos o que el cálculo de tamaño no está actualizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- Space interactivo Turbo Shrink (sliders A/B y vídeo HD): https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología completa: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Suite OOD de 20 prompts (Exp 49B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=qwen21_exp49b_ood20
- Suite 8-Corners Zero-Hook (Exp 49A): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=qwen21_exp49a_detangle_0hook
- Suite `16:9` y `2K` (Exp 53): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=qwen21_exp53_16x9_2k
- Rejilla 2D `4×4` (Exp 47B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=qwen21_exp47b_2d_grid
- Adaptadores relacionados: https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink · https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink · https://huggingface.co/MATLOWAI/moss-image-turbo-shrink · https://huggingface.co/MATLOWAI/krea-2-turbo-shrink · https://huggingface.co/MATLOWAI/z-image-turbo-shrink · https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink · https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
