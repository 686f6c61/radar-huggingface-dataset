# MATLOWAI/moss-image-turbo-shrink

## Resumen

MOSS-Image-SFT Turbo Shrink es un micro-LoRA de 1,83 MiB (1,91 MB) desarrollado por MATLOWAI para acelerar la generación de imágenes con el modelo base MOSS-Image (un DiT de 5B parámetros). El adaptador reduce drásticamente el coste computacional del LoRA original de 4 pasos de akhaliq (1.134 MB) mediante poda selectiva de bloques y una técnica de desbloqueo escalar denominada M-Unclamp, consiguiendo un factor de compresión de 621×.

El modelo resuelve un problema práctico: aplicar LoRAs de turbo-aceleración en pipelines de ComfyUI sin cargar cientos de megabytes de pesos. Con solo 1,83 MiB, el adaptador permite generar imágenes en 0,98 s por imagen (1,82× más rápido en modo hook dinámico int8) y recupera el 82 % de la diversidad DINO del profesor de 25 pasos en 20 prompts OOD no vistos. Incluye además un conjunto de "basins" DeTangle de 265 KiB sin hooks, que eliminan el efecto de doble pizarra (ghosting) en pasos 2–4.

Es relevante ahora porque demuestra que es posible destilar el comportamiento de un LoRA turbo de cientos de MB a un fichero de menos de 2 MB manteniendo calidad visual y diversidad, lo que facilita el despliegue en entornos con VRAM y ancho de banda limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (micro-LoRA) sobre DiT MOSS-Image de 5B parámetros |
| Parámetros totales | No disponible (peso del fichero principal: 1,83 MiB / 1,91 MB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no aplica contexto textual) |
| Tipos de cuantización | bf16 (fichero principal), fp32 (ficheros alternativos B21–41 y basins) |
| Idiomas soportados | No disponibles (prompts en inglés en los ejemplos de la model card) |
| Licencia | other — hereda la licencia del modelo base y del adaptador upstream |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 aplicado sobre los bloques 25 a 41 (B25–41) del DiT MOSS-Image de 5B parámetros. El entrenamiento parte del LoRA de 4 pasos de akhaliq (1.134 MB) y aplica poda de bloques tempranos (B00–24), demostrando que el motor real de la aceleración de 4 pasos reside en las capas FFN tardías (1,06 MB): un adaptador solo-FFN sin pesos de atención produce renders nítidos en 4 pasos y mantiene aproximadamente el doble de diversidad nativa.

La innovación técnica principal es el descubrimiento del desbloqueo escalar M-Unclamp: una tabla de verdad AdaLN completa (2³ = 8 combinaciones, con identidad exacta rel_L2 = 0.000000) demuestra que un único escalar por capa (M = v1ᵀ mean(h_inp)) es necesario y suficiente para explicar el 100 % del colapso del modo turbo. Fijando M = 0.25 sobre el LoRA R1 de 1,83 MiB se obtiene 0,98 s por imagen y se recupera el 82 % de la brecha DINO del profesor de 25 pasos. Adicionalmente, los basins DeTangle de 265 KiB implementan un self-gating de paso 1 en forma cerrada sobre LoRAs Kohya, con 10,3× menos ruido en pasos 2–4 y sin hooks.

## Capacidades

- Generación de imágenes text-to-image en 4 pasos sobre el modelo base MOSS-Image (DiT de 5B).
- Aceleración turbo: 0,98 s por imagen con el fichero principal de 1,83 MiB; 1,82× más rápido en modo hook dinámico int8.
- Recuperación del 82 % de la diversidad DINO del profesor de 25 pasos en 20 prompts OOD no vistos (CLIP 30.04 frente a 30.06, Δ-0.02).
- Modo FFN-only (1,01 MiB) que mantiene renders nítidos en 4 pasos con el doble de diversidad nativa y sin pesos de atención.
- Basins DeTangle sin hooks (265 KiB) que eliminan el ghosting de doble pizarra en pasos 2–4.
- Compatibilidad con ComfyUI mediante `LoraLoaderModelOnly` estándar o el nodo `MAIDialTurboUnclamp` (`mean_clamp=0.25`, `gate_steps=1`, 4 pasos).
- No dispone de soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un adaptador de generación de imágenes.

## Casos de uso

- Generación de imágenes rápida en ComfyUI: cargar el fichero `moss_sft_4step_akhaliq_r1_B25_41_bf16.safetensors` con `LoraLoaderModelOnly` a fuerza 1.0 y 4 pasos, CFG 1.0, para obtener renders en menos de un segundo por imagen sin ocupar cientos de MB de VRAM en pesos de LoRA.
- Despliegue en entornos con VRAM limitada: al ocupar 1,83 MiB, el adaptador cabe junto al DiT de 5B en GPUs consumer de 8–12 GB, permitiendo turbo-aceleración donde un LoRA de 1,1 GB resultaría inviable.
- Iteración creativa con diversidad controlada: usar el nodo `MAIDialTurboUnclamp` con `mean_clamp=0.25` para recuperar el 82 % de la diversidad del profesor de 25 pasos, útil en exploración de prompts y variaciones de semilla.
- Pipelines de generación por lotes: el modo FFN-only de 1,01 MiB ofrece renders nítidos con el doble de diversidad nativa, adecuado para batches grandes donde importa la variedad de salidas.
- Eliminación de artefactos de ghosting: aplicar los basins DeTangle de 265 KiB en flujos de 4 pasos para evitar el doble contorno típico de los LoRAs turbo en pasos 2–4.
- Integración en flujos de calidad híbridos: usar el fichero FP32 B21–41 (4,47 MiB) como driver de pasos 1–2 en una estrategia "5s Quality Graft → 8s R4" (1,61 s, +26 % de nitidez).
- Evaluación comparativa de adaptadores: los espacios interactivos de Hugging Face permiten inspeccionar píxeles antes de descargar, útil para validar el adaptador frente a alternativas en un mismo prompt.

## Benchmarks y rendimiento

| Métrica | Resultado | Referencia |
|---|---|---|
| Tamaño del fichero principal | 1,83 MiB (1,91 MB) | LoRA original de akhaliq: 1.134 MB (621× mayor) |
| Tiempo por imagen | 0,98 s | Profesor de 25 pasos: 25 s (8,9× más lento) |
| Velocidad en modo hook int8 | 1,82× más rápido | — |
| Recuperación de diversidad DINO | 82 % de la brecha del profesor | 20 prompts OOD no vistos |
| CLIP score | 30.04 | Profesor: 30.06 (Δ-0.02) |
| Reducción de ruido en pasos 2–4 (basins) | 10,3× más silencioso | — |
| Nitidez en flujo híbrido (B21–41 FP32) | +26 % | 1,61 s |
| Tamaño del adaptador FFN-only | 1,01 MiB | — |
| Tamaño de los basins DeTangle | 265 KiB | — |

No se han publicado resultados de benchmarks estándar (FID, CLIP score global, etc.) en la información disponible; los datos anteriores provienen de las mediciones internas del autor en los espacios interactivos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el adaptador añade solo 1,83 MiB a los pesos del DiT base de 5B, por lo que el requisito dominante es el del modelo MOSS-Image base.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base es un DiT de 5B, por lo que se espera que requiera GPUs con al menos 8–12 GB de VRAM en cuantizaciones bajas, aunque el autor no lo especifica.
- Cabe en GPU consumer: no confirmado explícitamente, pero el tamaño del adaptador (1,83 MiB) no es el factor limitante.
- Opciones de despliegue: ComfyUI (con `LoraLoaderModelOnly` o el nodo `MAIDialTurboUnclamp`), modo hook dinámico int8. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un adaptador de difusión).
- Latencia y throughput: 0,98 s por imagen con el fichero principal; 1,61 s en el flujo híbrido B21–41 FP32; 1,82× de aceleración en modo hook int8.

## Comparativa con modelos similares

| Modelo | Tamaño | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-Image Turbo Shrink (este) | 1,83 MiB | MOSS-Image 5B DiT | other (hereda upstream) | Hugging Face, 0 descargas |
| LoRA original de akhaliq | 1.134 MB | MOSS-Image 5B DiT | no disponible | Hugging Face |
| Ideogram 4.6 Turbo Shrink | 820 KB – 5,69 MB | Ideogram 4.6 (9,3B) | other (hereda upstream) | Hugging Face, colección MATLOWAI |
| Z-Image Turbo Shrink | 331 KB – varios MB | Z-Image (6,15B) | other (hereda upstream) | Hugging Face, colección MATLOWAI |
| Qwen-Image 2.1 Turbo Shrink | 385 KB | Qwen-Image 2.1 (32 bloques) | other (hereda upstream) | Hugging Face, colección MATLOWAI |

La comparativa directa con el LoRA original de akhaliq es la más relevante: este adaptador es 621× más pequeño y 8,9× más rápido que el profesor de 25 pasos, con una pérdida de diversidad DINO del 18 %. Frente a los demás adaptadores de la colección Turbo Shrink, comparte metodología (M-Unclamp, basins DeTangle) pero se aplica a un modelo base distinto (MOSS-Image 5B frente a Ideogram 4.6, Z-Image o Qwen-Image).

## Limitaciones y advertencias

- Licencia "other" que hereda la licencia del modelo base MOSS-Image y del adaptador upstream de akhaliq: es necesario revisar ambas licencias antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0,0 GB: el modelo es muy reciente y no ha sido validado por la comunidad.
- La información de benchmarks proviene exclusivamente de mediciones internas del autor en espacios interactivos, no de evaluaciones independientes.
- El adaptador está diseñado para 4 pasos con CFG 1.0; su comportamiento fuera de esa configuración no está documentado.
- Los prompts de ejemplo están en inglés; no se documenta el rendimiento multilingüe.
- La recuperación de diversidad es del 82 % frente al profesor de 25 pasos: existe una pérdida medible de variedad en las salidas.
- El modo FFN-only elimina los pesos de atención; aunque el autor reporta renders nítidos, puede afectar a prompts que dependan de estructura espacial compleja.
- Los basins DeTangle requieren el flujo específico de self-gating de paso 1; su integración fuera de ComfyUI no está documentada.
- Riesgo de alucinación visual y sesgos del modelo base MOSS-Image: no se documentan en la información disponible, pero hereda los del modelo subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/moss-image-turbo-shrink
- Espacio interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología completa: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Colección Turbo Shrink (Ideogram 4.6): https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink
- Colección Turbo Shrink (MiniMax-H3): https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- Colección Turbo Shrink (Krea 2): https://huggingface.co/MATLOWAI/krea-2-turbo-shrink
- Colección Turbo Shrink (Z-Image): https://huggingface.co/MATLOWAI/z-image-turbo-shrink
- Colección Turbo Shrink (LTX-2.5): https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
- Colección Turbo Shrink (Qwen-Image 2.1): https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- Colección Turbo Shrink (FLUX.2-Klein): https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
