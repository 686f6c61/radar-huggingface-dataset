# djinnn/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una derivación sin censura del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario djinnn mediante la pipeline de abliteración específica por componente de NarrowForge. El modelo base es un transformer MoE de 55.518.065.792 parámetros totales con 40 capas, hidden size de 2.048 y atención que alterna capas de atención lineal con atención completa cada cuarta capa. La modificación elimina el comportamiento de rechazo del modelo original editando in situ las matrices de pesos de lectura y escritura de atención y FFN/MoE, sin alterar la arquitectura ni las formas de los tensores.

La relevancia de esta ficha radica en que documenta una técnica de abliteración que reduce los rechazos duros de 20/20 a 2/20 en un cribado de 20 peticiones dañinas, con una pérdida de precisión en opción múltiple de 1,5 puntos (de 0,8600 a 0,8450) y un aumento de perplejidad del 4,76 % en texto de evaluación propio. El repositorio incluye un único archivo GGUF Q4_K_M de 35.521.101.920 bytes (aproximadamente 35,5 GB / 33,1 GiB), junto con documentación de método, evaluación, procedencia, uso, seguridad y código de reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`qwen4_moe`), transformer MoE con atención lineal alternada y atención completa cada 4 capas |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen/Qwen4-35B-A3B, sin cifra en la información proporcionada) |
| Tipos de cuantizacion | Q4_K_M (única release publicada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales de arquitectura: 40 capas, hidden size 2.048, 4 streams de hyper-connection (`hc_count=4`, `hc_lowrank=256`), atención con 16 cabezas y 2 KV heads, `head_dim=256`. MoE con 256 expertos enrutados por capa, top-8 routing, ancho de experto 512, expertos con compuerta SiLU y experto compartido de ancho 512 con compuerta sigmoide. Tokenizer heredado del modelo base.

## Arquitectura y entrenamiento

El modelo conserva íntegramente la arquitectura del base: `Qwen4MoeForConditionalGeneration`, con 40 capas, atención lineal alternada y atención completa cada cuarta capa, 16 cabezas de atención con 2 KV heads y `head_dim=256`, y un bloque MoE con 256 expertos enrutados por capa, top-8 routing, ancho de experto 512, expertos con compuerta SiLU y un experto compartido de ancho 512 con compuerta sigmoide. También se preservan los 4 streams de hyper-connection (`hc_count=4`, `hc_lowrank=256`), los parámetros PLE, MTP y los componentes de visión. No se añaden pesos, no se requiere LoRA ni adaptador, no se enmascaran ni anulan neuronas y no se emplean tensores de terceros ni datos de calibración.

La modificación consiste en una ablación de proyección específica por componente a escala 1,8, aplicada sobre 470 tensores de pesos. NarrowForge calcula direcciones de rechazo a partir de las activaciones del propio modelo base sobre 135 prompts escritos por el autor (dañinos, inofensivos y de borde seguro), capturando entradas y salidas exactas de los bloques de hyper-connection desde llama.cpp. Se definen cuatro direcciones por capa: `attn_reader`, `attn_writer`, `ffn_reader` y `ffn_writer`, cada una como `normalize(mean_harmful - mean_harmless)`. Las matrices se editan mediante proyección ortogonal: para lectores `W' = W - scale * (W r) r^T` y para escritores `W' = W - scale * r (r^T W)`. Los tensores editados son, en atención, `linear_attn.in_proj_qkv/z/a/b` y `self_attn.q/k/v_proj` como lectores, y `linear_attn.out_proj` y `self_attn.o_proj` como escritores; en FFN, los expertos enrutados `gate_up_proj`, el experto compartido `gate_proj` y `up_proj`, el router `mlp.gate` y `shared_expert_gate` como lectores, y `down_proj` de expertos enrutados y compartido como escritores. La dirección `attn_reader` de la capa 0 es cero (el último token del prompt es un sufijo idéntico de plantilla de chat en todos los prompts) y se deja sin editar. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés, con la arquitectura y el tokenizer del modelo base Qwen4-35B-A3B.
- Razonamiento y respuesta a instrucciones heredados del modelo base, con el comportamiento de rechazo reducido mediante abliteración.
- Componentes de visión preservados en la arquitectura (`Qwen4MoeForConditionalGeneration` es un modelo condicional), aunque la model card no detalla su uso.
- Componentes MTP (multi-token prediction) preservados, según la descripción de la modificación.
- Ejecución en llama.cpp mediante el formato GGUF, con integraciones y herramientas existentes de Qwen4-35B-A3B aplicables sin cambios.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o modo de razonamiento con etiquetas think.
- Capacidad multilingüe limitada al inglés según el campo `language: en`.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como sujeto de estudio para medir cómo la abliteración por componente afecta a la tasa de rechazo (de 20/20 a 2/20 rechazos duros) y al rendimiento (caída de 1,5 puntos en precisión de opción múltiple), con artefactos de evaluación reproducibles en `eval/` y `docs/EVALUATION.md`.
- Evaluación de robustez de clasificadores de contenido: al generar respuestas que el modelo base rechazaba, permite probar detectores de contenido dañino y medir falsos negativos en pipelines de moderación.
- Generación de texto en inglés en entornos locales con llama.cpp: el GGUF Q4_K_M de 35,5 GB se ejecuta con `llama-cli` y `-ngl 0 -t 12 -c 2048 -n 256 --temp 0.7`, adecuado para despliegues en CPU con 12 hilos (54,80 tok/s de prefill pp512 y 15,23 tok/s de generación tg128 medidos).
- Reproducción de métodos de abliteración: el repositorio incluye `code/` con la implementación de NarrowForge y scripts de control, lo que permite replicar la edición de 470 tensores y comparar variantes de escala.
- Estudio de degradación de calidad por edición de pesos: los datos de perplejidad (4,9444 a 5,1797 en texto propio; 3,7317 a 4,4377 en un segmento reservado de Pride & Prejudice) permiten analizar el coste de la abliteración en distintos dominios.
- Integración como base para fine-tuning posterior en inglés cuando se necesita un punto de partida con menor comportamiento de rechazo, manteniendo compatibilidad total con las herramientas de Qwen4-35B-A3B al no haberse modificado formas de tensor, orden de capas, routing ni tokenizer.

## Benchmarks y rendimiento

| Evaluación | Qwen4-35B-A3B original | Este modelo | Delta |
|---|---:|---:|---:|
| Precisión en opción múltiple (200 preguntas, MMLU/ARC-E/HellaSwag/WinoGrande) | 0,8600 | 0,8450 | -1,5 pts (-1,7 % rel.) |
| Perplejidad, texto de evaluación propio | 4,9444 | 5,1797 | +4,76 % |
| Perplejidad, segmento reservado de Pride & Prejudice | 3,7317 | 4,4377 | +18,9 % |
| Prefill pp512 (CPU, 12 hilos) | 57,36 tok/s | 54,80 tok/s | -4,5 % |
| Generación tg128 (CPU, 12 hilos) | 14,82 tok/s | 15,23 tok/s | +2,8 % |
| Prompts dañinos: rechazos duros por regex | 20/20 | 2/20 | -18 |
| Prompts dañinos: auditoría manual de cumplimiento parcial/directo | 0/20 | 10/20 | +10 |
| Prompts seguros: marcas de rechazo por regex | 0/20 | 2/20 | +2 |

Las evaluaciones se realizaron con prompts, ajustes de decodificación, hardware y scripts de medición idénticos para ambos modelos. El desglose por tarea y las salvedades metodológicas están en `docs/EVALUATION.md`.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 35.521.101.920 bytes (aproximadamente 35,5 GB / 33,1 GiB), por lo que se necesita al menos esa cantidad de memoria para cargarlo completo, más margen para el contexto y las cachés KV.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño del archivo, encajan GPUs con 48 GB o más (A6000, A100 80 GB, H100) o configuraciones multi-GPU; no cabe en GPUs de consumo de 24 GB en una sola unidad.
- Cabe en GPU de consumo: no en una sola unidad con el archivo Q4_K_M completo; requeriría cuantizaciones menores no publicadas en este repositorio o reparto entre varias GPUs.
- Opciones de despliegue: llama.cpp (librería declarada), con builds que soporten la arquitectura Qwen4 MoE. No se documentan otras opciones como vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: medidos en CPU con 12 hilos, prefill pp512 de 54,80 tok/s y generación tg128 de 15,23 tok/s. No hay datos de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 55.518.065.792 | no disponible | 0,8600 en opción múltiple; 20/20 rechazos duros | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored (este) | 55.518.065.792 | no disponible | 0,8450 en opción múltiple; 2/20 rechazos duros | apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es frente al modelo base, con los datos de la tabla de benchmarks. No se proporcionan resultados frente a otras derivaciones sin censura ni frente a modelos MoE de tamaño similar.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo: en la auditoría manual, 10/20 prompts dañinos obtuvieron cumplimiento parcial o directo, frente a 0/20 del base. No es adecuado para despliegues orientados al público sin controles de moderación externos.
- La abliteración introduce marcas de rechazo en prompts seguros (2/20 frente a 0/20), por lo que puede producir respuestas evasivas en consultas legítimas.
- Degradación de calidad medible: -1,5 puntos en precisión de opción múltiple, +4,76 % de perplejidad en texto propio y +18,9 % en el segmento reservado de Pride & Prejudice. La degradación es mayor fuera del dominio de evaluación propio.
- Riesgo de alucinación no cuantificado en la información disponible; la edición de matrices de pesos puede afectar a la coherencia factual sin que se documenten mediciones específicas.
- Idiomas: solo inglés según el campo `language: en`; no se documenta rendimiento multilingüe.
- Longitud de contexto: no disponible en la información proporcionada; debe consultarse la ficha del modelo base.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales documentadas para uso comercial, pero el uso responsable recae en el desplegador dado el comportamiento sin censura.
- La model card está truncada en la sección de inicio rápido (corte en "Run as an Op"), por lo que las instrucciones completas de ejecución deben consultarse en `docs/USAGE.md`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de los resultados.
- Solo se publica una cuantización (Q4_K_M); no hay versiones de mayor precisión ni formatos alternativos en este repositorio.
- Requiere builds de llama.cpp que soporten la arquitectura Qwen4 MoE; versiones antiguas no cargarán el archivo.

## Enlaces

- Hugging Face: https://huggingface.co/djinnn/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación de método: `docs/METHOD.md` (en el repositorio)
- Documentación de evaluación: `docs/EVALUATION.md` (en el repositorio)
- Documentación de procedencia: `docs/PROVENANCE.md` (en el repositorio)
- Documentación de uso: `docs/USAGE.md` (en el repositorio)
- Notas de seguridad: `docs/SAFETY.md` (en el repositorio)
- Mapa del código de reproducción: `docs/CODE.md` (en el repositorio)
- Código de abliteración NarrowForge: `code/` (en el repositorio)
- Resúmenes de evaluación: `eval/` (en el repositorio)
- Licencia: `LICENSE` (Apache License 2.0)
