# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF

## Resumen

Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF es un export en formato GGUF de un modelo de lenguaje de 27.320.697.856 parámetros (27,36 B), basado en Qwen 3.8 27B de Qwen y editado con la técnica de ablación direccional "Heretic" (eliminación de rechazos) por Umranz. El modelo recibe texto e imágenes como entrada y declara una ventana de contexto de 262.144 tokens. Su arquitectura es híbrida: Gated DeltaNet más atención, identificada en los shards como `qwen35`.

La ficha corresponde a una cuantización derivada: un export GGUF `Q8_0` de texto (8 shards, 29,05 GB, 27,05 GiB) generado a partir del checkpoint padre `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw`, con asignación de 3,5 bits por peso (bpw) y perplejidad 5,3442 frente a la referencia BF16 de 5,3747, con una KLD media de 0,0280 sobre 400 matrices. Está empaquetado específicamente para snapFIT, un motor basado en llama.cpp orientado a máquinas con Qualcomm Snapdragon X.

Su relevancia radica en que permite ejecutar un modelo de 27 B en hardware ARM con memoria unificada de 32 GB, algo inviable con los pesos en BF16. La licencia es Apache-2.0, lo que facilita el uso comercial, aunque conviene tener en cuenta que se trata de una edición que elimina los mecanismos de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención (identificador `qwen35` en los shards GGUF) |
| Parametros totales | 27.320.697.856 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según model card); 24.576 tokens usados en la ejecución registrada |
| Tipos de cuantizacion | GGUF Q8_0 (360 matrices F32, 410 matrices Q8_0); padre FITQ 2.0 a 3,5 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en 8 shards (repositorio con 18 archivos, 27,05 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen 3.8 27B, de arquitectura híbrida Gated DeltaNet más atención, con 27,36 B de parámetros, entrada multimodal (texto e imagen; pipeline `image-text-to-text`) y una ventana de contexto declarada de 262.144 tokens. Sobre ese checkpoint se aplicó la edición "Heretic" de Umranz, que consiste en una ablación direccional de las direcciones de rechazo para reducir las negativas del modelo a peticiones que el modelo original declina.

El checkpoint intermedio es una cuantización FITQ 2.0 a 3,5 bpw con perplejidad 5,3442 (referencia BF16: 5,3747) y una KLD media de 0,0280, mediana de 0,0128 y p90 de 0,0646 sobre 400 matrices. El repositorio actual exporta de ese padre un GGUF `Q8_0` de texto en 8 shards (29,05 GB) con arquitectura `qwen35`, pensado para el motor snapFIT (llama.cpp 1.2.0-dev) con kernels FITQ2, repack de CPU filtrado por prioridad y puerta de KV Vulkan. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La verificación del export se limitó a una comprobación greedy en CPU x86-64 ("What is 37 + 25? Reply with only the number." → "62").

## Capacidades

- Generación de texto conversacional y razonamiento, según la model card y el pipeline declarado.
- Entrada multimodal de texto e imagen: el pipeline del Hub es `image-text-to-text`.
- Ventana de contexto declarada de 262.144 tokens, adecuada para documentos largos.
- Etiquetas think para modo de razonamiento extendido: la model card no las detalla, pero el linaje Qwen 3 emplea normalmente "etiquetas think"; no disponible confirmación explícita en el repositorio.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; el repositorio incluye un AGENTS.md para configuración con agentes, pero no especifica capacidades.
- Edición Heretic: el modelo está modificado para eliminar negativas de rechazo del modelo original.

## Casos de uso

- Asistentes conversacionales sin filtrado de rechazos: para desarrolladores que necesitan un modelo que responda a peticiones que el Qwen original declina, con la advertencia de que esto reduce las salvaguardas de contenido.
- Documentos técnicos extensos en contexto largo: la ventana declarada de 262.144 tokens permite analizar manuales o repos completos sin dividir en fragmentos, aunque en la ejecución registrada solo se usaron 24.576 tokens.
- Análisis de capturas o diagramas técnicos: al ser un modelo `image-text-to-text`, puede extraer información de imágenes complementando el texto, con la salvedad de que el export actual es de texto y el soporte de imagen en este GGUF no está verificado.
- Inferencia local en portátiles ARM con Snapdragon X: es el caso de uso explícito del repositorio; un modelo de 27 B cabe en 32 GB de memoria unificada con 22,5 GB de pico registrado.
- Experimentación en investigación sobre edición de modelos: sirve para comparar la calidad de salidas con el Qwen 3.8 original y cuantificar el efecto de la ablación Heretic.
- Verificación offline y pipelines reproducibles: el repositorio incluye `SHA256SUMS` y `measurements.json` para comprobar integridad antes de servir, útil en entornos sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son de calidad de cuantización y verificación:

| Metrica | Valor |
|---|---|
| Perplejidad del padre FITQ 2.0 (3,5 bpw) | 5,3442 |
| Perplejidad referencia BF16 | 5,3747 |
| KLD media (400 matrices) | 0,0280 |
| KLD mediana | 0,0128 |
| KLD p90 | 0,0646 |
| Check greedy CPU | "37 + 25" → "62" |
| Pico de memoria registrado | 22,5 GB (Snapdragon X X1-26-100 Oryon) |

## Requisitos de hardware

- VRAM o memoria unificada estimada: los archivos pesan 27,05 GiB; el autor registró 22,5 GB de pico en Snapdragon X con contexto de 24.576 tokens, incluido el caché KV y buffers del motor.
- GPU recomendadas: no se han probado; el único dispositivo registrado es Qualcomm Snapdragon X X1-26-100 Oryon (CPU ARM64 con memoria unificada de 32 GB).
- Compatibilidad con GPU de consumo: no verificada. Con 27 GiB de pesos, no cabe en GPUs de 24 GB (RTX 4090) sin reducir el contexto o usar cuantizaciones menores.
- Opciones de despliegue: snapFIT (build de llama.cpp 1.2.0-dev con kernels FITQ2 y Vulkan) en Snapdragon ARM64 Linux; llama.cpp estándar con arquitectura `qwen35`; en x86-64 solo se verificó la carga de los 8 shards en CPU.
- Latencia y throughput: no disponible. Solo hay un único run registrado, sin datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SNAP-GGUF Q8_0) | 27,36 B | 262.144 (declarado) | PPL 5,3442; KLD 0,0280 | Apache-2.0 | Hugging Face, 987 descargas |
| `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw` (padre) | 27,36 B | 262.144 (declarado) | PPL 5,3442; KLD 0,0280 (checkpoint padre) | Apache-2.0 | Hugging Face |
| `Umranz/Qwen3.8-27B-heretic` (base del linaje) | 27,36 B | 262.144 (declarado) | no disponible en esta informacion | no disponible en esta informacion | Hugging Face |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye resultados de benchmarks que permitan comparar el rendimiento con modelos de la misma categoría como Llama u otros Qwen.

## Limitaciones y advertencias

- La edición Heretic elimina las direcciones de rechazo del modelo; esto puede aumentar el riesgo de generar contenido dañino o inapropiado y reduce el alineamiento y las salvaguardas del Qwen original.
- El export es un GGUF `Q8_0` derivado de un padre FITQ a 3,5 bpw; las métricas de KLD y perplejidad corresponden al padre, no al export final.
- Solo hay un run registrado, en un único dispositivo y motor; el rendimiento en CPU x86-64 solo cubre la carga y un check greedy.
- Aunque el pipeline es `image-text-to-text`, el export descrito es de texto; el soporte multimodal en este GGUF no está verificado.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en tool calling o razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero no exonera de los riesgos de seguridad de un modelo sin rechazos.
- La ventana real usada en la prueba fue de 24.576 tokens, muy inferior a los 262.144 tokens declarados; ejecutar el contexto completo exigiría mucha más memoria.

## Enlaces

- [Hugging Face: abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF](https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF)
- [Modelo base cuantizado: abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw](https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw)
- [Modelo de partida: Umranz/Qwen3.8-27B-heretic](https://huggingface.co/Umranz/Qwen3.8-27B-heretic)
- [Motor snapFIT (GitHub)](https://github.com/abliter8-ai/snapFIT)
- [Colección FITQ2 · Qwen 3.8 & Inkling 2](https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a)
- [Arbol de archivos de la revisión f8471fbb0a95](https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-SNAP-GGUF/tree/f8471fbb0a95abb40c19f35b970d5f5702a3db97)
- [AGENTS.md](../AGENTS.md) (en el repositorio)
