# AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp

## Resumen

Qwen3.8-27B-AX8860-llama.cpp es una cuantización en formato GGUF (MXFP4) del modelo Qwen3.8-27B de Qwen, publicada por AXERA-TECH y optimizada para ejecutarse sobre la NPU Axera AX8860 mediante la librería llama.cpp con el backend ggml-axera. El paquete incluye el modelo multimodal (entrada de texto e imagen) junto con una pila de inferencia preparada para producción: decodificación especulativa por difusión de bloques DFlash2 activada por defecto, KV cache paginada unificada (`-kvu`), caché de prefijos LCP/RAM multiusuario y un servidor compatible con la API de OpenAI.

El modelo base Qwen3.8-27B es un transformer de 27.000 millones de parámetros con capacidad de visión y una ventana de contexto de hasta 262.144 tokens. Esta variante cuantizada reduce el peso a MXFP4 para caber en los 48 GiB de CMM (memoria gestionada) de la NPU AX8860, manteniendo el soporte de 256k de contexto y decodificación especulativa con aceleraciones medidas de hasta 6,55x frente a la decodificación plana.

Su relevancia actual radica en que demuestra que un modelo de 27B con visión y contexto largo puede servirse en hardware NPU de borde con concurrencia de 2 a 8 vías y rendimiento agregado superior a 250 tokens/s en cargas de código, con licencia Apache 2.0 y despliegue vía llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificación especulativa DFlash2; backend ggml-axera sobre llama.cpp |
| Parametros totales | 1.924.404.480 (según metadatos del Hub; el modelo base se denomina Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (256k); configuración por defecto del servidor: 32.768 tokens |
| Tipos de cuantizacion | MXFP4 (formato GGUF) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Qwen (Qwen3.8-27B) que acepta texto e imagen como entrada. La variante publicada por AXERA-TECH es una cuantización MXFP4 en GGUF destinada a la NPU Axera AX8860 (4 núcleos NPU, 48 GiB de CMM, LPDDR5X a 7500 MT/s, SDK V0.11.0_20261211160211). Sobre el modelo se añade una pila de inferencia con decodificación especulativa por difusión de bloques DFlash2 (block_size=8, `--spec-draft-n-max 7`), activada por defecto, junto con KV cache paginada unificada (`-kvu`) y caché de prefijos LCP/RAM para múltiples usuarios.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de esta publicación es la integración del backend ggml-axera con kernels específicos (`verify_1x8_dyn`, `verify_2x8_dyn`, `verify_4x8_dyn`, `verify_8x8_dyn`, `draft_b8_opt`, `lm_head.verify*.argmax`) que permiten decodificación especulativa multi-vía y reconstrucción del codificador visual (`vit3072`) para entradas de imagen.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Procesamiento de imágenes (image-text-to-text): descripción e interpretación de imágenes en entrada multimodal.
- Generación de código, con rendimiento medido de 55,49 tokens/s en decodificación especulativa (código Fibonacci: 75,34 tokens/s).
- Razonamiento matemático (55,33 tokens/s en tareas de matemáticas; 91,72 tokens/s en derivación de Maclaurin).
- Traducción chino-inglés (57,86 tokens/s).
- Modo de razonamiento opcional (`REASONING=auto`; desactivado por defecto), con etiquetas think cuando se activa.
- Concurrencia de 2 a 8 vías en texto puro y multimodal, con agregación de hasta 254,93 tokens/s (N=8 en código).
- Servidor compatible con la API de OpenAI (endpoints compatibles), con caché de prefijos LCP/RAM multiusuario.
- Contexto largo de hasta 262.144 tokens con KV cache paginada unificada (`-kvu`).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible, aunque el servidor OpenAI-compatible y el contexto de 128K para "Agent / MCP" sugieren su uso en ese escenario.

## Casos de uso

- Servicio de generación de código en producción: con DFlash2 activado por defecto y concurrencia N=8, el modelo alcanza 254,93 tokens/s agregados en tareas de código (Fibonacci, 128 tokens por vía), lo que permite atender a varios usuarios simultáneamente en un único nodo AX8860.
- Agentes con contexto largo: la configuración `CTX=131072 sh run.sh -s 8080` está pensada para servicios de agente y MCP de un solo usuario con 128K de contexto, útil para tareas que requieren mantener documentación o historial extenso.
- Traducción automática chino-inglés: con 57,86 tokens/s en decodificación especulativa (4,13x sobre decodificación plana), es adecuado para servicios de traducción en tiempo real de documentos y mensajes.
- Asistencia matemática y explicaciones paso a paso: el modelo alcanza 55,33 tokens/s en resolución de problemas matemáticos y 91,72 tokens/s en derivaciones simbólicas, lo que lo hace viable para tutores o asistentes educativos.
- Análisis de imágenes en lote: con concurrencia multimodal N=4 (`4IMG`), el modelo procesa cuatro imágenes concurrentes a 48,66 tokens/s de extremo a extremo con reconocimiento correcto (0 errores reportados), adecuado para clasificación o descripción de imágenes en pipelines de ingestión.
- Chat conversacional multiusuario: el servidor OpenAI-compatible con caché de prefijos LCP/RAM y KV paginada permite atender conversaciones multi-turno de varios usuarios compartiendo prefijos comunes, reduciendo el coste de prefill.
- Procesamiento de documentos largos: la ventana de 262.144 tokens con `-kvu` y un pico de 27,9 GiB de CMM en N=8 permite resumir o consultar documentos extensos sin truncar el contexto.
- Generación de tablas y Markdown estructurado: 47,22 tokens/s en tareas de tabla (3,37x sobre decodificación plana), útil para generación de informes y documentación técnica.

## Benchmarks y rendimiento

Rendimiento medido en AX8860 (4 núcleos NPU, 48 GiB CMM, LPDDR5X-7500, SDK V0.11.0_20261211160211):

| Metrica | Valor medido |
|---|---|
| Decodificación plana (`DFLASH=0`) | 14,0–14,1 tokens/s |
| DFlash2 single-lane (NP=1, por defecto) | 44,75 tokens/s de media greedy en 6 categorías; 40,47 tokens/s de media en 8 escenarios |
| DFlash2 código (`1_code`) | 55,49 tokens/s (3,96x) |
| DFlash2 traducción (`2_translate`) | 57,86 tokens/s (4,13x) |
| DFlash2 matemáticas (`4_math`) | 55,33 tokens/s (3,95x) |
| DFlash2 Maclaurin | 91,72 tokens/s (6,55x) |
| DFlash2 Fibonacci código | 75,34 tokens/s |
| DFlash2 N=8 código agregado | 254,93 tokens/s (E2E 213,72) |
| Decodificación plana N=8 agregado | 84,44 tokens/s (single 13,92) |
| Prefill de prompt largo (12k–16k) | 1263 tokens/s |
| Prompt cache (186 MiB) | 16–18 ms |
| Contexto máximo con `-kvu` | 262.144 tokens, pico 27,9 GiB / 48 GiB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son de throughput y latencia de inferencia en el hardware AX8860.

## Requisitos de hardware

- Hardware de referencia: NPU Axera AX8860 con 4 núcleos NPU, 48 GiB de CMM y LPDDR5X a 7500 MT/s.
- VRAM/memoria estimada: pico de 27,9 GiB de CMM en configuración `NP=8 -c 262144 -kvu`; tamaño del repositorio 22,9 GB en pesos MXFP4.
- GPU recomendadas: no aplica directamente; el despliegue está orientado a la NPU AX8860 mediante el backend ggml-axera.
- ¿Cabe en GPU consumer? No disponible: la publicación no reporta ejecución en GPUs consumer; el formato MXFP4 y el backend ggml-axera están orientados a la NPU Axera.
- Opciones de despliegue: llama.cpp con backend ggml-axera; servidor compatible con OpenAI (`sh run.sh -s 8080`); scripts `run.sh` con opciones `-i` (imagen), `-c` (chat), `CTX`, `NP`, `DFLASH`, `REASONING`, `CACHE_DIR`.
- Latencia y throughput: 14,0 tokens/s en decodificación plana single-lane; 44,75 tokens/s con DFlash2; 254,93 tokens/s agregados en N=8; prefill de 1263 tokens/s en prompts de 12k–16k; guardado de prompt cache de 16–18 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-AX8860-llama.cpp (esta ficha) | 1.924.404.480 (metadatos Hub; base 27B) | 262.144 tokens | 44,75 tokens/s single-lane con DFlash2; 254,93 tokens/s agregados N=8 en AX8860 | Apache 2.0 | GGUF en Hugging Face, backend ggml-axera |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 tokens (según esta publicación) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa con alternativas de 27B o de la misma tarea multimodal.

## Limitaciones y advertencias

- Idiomas: la model card solo declara chino e inglés; el rendimiento en otros idiomas (incluido el español) no está documentado y puede degradarse.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con datos web, puede heredar sesgos de su corpus.
- Riesgo de alucinación: no se proporcionan evaluaciones de fidelidad factual; el modo de razonamiento está desactivado por defecto (`REASONING=auto` para activarlo), lo que puede afectar a tareas que requieren verificación interna.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B y de los componentes del backend ggml-axera.
- Dependencia de hardware: el rendimiento reportado está medido exclusivamente en AX8860 con el SDK V0.11.0_20261211160211; en otras plataformas el comportamiento de DFlash2 y de los kernels específicos no está garantizado.
- Concurrencia y memoria: el contexto máximo de 262.144 tokens con N=8 consume 27,9 GiB de los 48 GiB de CMM, lo que deja margen limitado para cargas adicionales.
- Cuantización MXFP4: la cuantización a 4 bits puede introducir pérdida de precisión frente al modelo base en tareas sensibles; la model card describe DFlash2 como "sin pérdida" (无损) respecto a la decodificación plana, pero no se reportan evaluaciones de calidad frente al modelo sin cuantizar.
- Multimodalidad: el rendimiento multimodal se reporta solo en configuraciones concretas (N=4, 128 tokens por vía) y con reconocimiento "correcto, 0 errores" sin detallar el conjunto de evaluación.
- Tool calling y agentes: no se documenta soporte explícito de function calling; el uso en agentes se sugiere por el contexto de 128K y el servidor OpenAI-compatible, pero no está verificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio llama.cpp: no disponible en la información proporcionada
- Paper o blog técnico de DFlash2: no disponible en la información proporcionada
- Demo o documentación del SDK AX8860: no disponible en la información proporcionada
