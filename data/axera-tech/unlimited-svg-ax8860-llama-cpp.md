# AXERA-TECH/Unlimited-SVG-AX8860-llama.cpp

## Resumen

Unlimited-SVG-AX8860-llama.cpp es un paquete de despliegue en formato GGUF publicado por AXERA-TECH que permite ejecutar el modelo `baidu/Unlimited-SVG` sobre el acelerador NPU AX8860 de 4 núcleos, en precisión Full-BF16. El modelo convierte una imagen de entrada en código SVG vectorial de forma interactiva y en streaming, combinando un codificador visual DeepEncoder (SAM-ViT-B de 12 capas más CLIP-ViT-L de 24 capas con proyección lineal) y un decodificador MoE DeepSeek-V2 de aproximadamente 2,93 mil millones de parámetros totales y 0,57 activos, con 12 capas, 64 expertos enrutados más 2 compartidos y Top-6.

El repositorio incluye todo lo necesario para inferencia en placa: pesos BF16 del LLM (5,47 GiB) y del ViT (788 MiB), kernels precompilados `.axmodel` para NPU, binarios aarch64 de `llama.cpp`, un servidor web de generación SVG en streaming sin dependencias externas y un script de arranque. Es relevante porque demuestra una entrega de inferencia multimodal determinista (salidas idénticas entre ejecuciones verificadas por MD5) en hardware edge, con un DeepEncoder a 2048×2048 que produce 1057 tokens visuales y un contexto de 16K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: DeepEncoder (SAM-ViT-B 12 capas + CLIP-ViT-L 24 capas + proyeccion lineal) + decodificador MoE tipo DeepSeek-V2 |
| Parametros totales | 2.934.734.080 (aproximadamente 2,93B) |
| Parametros activos | Aproximadamente 0,57B (3B-A0.57B, Top-6 sobre 64 expertos enrutados + 2 compartidos) |
| Longitud de contexto | 16384 tokens (CTX=16384; KV Cache en BF16) |
| Tipos de cuantizacion | Full-BF16 (sin cuantizacion en esta entrega); formato GGUF con pesos BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`unlimited-svg-bf16.gguf`, `mmproj-unlimited-svg-bf16.gguf`) + kernels `.axmodel` para NPU AX8860 |
| Capas del decodificador | 12 |
| Expertos | 64 enrutados + 2 compartidos, Top-6 |
| Tokens visuales | 1057 por imagen (entrada 2048×2048) |
| Hardware objetivo | AX8860 (4-core NPU), binarios aarch64 |

## Arquitectura y entrenamiento

La arquitectura es multimodal de tipo encoder-decoder: un codificador visual DeepEncoder a resolución 2048×2048 compuesto por SAM-ViT-B (12 capas, con atención por ventanas y atención global) y CLIP-ViT-L (24 capas), seguido de una proyección lineal de 2048 a 1280 dimensiones que genera 1057 tokens visuales. El decodificador es un transformer MoE de 12 capas con 64 expertos enrutados más 2 compartidos y selección Top-6, con un total de 2,93B parámetros y aproximadamente 0,57B activos por token. El modelo card indica 16K de KV Cache en BF16.

La entrega de AXERA-TECH no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en el material proporcionado. La innovación destacable de esta entrega es la ejecución íntegra en BF16 sobre NPU, con 10 kernels deterministas para el ViT y 4 para el LLM, que produce salidas 100 % deterministas (tres ejecuciones repetidas con MD5 idéntico). Se ofrecen dos modos de despliegue: `llama-server` en placa con un servidor web local que genera y dibuja el SVG en streaming, o separación entre la placa (inferencia) y un equipo anfitrión (interfaz web).

## Capacidades

- Generación de código SVG vectorial en streaming a partir de una imagen de entrada.
- Codificación visual de alta resolución (2048×2048) con 1057 tokens visuales por imagen.
- Generación de texto y conversación (etiqueta `conversational`, plantilla `chat_template.jinja`).
- Modo de razonamiento: el modelo card no menciona etiquetas think; no disponible.
- Tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la ficha de idiomas no está disponible; el prompt de referencia del ejemplo usa la cadena `<__media__> SVG:`.
- Inferencia determinista en BF16 (parámetro `temp=0.0`, `max=16384` recomendado en los ejemplos).
- Servidor compatible con la API de OpenAI (`llama-server`, puerto 127.0.0.1:8861) e interfaz web con visualización y exportación a `.svg` y `.png`.

## Casos de uso

- Vectorización automática de imágenes y logotipos: el modelo transforma una captura o fotografía en SVG editable, útil en pipelines de diseño gráfico donde se necesita salida vectorial en lugar de ráster.
- Generación interactiva de ilustraciones en navegador: el servidor web incluido dibuja el SVG elemento a elemento y permite zoom y exportación, adecuado para demostraciones o herramientas internas de diseño asistido.
- Digitalización de diagramas técnicos y esquemas: el codificador a 2048×2048 conserva detalle fino, útil para convertir planos o esquemas en SVG escalable.
- Procesamiento en edge con NPU: el paquete corre en AX8860 con 6,24 GiB de pesos, escenario de despliegue local sin GPU dedicada donde se requiere privacidad o baja latencia en red.
- Integración vía API OpenAI-compatible: el servidor `llama-server` permite conectar la generación SVG a aplicaciones existentes que hablen el protocolo OpenAI sin reescribir clientes.
- Evaluación comparativa y reproducción de rendimiento: el script `bench.sh` y los kernels deterministas permiten medir latencia y throughput reproducible en placa.
- Procesamiento por lotes de imágenes (CLI): `llama-mtmd-cli` admite una imagen y un límite de tokens por ejecución, apto para convertir colecciones de imágenes en SVG offline.

## Benchmarks y rendimiento

Se presentan los datos de rendimiento medidos en AX8860 (4-core NPU, CTX=16384, `-b 2048 -ub 2048`, Full-BF16 determinista):

| Metrica | Valor medido | Notas |
|---|---:|---|
| DeepEncoder 2048×2048 ViT (caliente) | 580,3 ms | `llama-server` residente, 10 kernels NPU |
| DeepEncoder 2048×2048 ViT (frio, CLI) | 607,9 ms | `llama-mtmd-cli`, proceso único |
| LLM Prefill (`pp1024`) | más de 2200 tok/s | 1057 tokens visuales en menos de 0,5 s |
| LLM Decode (`tg128`) | 115–150 tok/s | MoE Top-6 en Full-BF16 |
| Ocupación de pesos | 6,24 GiB | LLM 5,47 GiB + ViT 788 MiB |

Desglose por fases del ViT (caliente):

| Fase | Kernel | Tiempo |
|---|---|---:|
| SAM Patch Embed | `usvg_sam_patch` | 8–12 ms |
| SAM Window Attention ×8 (40 llamadas) | `usvg_sam_win` + pack/unpack | 160,4 ms + aprox. 16 ms |
| SAM Global Attention ×4 | `usvg_sam_glb_{pre,attn,post}` | 342,4 ms |
| SAM Conv Neck (FP32-acc) | `usvg_sam_neck` | 17,6 ms |
| CLIP-ViT-L ×24 (1025 tokens) | `usvg_clip_layer` | 57,8 ms |
| Proyección lineal (2048 → 1280) | `usvg_clip_proj` | aprox. 2 ms |
| Total ViT en caliente | 10 kernels | 580,3 ms |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo de esta entrega: AX8860 (NPU de 4 núcleos) con binarios aarch64 precompilados; no es una entrega pensada para GPU convencional.
- VRAM aproximada: los pesos suman 6,24 GiB en Full-BF16 (5,47 GiB LLM + 788 MiB ViT), más el coste de la KV Cache de 16K tokens en BF16.
- GPU recomendadas: no aplica a esta entrega; no se indican modelos de GPU compatibles en la documentación.
- ¿Cabe en GPU de consumo? No disponible para esta entrega; el empaquetado está orientado a NPU AX8860.
- Opciones de despliegue: `llama-server` (API compatible con OpenAI en 127.0.0.1:8861), `llama-mtmd-cli` (CLI), servidor web local (`web/server.py`, Python 3 estándar; Pillow opcional) y script de arranque `run.sh` con modos `-w`, `-s`, `-i`.
- Latencia y throughput: ViT en caliente 580,3 ms; prefill superior a 2200 tok/s; decode 115–150 tok/s según las mediciones del model card.
- Almacenamiento: el repositorio ocupa 6,9 GB.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otros modelos de generación de SVG o de visión-lenguaje.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo, idiomas soportados ni composición del entrenamiento.
- Riesgo de alucinación: no documentado; al generar código SVG, el modelo puede producir geometrías o etiquetas inválidas en ejemplos complejos, aunque no hay evidencia cuantificada en la información disponible.
- La entrega está ligada a hardware AX8860 con kernels `.axmodel` precompilados; no se documenta funcionamiento en CUDA, Metal u otras plataformas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El determinismo (MD5 idéntico entre ejecuciones) solo se verifica en las condiciones reportadas (CTX=16384, `-b 2048 -ub 2048`, Full-BF16).
- Los ejemplos recomiendan `temp=0.0` y `max=16384`, es decir, generaciones más largas que la mitad del contexto; la calidad puede degradarse con prompts muy extensos.
- Los 16384 tokens de contexto incluyen los 1057 tokens visuales; el margen para texto e historial de conversación se reduce en proporción.
- No hay datos sobre tool calling, agentes ni capacidad multilingüe, por lo que no debe asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Unlimited-SVG-AX8860-llama.cpp
- Modelo base: `baidu/Unlimited-SVG` (citado en la model card; no se proporciona enlace específico)
- Demo: `assets/chiikawa.gif` incluido en el repositorio
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada
