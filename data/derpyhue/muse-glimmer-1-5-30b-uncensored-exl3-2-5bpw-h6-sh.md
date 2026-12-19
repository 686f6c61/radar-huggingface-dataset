# Derpyhue/Muse-Glimmer-1.5-30B-Uncensored-exl3-2.5bpw-H6-SH

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-2.5bpw-H6-SH es una variante cuantizada en EXL3 (2,5 bits por peso, formato H6-SH) del modelo Muse-Glimmer-1.5-30B-Uncensored, un fine-tune derivado de meta-models/Muse-Glimmer-1.5-30B (Meta Superintelligence Labs, diciembre de 2026). El modelo original es un transformer denso de 29,6B parámetros con 1M de tokens de contexto y entrada multimodal de texto, imagen y vídeo; la variante "Uncensored" aplica ablación direccional sobre las proyecciones de salida de atención (`o_proj`) y de bajada del MLP (`down_proj`) de las 52 capas para eliminar los rechazos del modelo base.

El resultado publicado por el autor de la ablación reduce los rechazos de 99/100 a 5/100 en un conjunto de 100 peticiones dañinas, manteniendo MMLU en 87,7% (300 preguntas) y con una deriva de KL de 0,017 por token en 50 prompts inocuos. Esta ficha describe la cuantización EXL3 publicada por Derpyhue, orientada a ejecución con baja huella de VRAM (repo de 13,1 GB, 6.514.497.920 parámetros almacenados), y advierte de que se trata de un modelo sin censura con implicaciones legales y de seguridad relevantes.

La relevancia actual radica en que combina un modelo multimodal de contexto muy largo con una cuantización agresiva (2,5 bpw) que permite servirlo en GPUs de consumo o en nodos con poca memoria, a costa de una pérdida de precisión no documentada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (muse_glimmer) con normas sandwich RMSNorm por subcapa |
| Parametros totales | 29,6B en el modelo base; 6.514.497.920 parámetros almacenados en esta cuantización EXL3 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (según model card del base) |
| Tipos de cuantizacion | EXL3, 2,5 bits por peso, formato H6-SH |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye USAGE_POLICY.md de Meta sin modificar) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros con 52 capas, atención con normas sandwich (`post_attention_layernorm` y `post_feedforward_layernorm`, ganancia `1 + w`) y soporte multimodal de texto, imagen y vídeo. Incorpora un modo de razonamiento privado previo a la respuesta con niveles de esfuerzo configurables por petición (`low`, `medium`, `high`, `xhigh`) y decodificación especulativa mediante el método `dflash` con el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (15 tokens especulativos). El contexto nativo es de 1M de tokens.

El proceso de "abliteration" descrito por el autor consistió en leer la dirección de rechazo en el residual stream promediado sobre los tokens de razonamiento (capa 28), y proyectarla fuera de `o_proj` y `down_proj` en las capas 0 a 51 con fuerza `s = 1.0`, seleccionada entre 36 configuraciones evaluadas. El cálculo se hizo en FP32 y se redondeó a BF16; 104 tensores se modificaron y el resto (encoder de visión, embeddings, `lm_head`, normas) permanece byte-idéntico al release de Meta. La cuantización EXL3 a 2,5 bpw es posterior y no documenta el método de calibración ni la pérdida de calidad asociada.

## Capacidades

- Generación de texto, razonamiento y matemáticas con niveles de esfuerzo configurables por petición.
- Entrada multimodal: texto, imagen y vídeo (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling (parser `muse_glimmer` en vLLM, con `--enable-auto-tool-choice`).
- Modo de razonamiento con etiquetas think y esfuerzo variable (`low` a `xhigh`).
- Ventana de contexto de hasta 1M de tokens.
- Conversación multi-turno.
- Decodificación especulativa con modelo asistente dedicado.
- Comportamiento sin censura: rechazos reducidos al 5% en el conjunto de evaluación del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos extensos adjuntos gracias a la ventana de 1M tokens, y usar tool calling para consultar sistemas internos.
- Análisis de documentación técnica multimodal: procesar capturas de pantalla, diagramas o vídeos junto a texto para extraer información estructurada en pipelines de ingeniería.
- Generación y revisión de código en producción: el soporte de tool calling y el parser `muse_glimmer` permiten integrarlo en agentes que ejecutan comandos, leen ficheros y validan cambios en CI/CD.
- Investigación en seguridad de modelos: la variante sin censura y el fichero `abliteration_edit.safetensors` permiten estudiar direcciones de rechazo y comparar comportamiento con el modelo base en condiciones controladas.
- Evaluación de cuantizaciones: al ser una cuantización EXL3 de 2,5 bpw sobre un modelo de 29,6B, sirve para medir la degradación de calidad frente al BF16 y NVFP4 originales en tareas de razonamiento y multimodalidad.
- Despliegue en hardware limitado: con 13,1 GB de repo, puede servirse en una única GPU de consumo de 24 GB (RTX 4090, RTX 3090) para prototipos y demos locales con vLLM.
- Agentes de razonamiento multi-paso: el modo `xhigh` con hasta 8.192 tokens de razonamiento y tool calling permite construir agentes que planifican y ejecutan subtareas.
- Procesamiento de vídeo y documentos largos: la combinación de contexto de 1M tokens y entrada de vídeo habilita resúmenes y búsqueda sobre material audiovisual extenso.

## Benchmarks y rendimiento

Datos publicados por el autor de la ablación (no específicos de la cuantización EXL3):

| Metrica | Muse Glimmer 1.5 30B | Este modelo (sin cuantizar) |
|---|---|---|
| Rechazos, esfuerzo low (100 peticiones dañinas) | 99 / 100 | 5 / 100 |
| Rechazos, esfuerzo xhigh | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas, low, greedy) | 87,7% | 87,7% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva KL por token en 50 prompts inocuos (menor es mejor) | 0 | 0,017 |

No se han publicado resultados de benchmarks para la cuantización EXL3 2,5 bpw H6-SH en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13-14 GB para los pesos en EXL3 2,5 bpw, más overhead de contexto KV; con 1M de tokens de contexto el consumo de KV cache crece de forma significativa y requerirá GPUs de datacenter o técnicas de compresión de KV.
- GPU recomendadas: para contexto corto y prototipos, RTX 4090 o RTX 3090 (24 GB); para contexto largo y producción, A100 80GB, H100 80GB o H200.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) y potencialmente en GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: vLLM con el fichero de modelo de Meta (PR vllm-project/vllm#75696) y soporte EXL3; llama.cpp/Ollama no están confirmados para EXL3 en la información disponible. La API de OpenUncensored ofrece acceso gestionado sin GPU.
- Latencia y throughput: no disponibles. El autor recomienda decodificación especulativa `dflash` con 15 tokens especulativos para mejorar throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-exl3-2.5bpw-H6-SH (este) | 29,6B (6,5B almacenados) | 1M | Texto, imagen, vídeo | Apache 2.0 | Cuantización EXL3 2,5 bpw, sin censura |
| meta-models/Muse-Glimmer-1.5-30B | 29,6B | 1M | Texto, imagen, vídeo | Apache 2.0 | Modelo base BF16, con censura |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 29,6B | 1M | Texto, imagen, vídeo | Apache 2.0 | Versión sin cuantizar del mismo fine-tune |
| Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No disponible | Apache 2.0 | Modelo asistente para decodificación especulativa |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: los filtros de rechazo se han eliminado mediante ablación direccional, por lo que puede generar contenido dañino, ilegal o inseguro. Su uso en producción exige filtros externos y evaluación de riesgos.
- La cuantización EXL3 a 2,5 bpw puede degradar la calidad respecto al BF16 y al NVFP4 originales; no hay benchmarks publicados de esta cuantización concreta.
- La ablación se validó con 100 peticiones dañinas y 50 prompts inocuos; el conjunto es pequeño y puede no reflejar el comportamiento en dominios específicos.
- Riesgo de alucinación no cuantificado en la información disponible; el dato de SQuAD 2.0 (22/100 preguntas sin respuesta respondidas igualmente) sugiere cierta tendencia a responder cuando no procede.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0, pero incluye el `USAGE_POLICY.md` de Meta sin modificar, que puede imponer restricciones adicionales de uso aceptable.
- Requiere soporte específico de EXL3 en el motor de inferencia; la integración con vLLM depende de un PR no fusionado en el momento de la publicación.
- El contexto de 1M tokens implica un coste de KV cache muy alto que puede hacer inviable su uso en GPUs de consumo.
- El modelo base y la fecha de publicación (diciembre de 2026) son recientes; el ecosistema de herramientas puede no estar maduro.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Derpyhue/Muse-Glimmer-1.5-30B-Uncensored-exl3-2.5bpw-H6-SH
- Modelo sin cuantizar del mismo fine-tune: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR de vLLM con soporte del modelo: https://github.com/vllm-project/vllm/pull/75696
- API gestionada: https://openuncensored.com/models/muse-glimmer-1.5-30b-uncensored
- Créditos de la API: https://openuncensored.com/credits
- Perfil en X: https://x.com/OpenUncensored
