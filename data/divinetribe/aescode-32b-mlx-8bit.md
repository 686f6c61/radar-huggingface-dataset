# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/AesCode-32B, publicada por el usuario divinetribe para su ejecución nativa en Apple Silicon. AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct (clase `Qwen3VLForConditionalGeneration`) desarrollado por el equipo de Microsoft, especializado en generación de código estético: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, pósteres, dashboards, páginas de producto). Esta variante mantiene la torre de visión en bfloat16 (351 tensores `vision_tower.*`) mientras cuantiza únicamente la torre de lenguaje a 8 bits, con el objetivo de conservar la calidad de la ruta de imagen.

El modelo resuelve el problema de la conversión imagen-a-código con fidelidad visual, un caso de uso cada vez más demandado en prototipado de interfaces, auditoría de diseño y automatización de maquetación. La relevancia de esta build concreta es la ejecución local y privada en Macs de la serie M, sin necesidad de nube ni claves de API, con un tamaño aproximado de 34 GB en disco (frente a los 36 GB del repositorio, que incluye ficheros auxiliares).

La información disponible sobre el modelo base es limitada: se conoce su procedencia (Microsoft), su paper asociado (arXiv:2610.18860) y algunos datos de benchmark, pero no se detallan la composición del dataset de entrenamiento ni el proceso de alineación. Esta ficha distingue explícitamente entre los datos del modelo base y los de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration), vision tower + language tower |
| Parametros totales | 32B (según denominación del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en la torre de lenguaje; bf16 en la torre de visión (351 tensores) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base AesCode-32B es un finetune de Qwen3-VL-32B-Instruct, un transformer multimodal con una torre de visión y una torre de lenguaje. La innovación específica del finetune de Microsoft, según el título de su paper ("Aesthetic Code Generation with Decoupled Cross-Modal Rewards"), es el uso de recompensas cross-modales desacopladas durante el entrenamiento, orientadas a la generación de código estéticamente fiel a una referencia visual. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

Esta build concreta no modifica la arquitectura: aplica cuantización de 8 bits únicamente a la torre de lenguaje y preserva los 351 tensores de la torre de visión en bfloat16, junto con `vision_config` y los configuración del procesador. El autor declara haber validado la ruta de visión antes de publicar, alimentando una captura real de una página de producto y comprobando que el modelo identificaba elementos de la página y generaba texto alternativo utilizable.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen o captura de pantalla, con CSS inline en un único fichero.
- Comprensión visual de interfaces: lectura de titulares, botones, badges, valoraciones e imágenes de producto.
- Auditoría de páginas web: SEO, marketing y accesibilidad, más generación de texto alternativo para imágenes.
- Generación de texto y conversación multi-turno en inglés.
- Pipeline `image-text-to-text` (entrada imagen + texto, salida texto).
- Ejecución local en Apple Silicon mediante `mlx-vlm`, sin telemetría ni claves de API.
- Integración con Claude Code Local según el autor (ejecución del modelo dentro de esa herramienta en local).

No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento agéntico multi-paso, matemáticas avanzadas, audio ni modo thinking.

## Casos de uso

- Recreación de maquetas a partir de capturas: el modelo recibe una captura de un diseño (póster, slide, dashboard) y devuelve un fichero HTML con CSS inline, adecuado para prototipado rápido de interfaces sin escribir el marcado a mano.
- Auditoría SEO automatizada: dado el screenshot de una página de producto, el modelo identifica el H1, los elementos de confianza y las llamadas a la acción, y produce recomendaciones de marketing y SEO, como demuestra la validación del autor sobre ineedhemp.com.
- Generación de texto alternativo accesible: a partir de imágenes de producto, el modelo redacta descripciones precisas ("producto en acabado metálico con agarre texturado y cámara de vidrio") que pueden volcarse directamente en atributos `alt`.
- Prototipado de páginas de producto en comercio electrónico: el modelo traduce una referencia visual de una PDP a HTML/CSS, útil para equipos que iteran diseños antes de pasar a producción.
- Conversión de diseños a código en flujos locales y privados: al ejecutarse en un Mac de la serie M sin nube, es apto para equipos con requisitos de confidencialidad sobre capturas de producto o diseños internos.
- Asistencia dentro de Claude Code Local: el autor indica que puede usarse como modelo local dentro de esa herramienta, lo que permite flujos de generación de código asistida sin conexión.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del paper del modelo base (arXiv:2610.18860), evaluado sobre 300 muestras de estilo infográfico con puntuación de corrección en el seguimiento de reglas y calidad visual. No son benchmarks de esta cuantización de 8 bits, sino del modelo original AesCode-32B.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks específicos de esta cuantización MLX de 8 bits en la información disponible.

## Requisitos de hardware

- Tamaño en disco: aproximadamente 34 GB según el autor (el repositorio ocupa 36 GB).
- VRAM/unified memory estimada: no disponible de forma oficial; por el tamaño del build, se requiere un Mac con memoria unificada holgada (el autor orienta esta variante a "máquinas más pequeñas" frente a la bf16).
- GPU: Apple Silicon de la serie M; no está pensado para GPU NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; está diseñado para memoria unificada de Apple Silicon, no para GPU discretas.
- Despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Overall, benchmark del paper) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit (esta build) | 32B | no disponible | no evaluado en esta cuantización | apache-2.0 | Hugging Face, MLX |
| microsoft/AesCode-32B (bf16) | 32B | no disponible | 85.89 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 (con referencia) | no disponible en la información | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76.78 (sin referencia) | propietaria | API |

La comparación con Claude Opus 4.8 y GPT-5.5 no es homogénea: el paper puntúa a AesCode con imagen de referencia y a los modelos propietarios sin ella, por lo que las cifras no son directamente equiparables.

## Limitaciones y advertencias

- La cuantización de 8 bits reduce precisión: el autor advierte que no añade conocimiento ni garantiza la corrección de la salida.
- Solo se declara soporte de inglés; el rendimiento en castellano no está documentado.
- La longitud de contexto no está disponible, lo que impide planificar casos con ventanas largas.
- Los benchmarks citados son del modelo base, no de esta build cuantizada; no hay evaluación independiente de la versión MLX.
- Las comparaciones del paper con modelos propietarios usan condiciones distintas (con y sin imagen de referencia), lo que puede sobreestimar la ventaja.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al inferir elementos no visibles en la captura.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL subyacente.
- Dependencia de `mlx-vlm` y de hardware Apple Silicon: no es portable a otros stacks sin conversión.
- El repositorio tiene pocas descargas (834) y un solo "like" en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Paper: https://arxiv.org/abs/2610.18860
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Página de software del autor: https://nicedreamzwholesale.com/software/huggingface/
