# kiteteam/Inkling-2-Mini-q2ia6-MLX

## Resumen

Inkling 2 Mini es un modelo de mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 3.400 millones activos, desarrollado por Thinking Machines. Su rasgo arquitectónico más distintivo es el bucle de capas: las 12 capas centrales (6 a 17) se ejecutan tres veces por token, mientras que las 12 capas exteriores (0 a 5 y 18 a 23) se ejecutan una sola vez. El modelo es multimodal (entrada de imagen y texto) y está orientado a conversación y razonamiento agéntico.

La ficha que nos ocupa, sin embargo, no es el modelo original sino una cuantización mixta sub-4-bit publicada por el usuario kiteteam bajo el identificador `kiteteam/Inkling-2-Mini-q2ia6-MLX`. Está construida sobre la conversión densa en BF16 `pipenetwork/Inkling-2-Mini-MLX-bf16` y combina pesos de expertos empaquetados en GGML (`IQ2_XXS` y `Q2_0`) con cuantización afín estándar de MLX en el resto de proyecciones. El objetivo declarado es que el modelo quepa y funcione en Macs de Apple Silicon con 16 GB de memoria unificada.

El resultado son 9,18 GB de pesos (frente a 19,59 GB en BF16, un recorte de 10,41 GB), con una divergencia KL de 0,0722 respecto al base y un 89,0 % de acuerdo top-1. La licencia es Apache 2.0 y la librería de despliegue es MLX, por lo que su ámbito natural es la inferencia local en hardware Apple, no servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (12 capas centrales ejecutadas 3 veces, 12 exteriores una vez); torre de visión multimodal |
| Parametros totales | 9.614.521.938 (según safetensors del repo cuantizado); el modelo original declara 26,4B totales |
| Parametros activos | 3,4B (modelo original) |
| Longitud de contexto | 64K tokens (según la model card, en el escenario de chat con DFlash 2) |
| Tipos de cuantizacion | Mixta sub-4-bit: GGML `IQ2_XXS` (2,06 bpw), GGML `Q2_0` (2,25 bpw), afín 3-bit/g64, 4-bit/g64, 6-bit/g64, 8-bit/g64, NVFP4 nativo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) con tensores GGML empaquetados en `uint8` |

## Arquitectura y entrenamiento

La arquitectura es un MoE con enrutamiento por expertos y una estructura de bucle: las capas 6 a 17 forman el núcleo que se recorre tres veces por token, mientras que las capas 0 a 5 y 18 a 23 se ejecutan una sola vez. Esta recurrencia reduce el número de parámetros únicos necesarios para una profundidad efectiva alta. El modelo incorpora además proyecciones de convolución corta (`_sconv`) y una torre de visión con proyecciones lineales, lo que lo convierte en un modelo de entrada imagen-texto.

El proceso de cuantización documentado es notablemente detallado. Se recogieron matrices Hessianas e importancias ponderadas por enrutamiento (con encogimiento ESS de Kish) por experto sobre 131.000 tokens de calibración (256×512), mezclando conversaciones de asistente personal y archivos de código y prosa. Los expertos `gate_up_proj` de las capas 0 a 22 se empaquetaron en `IQ2_XXS` mediante GPTQ Hessiano de superbloques de 256 elementos con `damp=0.05` e `imatrix` por experto; los `down_proj` de las capas 0 a 5 y 18 a 19 se pasaron a `Q2_0` con GPTQ por columnas y Cholesky de Hessiana completa. Las proyecciones de atención, convolución corta y `lm_head` se mantuvieron en 6-bit/g64, el `embed_tokens` en 4-bit/g64 y la torre de visión en 8-bit/g64. Los kernels Metal de `MLXLMCommon/GGML` detectan automáticamente los formatos `IQ2_XXS` y `Q2_0` a partir de las dimensiones y fusionan la descompresión en decodificación, verificación de DFlash 2 y prefill.

No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, si hubo RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con ventana de contexto de hasta 64K tokens.
- Entrada multimodal imagen-texto: incluye torre de visión con proyecciones lineales cuantizadas a 8-bit.
- Razonamiento agéntico de varios pasos, evaluado por el autor con un conjunto de 181 casos de agente.
- Uso de herramientas (tool calling): la model card reporta un 81,9 % de acierto en la categoría `tool-heavy`.
- Navegación por pasos de navegador (browser steps), con una puerta de evaluación propia del autor.
- Decodificación especulativa DFlash 2 con borradores de 4-bit, integrada en el runtime.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repo.
- Modo de pesos mixtos con expertos en 2-bit empaquetado y capas sensibles a mayor precisión.

## Casos de uso

- Asistente conversacional local en Mac de 16 GB: el modelo cabe en el presupuesto de GPU de 11,635 GB de un Mac de 16 GB (pico de 11,27 GB) y sostiene un chat completo de 64K tokens, lo que permite conversaciones largas sin salir del equipo.
- Automatización de agentes con herramientas en local: el 81,9 % de acierto en `tool-heavy` y las 0 alucinaciones dañinas reportadas lo hacen apto para pipelines de agentes que invocan APIs y funciones en estaciones de trabajo Apple.
- Navegación web automatizada: la evaluación de pasos de navegador (74,2 % correctos, 26/27 en `fixture+sites`) respalda su uso en tareas de rellenado de formularios y extracción guiada por interfaz.
- Prototipado de aplicaciones multimodales: la torre de visión a 8-bit permite clasificar o describir imágenes en local sin depender de servicios en la nube.
- Evaluación e investigación de cuantización: el recetario reproducible (`quants.q2ia6`) y las métricas KLD/top-1 publicadas lo convierten en referencia para estudiar el impacto de cuantizaciones sub-4-bit en MoE con bucle.
- Generación de código y prosa en local: la calibración incluye archivos de código y prosa, y la evaluación `writing` reporta 37,5 % / 82,2 en el build base, lo que permite usarlo como asistente de redacción técnica en el dispositivo.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en Apple Silicon con MLX, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

| Metrica | Base MLX (BF16 denso) | q2ia6 |
|---|---|---|
| Pesos en disco | 19,59 GB | 9,18 GB (−10,41 GB; 8,79 GB solo texto) |
| KLD en 511 filas retenidas (menor es mejor) | 0 | 0,0722 (mediana 0,0351) |
| Acuerdo top-1 con el base | 100 % | 89,0 % |
| Velocidad de decodificación a 4K (M4 Pro 20 núcleos) | 36,9 tok/s (548 tok/s prefill) | 54,4 tok/s sin especulación (1,47×; 563–569 tok/s prefill) / 59,6 tok/s con DFlash 2 de 4-bit |
| Evaluación de agente de 181 casos (Kite) | no disponible | 68,8 % pass / 82,3 headline; 0 errores, 0 daños; 81,9 % pass / 89,2 en `tool-heavy` |
| Puerta de pasos de navegador | no disponible | 74,2 % correctos, 3 elecciones irreversibles; 26/27 en `fixture+sites` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,18 GB de pesos (8,79 GB en modo solo texto); pico de 11,27 GB y régimen estable de 10,31–10,52 GB en un Mac de 16 GB con presupuesto de GPU de 11,635 GB.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada (validado en M4 Pro de 20 núcleos).
- Para Macs de 24 GB o más, el autor remite a `kiteteam/Inkling-2-Mini-q3a6-MLX`, una cuantización de mayor precisión.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa, ya que los kernels GGML están implementados en Metal para Apple Silicon.
- Opciones de despliegue: runtime MLX con `MLXLMCommon/GGML` (kernels Metal propios); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 54,4 tok/s en decodificación plana y 59,6 tok/s con DFlash 2 de 4-bit a 4K de contexto, con prefill de 563–569 tok/s en M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-q2ia6-MLX (esta ficha) | 26,4B totales / 3,4B activos (9,18 GB cuantizado) | 64K | Apache 2.0 | Hugging Face, MLX | KLD 0,0722, 89,0 % top-1, 54,4 tok/s |
| kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX | misma base, 9,18 GB | 64K | Apache 2.0 | Hugging Face, MLX | KLD 0,0710, aceptación DFlash 2 de 1,25 tok/rd, mejor `writing` (67,5 % / 82,2) |
| kiteteam/Inkling-2-Mini-q3a6-MLX | misma base, mayor precisión | 64K | Apache 2.0 | Hugging Face, MLX | Recomendado por el autor para Macs de 24 GB o más |
| pipenetwork/Inkling-2-Mini-MLX-bf16 | 26,4B totales / 3,4B activos | 64K | Apache 2.0 | Hugging Face, MLX | 19,59 GB, referencia densa sin pérdida de cuantización |

No se dispone de datos de benchmarks estándar para establecer comparaciones cuantitativas con modelos de otros autores.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- La cuantización sub-4-bit introduce una divergencia medible: KLD de 0,0722 y 89,0 % de acuerdo top-1 frente al BF16, lo que implica degradación en tareas sensibles a la precisión de los logits.
- El autor marca este build como superado en Macs de 16 GB por `Swift-Inkling-2-Mini-q2ia6-MLX`, con mejores métricas de KLD, aceptación especulativa, redacción y `fixture+sites`; conviene evaluar ese sucesor antes de adoptar este.
- Los kernels GGML están implementados en Metal y orientados a Apple Silicon; no hay soporte documentado para CUDA ni ROCm.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las métricas reportadas por el autor.
- Las evaluaciones de agente, navegador y redacción son conjuntos propios del autor (Kite), no benchmarks académicos estándar; no son directamente comparables con MMLU, HumanEval o GSM8K.
- Riesgo de alucinación inherente a los modelos de lenguaje: la model card reporta 0 errores y 0 daños en su evaluación de agente, pero esa cifra procede de un conjunto acotado y no garantiza comportamiento libre de alucinaciones en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y verificar las condiciones del modelo base original de Thinking Machines.
- El pipeline declarado es `image-text-to-text`, pero las métricas publicadas se centran en texto y agentes; el rendimiento de la torre de visión cuantizada a 8-bit no está cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kiteteam/Inkling-2-Mini-q2ia6-MLX
- Modelo base MLX BF16: https://huggingface.co/pipenetwork/Inkling-2-Mini-MLX-bf16
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sucesor recomendado para 16 GB: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX
- Cuantización para 24 GB o más: https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
