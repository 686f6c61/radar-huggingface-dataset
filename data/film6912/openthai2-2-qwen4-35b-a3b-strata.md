# FILM6912/OpenThai2.2-Qwen4-35b-a3b-Strata

## Resumen

OpenThai2.2-Qwen4-35b-a3b-Strata es una conversión experimental en formato `.strata` del modelo OpenThai2.2-Qwen4-35b-a3b, un ajuste fino en tailandés e inglés sobre la base Qwen4-35B-A3B. Lo publica el usuario FILM6912 y no constituye un lanzamiento oficial ni de OpenThai ni de Strata: se trata de un delta de pesos destilado a partir de la comparación entre los tensores BF16 del modelo base y los del ajuste fino, recomprimido sobre la plantilla QAT Compact de Strata.

El interés técnico del artefacto es su empaquetado: un único fichero `.strata` de aproximadamente 11,49 GB que, junto a un GGUF auxiliar obligatorio de 11,52 GB, permite cargar un modelo de 35 000 millones de parámetros totales con 3000 millones activos (MoE) en una GPU de consumo de 12 GiB, como una RTX 3060, con contexto de 8192 tokens y KV en int8. Es, por tanto, una muestra del ecosistema emergente de runtimes alternativos (Strata) que compiten con llama.cpp o vLLM en el nicho de modelos grandes cuantizados para hardware modesto.

La relevancia práctica es limitada por la propia advertencia del autor: la calidad lingüística no ha superado la aceptación, se observan respuestas mezcladas en tailandés e inglés, y no existe ninguna evaluación comparativa contra el modelo original BF16. Es un artefacto de investigación y prueba de concepto, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B); empaquetado propietario `.strata` con cuantización S6_K/S8_K |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B), según nomenclatura A3B |
| Longitud de contexto | 8192 tokens (probado); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | Formato S6_K/S8_K de la plantilla QAT Compact; requiere además un GGUF Q4 (Qwen4-35B-A3B-PLE-Q4) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` (11,49 GB) + GGUF auxiliar (11,52 GB); tokenizers en directorios `tokenizer/` y `tokenizer-hf/` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, según la convención de nombres de Qwen4. La conversión no entrena nada: compara los tensores BF16 del base `Qwen/Qwen4-35B-A3B` (commit `849378c8`) con los del ajuste fino `iapp/OpenThai2.2-Qwen4-35b-a3b` (commit `5e47ebd8`) y detecta 26 de 33 shards idénticos; en los 7 restantes encuentra 251 tensores modificados (250 matrices del modelo lingüístico más la cabeza LM).

El proceso decodifica esas matrices en la plantilla QAT Compact oficial, aplica el delta de pesos rotado (OpenThai menos base) y recuantiza al formato S6_K/S8_K, actualizando checksums. Los pesos de la plantilla que no cambiaron, incluidos los expertos enrutados, se conservan intactos; los pesos PLE y MTP no presentaban diferencias en la auditoría. El autor advierte explícitamente que este método preserva de forma aproximada los ajustes QAT de la plantilla, pero no reproduce el pipeline QAT ni garantiza equivalencia con los pesos BF16 ajustados. No hay información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en tailandés e inglés, con calidad lingüística no validada y mezcla de idiomas observada en las pruebas.
- Razonamiento aritmético básico: superó comprobaciones simples de capitales, aritmética y suma en Python.
- Generación de código a nivel de fragmentos sencillos (prompts de suma en Python verificados).
- Servicio mediante API compatible con `/v1/models` y `/v1/chat/completions` con autenticación Bearer.
- Soporte de decodificación especulativa MTP opcional mediante sidecar oficial de Qwen4 y `--spec 2` (desactivado por defecto).
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de runtimes alternativos: probar el motor Strata (`strata-q4-lite` 0.1.75.1) frente a llama.cpp o vLLM en cargas MoE de 35B sobre GPU de 12 GiB, midiendo latencia y consumo reales.
- Investigación sobre destilación de deltas: replicar el método de comparación de shards y recuantización para estudiar cómo se degrada la calidad al recomprimir ajustes finos BF16 en formatos QAT.
- Despliegue local de bajo presupuesto en tailandés: servir un modelo de 35B en una RTX 3060 para prototipos internos donde la mezcla ocasional de idiomas sea tolerable.
- Pruebas de integración de API: validar pipelines de CI que consumen endpoints `/v1/chat/completions` con autenticación Bearer antes de migrar a modelos en producción.
- Benchmarking de decodificación especulativa: usar el modo MTP con `--spec 2` para medir tasas de aceptación de drafts (59 borradores, 20 aceptados en una completación según el autor) en hardware limitado.
- Docencia y experimentación con MoE: estudiar el comportamiento de expertos enrutados y matrices PLE/MTP en un entorno reproducible con Docker Compose y checksums verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los informes describen pequeñas pruebas de humo (smoke tests), no puntuaciones de benchmark, y que no se realizó ninguna evaluación contra la referencia BF16 original ni prueba de contexto largo.

| Prueba | Resultado reportado |
|---|---|
| Carga del motor nativo y servicio API autenticado | Correcta a contexto 8192 |
| Capitales, aritmética y suma en Python | Correcta en comprobaciones básicas |
| Calidad lingüística (tailandés/inglés) | Fallida: respuestas mezcladas o malformadas |
| Memoria tras carga sin MTP (snapshot global GPU) | ~10,8 GiB, incluyendo otros procesos |
| MTP con `--spec 2` | 59 drafts, 20 aceptados en una completación (sin aceleración demostrada) |

## Requisitos de hardware

- VRAM estimada: ~10,8 GiB observados tras la carga en un snapshot global de GPU (no es un pico medido ni una garantía universal); el fichero principal pesa 11,49 GB y el GGUF auxiliar 11,52 GB, por lo que el requisito de disco y RAM supera el tamaño del modelo.
- GPU probada: NVIDIA RTX 3060 de 12 GiB con 32 GiB de RAM de sistema, contexto 8192, KV en int8, solo texto.
- GPU recomendadas: no disponible en la información proporcionada; el autor solo documenta la RTX 3060.
- ¿Cabe en GPU de consumo? Sí, según la prueba del autor en RTX 3060 12 GiB, con el caveat de que algunos expertos se movieron a RAM del host durante el ensayo MTP.
- Despliegue: imagen Docker `ghcr.io/niko1221/strata:0.2.28-cuda13`, motor nativo `strata-q4-lite` 0.1.75.1, Docker Compose con bind a localhost y puerto 8080. Requiere runtime NVIDIA Docker funcional. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor señala que el ensayo MTP no es un benchmark controlado y no se estableció aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-Strata (este) | 35B totales / 3B activos | 8192 (probado) | Apache-2.0 | `.strata` + GGUF auxiliar | Hugging Face, 0 descargas |
| iapp/OpenThai2.2-Qwen4-35b-a3b | 35B totales / 3B activos | no disponible | no disponible | BF16 (safetensors presumiblemente) | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata | 35B totales / 3B activos | no disponible | no disponible | `.strata` + GGUF Q4 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | BF16 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única referencia cualitativa es la advertencia del autor de que la calidad no se ha confirmado equivalente al OpenThai original.

## Limitaciones y advertencias

- Calidad lingüística no aceptada: el autor reporta respuestas mezcladas en tailandés e inglés y un prompt sobre comida tailandesa respondido mayoritariamente en inglés.
- No es una reproducción fiel del pipeline QAT de Strata; la preservación de los ajustes de la plantilla es aproximada y no garantiza equivalencia con los pesos BF16 ajustados.
- No se realizó ninguna evaluación contra la referencia BF16 original, ni prueba de contexto largo, ni evaluación de fiabilidad en producción.
- Riesgo de alucinación no cuantificado; sin benchmarks no puede estimarse.
- El fichero `.strata` por sí solo es insuficiente: requiere obligatoriamente el GGUF `Qwen4-35B-A3B-PLE-Q4.gguf` de 11,52 GB del repositorio `strata-engine/Qwen4-35B-A3B-Strata` en la revisión `e41f3637`.
- Dependencia de un runtime propietario (Strata) y de una imagen Docker concreta; no hay soporte documentado para ecosistemas estándar como vLLM o llama.cpp.
- El snapshot de memoria de ~10,8 GiB incluye otros procesos y no constituye un pico medido ni una garantía de VRAM.
- El modo MTP está desactivado por defecto y su aceleración no está demostrada; en la prueba movió expertos a RAM del host.
- Licencia Apache-2.0 permite uso comercial, pero la falta de validación de calidad desaconseja su uso en producción sin evaluación propia.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FILM6912/OpenThai2.2-Qwen4-35b-a3b-Strata
- Modelo original OpenThai: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plantilla Compact y tokenizers: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- GGUF auxiliar requerido: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/main/Qwen4-35B-A3B-PLE-Q4.gguf
- Runtime Strata: https://github.com/Niko1221/Strata
