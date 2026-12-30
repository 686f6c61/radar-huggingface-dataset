# executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF

## Resumen

Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF es una redistribución cuantizada en formato GGUF del modelo MoE Qwen4-35B-A3B de Qwen, publicada por executionakata. El modelo base se ha adaptado al japonés mediante un LoRA propio con licencia Apache-2.0 (Self Clean v2, r=16, alpha=32, 1 época, 887 ejemplos de entrenamiento y 47 de validación), integrado a un factor de escala 0,65 con el kit Qwen4-35B-A3B-ja-kit v0.6.0. Sobre esa mezcla se incrusta una cabeza de salida condicional en japonés (v0.6.0) que pone a cero 53.510 filas de `output.weight` para evitar fugas de caracteres chinos.

La distribución ofrece 18 configuraciones: 9 cuantizaciones (desde UD-Q4_K_S de 34,18 GB hasta UD-Q8_K_XL de 62,29 GB) multiplicadas por dos perfiles de uso, `Coding` (diálogo técnico y código en japonés) y `Novel` (escritura creativa y ensayo en japonés). Cada configuración consta de dos shards GGUF y está pensada para ejecutarse directamente en llama.cpp, LM Studio u Ollama. Su relevancia actual radica en que combina un MoE grande con cuantizaciones de la familia Unsloth Dynamic y un ajuste específico para japonés que preserva bit a bit los expertos MoE y las capas auxiliares respecto al GGUF upstream.

El repositorio tiene 552,6 GB de tamaño total, 9.690 descargas, licencia Apache-2.0 y se actualizó el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Attention y Gated DeltaNet (según la model card) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; nombre comercial 35B-A3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic: UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards por configuración, `00001-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) que, según la model card, combina capas de atención con Gated DeltaNet. El autor restaura 130 proyecciones de Attention y Gated DeltaNet al tipo de tensor original de cada cuantización tras la fusión en BF16, de modo que la distribución final conserva las 911 entradas de tensor del paquete upstream. Los expertos MoE, las capas auxiliares y el PLE del segundo shard son idénticos bit a bit a unsloth/Qwen4-35B-A3B-GGUF.

El ajuste japonés se realizó con un LoRA propio (Self Clean v2, rango 16, alpha 32, 1 época, 887 ejemplos de entrenamiento y 47 de validación), fusionado con el GGUF estándar de Unsloth a un multiplicador de 0,65. Encima se aplica una cabeza de salida condicional en japonés (v0.6.0) construida con una sonda Paired Loop-Invariant: en el perfil `Coding` se ponen a cero 53.510 filas, se atenúan condicionalmente 92.205 filas de prosa inglesa y se preservan íntegras 102.605 filas de japonés, código, Rust y tokens especiales; en `Novel` se ponen a cero las mismas 53.510 filas, se cierran 134.316 filas mediante una lista de permitidos invertida y se preservan 60.494 filas de japonés, abreviaturas cotidianas y tokens especiales. La model card menciona una versión posterior v0.6.1 con 53.534 filas puestas a cero, protección de los 2.965 caracteres JIS de primer nivel y 135 de 142 prefijos UTF-8 CJK de dos bytes, distribuida como cabeza independiente en el kit.

## Capacidades

- Generación de texto en japonés e inglés con modo de razonamiento (thinking) según los ajustes de muestreo recomendados por Qwen.
- Programación y asistencia técnica en japonés: el perfil `Coding` está orientado a documentación técnica, código y flujos tipo OpenCode.
- Escritura creativa y ensayo en japonés: el perfil `Novel` está orientado a prosa, ensayo y conversaciones largas.
- Conversación multi-turno con plantilla Jinja (`--jinja`) en llama.cpp.
- Integración con llama.cpp, LM Studio, Ollama y endpoints compatibles, según las etiquetas del repositorio.
- Control de fugas de caracteres chinos mediante la cabeza de salida condicional (`no-zh-leak`).
- Visión y borrador MTP: la model card indica que el `mmproj` y el borrador MTP deben tomarse sin modificar de unsloth/Qwen4-35B-A3B-GGUF; no se han evaluado en esta distribución.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en japonés: con el perfil `Coding` y una cuantización UD-Q4_K_M (35,18 GB), el modelo atiende consultas técnicas mixtas de código y documentación manteniendo el japonés y evitando fugas de caracteres de otros idiomas, lo que encaja en flujos tipo OpenCode o revisión de código.
- Chat técnico de atención interna: el modelo puede servir conversaciones multi-turno sobre infraestructura y Git en japonés usando llama-server con `--jinja`; la cabeza condicional reduce el riesgo de respuestas parcialmente en chino.
- Redacción creativa y ensayo en japonés: el perfil `Novel` está diseñado para prosa, ensayo y conversaciones largas; conviene usar cuantizaciones altas (UD-Q6_K o superiores) para minimizar degradación en estilos literarios.
- Generación de documentación técnica bilingüe japonés-inglés: la preservación explícita de filas de japonés, código y Rust en el perfil `Coding` permite alternar entre texto técnico en japonés y fragmentos de código sin contaminación léxica.
- Despliegue local en estaciones de trabajo con VRAM limitada: las cuantizaciones UD-Q4_K_S (34,18 GB) y UD-Q4_K_M (35,18 GB) permiten ejecutar el MoE en una única GPU con los expertos descargados a CPU (`--n-cpu-moe`), según el ejemplo de llama-server de la model card.
- Evaluación y prototipado de investigación sobre ajuste japonés: el kit asociado (cabezas, sondas `.npz`, scripts y tablas BAN) permite reproducir o modificar la cabeza condicional sin reentrenar el LoRA.
- Servicio de generación de texto por API local: la etiqueta `endpoints_compatible` y el uso de llama-server con `--host` y `--port` permiten exponer el modelo en la red interna para aplicaciones japonesas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente documenta una prueba de humo de `llama-server` sobre las 18 configuraciones (36 respuestas con `seed=42` y `max_tokens=2048`): todas finalizaron con `finish=stop` y cero marcas de caracteres de otros idiomas; 35 de 36 superaron además la comprobación de palabras clave y una única respuesta (UD-Q8_K_XL, perfil `Novel`, pregunta técnica) omitió la palabra `Git`. El autor indica que no se ha evaluado la calidad global, la consistencia de narrador en textos largos ni el funcionamiento de MTP.

## Requisitos de hardware

- VRAM estimada: entre 34,18 GB (UD-Q4_K_S) y 62,29 GB (UD-Q8_K_XL) solo para los pesos; hay que añadir la caché KV y los buffers de contexto. La model card no publica cifras de VRAM total medidas.
- GPU recomendadas: no disponibles de forma explícita; el ejemplo probado usa una única GPU con `-ngl 99` y descarga de 40 capas MoE a CPU (`--n-cpu-moe 40`) y el PLE en CPU (`-ot "per_layer_token_embd=CPU"`).
- GPU de consumo: las cuantizaciones UD-Q4_K_S y UD-Q4_K_M (34–35 GB) no caben íntegras en tarjetas de consumo de 24 GB; encajan en GPUs de 48 GB o en configuraciones con descarga parcial a CPU. La model card no confirma cuantizaciones pensadas para 24 GB en este repositorio (existen variantes GSQ-RCO de 12–20 GB en repositorios hermanos).
- Opciones de despliegue: llama.cpp y llama-server (probado con la versión CUDA 13 2.86.1 incluida en LM Studio), LM Studio y Ollama; también etiquetas compatibles con endpoints.
- Latencia y throughput: no disponibles. El único dato operativo disponible es el comando de arranque de llama-server con `-c 4096 -np 1`, que sugiere un throughput bajo con una sola petición simultánea.
- Muestreo obligatorio: la model card exige `top_k=20` (o `min_p >= 0.01`) porque las filas puestas a cero producen `logit = 0.0` en lugar de `-inf`. Los valores recomendados oficiales son `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repeat_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF | 56.376.690.560 totales (metadatos); 35B-A3B comercial | no disponible | apache-2.0 | GGUF, 9 cuantizaciones × 2 perfiles | Ajuste japonés con LoRA y cabeza `no-zh-leak` |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible en la información | Modelo base en el Hub | Sin ajuste japonés |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible en la información | GGUF UD-Q4_K_S a UD-Q8_K_XL | Fuente de las cuantizaciones y de los expertos MoE idénticos bit a bit |
| Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF | misma base | no disponible | no disponible en la información | GGUF GSQ-RCO de 12–20 GB | Variante ligera del mismo autor para equipos con menos VRAM |
| Qwen4-35B-A3B-ja-coding-GGUF | misma base | no disponible | no disponible en la información | GGUF | Versión v0.5.0 sin entrenamiento adicional |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos: el ajuste está centrado en japonés e inglés; el resto de idiomas no están soportados según la etiqueta de idiomas. El perfil `Novel` aplica una lista de permitidos invertida que puede reducir la variedad léxica fuera del dominio previsto.
- Alucinación: no se han publicado evaluaciones de veracidad; el código no garantiza corrección factual y la prueba de humo solo verifica finalización y palabras clave.
- Contexto e idioma: la longitud de contexto del modelo no está documentada en la información disponible; el ejemplo de despliegue usa `-c 4096`, lo que no implica que sea el límite del modelo.
- Restricción operativa crítica: con `top_k` desactivado o muestreo aleatorio sin filtro, las filas puestas a cero (`logit = 0.0`) pueden activarse y contaminar la salida; el ajuste `top_k=20` o `min_p >= 0.01` es obligatorio en producción.
- Shards: hay que descargar los dos archivos de la misma carpeta (`Coding/<cuantización>` o `Novel/<cuantización>`) y no mezclar shards de cuantizaciones o perfiles distintos.
- Visión y MTP: no están evaluados en esta distribución; la model card remite al GGUF de Unsloth para `mmproj` y el borrador MTP.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse las obligaciones del modelo base Qwen4-35B-A3B, cuya licencia concreta no se detalla en la información disponible.
- Tamaño del repositorio: 552,6 GB totales; el almacenamiento y el ancho de banda para descargar una sola configuración son considerables (34–62 GB por configuración).
- Calidad: el autor declara explícitamente que no se han evaluado la calidad global, la consistencia de narrador en textos largos ni el comportamiento de MTP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Kit asociado: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Versión SC117 sin censura (GGUF): https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Versión GSQ-RCO ligera: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Versión GSQ-RCO SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Versión nativa `.strata`: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Versión nativa `.strata` SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Versión CHiPS-Abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Versión v0.5.0 sin entrenamiento: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Recurso de herramientas (mencionado en la model card): executionakata/Qwen4-35B-A3B-ja-kit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF upstream de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
