# fengdi/Agent-Venus-35BA3B-ht5

## Resumen

Agent-Venus-35BA3B-ht5 es una cuantización de 5 bits en formato halogen (`.hgn`) del modelo multimodal Agent-Venus-35BA3B, desarrollado por inclusionAI (Ant Group) y construido sobre Qwen/Qwen4-35B-A3B. El checkpoint ha sido generado por el usuario fengdi y está orientado a su despliegue en AMD Strix Halo (gfx1151) mediante halogen-flash-server 0.24.0 o superior. El contenedor ocupa 21,80 GiB con una media de 5,2170 bits por peso, lo que reduce sustancialmente la huella del modelo original de 35B parámetros totales.

Se trata de un modelo de mezcla de expertos (MoE) con 35.896B parámetros totales y 3B activos, especializado en agentes multimodales: razonamiento, uso de herramientas, function calling, operaciones de terminal y ficheros, navegación web y control de escritorio/GUI. El checkpoint incluye tabla n-gram propia del fine-tune, torre de visión heredada del modelo base y cabezas de decodificación especulativa (MTP drafter v2 y DFlash2).

Su relevancia actual radica en que permite ejecutar un agente multimodal de 35B en hardware AMD Strix Halo con memoria unificada de 124 GiB, manteniendo velocidades de prefill en torno a 3800-4000 tokens/s y decodificación cercana a 120 tokens/s con MTP, algo que el formato original BF16 no facilitaría en ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35.896B (según contenedor de cuantización) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (configuración de servidor por defecto: 8 slots, pool KV de 524.288) |
| Tipos de cuantizacion | halogen ht5 (5-bit, media 5,2170 bpw); mezcla de HT trellis K=5 (5,0 bpw), kind 11 Q8 block-32 (8,5 bpw), Q4C-P (4,5 bpw), Q8G64 (8,5 bpw) y BF16 pass-through |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (DFlash2 tiene su propia licencia en LICENSE-DFlash2) |
| Formato de pesos | halogen `.hgn` (HGN1 versión 2); no disponible en safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, sobre el que inclusionAI ha realizado el fine-tune Agent-Venus orientado a agentes multimodales. La cuantización aquí publicada es una halogen ht5 con 1627 entradas: 311 tensores de lineales troncales y expertos enrutados codificados en HT trellis K=5 (qparam `0x130a`, 5,0 bpw), que representan 34.105B parámetros (95% del total), 30 tensores de proyecciones de atención en kind 11 Q8 row-wise block-32 (8,5 bpw), 103 tensores Q4C-P (4,5 bpw con codebook `mul1` de 64 B por tensor), 260 tensores Q8G64 (8,5 bpw) y 298 normas/embeddings en BF16 pass-through, además de 3 constantes I64.

El proceso de cuantización partió de un esqueleto ht4 y reencodificó 231 lineales troncales y 80 stacks de expertos con el encoder K=5 (6889,3 s para expertos, aproximadamente 2 h en total). El corpus de calibración consta de 262.199 tokens mixtos en zh/en, código Python/Rust y prompts de benchmark. La tabla n-gram se regeneró para este fine-tune (sha256 distinto al de la base); la torre de visión y los dos drafters (MTP drafter v2 y DFlash2) se heredan sin cambios del modelo base Qwen4-35B-A3B, por lo que la aceptación de especulación baja de 3,22 a 2,90 tokens por ronda tras el fine-tune. No se especifican en la información disponible datos de pretraining, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento sobre tareas complejas con modo de esfuerzo configurable (`reasoning_effort=low` usado en las pruebas del autor).
- Uso de herramientas y function calling.
- Ejecución de operaciones de terminal y manipulación de ficheros.
- Navegación web y uso de navegador.
- Control de aplicaciones de escritorio y GUI (computer use).
- Razonamiento multi-paso orientado a agentes.
- Decodificación especulativa mediante MTP drafter v2 o DFlash2 (opcional).
- Capacidades multilingües limitadas a inglés y chino.
- Etiquetas think gestionadas por el chat template del checkpoint.

## Casos de uso

- Automatización de tareas de escritorio en Linux: Agent-Venus permite controlar aplicaciones GUI y ejecutar acciones secuenciales vía tool calling. En Strix Halo se puede servir con vision activada y 262K de contexto, lo que facilita mantener el estado de tareas largas.
- Asistente de terminal y gestión de ficheros: el modelo puede decidir qué comandos lanzar, inspeccionar salidas y corregir errores en bucle; los 3B activos permiten decodificación rápida (~120 tokens/s con MTP) mientras se mantiene la calidad de un 35B.
- Agente de navegación web para extracción de datos: con entrada de imagen y texto, puede interpretar capturas y refactorizar la estrategia de extracción ante cambios de DOM.
- Atención al cliente técnica con contexto largo: 262.144 tokens permiten incorporar documentación extensa, historiales de tickets y registros de sesión en inglés o chino.
- Revisión de código en pipelines de CI con soporte Python/Rust: el corpus de calibración incluyó código en esos lenguajes y el modelo puede generar parches invocando herramientas.
- Orquestación de tareas RPA en entornos aislados: ejecutar flujos de escritorio repetitivos en una máquina con Ryzen AI Max+ 395 sin necesidad de GPUs dedicadas.
- Evaluación de agentes en investigación: gracias al formato `.hgn` y al servidor halogen-flash-server, se puede comparar este fine-tune frente al base `qwen4-35b-a3b-ht5` manteniendo constantes el hardware y la configuración de servidor.

## Benchmarks y rendimiento

Resultados medidos por el autor en AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), 124 GiB de memoria unificada, imagen `ghcr.io/peonist-ai/halogen-flash-server:0.24.0`, configuración por defecto (contexto 262.144, 8 slots, pool KV 524.288, visión activada, drafter-v2 MTP), decodificación greedy y `reasoning_effort=low`, comparando con el modelo base `qwen4-35b-a3b-ht5`.

Prefill (pp t/s, media de 2 repeticiones):

| Objetivo | base ht5 | agent-venus-ht5 | Variación |
|---:|---:|---:|---:|
| 2.048 | 3848,7 | 3750,9 | −2,5% |
| 8.192 | 4125,3 | 4026,5 | −2,4% |
| 32.768 | 3970,9 | 3898,0 | −1,8% |
| 65.536 | 3867,9 | 3818,5 | −1,3% |

Decode con MTP (tg t/s, % de aceptación), muestras de 128 tokens:

| Objetivo | base ht5 | agent-venus-ht5 |
|---:|---:|---:|
| 8.192 | 119,9 (57,2) | datos truncados en la información disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el contenedor de cuantización ocupa 21,80 GiB y el conjunto completo de ficheros (incluyendo tabla n-gram, torre de visión y drafters) suma aproximadamente 43 GiB en disco.
- GPU recomendada: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 124 GiB de memoria unificada es el entorno validado por el autor.
- Otras GPU: no disponible; el formato `.hgn` y halogen-flash-server 0.24.0 están orientados a AMD Strix Halo y ROCm.
- Despliegue: halogen-flash-server 0.24.0 o superior. Variables relevantes: `HALOGEN_VISION_TOWER=1` para activar la torre de visión y `HALOGEN_DRAFTER=mtp` para drafter-v2; DFlash2 es el drafter por defecto en 0.24.0.
- No es cargable por transformers, vLLM ni llama.cpp.
- Latencia y throughput: prefill entre 3750 y 4026 tokens/s según longitud; decode con MTP aproximadamente 120 tokens/s a 8192 de contexto (datos parciales en la información disponible).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-ht5 | 35.896B totales / 3B activos | 262.144 | `.hgn` (halogen 5-bit) | Apache-2.0 | Hugging Face (fengdi) |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos | no disponible | safetensors/BF16 (upstream) | Apache-2.0 | Hugging Face y ModelScope |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors/BF16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El formato `.hgn` solo funciona con halogen-flash-server 0.24.0+ y en hardware AMD gfx1151; no es portable a otros runtimes ni a GPUs NVIDIA.
- Al heredar torre de visión y drafters del modelo base, la especulación acepta menos tokens tras el fine-tune (3,22 → 2,90 tokens/ronda), reduciendo parte del beneficio de la decodificación especulativa.
- Las cabezas drafters y la torre de visión no están reentrenadas para el fine-tune Agent-Venus; su comportamiento en tareas específicas del agente puede degradarse respecto al base.
- Solo soporta inglés y chino; no hay datos sobre calidad en otros idiomas.
- Riesgo de alucinación habitual en modelos de razonamiento y acción: las operaciones de terminal, ficheros o GUI deben ejecutarse con sandbox y validación humana cuando afecten a sistemas productivos.
- La cuantización de 5 bits puede degradar la precisión frente al BF16 original, especialmente en tareas de precisión numérica o código; el autor no aporta evaluación de calidad frente al BF16.
- El contenedor se ha verificado con `halogen verify` (PASS), pero no hay informes de sesgos ni evaluaciones de seguridad.
- Restricciones de licencia: Apache-2.0 para el modelo base y cuantización; el componente DFlash2 tiene una licencia propia incluida en `LICENSE-DFlash2` que debe revisarse antes de uso comercial.
- El repositorio no incluye pesos BF16 ni safetensors; para uso fuera de halogen hay que acudir al modelo base o al fine-tune upstream.

## Enlaces

- Hugging Face: https://huggingface.co/fengdi/Agent-Venus-35BA3B-ht5
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base en ModelScope: https://modelscope.cn/models/inclusionAI/Agent-Venus-35BA3B
- Página del proyecto Agent-Venus: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
