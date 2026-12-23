# AXERA-TECH/Unlimited-SVG-AX8860-llama.cpp

## Resumen

Unlimited-SVG-AX8860-llama.cpp es un paquete de despliegue listo para ejecutar del modelo `baidu/Unlimited-SVG` sobre la NPU AX8860 de AXERA (4 núcleos), empaquetado en formato GGUF e integrado con el ecosistema llama.cpp. El modelo combina un codificador visual DeepEncoder de 2048×2048 (SAM-ViT-B de 12 capas más CLIP-ViT-L de 24 capas y una proyección lineal, con 1057 tokens visuales) con un decodificador MoE tipo DeepSeek-V2 de 3B parámetros totales y 0,57B activos (12 capas, 64 expertos enrutados más 2 compartidos, Top-6). Su tarea principal es la generación de SVG vectorial a partir de una imagen de entrada, con salida en streaming.

El repositorio incluye los pesos en precisión Full-BF16 (5,47 GiB para el LLM y 788 MiB para el ViT), kernels `.axmodel` precompilados para la NPU AX8860, binarios aarch64 de llama.cpp (`llama-server`, `llama-mtmd-cli`, `llama-bench`), una interfaz web de dibujo SVG en tiempo real sin dependencias externas y seis imágenes de prueba. La inferencia es determinista en modo Full-BF16: tres ejecuciones repetidas producen el mismo MD5.

Es relevante porque demuestra la ejecución de un modelo multimodal MoE de 3B en hardware de borde (NPU de 4 núcleos) con cuantización BF16 sin pérdida, alcanzando unos 115-150 tok/s en decodificación y más de 2200 tok/s en prefill, con tiempos de codificación visual en torno a 580 ms en caliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: DeepEncoder 2048×2048 (SAM-ViT-B 12 capas + CLIP-ViT-L 24 capas + proyección lineal) + decodificador MoE tipo DeepSeek-V2 (12 capas, 64 expertos enrutados + 2 compartidos, Top-6) |
| Parametros totales | 2.934.734.080 (aproximadamente 2,93B) |
| Parametros activos | 0,57B (3B-A0.57B, según la model card) |
| Longitud de contexto | 16384 tokens (16K BF16 KV Cache) |
| Tipos de cuantizacion | Full-BF16 (sin cuantización; ViT, LLM y KV Cache en BF16) |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el prompt de ejemplo usa inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`unlimited-svg-bf16.gguf` 5,47 GiB y `mmproj-unlimited-svg-bf16.gguf` 788 MiB) más kernels propietarios `.axmodel` para NPU AX8860 |

## Arquitectura y entrenamiento

El modelo es un sistema multimodal de dos partes. El codificador visual DeepEncoder procesa imágenes a 2048×2048 y produce 1057 tokens visuales: usa SAM-ViT-B de 12 capas (con atención por ventanas y atención global) seguido de CLIP-ViT-L de 24 capas y una proyección lineal de 2048 a 1280 dimensiones. El decodificador es un transformer MoE de 12 capas con 64 expertos enrutados y 2 expertos compartidos, enrutamiento Top-6, y un total de 3B parámetros de los cuales 0,57B están activos por token. La caché KV es de 16K tokens en BF16.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa. La característica técnica destacable de este repositorio no es el entrenamiento del modelo, sino el despliegue: kernels NPU deterministas específicos para AX8860 (10 kernels para el ViT y 4 para el LLM) y ejecución íntegra en BF16 sin pérdida de precisión, con salida reproducible bit a bit.

## Capacidades

- Generación de SVG vectorial a partir de una imagen: el modelo produce código SVG completo y lo emite en streaming.
- Comprensión de imágenes: entrada visual de 2048×2048 codificada en 1057 tokens.
- Generación de texto multimodal condicionada a la imagen y al prompt (formato de prompt con marcador `<__media__>`).
- Razonamiento sobre contenido visual para estructurar elementos gráficos del SVG.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la documentación.
- Modo de generación determinista con temperatura 0,0 (recomendado en 5 de las 6 imágenes de prueba).
- Salida en streaming con monitorización de tiempos por fase en la interfaz web.

## Casos de uso

- Vectorización automática de imágenes a SVG: a partir de una fotografía o ilustración, el modelo genera un SVG editable. Es adecuado porque el decodificador MoE de 0,57B activos mantiene un throughput de 115-150 tok/s en NPU, suficiente para emitir SVG largos (hasta 16384 tokens) en un tiempo interactivo.
- Diseño asistido en tiempo real: la interfaz web integrada muestra el dibujo vectorial elemento a elemento con zoom y exportación a `.svg` y `.png`, útil para diseñadores que quieren iterar sobre una imagen de referencia.
- Generación de iconos y logotipos a partir de bocetos: el modelo convierte una imagen de entrada en código SVG reutilizable en pipelines de diseño o documentación técnica.
- Automatización de documentación técnica: convertir diagramas o capturas en SVG vectorial para insertarlos en manuales y wikis con calidad escalable.
- Prototipado en dispositivos de borde (edge): el paquete se ejecuta sobre la NPU AX8860 con 6,24 GiB de pesos totales, lo que permite desplegar generación de SVG en hardware embebido sin GPU dedicada.
- Servicio de API compatible con OpenAI: `llama-server` expone un endpoint compatible con OpenAI en el puerto 8861, lo que permite integrar la generación de SVG en aplicaciones web o pipelines de CI/CD.
- Evaluación reproducible de modelos multimodales: el modo Full-BF16 determinista (MD5 idéntico en tres ejecuciones) sirve para pruebas de regresión y validación de calidad en producción.

## Benchmarks y rendimiento

Datos medidos en AX8860 (4 núcleos NPU), `CTX=16384`, `-b 2048 -ub 2048`, Full-BF16 determinista:

| Metrica | Valor medido | Notas |
|---|---|---|
| DeepEncoder 2048×2048 ViT (caliente) | 580,3 ms | `llama-server` residente, 10 kernels deterministas |
| DeepEncoder 2048×2048 ViT (frío CLI) | 607,9 ms | `llama-mtmd-cli` en proceso único |
| LLM Prefill (`pp1024`) | ~2200+ tok/s | Prefill de 1057 tokens visuales en menos de 0,5 s |
| LLM Decode (`tg128` / generación real) | ~115-150 tok/s | 12 capas MoE Top-6 en Full-BF16 |
| Ocupación total de pesos | 6,24 GiB | LLM 5,47 GiB + ViT 788 MiB |

Desglose de tiempos del ViT por etapa (10 kernels NPU):

| Etapa | Kernel | Tiempo |
|---|---|---|
| SAM Patch Embed | `usvg_sam_patch` | ~8-12 ms |
| SAM Window Attention ×8 (40 llamadas) | `usvg_sam_win` + pack/unpack | 160,4 ms + ~16 ms |
| SAM Global Attention ×4 | `usvg_sam_glb_{pre,attn,post}` | 342,4 ms |
| SAM Conv Neck (acumulación FP32) | `usvg_sam_neck` | 17,6 ms |
| CLIP-ViT-L ×24 (1025 tokens) | `usvg_clip_layer` | 57,8 ms |
| Proyector lineal (2048 a 1280) | `usvg_clip_proj` | ~2 ms |
| Total ViT en caliente | 10 kernels | 580,3 ms |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/residentes en memoria: 6,24 GiB de pesos en Full-BF16 (5,47 GiB LLM + 788 MiB ViT), más la caché KV BF16 de 16K tokens.
- Hardware objetivo: NPU AX8860 de AXERA con 4 núcleos y arquitectura aarch64. Es el único hardware para el que se proporcionan kernels precompilados.
- GPU consumer: no aplica; el paquete está orientado a la NPU AX8860. Los binarios de `bin/` son aarch64 y los kernels `.axmodel` son específicos de la NPU.
- Opciones de despliegue: `llama-server` (API compatible con OpenAI en el puerto 8861), `llama-mtmd-cli`, `llama-cli`, `llama-completion`, `llama-bench`, `llama-perplexity`, y el servidor web `web/server.py` (Python 3, sin dependencias externas).
- Latencia y throughput: ViT en caliente 580,3 ms; prefill ~2200+ tok/s; decodificación ~115-150 tok/s.
- Despliegue separado: es posible ejecutar la inferencia en la placa AX8860 y la interfaz web en un host con Python 3 (con Pillow opcional para vista previa 2048×2048).

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. La tabla siguiente recoge únicamente los datos documentados del modelo y marca como no disponibles los campos de los alternativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Unlimited-SVG (AX8860) | 2,93B totales / 0,57B activos (MoE) | 16K | Apache-2.0 | GGUF + kernels NPU AX8860 |
| `baidu/Unlimited-SVG` (modelo base) | No disponible en la información | No disponible | No disponible | No disponible |
| Alternativas de generación imagen-a-SVG | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no evaluado; al tratarse de generación de código SVG a partir de una imagen, pueden aparecer elementos gráficos inexistentes o imprecisos en la imagen de entrada.
- Limitaciones de contexto: ventana de 16K tokens; las imágenes de prueba recomiendan `max=16384`, por lo que SVGs muy complejos pueden truncarse.
- Idiomas: no se especifican los idiomas soportados; el prompt de ejemplo está en inglés.
- Licencia: Apache-2.0, permisiva para uso comercial. Los kernels `.axmodel` y los binarios de AXERA pueden tener condiciones propias no detalladas en la model card.
- Dependencia de hardware: los kernels y binarios son específicos de la NPU AX8860 (aarch64); el paquete no es portable a GPU o CPU genéricas sin recompilar.
- Precisión: el paquete es Full-BF16, lo que implica 6,24 GiB de pesos; no se ofrecen versiones cuantizadas (Q4, Q8) en este repositorio.
- Determinismo: solo garantizado en modo Full-BF16; con temperatura mayor que 0 (como en `test4`, `temp=0.6`) la salida deja de ser determinista.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Unlimited-SVG-AX8860-llama.cpp
- Modelo base citado en la model card: `baidu/Unlimited-SVG` (sin URL directa en la información proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
