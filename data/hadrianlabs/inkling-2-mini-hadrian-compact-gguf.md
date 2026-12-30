# HadrianLabs/Inkling-2-Mini-Hadrian-Compact-GGUF

## Resumen

Inkling-2-Mini-Hadrian-Compact-GGUF es una cuantización en un único archivo GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por HadrianLabs el 14 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) de la familia Inkling 2 de Thinking Machines Lab, con 26.070.390.272 parámetros totales, orientado a generación de texto conversacional con razonamiento explícito.

Esta variante aplica cuantización mixta propia (etiquetada comercialmente como IQ3_M, aunque el autor indica que no sigue el formato estándar de ese nombre) para comprimir el modelo hasta 13,71 GB, un tamaño que cabe en una GPU de 16 GB como la RTX 5060 Ti manteniendo una ventana de contexto de hasta 62.000 tokens. Se deriva del GGUF de 8 bits de Unsloth y requiere una versión reciente de llama.cpp (noviembre de 2026 o posterior) que soporte el alias de arquitectura `inkling2_loop`.

Su relevancia práctica es hoy día: permite ejecutar localmente un MoE de 26.000 millones de parámetros con contexto largo en hardware de consumo, a costa de no ser multimodal (es solo texto) y de rendir por debajo de la versión de 8 bits en precisión aproximada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); alias de arquitectura en llama.cpp: `inkling2_loop` |
| Parametros totales | 26.070.390.272 |
| Parametros activos | No disponible |
| Longitud de contexto | Probado hasta ~62.000 tokens (ventana de servicio documentada: 32.768 tokens en la línea de comandos de referencia) |
| Tipos de cuantizacion | Mezcla propia de formatos del autor (etiquetada IQ3_M; no es el IQ3_M estándar); comparativa con versión de 8 bits (21,3 GiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único: Hadrian-Inkling-2-Mini-Compact-IQ3_M.gguf, 13.706.703.936 bytes / 12,77 GiB) |

## Arquitectura y entrenamiento

La model card de esta cuantización no documenta el entrenamiento del modelo base. Como datos verificables: el modelo base es thinkingmachines/Inkling-2-Mini, de Thinking Machines Lab, y la arquitectura corresponde a un mechImá de expertos (MoE) con 26.070.390.272 parámetros totales según los metadatos del Hub; la arquitectura concreta en llama.cpp se identifica como `inkling2_loop`. El número de parámetros activos por token, los tokens de entrenamiento, la composición del corpus y si se emplearon técnicas de ajuste (RLHF, DPO, RL verificado) no están disponibles en la información proporcionada.

Esta versión es una cuantización derivada: HadrianLabs parte del GGUF de 8 bits de Unsloth (`unsloth/Inkling-2-Mini-GGUF`) y genera un archivo único mayoritariamente IQ3 con tablas de importancia (imatrix). El autor indica que la proximidad respecto a la versión de 8 bits, medida en WikiText-2, es del 94,1 % en textos cortos y del 95,0 % en textos largos en cuanto a coincidencia del primer token predicho. El archivo fue reemplazado el 16 de diciembre de 2026 por una versión mejorada con el mismo nombre, por lo que conviene verificar el SHA-256 si se descargó antes de esa fecha.

## Capacidades

- Generación de texto conversacional en inglés.
- Modo de razonamiento explícito con la etiqueta think, configurable mediante `reasoning_effort` con los niveles `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh` y `max`.
- Recuperación de información a largo plazo dentro de la ventana de contexto: búsqueda de un registro entre miles de tokens (hasta ~62.000) y localización del valor más reciente de una serie de datos espaciados hasta ~16.000 tokens.
- Detección de ausencia de información en el contexto (el modelo avisa cuando algo no aparece en el texto).
- Generación de código (evaluación con HumanEval sobre un subconjunto de 60 problemas de 164).
- Formato de chat compatible con plantilla Jinja (`--jinja`) y formato de razonamiento tipo DeepSeek (`--reasoning-format deepseek`).
- Integración con llama.cpp, con la etiqueta `endpoints_compatible` declarada en el Hub.
- No tiene capacidad de visión: para imágenes sería necesario un archivo `mmproj` adicional (por ejemplo, de `ggml-org/Inkling-2-Mini-GGUF`), que el autor no ha probado.
- No se documenta soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Análisis de documentos largos con preguntas de recuperación: el autor ha verificado recuperación de un registro concreto entre miles de tokens en ventanas de hasta ~62.000, lo que permite procesar informes técnicos, actas o expedientes completos y extraer datos concretos sin fragmentar el documento.
- Limpieza y exactitud sobre textos extensos: en la prueba de "valor más reciente" sobre 16.000 tokens el modelo alcanza el 93,8 %, útil para pipelines de extracción de datos temporales (logs, series de mediciones, versiones de configuración).
- Generación y completado de código en local: con un 91,7 % en 60 problemas de HumanEval, resulta apto para asistentes de programación que se ejecuten íntegramente en una GPU de consumo, sin enviar código a servicios externos.
- Detección de información ausente en contratos o normativas: la prueba de "dice cuándo algo no está en el texto" obtuvo un 90,0 %, lo que lo hace adecuado para sistemas de cumplimiento o auditoría internos que deban señalar vacíos documentales en lugar de inventar datos.
- Asistente conversacional privado en inglés: con licencia Apache 2.0 y despliegue local con llama-server, puede dar servicio a un equipo sin conexión saliente, tratando conversaciones multi-turno con una ventana de 32.768 tokens.
- Integración en entornos con plantilla Jinja y formato de razonamiento tipo DeepSeek: permite conectar el modelo a interfaces existentes que ya esperan el formato de chat de DeepSeek y que aprovechen la etiqueta think para mostrar el proceso de razonamiento.
- Evaluación de calidad de cuantizaciones en pipelines de investigación: por su métrica de perplejidad en WikiText-2 (6,5377) y la comparativa de coincidencia con la versión de 8 bits, sirve como referencia reproducible en estudios de compresión de MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La perplejidad se midió en WikiText-2 Raw, split test, con contexto de 512 tokens y 32 fragmentos. Las pruebas de capacidad se realizaron en una única RTX 5060 Ti de 16 GB con `reasoning_effort` en `none` y `temperature=0`. Para la comparativa con la versión de 8 bits (21,3 GiB, dos GPU) solo hay datos en dos pruebas.

| Benchmark | Resultado esta cuantización (IQ3_M, 13,71 GB) | Versión de 8 bits (21,3 GiB) |
|---|---|---|
| WikiText-2 Raw, test (ctx 512, 32 chunks), perplejidad | 6,5377 | No disponible |
| Valor más reciente de varios, ~4.000 tokens atrás (n=240) | 97,1 % | 97,9 % |
| Valor más reciente de varios, ~16.000 tokens atrás (n=80) | 93,8 % | 91,3 % |
| Dice cuándo algo no está en el texto (n=120) | 90,0 % | No disponible |
| Encuentra un registro entre miles, hasta 62.000 tokens (n=40) | 100 % | No disponible |
| HumanEval (60 de 164 problemas) | 91,7 % (55 aciertos) | No disponible |
| Coincidencia con la versión de 8 bits en la primera opción del siguiente token (WikiText-2) | 94,1 % en textos cortos; 95,0 % en textos largos | — |

El autor señala que no se han ejecutado pruebas de conocimiento general, ciencias ni matemáticas sobre este archivo. El rendimiento de velocidad no se ha medido en esta versión; la primera versión (un 7 % más pequeña) generaba unos 64 tokens por segundo.

## Requisitos de hardware

- VRAM: el archivo pesa 13,71 GB (12,77 GiB), por lo que la inferencia requiere aproximadamente 14 GB de VRAM con contexto moderado; con contexto de ~53.000 tokens se midieron 14,4 de 16,3 GB en una RTX 5060 Ti.
- GPU recomendadas: RTX 5060 Ti 16 GB (única tarjeta con la que el autor ha probado llama.cpp para este archivo); tarjetas con 16 GB o más de VRAM son el objetivo mínimo. La versión de 8 bits (21,3 GiB) se ejecutó en dos tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores (RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 4080, RTX 4090). No cabe en tarjetas de 8 o 12 GB.
- Despliegue: llama.cpp con versión de noviembre de 2026 o posterior (soporte de `inkling2_loop`); llama-server es la vía documentada (`-ngl 99 -fa on -c 32768 -np 1 -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek`). Ollama y LM Studio se construyen sobre llama.cpp, pero no fueron probados por el autor. No hay datos de vLLM ni TGI para este formato.
- Latencia y throughput: no medidas para esta versión; como referencia, la primera versión del archivo (un 7 % más pequeña) alcanzaba unos 64 tokens por segundo. El tamaño del contexto reduce la velocidad útil y el autor recomienda dejar holgura de tokens de salida.
- Nota de plataforma: para tarjetas RTX de la serie 50, el autor remite a sus archivos Aether (más rápidos y con soporte de imagen).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HadrianLabs/Inkling-2-Mini-Hadrian-Compact-GGUF | 26,07 B totales (MoE) | Probado hasta ~62.000 | Perplejidad 6,5377 en WikiText-2; HumanEval 91,7 % (60 problemas) | Apache 2.0 | GGUF único de 13,71 GB en Hugging Face |
| HadrianLabs/Inkling-2-Mini-Hadrian-Aether | No disponible | No disponible | No disponible | No disponible | Disponible en Hugging Face |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26,07 B totales (MoE) | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| llama.cpp | — | — | No disponible | No disponible | No disponible |
| unsloth/Inkling-2-Mini-GGUF (versión de 8 bits) | 26,07 B totales (MoE) | No disponible | 21,3 GiB; 97,9 % en valor reciente a 4.000 tokens | No disponible | GGUF en Hugging Face |
| ggml-org/Inkling-2-Mini-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face (incluye `mmproj` para visión) |

No se dispone de datos de otros modelos de la misma categoría (MoE de ~26.000 millones con contexto largo en GGUF) en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: no procesa imágenes sin un archivo `mmproj` adicional, que el autor no ha probado.
- Idiomas: cubre únicamente inglés (en); el rendimiento en castellano no está documentado.
- Riesgo de alucinación: no se han medido pruebas de conocimiento general; el modelo tiene documentada la tarea de señalar ausencia de información con un 90,0 %, pero conviene validar respuestas en dominios factuales.
- Historial de fallos del archivo: la primera versión, distinta de la actual pese a compartir nombre, se quedaba atascada en aproximadamente un tercio de las respuestas cuando se desactivaba el razonamiento con `--reasoning-budget 0`. El autor recomienda no usar `--reasoning-budget 0`; incluso en `reasoning_effort: none` persiste un bloque breve de pensamiento.
- Recomendación de tokens de salida: la mayoría de los errores observados en las pruebas fueron respuestas truncadas, por lo que hay que reservar margen suficiente de generación.
- Rendimiento no verificado: el benchmark de perplejidad está marcado como no verificado; las pruebas de capacidad son del autor y tienen tamaños de muestra reducidos (n=40 a n=240; 60 problemas de HumanEval).
- Compatibilidad: requiere llama.cpp reciente (noviembre de 2026 o posterior) con soporte de `inkling2_loop`; Ollama y LM Studio no están validados. La cuantización no es el IQ3_M estándar de los formatos GGUF, lo que puede complicar pruebas comparativas con otras herramientas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero no es una publicación de Thinking Machines Lab ni de Unsloth; conviene revisar los avisos de atribución al redistribuir.
- Reproducibilidad: hubo una sustitución del archivo el 16 de diciembre de 2026; verificar el SHA-256 (`bc78fa5b62a57861f9a79172a1db9f7c1dd9ee84e9e7364b0b6b5c4f0e809a46`) y el tamaño (13.706.703.936 bytes) antes de usar en producción.
- Sin datos de tool calling, agentes o function calling: no asumir estas capacidades sin validación propia.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/HadrianLabs/Inkling-2-Mini-Hadrian-Compact-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de 8 bits de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- GGUF de ggml-org (con `mmproj`): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Archivos Aether de HadrianLabs: https://huggingface.co/HadrianLabs/Inkling-2-Mini-Hadrian-Aether
- Modelo base (citado en la model card): https://huggingface.co/thinkingmachines/Inkling-2-Mini
