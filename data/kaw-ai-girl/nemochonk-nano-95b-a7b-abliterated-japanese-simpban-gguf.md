# kaw-ai-girl/NemoChonk-Nano-95B-A7B-Abliterated-Japanese-SimpBan-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated-Japanese-SimpBan-GGUF es una cuantización GGUF de un modelo derivado de Mistral 5 Nano Preview (NemoChonk-Nano-95B-A7B), publicado por el usuario kaw-ai-girl. Se trata de una arquitectura Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7B activos (según el sufijo A7B), con una ventana de contexto de 262.144 tokens según las mediciones incluidas en la model card. El modelo base pertenece a la familia Mistral 5 Nano Preview, licenciada bajo `mistral-5-ecosystem-open-weight`.

Sobre el modelo base se han aplicado dos modificaciones: una edición de "abliteration" (eliminación direccional de rechazos, 72 tensores densos) mediante OpenUncensored, y una prohibición de glifos simplificados chinos integrada en la capa de salida (`output.weight`). El objetivo de esta segunda edición es evitar que, tras el abliteration, aparezcan caracteres simplificados mezclados en respuestas en japonés, un problema medido por el autor (8 glifos en 24 prompts). No es un fine-tune en japonés: no hay SFT ni LoRA en japonés.

La relevancia práctica es doble: por un lado, ofrece un GGUF listo para usar en llama.cpp con soporte nemochonk; por otro, documenta una técnica reproducible (lista de 4.016 tokens prohibidos + script de bake-in) aplicable a otros GGUF de la misma familia con vocabulario tekken de 262.144 tokens. El repositorio incluye además el JSON de `logit_bias` y el script `apply_simp_ban.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; cuantización MXFP4 (tronco Q8_0 + expertos enrutados MXFP4) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (sufijo A7B) |
| Longitud de contexto | 262.144 tokens (según mediciones del autor) |
| Tipos de cuantizacion | MXFP4 (Q8_0 en tronco, MXFP4 nativo en expertos enrutados) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight (otra) |
| Formato de pesos | GGUF |
| Vocabulario | Tekken, 262.144 tokens |
| Tamano del archivo GGUF | 53.382.640.032 bytes (49,7 GiB) |
| Tamano del repo | 53,4 GB |
| Ediciones aplicadas | Abliteration (72 tensores densos) + ban de glifos simplificados en `output.weight` |
| Plantilla de chat | Idéntica a la versión stock (sha256 `4cd6d842...`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 95B parámetros totales y ~7B activos por token, denominado NemoChonk-Nano-95B-A7B dentro de la familia Mistral 5 Nano Preview. La cuantización GGUF utilizada es la de ggml-org en formato MXFP4, que mantiene el tronco en Q8_0 y los expertos enrutados en MXFP4 nativo. El vocabulario es tekken con 262.144 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Las modificaciones aplicadas por el autor son de tipo post-entrenamiento sin gradientes:

- Abliteration: edición de ablación direccional de OpenUncensored sobre 72 tensores densos, que elimina la dirección de rechazo en el espacio de activaciones.
- Ban de simplificado: se construyó un conjunto de 3.608 glifos simplificados a partir de OpenCC `STCharacters.txt` (Apache-2.0), excluyendo 203 glifos codificables en cp932 (kanji japoneses de uso común como 国, 学, 体) y añadiendo 2 glifos del detector propio. A partir de ese conjunto se identificaron 4.016 tokens del vocabulario tekken cuyo texto decodificado contiene alguno de esos glifos, y se copió la fila `<pad>` de `output.weight` sobre esas 4.016 filas (unos 13,1 MB del archivo modificados). El autor señala que prohibir solo los tokens de un único carácter deja pasar tokens compuestos, por lo que la lista completa es necesaria.

El autor reporta que la versión stock no mostraba mezcla de simplificado en su set de prueba en japonés, pero que tras aplicar la abliteration aparecieron 8 glifos simplificados en 24 prompts junto con respuestas más cortas o vacías, y que el ban elimina esa mezcla sin reentrenamiento.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento de múltiples pasos con modo de "thinking" (etiquetas think); el autor recomienda `effort low` y un límite de salida amplio porque el modelo razona de forma extensa.
- Capacidad de ejecución de tareas de diseño estructurado: la model card menciona una "design task" con 10 diseños JSON.
- Comportamiento sin rechazos (uncensored) gracias a la edición de abliteration.
- Salida en japonés sin glifos simplificados chinos mezclados, gracias al ban integrado en la capa de salida.
- Compatibilidad con endpoints estándar de generación de texto (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de texto en japonés sin contaminación de glifos simplificados: el ban integrado en `output.weight` evita que aparezcan caracteres como 载, 时间 o 问题 en respuestas en japonés, lo que resulta adecuado para productos dirigidos a usuarios japoneses donde la mezcla de simplificado se percibe como un error de calidad.
- Asistentes conversacionales sin filtros de rechazo: la edición de abliteration elimina las negativas del modelo base, útil en entornos donde se requiere contenido sin restricciones editoriales y el operador asume la responsabilidad del filtrado posterior.
- Razonamiento extenso con contexto muy largo: la ventana de 262.144 tokens permite procesar documentos largos o conversaciones multi-turno extensas; el autor recomienda `effort low` y límites de salida amplios para evitar respuestas vacías.
- Tareas de diseño estructurado: la model card cita una tarea de diseño con 10 diseños JSON, por lo que el modelo puede emplearse para generar salidas estructuradas en pipelines de diseño o configuración.
- Evaluación comparativa de técnicas de abliteration y bans de tokens: el repositorio incluye el JSON de `logit_bias` y el script `apply_simp_ban.py`, lo que permite reproducir el experimento y aplicar el mismo ban a otros GGUF de la familia Nano.
- Despliegue local en hardware modesto: al ser una cuantización MXFP4 de un MoE con ~7B activos, el autor lo ejecutó en una GPU P100 de 16 GB con el parche comunitario Strata, lo que lo hace viable en entornos con VRAM limitada.
- Integración en servidores llama.cpp: el GGUF funciona directamente en builds recientes de llama.cpp con soporte nemochonk o en el motor Strata nemochonk, sin necesidad de `logit_bias` ni scripts adicionales.

## Benchmarks y rendimiento

El autor publica mediciones propias con una sola semilla y condiciones idénticas para las tres variantes (P100 16 GB, parche comunitario Strata, contexto 262.144 elástico, temp 0,6 / top_p 0,95 / top_k 20 / seed 42, effort low, MTP desactivado). El set en japonés consta de 24 prompts con límite de 3.000 tokens.

| Metrica | Stock | Uncensored | Uncensored + ban |
|---|---:|---:|---:|
| Glifos simplificados en JA24 (cuerpo / thinking) | 0 / 0 | 8 / — | 0 / 0 |
| Longitud del cuerpo JA24 | 11.091 caracteres | 8.916 caracteres | 10.211 caracteres (+14,5 %) |
| Respuestas vacías JA24 | 0 | 3 | 0 |
| Razonamiento, 34 preguntas (low) | 34/34, 150,9 s | 34/34, 163,2 s | 34/34, 149,7 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 49,7 GiB (53.382.640.032 bytes); el autor lo ejecutó en una GPU P100 de 16 GB con contexto elástico de 262.144 tokens, lo que indica que el motor Strata permite descargar parte de los expertos a memoria del sistema.
- GPU recomendadas: el autor cita P100 16 GB como mínimo probado; para mantener el modelo completo en VRAM se necesitarían GPUs con 48-80 GB (A100 80 GB, H100, o configuraciones multi-GPU). No hay datos publicados para RTX 4090 u otras consumer.
- Cabe en consumer GPU: no está confirmado en la información disponible; con 49,7 GiB de pesos, una RTX 4090 de 24 GB requeriría offload de expertos.
- Opciones de despliegue: llama.cpp (builds recientes con soporte nemochonk), motor Strata nemochonk, servidor llama.cpp (con o sin `logit_bias`), y cualquier runtime compatible con GGUF de la familia nemochonk. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: el autor reporta 149,7 s para 34 preguntas de razonamiento en modo low sobre P100 16 GB, lo que equivale a aproximadamente 4,4 s por pregunta en ese hardware.
- Parámetros de muestreo recomendados: temp 0,6, top_p 0,95, top_k 20, effort low, límite de salida amplio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Abliterated-Japanese-SimpBan (este) | 95B totales, ~7B activos | 262.144 | mistral-5-ecosystem-open-weight | GGUF MXFP4 | Abliterated + ban de simplificado en japonés |
| Mistral 5 Nano Preview (NemoChonk-Nano-95B-A7B) | 95B totales, ~7B activos | no disponible | mistral-5-ecosystem-open-weight | no disponible | Modelo base stock, sin abliteration ni ban |
| Stock MXFP4 GGUF con abliteration OpenUncensored | 95B totales, ~7B activos | 262.144 (medido) | mistral-5-ecosystem-open-weight | GGUF MXFP4 | Variante intermedia: 8 glifos simplificados y 3 respuestas vacías en JA24 |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo base; el operador debe asumir el filtrado de contenido en producción.
- El ban de simplificado se aplica sobre 4.016 tokens del vocabulario tekken; cualquier token fuera de esa lista que contenga glifos simplificados podría seguir apareciendo.
- El ban copia la fila `<pad>` de `output.weight` sobre las filas prohibidas, lo que puede degradar ligeramente la distribución de probabilidad en esos tokens; el autor lo describe como un ban estilo Kestrom.
- El modelo solo declara soporte de japonés e inglés; no hay datos sobre otros idiomas.
- La licencia `mistral-5-ecosystem-open-weight` es de tipo "other" y remite a la licencia del modelo base; deben revisarse las condiciones de uso comercial en el enlace de licencia antes de desplegar.
- El modelo razona de forma extensa; con límites de salida pequeños puede devolver respuestas vacías, como se observó en la variante uncensored sin ban (3 respuestas vacías en 24 prompts).
- Algunos builds de servidor nemochonk no procesan `logit_bias` en su capa HTTP (el autor cita un parche comunitario P100 Strata que lo ignoraba); en esos casos hay que usar el GGUF con el ban ya integrado.
- Los benchmarks publicados son mediciones propias con una sola semilla y un set de 24 prompts en japonés; no hay evaluación independiente.
- No se documenta soporte de tool calling, visión, audio ni agentes multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaw-ai-girl/NemoChonk-Nano-95B-A7B-Abliterated-Japanese-SimpBan-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- OpenCC (fuente de los glifos simplificados, Apache-2.0): https://github.com/BYVoid/OpenCC
