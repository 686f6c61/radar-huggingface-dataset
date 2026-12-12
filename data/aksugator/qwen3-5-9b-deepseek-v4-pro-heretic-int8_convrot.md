# aksugator/Qwen3.5-9B-DeepSeek-V4-Pro-heretic-int8_convrot

## Resumen

Este repositorio contiene tres builds cuantizados en formato ConvRot del modelo `DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, un text encoder de 9B parámetros derivado de Qwen3.5-9B. La cadena de procedencia es larga: parte de Qwen3.5-9B (Apache-2.0), se destila con SFT y GSPO sobre unas 250.000 muestras de matemáticas y STEM generadas por DeepSeek-V4-Pro, y posteriormente se le aplica una ablación Heretic (ARA, capas 9 a 24, Heretic v2.0.0.dev0) que elimina los rechazos del modelo. El resultado es un modelo sin censura orientado a razonamiento y contenido STEM.

El autor, `aksugator`, no entrena ni modifica los pesos más allá del reempaquetado: convierte las capas lineales a los formatos `int8_convrot`, `w6a8_convrot` y `w4a8_convrot` que consume ComfyUI como text encoder. Incluye la torre de visión (549 tensores) y la cabeza MTP (multi-token prediction) para decodificación especulativa. El repo pesa 24,8 GB en total y la build de referencia int8 ocupa 9,75 GB.

Es relevante ahora porque permite usar un encoder de 9B con capacidades multimodales y decodificación especulativa dentro de flujos de ComfyUI (MOSS-Image / Krea 2) sin necesidad de un checkpoint transformers completo, algo que hasta hace poco requería infraestructura propia. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (`linear_attn`) y atención completa; torre de visión; cabeza MTP; derivado de Qwen3.5-9B |
| Parámetros totales | 9B (modelo base Qwen3.5-9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 tensorwise + ConvRot; w6a8 (6 bits empaquetado, K→0,75K); w4a8 asimétrico (4 bits empaquetado, K→0,5K); pins int8 en 110 capas |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con empaquetado ConvRot de ComfyUI (no cargable con `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer con atención lineal en parte de sus capas (`linear_attn.in_proj_a/b`, `A_log`, `norm`) y una torre de visión completa, lo que le da capacidad image-text-to-text. Sobre esa base, `Jackrong` aplicó una destilación de DeepSeek-V4-Pro mediante SFT y GSPO (optimización de política con recompensa group-relative) sobre aproximadamente 250.000 muestras de matemáticas y STEM. Después, `xtools-at` aplicó una ablación Heretic con ARA en las capas 9 a 24 usando Heretic v2.0.0.dev0, que suprime el comportamiento de rechazo.

Las builds de este repositorio no reentrenan nada: reempaquetan las capas lineales a los formatos ConvRot de ComfyUI. Se mantienen 110 capas fijadas en int8 tensorwise (embeddings, `lm_head` y toda la torre visual) con una escala F32 por fila de salida. Las 207 capas restantes del LM y de la cabeza MTP se cuantizan al ancho de cada build, con escalas F32 por canal más una escala relativa `fp8_e4m3` por cada 16 pesos. Permanecen en BF16 `linear_attn.in_proj_a/b`, `visual.merger` y `mtp.fc`; en F32, `linear_attn.A_log` y `linear_attn.norm`. La cabeza MTP se incluye y ComfyUI la activa automáticamente al detectar `mtp.fc.weight`, habilitando decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento, con especial énfasis en matemáticas y STEM por la destilación de DeepSeek-V4-Pro.
- Procesamiento image-text-to-text: la torre de visión completa se conserva en las tres builds.
- Decodificación especulativa mediante la cabeza MTP incluida (verificada con `mtp = 3` en ComfyUI).
- Comportamiento sin censura (abliteración Heretic), sin rechazos ante peticiones que el modelo base rechazaría.
- Multilingüe limitado a inglés y chino.
- Funciona como text encoder / CLIP en ComfyUI, no como modelo generativo autónomo en transformers.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Codificación de prompts en ComfyUI para MOSS-Image / Krea 2: se carga con `CLIPLoader` tipo `qwen_image` y actúa como encoder de texto del pipeline de generación de imagen, aprovechando la build w6a8 como opción por defecto casi sin pérdida.
- Razonamiento matemático y STEM en local: la destilación sobre 250.000 muestras de matemáticas y ciencia lo hace adecuado para resolver problemas técnicos, explicar derivaciones o generar ejercicios, con la ventaja de no requerir conexión externa.
- Generación de contenido sin restricciones editoriales: la ablación Heretic permite abordar temas que los modelos alineados rechazan, útil en investigación creativa o análisis de contenido sensible.
- Prototipado de decodificación especulativa: la cabeza MTP incluida y funcional permite experimentar con generación acelerada en ComfyUI (`TextGenerateV2` con `mtp` activo) sin montar infraestructura propia.
- Evaluación de cuantización agresiva: las tres builds (int8, w6a8, w4a8) permiten medir el impacto de la cuantización en un mismo modelo con un pipeline reproducible y hashes SHA-256 publicados.
- Flujos multimodales ligeros: la torre de visión conservada permite tareas image-text-to-text en un único archivo de menos de 10 GB, adecuado para equipos con una sola GPU consumer.
- Investigación sobre alineación y abliteración: comparar el comportamiento del modelo heretic frente al base Qwen3.5-9B en tareas de rechazo es un caso de estudio directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una verificación cualitativa: con `mtp = 3` en una RX 7800 XT, la respuesta greedy a una suma es correcta en w6a8 y w4a8 (`"17 + 25 equals 42."`), y con muestreo y semilla fija la build MTP genera una frase distinta a la de `mtp = off`, lo que confirma que la decodificación especulativa se ejecuta y ambas salidas son coherentes.

## Requisitos de hardware

- VRAM estimada: int8 ~9,75 GB de pesos; w6a8 ~8,41 GB; w4a8 ~6,63 GB. Añadir overhead de activaciones y contexto (no cuantificado en la información disponible).
- GPU verificada: AMD RX 7800 XT (ROCm gfx110x) con ComfyUI 0.46.0 y `comfy_kitchen` 0.2.42.
- Cabe en GPU consumer de 12-16 GB con la build w4a8 o w6a8; la int8 requiere al menos 12 GB libres en la práctica.
- Despliegue: exclusivamente ComfyUI mediante `CLIPLoader`; no funciona con vLLM, llama.cpp, Ollama ni TGI, ni con `AutoModelForCausalLM.from_pretrained`.
- Requiere una build de ComfyUI con soporte de `int8_convrot` y cuantización agrupada; PyTorch estándar no es suficiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (w6a8) | 9B | no disponible | Apache-2.0 | safetensors ConvRot | Solo ComfyUI; sin censura; visión; MTP |
| Qwen/Qwen3.5-9B | 9B | no disponible | Apache-2.0 | safetensors transformers | Modelo base alineado; cargable en transformers |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | no disponible | Apache-2.0 | BF16 (19,3 GB) | Padre sin cuantizar; sin censura; más VRAM |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9B | no disponible | Apache-2.0 | safetensors transformers | Distilación sin ablación; alineado |

## Limitaciones y advertencias

- No es un checkpoint transformers: `AutoModelForCausalLM.from_pretrained` fallará; solo carga en ComfyUI con `CLIPLoader`.
- Dependencia de una build concreta de ComfyUI (`int8_convrot`, `comfy_kitchen`); versiones anteriores no lo cargarán.
- Solo inglés y chino; sin soporte documentado de español.
- Modelo abliterado: puede generar contenido ofensivo, ilegal o dañino sin filtros; no apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente a un modelo de 9B destilado; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- La ablación puede degradar capacidades de razonamiento o coherencia en comparación con el modelo alineado; no se documenta evaluación de este efecto.
- La cuantización w4a8 puede introducir pérdida de calidad; el autor recomienda probar contra int8 primero.
- El fallo conocido de `mtp.fc` en int8 (`hipErrorInvalidValue`) se evita manteniéndolo en BF16, pero otras configuraciones no están verificadas.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Sin archivos de config ni tokenizer: dependen de que ComfyUI los aporte para el tipo CLIP Qwen3.5.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aksugator/Qwen3.5-9B-DeepSeek-V4-Pro-heretic-int8_convrot
- Modelo base (padre sin cuantizar): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Distilación DeepSeek-V4-Pro: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Modelo profesor DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Referencia de cuantización Comfy-Org/MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image
