# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (framework MLX) de microsoft/AesCode-32B, un modelo multimodal de 32B parametros derivado de Qwen3-VL-32B-Instruct y especializado en generar codigo HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe con licencia Apache 2.0 y es un fine-tune con la direccion de rechazo ablacionada (abliterated) sobre la torre de lenguaje.

El modelo resuelve la tarea de "aesthetic code generation": dado un screenshot de un diseno (slides, posters, dashboards, paginas de producto), produce el codigo HTML/CSS que lo reproduce. Esta build concreta comprime solo la torre de lenguaje a 4 bits mientras mantiene los 351 tensores de `vision_tower` en bfloat16, de modo que la ruta visual conserva su calidad y el modelo sigue "viendo" la imagen.

Es relevante para desarrolladores en macOS con chips M-series que quieren ejecutar un modelo de 32B de forma local, privada y sin conexion (~18 GB en disco), integrandolo en flujos como Claude Code Local. El contexto no se indica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language); implementacion `Qwen3VLForConditionalGeneration` heredada de Qwen3-VL-32B-Instruct |
| Parametros totales | 32B (segun el nombre del modelo y el modelo base microsoft/AesCode-32B); conteo detallado no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en la torre de lenguaje; bfloat16 en la torre de vision (351 tensores `vision_tower.*`); la familia ofrece bf16, 8-bit y 4-bit |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), ~19.6 GB de repositorio, ~18 GB en disco |
| Pipeline | image-text-to-text |
| Libreria / runtime | mlx, mlx-vlm |
| Tecnica de modificacion | Abliteration (ablacion direccional de rechazo, Arditi et al. 2024) sobre la torre de lenguaje, direccion tomada de la capa 44 de 64 |
| Modelo base | microsoft/AesCode-32B (fine-tune de Qwen/Qwen3-VL-32B-Instruct) |

## Arquitectura y entrenamiento

El modelo base, microsoft/AesCode-32B, es un finetune de Qwen3-VL-32B-Instruct bajo la clase `Qwen3VLForConditionalGeneration`, por lo que combina una torre de vision con un transformer de lenguaje. El paper de Microsoft "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860) describe el enfoque de recompensas desacopladas cross-modales para la generacion de codigo esteticamente fiel al screenshot de referencia. No hay datos en la informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

Esta build aplica abliteration segun la tecnica de Arditi et al. (arXiv:2406.11717): ablacion direccional sobre la torre de lenguaje usando la direccion de rechazo de la capa 44 de 64, sin tocar la torre de vision. Ademas, solo la torre de lenguaje se cuantiza a 4 bits mientras los 351 tensores de la torre de vision permanecen en bfloat16, con `vision_config` y los configs del procesador intactos. El autor indica que cada tamano se valida con un "gate" visual (auditoria SEO, marketing y accesibilidad sobre una captura real) antes de publicarse.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla: reconstruccion de slides, posters, dashboards, paginas de producto.
- Comprension de imagen y texto (image-text-to-text): lectura de layouts, identificacion de elementos de UI, generacion de texto alternativo (alt-text) para imagenes.
- Auditoria de paginas web: analisis de SEO, marketing y accesibilidad sobre una captura.
- Conversacion multi-turno (tag conversational).
- Generacion de codigo orientada a diseno visual; capacidades generales de codigo y razonamiento no cuantificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la metadata.
- Ejecucion local en Apple Silicon sin nube, sin API keys y sin telemetria.

## Casos de uso

- Reconstruccion de disenos desde screenshots: el modelo recibe una captura de un slide o poster y genera un unico archivo HTML con CSS en linea, util para pasar de mockups a prototipos funcionales rapidamente.
- Generacion de landings y paginas de producto: a partir de una captura de una tienda (por ejemplo, una pagina de producto con precio, botones y badges), produce el HTML/CSS correspondiente para prototipado o migracion.
- Auditoria de accesibilidad y SEO sobre capturas: el modelo puede analizar una pagina renderizada y devolver observaciones sobre estructura, jerarquia y textos alternativos, como demuestra el test del autor con ineedhemp.com.
- Creacion automatica de alt-text para catalogos e imagenes de producto: la ruta de vision en bf16 permite describir imagenes de forma util para accesibilidad y SEO.
- Prototipado local de interfaces en macOS: integrandolo en Claude Code Local o en `mlx-vlm`, un desarrollador puede generar HTML a partir de referencias visuales sin enviar datos a servicios externos.
- Conversion de dashboards y visualizaciones en maquetas HTML: reconstruccion de paneles con tarjetas, graficos y tablas para iteracion rapida en entorno offline y con proteccion de datos.

## Benchmarks y rendimiento

Los numeros disponibles corresponden al modelo original AesCode-32B en el benchmark de sus autores (300 muestras de tipo infografia, puntuadas en seguimiento de reglas y calidad visual). No hay benchmark especifico de esta build 4-bit MLX.

| Modelo (con imagen de referencia salvo indicado) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos de la version abliterated 4-bit MLX en la informacion disponible. Para evaluaciones de vision general del backbone, el autor remite a las evaluaciones oficiales de Qwen3-VL-32B-Instruct.

## Requisitos de hardware

- Tamano en disco: ~18 GB (repositorio ~19.6 GB), gracias a la cuantizacion 4-bit de la torre de lenguaje.
- VRAM/unified memory estimada: no disponible de forma oficial; por tamano (~18 GB de pesos) el modelo requiere memoria unificada en torno a esa cifra mas overhead, por lo que encaja en Macs con 24-32 GB o mas. El autor indica que el 4-bit es "para las maquinas mas pequenas"; bf16 es la version de calidad completa.
- GPU recomendadas: Apple Silicon (chips de la serie M); no se mencionan GPUs NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada suficiente; no aplica a GPUs de consumo estandar con CUDA en esta build (es MLX).
- Opciones de despliegue: `mlx-vlm` (`python -m mlx_vlm.generate --model ... --image ...`), e integracion en Claude Code Local.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/AesCode-32B-abliterated-MLX-4bit | 32B (4-bit LM, bf16 vision) | no disponible | Screenshot a HTML/CSS, abliterated, local Apple Silicon | Apache 2.0 | Hugging Face, MLX via mlx-vlm |
| microsoft/AesCode-32B | 32B | no disponible | Screenshot a HTML/CSS (modelo original) | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | Vision-language general | no disponible en esta ficha | Hugging Face |
| Variantes divinetribe MLX bf16 / 8-bit | 32B | no disponible | Misma funcionalidad, distinta precision | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo: el modelo puede generar contenido que el modelo original rechazaria. El propio autor advierte que "abliteration elimina la direccion de rechazo" y que la responsabilidad del uso recae en quien lo construye.
- La cuantizacion a 4 bits introduce perdida de precision; el autor indica que no anade conocimiento ni garantiza correccion de la salida.
- La torre de vision permanece en bf16, pero los posibles efectos de la cuantizacion sobre tareas visuales finas no estan documentados de forma independiente.
- Soporte de idiomas limitado a ingles segun la metadata; no hay datos de rendimiento en castellano.
- No hay benchmarks publicados especificos de esta build; los numeros citados son del modelo original.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto muy largo sin verificar la configuracion del modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las restricciones del modelo base Qwen3-VL-32B-Instruct y de AesCode-32B en sus respectivas paginas.
- Dependiente del ecosistema MLX/Apple Silicon; no es desplegable directamente con vLLM o llama.cpp tipo GGUF en la informacion disponible.
- Riesgo de alucinacion en reconstruccion de UI: el modelo puede inventar elementos no presentes en la captura o generar CSS funcional pero con discrepancias visuales.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper AesCode (arXiv): https://arxiv.org/abs/2610.18860
- Paper de abliteration (arXiv): https://arxiv.org/abs/2406.11717
- Proyecto del autor en GitHub: https://github.com/nicedreamzapp
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
