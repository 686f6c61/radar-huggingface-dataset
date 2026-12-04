# ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit

## Resumen

Qwen3.8-27B-OCR-r4-MLX-8bit es una versión ajustada (fine-tune) del modelo multimodal Qwen/Qwen3.8-27B, especializada en OCR de texto plano de alta precisión sobre documentos técnicos: revistas escaneadas, libros de electrónica, hojas de datos, tablas y esquemas de circuitos. Lo desarrolla el usuario ikatkov y se distribuye con licencia Apache 2.0. El modelo base es un vision-language de 27 356 millones de parámetros (unos 27,4 B) que combina un codificador visual con un transformer de lenguaje; esta variante concreta se ha convertido a formato MLX en cuantización de 8 bits para su uso en Apple Silicon.

El problema que aborda es doble. Por un lado, los modelos VLM genéricos tienden a inventar listas secuenciales falsas de componentes (R1, R2... R1000) al leer esquemas eléctricos y a inyectar Markdown no deseado en la transcripción. Por otro, sufren bucles de repetición infinitos en páginas con líneas de puntos, índices o anuncios por palabras. Según la model card, el ajuste reduce drásticamente ambos problemas: en un conjunto de 36 páginas propensas a bucles, el 72 % termina limpiamente frente al 22 % del modelo base.

La relevancia actual reside en que ofrece una solución lista para producción de digitalización de documentación técnica histórica y moderna (material en inglés, ruso y polaco de los años 1920 a 2020), con salida en texto plano sin formato, y con variantes para servidor (FP8, vLLM), escritorio (GGUF, llama.cpp) y Python nativo en macOS (MLX, esta ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3.8-27B) con decodificación especulativa MTP integrada en el modelo base; cuantización MLX affine |
| Parametros totales | 27 356 728 560 (~27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (group_size=64, bits=8, mode=affine); el ecosistema del modelo incluye también FP8 (block-FP8), BF16 y GGUF |
| Idiomas soportados | no disponible en la ficha de HF; la model card menciona pruebas en inglés, ruso y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el repo pesa 29,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un vision-language transformer que procesa imagen y texto conjuntamente (pipeline image-text-to-text). Sobre esa base se ha aplicado un ajuste supervisado orientado a OCR técnico, cuyo adaptador LoRA original (rank=16, alpha=32) se distribuye por separado en el repositorio hermano Qwen3.8-27B-OCR-r4-LoRA (446 MB), junto con un script merge_lora.py para reconstruir los pesos BF16 completos (52 GB). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque indica que las pruebas de evaluación se hicieron sobre números de revista completamente excluidos del entrenamiento.

La innovación técnica más destacable no está en el ajuste en sí, sino en el aprovechamiento del modelo base: Qwen3.8 incorpora Multi-Token Prediction (MTP) como decodificación especulativa nativa, con una tasa de aceptación de borradores del ~94 %. En la variante GGUF, llama.cpp activa esta función (draftMtp: true) y alcanza ~23 tok/s en un M1 Max, mientras que esta variante MLX 8-bit, que aún no soporta MTP, decodifica un token por paso a ~11,5–12 tok/s. El ajuste también fija por defecto el modo no-thinking y decodificación greedy (temperature=0) mediante chat_template.jinja y generation_config.json, desactivando el razonamiento chain-of-thought y el muestreo que el modelo base activa por defecto.

## Capacidades

- Transcripción OCR de texto plano de alta precisión en documentos técnicos, revistas escaneadas, libros de electrónica, hojas de datos y tablas.
- Lectura de esquemas de circuitos y layouts de PCB: captura designadores de componentes (R12, C5, DD1, U3), valores (4.7k, 100nF) y números de pin de CI pequeños sin inventar listas secuenciales falsas.
- Salida en texto plano limpio, columna a columna y en orden de lectura, sin inyectar encabezados Markdown, negritas, bloques de código ni subíndices LaTeX rotos.
- Resistencia a bucles de repetición: 72 % de páginas difíciles completadas limpiamente frente al 22 % del modelo base FP8.
- Procesamiento de imágenes de página completa (escaneos de ~300 DPI y alta resolución de hasta 4200 px).
- Capacidades multilingües en la práctica: probado con material en inglés, ruso y polaco.
- Modo no-thinking forzado por defecto y decodificación greedy para OCR determinista.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso ni audio.

## Casos de uso

- Digitalización de revistas técnicas históricas: el modelo transcribe páginas escaneadas de los años 1920 a 2020 en orden de lectura y sin formato, lo que permite generar corpus de texto plano indexables para archivos y bibliotecas digitales.
- Extracción de texto de esquemas eléctricos y layouts de PCB: al capturar designadores y valores reales sin inventar listas secuenciales, se puede alimentar una base de datos de componentes o un BOM a partir de la imagen del esquema.
- Procesamiento de hojas de datos (datasheets) y manuales de servicio: la salida limpia sin Markdown facilita el parseo posterior y la extracción estructurada de tablas de características y pinouts.
- Pipeline de OCR por lotes en servidor: con la variante FP8 y MTP en una H100 se alcanzan ~2730 páginas/hora en escaneos estándar y ~1720–1860 páginas/hora en alta resolución, adecuado para digitalización masiva.
- Scripting en Python sobre macOS: la variante MLX 8-bit se integra con mlx-vlm para flujos automatizados de OCR en Apple Silicon con ~30 GB de RAM unificada, útil para investigación y prototipado local.
- Limpieza de índices, tablas de contenidos y anuncios por palabras: su resistencia a bucles de líneas de puntos y rejillas permite procesar estas páginas sin agotar el límite de tokens.
- Preservación de documentación multilingüe: al mantener el idioma original (ruso, inglés, polaco) sin traducir, sirve para archivos de documentación técnica de Europa del Este y anglosajona.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre números de revista excluidos del entrenamiento, con una NVIDIA H100 SXM (80 GB) y 32 peticiones concurrentes. La precisión se mide como F1 a nivel de palabra.

| Conjunto de prueba | Qwen3.8-27B base | r4 (BF16) | r4-FP8 |
|---|---:|---:|---:|
| Páginas de revista limpias y estándar (inglés) | 99,7 % | 99,8 % | 99,8 % |
| Páginas técnicas y esquemáticas escaneadas (inglés, 26 págs.) | 96,2 % | 98,5 % | 98,5 % |
| Páginas técnicas y esquemáticas escaneadas (ruso, 12 págs.) | 96,8 % | 98,4 % | 98,5 % |
| Páginas de revista escaneadas aleatorias (40 págs.) | — | 97,2 % | 97,2 % |
| Páginas difíciles propensas a bucles (36 págs.) | 22 % completadas (FP8) | 72 % completadas | 69 % completadas |

Rendimiento en 1× NVIDIA H100 (80 GB):

| Configuración de servicio | Escaneos estándar ~300 DPI | Escaneos alta resolución 4200 px | Aceleración vs. base BF16 |
|---|---:|---:|---:|
| Qwen3.8-27B base (BF16) | ~1100 págs/h | ~760 págs/h | 1,0× |
| Qwen3.8-27B base FP8 | ~1635 págs/h | ~1180 págs/h | 1,5× |
| r4 (BF16) | ~1130 págs/h | ~800 págs/h | 1,0× |
| r4-FP8 (block-FP8) | ~1700 págs/h | ~1180 págs/h | 1,5× |
| r4-FP8 + MTP k=2 | ~2730 págs/h | ~1720–1860 págs/h | 2,3×–2,5× |

En Apple Silicon (M1 Max de 64 GB), la variante MLX 8-bit alcanza ~11,5–12 tok/s y ~6 s de carga; la variante GGUF con MTP llega a ~23 tok/s.

## Requisitos de hardware

- VRAM/RAM estimada: ~30 GB de memoria unificada para esta variante MLX 8-bit; se recomienda un Mac con 48–64 GB o más.
- GPU recomendadas: para la variante MLX, Apple Silicon (M1 Max, M2/M3/M4 Max o Ultra); para la variante FP8 de servidor, GPUs de 48–80 GB (A100, H100); el repo FP8 ocupa 30,9 GB de pesos.
- ¿Cabe en GPU consumer? La variante MLX está pensada para memoria unificada de Apple Silicon, no para GPUs dedicadas consumer de 24 GB. La variante GGUF (~30 GB) requiere ~31 GB de RAM/VRAM, por lo que en GPUs consumer de 24 GB no cabe en su totalidad.
- Opciones de despliegue: mlx-vlm (CLI y Python) para esta variante; LM Studio y llama.cpp para la variante GGUF (con MTP, draftMtp: true); vLLM para la variante FP8 en servidor.
- Latencia y throughput: ~11,5–12 tok/s en M1 Max de 64 GB con MLX 8-bit (sin MTP); ~23 tok/s en M1 Max con GGUF y MTP; hasta ~2730 págs/h en H100 con r4-FP8 y MTP k=2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OCR-r4-MLX-8bit (esta ficha) | ~27,4 B | no disponible | OCR técnico, MLX 8-bit | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-OCR-r4-FP8 | ~27,4 B (30,9 GB) | no disponible | OCR técnico, servidor vLLM | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-OCR-r4-GGUF | ~27,4 B (30,0 GB) | no disponible | OCR técnico, escritorio con MTP | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27,4 B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos OCR de otros fabricantes (por ejemplo, PaddleOCR, Donut o TrOCR) ni de sus especificaciones, por lo que no se incluyen.

## Limitaciones y advertencias

- La variante MLX 8-bit no soporta MTP, por lo que decodifica un token por paso y es aproximadamente 2× más lenta que la variante GGUF con MTP en el mismo hardware.
- El modelo está especializado en OCR de texto plano; no se documentan capacidades de razonamiento general, tool calling, agentes ni audio, y forzar su uso fuera de ese dominio puede degradar la calidad.
- Riesgo de alucinación en esquemas: aunque el ajuste reduce la invención de listas de componentes, no la elimina por completo; conviene validar la salida en diagramas complejos.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de idioma: las pruebas se limitan a inglés, ruso y polaco; el rendimiento en otras lenguas o alfabetos no está verificado.
- La longitud de contexto no se especifica; páginas muy densas o de resolución extremadamente alta pueden requerir ajustar max-tokens (el ejemplo usa 8000).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar la atribución y revisar las condiciones del modelo base Qwen/Qwen3.8-27B.
- En producción conviene usar temperature=0 y desactivar Repeat Penalty, tal como indica la model card, para evitar derivas en la decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante FP8 (servidor): https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-FP8
- Variante GGUF (escritorio): https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-GGUF
- Adaptador LoRA: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-LoRA
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
