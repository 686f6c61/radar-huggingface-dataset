# Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit

## Resumen

Kvark-Sparkle-2.2-35B-A3B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal Kvark-Sparkle-2.2-35B-A3B, desarrollado por Egzakta. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de tipo Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a razonamiento, generación de código, agentes de programación y entrada de texto e imagen.

La variante publicada es específica para Apple Silicon: emplea pesos afines de 8 bits con `group_size=64`, mantiene el router MoE y el codificador de visión en BF16, y ocupa 55,8 GB en disco. El autor indica que requiere 96 GB o más de memoria unificada, con un pico de unos 60 GB. Incluye el tokenizador estándar de Hugging Face y una plantilla de chat Jinja, por lo que no necesita `trust_remote_code`.

Es relevante porque combina un entrenamiento nativo sobre 10 contratos reales de harness de agentes de código con decodificación especulativa MTP-3 en los formatos asociados, y porque cubre siete idiomas: inglés y seis lenguas eslavas del ámbito balcánico (serbio, croata, bosnio, búlgaro, macedonio y esloveno). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo Qwen4 / `qwen4_moe`), multimodal imagen-texto |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín MLX con `group_size=64`; router MoE y codificador de visión en BF16 |
| Idiomas soportados | en, sr, hr, bs, bg, mk, sl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (55,8 GB en disco; repo de 59,9 GB); checksums en `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de arquitectura Qwen4 (`qwen4_moe`) con 35B parámetros totales y 3B activos, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información se remite a la ficha del modelo base. El pipeline declarado es `image-text-to-text`, lo que confirma capacidad de entrada de imagen además de texto.

La innovación técnica más destacable que sí documenta esta ficha es el entrenamiento nativo sobre 10 contratos reales de harness de agentes de código, con evaluación en vivo sobre 5 harness, además del uso de decodificación especulativa MTP-3 en las variantes FP8 y GGUF del mismo modelo. Esta variante MLX mantiene router y encoder visual en BF16 para preservar precisión en el enrutado y en la imagen, y expone dos controles de razonamiento en la plantilla de chat: `reasoning_effort` (por defecto `high`) y `enable_thinking`.

## Capacidades

- Generación de texto y razonamiento con modo de "thinking" configurable mediante etiquetas think activables o desactivables en la plantilla de chat.
- Generación y edición de código, orientada a agentes de programación (`coding-agents`).
- Soporte de entrada multimodal imagen-texto: descripción de imágenes, pregunta-respuesta sobre imagen.
- Compatible con harness de agentes: el autor indica entrenamiento sobre 10 contratos de harness y evaluación en 5.
- Capacidad multilingüe en inglés, serbio, croata, bosnio, búlgaro, macedonio y esloveno.
- Aritmética y razonamiento numérico básico (ejemplo de la card: contar primos en un rango).
- Conversación multi-turno mediante plantilla de chat Jinja estándar.
- Inferencia en Apple Silicon mediante `mlx-vlm` y `mlx-lm`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes de programación en estaciones de trabajo Apple Silicon: el modelo se puede lanzar con `mlx-vlm` y cargar en un Mac con 96 GB o más de memoria unificada, integrándolo en flujos de edición de código y ejecución de tareas multi-paso donde el coste de 3B parámetros activos por token abarata la iteración.
- Asistencia de código con contexto visual: al aceptar imágenes, sirve para revisar capturas de errores, diagramas de arquitectura o maquetas de interfaz dentro de un pipeline de desarrollo y proponer cambios de código a partir de ellas.
- Documentación y soporte en lenguas del sur del Danubio: atención al cliente o generación de documentación en serbio, croata, bosnio, búlgaro, macedonio y esloveno sin necesidad de traducir al inglés, aprovechando el entrenamiento nativo en esos idiomas.
- Análisis de imagen local con privacidad: procesamiento de fotografía o documentación escaneada en local con `mlx_vlm.generate --image`, sin enviar datos a servicios externos, adecuado a entornos con requisitos de confidencialidad.
- Evaluación e investigación de harness de agentes: el modelo permite reproducir localmente los contratos de harness sobre los que fue entrenado y comparar el comportamiento con `reasoning_effort` alto o bajo y con el modo thinking activado o desactivado.
- Prototipado de razonamiento numérico y lógico: tareas de cálculo, comprobación de resultados y descomposición en pasos, con la opción de desactivar el modo thinking para reducir latencia en consultas sencillas.
- Despliegue como backend de chat en una aplicación de escritorio Mac: la plantilla Jinja estándar y la ausencia de `trust_remote_code` simplifican la integración en clientes propios con `mlx-lm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite las cifras completas, la velocidad de inferencia, las muestras de escritura balcánica y la metodología de evaluación por juez LLM a la ficha del modelo base, Kvark-Sparkle-2.2-35B-A3B.

## Requisitos de hardware

- Memoria: 55,8 GB en disco; el autor recomienda 96 GB o más de memoria unificada, con un pico de unos 60 GB durante la inferencia.
- Plataforma: exclusivamente Apple Silicon (formato MLX); no es ejecutable directamente en GPU NVIDIA sin conversión.
- GPU o equipos recomendados: Mac con chip de la serie M y 96 GB o más de memoria unificada (por ejemplo, configuraciones M2 Ultra o M3/M4 Max de 96-128 GB).
- Cabe en consumer GPU: no en el sentido convencional; no está pensado para GPU de consumo con memoria discreta. Existen variantes alternativas del mismo modelo (GGUF, FP8, MLX 4-bit y 6-bit) para otros entornos.
- Opciones de despliegue: `mlx-vlm` (`mlx_vlm.generate`) y `mlx-lm` (requiere instalar la rama del PR 2141 de `mlx-lm`). Para vLLM y SGLang se ofrece la variante FP8; para llama.cpp y Ollama, la variante GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.2-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | MLX, 8 bits afín, Apple Silicon | Apache 2.0 | Esta ficha; multimodal; 7 idiomas |
| Kvark-Sparkle-2.2-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (pesos completos) | Apache 2.0 | Modelo base; contiene benchmarks y metodología |
| Kvark-Sparkle-2.2-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | FP8 con MTP-3 para vLLM y SGLang | Apache 2.0 | Pensado para GPU NVIDIA |
| Kvark-Sparkle-2.2-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF dinámico 3.5 con MTP-3 para llama.cpp y Ollama | Apache 2.0 | Alternativa para CPU y GPU de consumo |
| Kvark-Sparkle-2.2-35B-A3B-MLX-4bit / 6bit | 35B totales / 3B activos | no disponible | MLX 4 y 6 bits | Apache 2.0 | Menor huella de memoria en Apple Silicon |

No se dispone en la información proporcionada de comparaciones con modelos de terceros de la misma categoría (MoE multimodal de ~35B con soporte de lenguas balcánicas).

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y está marcado como no verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización a 8 bits puede degradar la precisión respecto al modelo base BF16, especialmente en tareas de razonamiento numérico y en el enrutado fino del MoE.
- Dependencia de Apple Silicon: no hay soporte nativo para GPU NVIDIA, ROCm ni CPU x86 en este formato; para esos entornos hay que usar las variantes FP8 o GGUF.
- La longitud de contexto no está documentada en esta ficha, por lo que no se deben planificar cargas de contexto largo sin verificarla en el modelo base.
- No consta evaluación de sesgos, de tasas de alucinación ni de seguridad en la información disponible, pese a la licencia Apache 2.0 permisiva y al uso comercial autorizado.
- Los idiomas cubiertos son siete y se concentran en inglés y eslavo meridional; el rendimiento en castellano u otras lenguas no está documentado.
- La variante utiliza la rama del PR 2141 de `mlx-lm`, una dependencia no estable, lo que puede afectar a la reproducibilidad del despliegue; `mlx-vlm` sí se instala desde PyPI.
- El autor remite las cifras de rendimiento y la metodología de evaluación a la ficha del modelo base, de modo que esta cuantización no publica sus propios benchmarks.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria prácticamente inexistente.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit
- Modelo base (BF16, benchmarks y metodología): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B
- Variante FP8 (vLLM y SGLang): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-FP8
- Variante GGUF (llama.cpp y Ollama): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF
- MLX 4-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-4bit
- MLX 6-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-6bit
- MLX 8-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit
- Repositorio mlx-lm (PR 2141): https://github.com/ml-explore/mlx-lm/tree/refs/pull/2141/head
- Artefactos citados en la model card: `assets/hero.png`, `assets/agent-harnesses.png`, `SHA256SUMS`
