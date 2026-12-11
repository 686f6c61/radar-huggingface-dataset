# aksugator/Qwen3-8B-DreamFast-heretic-convrot

## Resumen

Qwen3-8B-DreamFast-heretic-convrot es un repositorio de repacks cuantizados del modelo Qwen3-8B, concretamente de la variante abliterada (sin mecanismos de rechazo) publicada por DreamFast. Lo desarrolla el usuario aksugator como builds nativos para ComfyUI, no como checkpoint estándar de transformers. El modelo base es Qwen3-8B de Alibaba Cloud (Apache-2.0), un transformer denso de 36 capas y 8.19B parámetros, al que DreamFast aplicó abliteración con Heretic v1.2.0 (3000 ensayos, ensayo 2681) reduciendo los rechazos de 100/100 a 13/100 en su conjunto de prueba, con una divergencia KL de 0.0838.

Este repositorio redistribuye el repack bf16 de DreamFast en tres formatos de cuantización propietarios de ComfyUI: int8 tensorwise con ConvRot, w6a8 (6 bits empaquetado) y w4a8 asimétrico (4 bits empaquetado), todos con grupos de 256 y escalas F32 por fila o canal. No es un fine-tune ni añade nueva abliteración: solo reempaqueta los 252 pesos lineales en formatos que ComfyUI carga mediante su ruta de embeddings cuantizados.

Su relevancia es acotada pero específica: sirve como text encoder sin censura para los grafos de Klein 9B y la familia Qwen-Image dentro de ComfyUI, con tamaños que van de 4.81 GiB a 8.79 GiB. No está pensado para inferencia con `AutoModelForCausalLM`, sino exclusivamente para el `CLIPLoader` de ComfyUI en versiones que soporten los formatos `int8_convrot`, `w6a8_convrot` y `asym_w4a8_convrot`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso, 36 capas, con q/k-norm) |
| Parametros totales | 8.19B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 tensorwise + ConvRot; w6a8 (6 bits empaquetado + int8 pins); w4a8 asimetrico (4 bits empaquetado + int8 pins) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con packing ConvRot de ComfyUI (no compatible con transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de 36 capas y 8.19B parámetros con atención estándar y tensores de normalización q/k. Sobre él, DreamFast aplicó abliteración con Heretic v1.2.0 (commit 19cdf7e) mediante 3000 ensayos, seleccionando el ensayo 2681, que redujo los rechazos de 100/100 a 13/100 con una divergencia KL de 0.0838 respecto al modelo original. Este repositorio no modifica la abliteración: solo reempaqueta los 252 pesos lineales (`q/k/v/o_proj`, `gate/up/down_proj` por capa) en los formatos ConvRot de ComfyUI, con escalas F32 por fila o canal y grupos de 256.

Los tres builds comparten la misma estructura de 399 tensores (252 lineales cuantizados + 147 en BF16). En int8, `embed_tokens`, `lm_head`, las 144 normas y `model.norm` permanecen en BF16. En w6a8 y w4a8, `embed_tokens` y `lm_head` se fijan a `int8_tensorwise` y las normas siguen en BF16. Cada capa incluye registros `comfy_quant` que permiten a ComfyUI seleccionar la ruta de dequantización sin configuración externa. No se documentan datos de entrenamiento adicionales, RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto como text encoder para grafos de ComfyUI (Klein 9B y familia Qwen-Image).
- Modo sin censura: la abliteración reduce los rechazos a 13/100 en el conjunto de prueba del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: ninguna documentada más allá del rol de text encoder; no se mencionan modo thinking, visión ni audio.

## Casos de uso

- Text encoder para Klein 9B en ComfyUI: cargar el archivo w6a8 con `CLIPLoader` y tipo `qwen_image` en grafos de generación de imagen que requieran un encoder sin censura y con menor huella de VRAM que el bf16.
- Text encoder para la familia Qwen-Image: usar el build int8 como referencia cuando la fidelidad al bf16 sea prioritaria y haya VRAM suficiente (8.79 GiB).
- Flujos de trabajo con VRAM limitada: el build w4a8 (4.81 GiB) permite encajar el encoder en GPUs de consumo junto al modelo de difusión, a costa de mayor pérdida por cuantización.
- Investigación sobre abliteración: comparar el comportamiento del encoder heretic frente al Qwen3-8B original en tareas de codificación de prompts, con la advertencia de que las métricas upstream no se transfieren a estos archivos cuantizados.
- Prototipado de pipelines de imagen personalizados: al no requerir config ni tokenizer propios, ComfyUI resuelve el tokenizer Qwen3 por tipo de CLIP, lo que simplifica el despliegue en entornos ya configurados.
- Evaluación de formatos ConvRot: servir como banco de pruebas para comparar int8, w6a8 y w4a8 en la misma arquitectura de 399 tensores y medir el impacto de la cuantización en la calidad del condicionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las cifras de evaluación upstream no se transfieren a estos archivos cuantizados. El único dato métrico aportado es la reducción de rechazos (13/100 frente a 100/100 del original) y la divergencia KL de 0.0838 de la abliteración, no de estos repacks.

## Requisitos de hardware

- VRAM estimada: 8.79 GiB (int8), 6.42 GiB (w6a8), 4.81 GiB (w4a8) solo para los pesos; hay que sumar la VRAM del modelo de difusión y del resto del grafo.
- GPU recomendadas: no especificadas en la información; el autor menciona pruebas en ROCm gfx110x.
- GPU de consumo: el build w4a8 (4.81 GiB) es el más viable en GPUs de 8-12 GB; w6a8 requiere al menos 8 GB libres; int8 exige 12 GB o más para convivir con el pipeline de imagen.
- Despliegue: exclusivamente ComfyUI mediante `CLIPLoader`, con una build que soporte `int8_convrot`, `w6a8_convrot` y `asym_w4a8_convrot` (ComfyUI 0.46.0 o superior con `comfy_kitchen` 0.2.42). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Qwen3-8B-DreamFast-heretic-convrot | 8.19B | no disponible | safetensors ConvRot (ComfyUI) | Apache-2.0 | Text encoder en ComfyUI |
| Qwen/Qwen3-8B | 8.19B | no disponible | safetensors (transformers) | Apache-2.0 | Texto general, con rechazos |
| DreamFast/qwen3-8b-heretic | 8.19B | no disponible | safetensors bf16 (ComfyUI) | Apache-2.0 | Text encoder sin censura, sin cuantizar |

La comparativa se limita a la cadena de procedencia porque no se dispone de datos de rendimiento ni de contexto para ninguno de los tres. La diferencia principal entre ellos es el formato de pesos y el nivel de cuantización, no la arquitectura ni los parámetros.

## Limitaciones y advertencias

- No es un checkpoint de transformers: `AutoModelForCausalLM.from_pretrained(...)` no carga estos archivos; solo funcionan en ComfyUI con soporte de los formatos ConvRot indicados.
- Modelo abliterado: los rechazos se reducen, no se eliminan (13/100 en el conjunto del autor); el uso debe ser lícito y responsable.
- La cuantización es con pérdida; el build w4a8 es el más agresivo y debe compararse con int8 sobre prompts propios antes de usarlo en producción.
- Solo se declara inglés como idioma soportado.
- No se distribuyen config ni tokenizer; dependen del tipo de CLIP de ComfyUI.
- Las métricas de evaluación upstream no aplican a estos archivos cuantizados.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es una build comunitaria no afiliada a Alibaba Cloud ni a los titulares de las marcas Qwen y Klein.
- Sin garantía de ningún tipo según la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aksugator/Qwen3-8B-DreamFast-heretic-convrot
- Modelo base abliterado: https://huggingface.co/DreamFast/qwen3-8b-heretic
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Herramienta Heretic (referencia en la model card): no disponible como enlace directo en la información proporcionada
- ComfyUI: no disponible como enlace directo en la información proporcionada
