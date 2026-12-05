# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-abliterated-HGN

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-abliterated-HGN es una conversión al formato propietario Halogen `.hgn` del modelo ThinkingCap-Qwen3.8-Flash-Next de BottleCap AI, publicada por el usuario johnlockejrr. El modelo subyacente es un post-entrenamiento de Qwen3.8-Flash-Next orientado a reducir el número de tokens de razonamiento (thinking tokens) manteniendo la precisión, y esta versión concreta incorpora además una eliminación de rechazos (abliteration) mediante transferencia de dirección sobre el contrato de 149 escritores residuales.

La relevancia de esta ficha es limitada y muy específica: no se trata de un modelo utilizable en el ecosistema estándar. Los pesos están en formato `.hgn` y, según el propio autor, no cargan en Transformers, vLLM ni llama.cpp; solo funcionan en un contenedor halogen-flash-server o runtime Halogen equivalente. Esto lo convierte en un artefacto para experimentación dentro de ese runtime, no en una opción general de despliegue.

El repositorio ocupa 118,8 GB y contiene el tronco del modelo con MTP embebido, una tabla de n-gramas obligatoria y una torre de visión opcional. La licencia declarada es qwen-community-license-1.0. No se especifican parámetros totales, longitud de contexto ni idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) derivado de Qwen3.8-Flash-Next; MTP embebido |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Conversión bf16-to-hgn perfil v2, política `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1` (RTN NF4 con trellis firmado y RMS); sin calibración GPTQ |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | Halogen `.hgn` (model.hgn, n-gram .hgn, vision .hgn); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3.8-Flash-Next, sobre el que BottleCap AI aplicó un post-entrenamiento orientado a eficiencia de razonamiento. Según la model card, ThinkingCap reduce en torno a un 38,5 % los tokens de pensamiento con una precisión de aproximadamente 88,8 % frente al 89,8 % del modelo base. El pack incluye MTP (multi-token prediction) embebido en `model.hgn` y una tabla de n-gramas separada obligatoria para el runtime.

La modificación respecto al modelo original consiste en una abliteration por transferencia de dirección: se toma la dirección de rechazo auditada de Quat3rnion (vector de 2560 dimensiones obtenido comparando Qwen estándar con una versión sin censura) y se proyecta sobre los 149 escritores residuales de ThinkingCap (salidas de atención, downs de expertos, downs compartidos, escritores MTP, valor PLE y embeddings). Los módulos no escritores se copian sin cambios. Posteriormente se convierte el BF16 resultante a `.hgn` con la herramienta `bf16-to-hgn` 0.1.0 en CUDA (HGN_CUDA_ARCH=86), perfil v2 y sin calibración de calidad. El autor advierte que no es un run completo de heretic con Optuna, sino un implante de dirección validado para finetunes estilo Swift.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (menos tokens de thinking que el modelo base).
- Procesamiento de visión opcional mediante la torre `qwen38-flash-next-vision.hgn`, activable con `HALOGEN_VISION_TOWER=1`.
- Predicción multi-token (MTP) integrada para decodificación especulativa dentro del runtime Halogen.
- Soporte de tabla de n-gramas para aceleración de generación en el servidor halogen-flash.
- Comportamiento de rechazo alterado por la abliteration (eliminación empírica de rechazos, no verificada).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no confirmado en la información disponible para esta conversión.

## Casos de uso

- Experimentación con el runtime Halogen: montar los pesos en un contenedor halogen-flash-server para evaluar el rendimiento del formato `.hgn` frente a otras conversiones del mismo modelo base.
- Investigación sobre abliteration: comparar el comportamiento de rechazo de esta versión con el pack sin abliteration (`ThinkingCap-Qwen3.8-Flash-Next-HGN`) para medir el efecto real del implante de dirección.
- Evaluación de eficiencia de razonamiento: reproducir la reducción de tokens de pensamiento reportada por BottleCap AI en cargas de trabajo de razonamiento multi-paso dentro del runtime Halogen.
- Pruebas de decodificación especulativa: aprovechar el MTP embebido y la tabla de n-gramas para medir throughput en el servidor halogen-flash.
- Prototipado de pipelines multimodales: activar la torre de visión para tareas de descripción de imágenes o extracción de información visual, siempre dentro del runtime compatible.
- Benchmarking interno de cuantización: usar la política RTN NF4 sin calibrar como referencia frente al pack calibrado RCO del mismo autor para decidir qué variante desplegar.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del modelo base ThinkingCap, no los de esta conversión:

| Métrica | ThinkingCap (base) | Modelo base de referencia |
|---|---|---|
| Tokens de pensamiento | ~38,5 % menos | referencia |
| Precisión | ~88,8 % | ~89,8 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) para esta conversión abliterated en formato HGN. El autor indica explícitamente que la eliminación de rechazos es empírica y no verificada hasta que se vuelva a evaluar.

## Requisitos de hardware

- Tamaño en disco: aproximadamente 111 GiB de payload (62,11 GiB model.hgn + 47,68 GiB n-gram + 0,84 GiB vision); el repositorio completo ocupa 118,8 GB.
- VRAM estimada: no disponible de forma explícita; por el tamaño del tronco (62 GiB en formato HGN) se requiere previsiblemente un sistema multi-GPU o GPUs de gran memoria, pero no hay cifra oficial.
- GPU recomendadas: no disponible; la conversión se generó con CUDA arch 86 (Ampere), lo que sugiere compatibilidad con A100/A10 y posteriores, sin confirmación del autor.
- Consumer GPU: no cabe en GPUs de consumo habituales dado el tamaño del tronco y la tabla de n-gramas obligatoria.
- Despliegue: exclusivamente halogen-flash-server o runtime Halogen equivalente; no compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Abliteration | Calibración | Licencia | Runtime |
|---|---|---|---|---|---|
| Este modelo (abliterated HGN) | `.hgn` | Sí (transferencia de dirección) | No (RTN NF4) | qwen-community-license-1.0 | Halogen |
| ThinkingCap-Qwen3.8-Flash-Next-HGN | `.hgn` | No | No | qwen-community-license-1.0 | Halogen |
| ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN | `.hgn` | No | Sí (RCO) | qwen-community-license-1.0 | Halogen |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next | safetensors BF16 | No | N/A | qwen-community-license-1.0 | Transformers/vLLM |

Los tres packs HGN comparten tabla de n-gramas y torre de visión; solo `model.hgn` difiere entre ellos. No se dispone de comparación de rendimiento numérica entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no cargan en Transformers, vLLM, llama.cpp ni herramientas estándar; quedan restringidos al runtime Halogen, lo que limita su portabilidad y audiencia.
- La abliteration puede degradar capacidades y alterar el comportamiento de rechazo de forma no verificada; el autor recomienda re-evaluar antes de cualquier uso serio.
- No es un run completo de heretic sobre ThinkingCap, sino un implante de dirección transferida; el autor lo describe como inferior en calidad a una abliteration nativa sobre el modelo.
- La conversión no usa calibración GPTQ; la cuantización RTN NF4 puede introducir pérdida de precisión frente al pack calibrado RCO.
- La tabla de n-gramas (`qwen38-flash-next-ngram.hgn`) es obligatoria; sin ella el modelo no funciona en el runtime.
- Licencia qwen-community-license-1.0: conviene revisar sus términos para uso comercial, ya que puede imponer restricciones adicionales a las de una licencia permisiva.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base, sin evaluación específica.
- Idiomas soportados y longitud de contexto no declarados; no se puede garantizar cobertura multilingüe ni ventanas largas sin verificación empírica.
- Repositorio con muy poca tracción (298 descargas, 2 likes) y autor individual; no hay garantía de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-abliterated-HGN
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Pack sin abliteration: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-HGN
- Pack calibrado RCO: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN
- Runtime halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Blog de BottleCap AI sobre ThinkingCap: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Web de BottleCap AI: https://www.bottlecapai.com/
- Dirección de abliteration de Quat3rnion: https://huggingface.co/Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2-abliterated/tree/main/abliteration
- Modelo sin censura de referencia: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
