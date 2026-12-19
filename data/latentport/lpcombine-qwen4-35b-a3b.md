# latentport/LPCombine-Qwen4-35B-A3B

## Resumen

LPCombine-Qwen4-35B-A3B es un artefacto de pesos publicado por latentport (Simon P. Villani) que complementa su runtime de inferencia LatentPort. No es un modelo de lenguaje entrenado desde cero, sino un componente de combinación de estados (state combination) para Qwen/Qwen4-35B-A3B: permite unir dos estados de texto capturados de forma independiente y reproducir los tokens del estado derecho sobre el estado izquierdo, reutilizando la KV-cache en lugar de recalcular el prefijo.

El artefacto contiene un readout en BF16 (aproximadamente 4,2 millones de parámetros según los metadatos del Hub) que se usa para recuperar tokens desde las claves y valores de la primera capa de atención completa en estados BF16 antiguos. El modelo base, Qwen4-35B-A3B, se descarga por separado y es un modelo MoE de 35B parámetros totales con 3B activos.

Su relevancia es práctica: aborda la gestión de contexto y la reutilización de KV-cache en inferencia de LLM, un problema habitual en agentes multi-turno, sesiones largas y pipelines donde reconstruir el contexto desde cero es costoso. El repositorio tiene un tamaño de 0,0 GB y 49 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer completo: artefacto de combinación de estados (readout BF16) sobre el modelo base Qwen/Qwen4-35B-A3B (MoE) |
| Parametros totales | 4.198.400 (pesos del artefacto LPCombine); el modelo base Qwen4-35B-A3B tiene 35B totales |
| Parametros activos | 3B (corresponden al modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, NF4 y GGUF (compatibilidad declarada en tags y en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` con el readout BF16); el modelo base se descarga aparte en BF16, NF4 o GGUF |

## Arquitectura y entrenamiento

LPCombine no entrena un LLM: implementa una operación de combinación de estados en orden izquierda-derecha. Dados dos estados capturados independientemente del mismo modelo, `combine(left, right, method="cache")` recupera los tokens del estado derecho y los reproduce sobre el estado izquierdo, de modo que el resultado equivale a haber hecho un append nativo del texto derecho sobre el izquierdo. La model card indica que ambos estados deben compartir la misma identidad de modelo.

La recuperación de tokens funciona por tres vías según el estado: canales de embedding de entrada guardados con cada estado nuevo, un readout entrenado sobre las claves y valores de la primera capa de atención completa para estados BF16 antiguos, y `method="tokens"`, que usa el historial de tokens retenido cuando está presente. El readout BF16 es el único peso entrenado que incluye el repositorio; la configuración de perfil registra su checksum, tamaño de entrenamiento y checkpoint base fijado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La evaluación publicada compara la combinación solo de caché frente al append nativo con el mismo backend y los mismos pesos, eliminando el texto y los metadatos de tokens del estado derecho y comparando logits tras el append y tras guardar, recargar y continuar un estado combinado.

## Capacidades

- Combinación de dos estados de texto capturados de forma independiente en orden izquierda-derecha.
- Reutilización de KV-cache y recuperación de tokens sin recalcular el prefijo.
- Tres backends: BF16 (`latentport[qwen4]`), NF4 (`latentport[qwen4-nf4]`) y GGUF (`latentport[qwen4-gguf]`).
- En NF4, el runtime CUDA empaqueta proyecciones densas elegibles y transmite proyecciones de expertos NF4 según se necesiten.
- En GGUF, el runtime por defecto usa un build de CPU fijado para Windows o Linux x64; el offload a GPU requiere la librería llama.cpp b12977 y `gpu_layers` mediante `lp.NativeOptions`.
- Sesiones persistentes sobre un estado combinado (`model.session(joined)`) con consultas encadenadas.
- Captura de estados en vivo mediante `model.live()` y `cache.snapshot()`.
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento propias del artefacto; dependen del modelo base Qwen4-35B-A3B.

## Casos de uso

- Agentes multi-turno con contexto reutilizable: capturar el estado de un prefijo estable (instrucciones de sistema, documentación de proyecto) una vez y combinarlo con el estado de cada turno de conversación, evitando reprocesar el prefijo en cada petición.
- Memoria de sesión entre procesos: guardar un snapshot del estado tras una fase de conversación y, en una ejecución posterior, combinarlo con un estado nuevo para continuar sin reenviar el historial completo.
- Pipelines RAG con contexto compartido: mantener el estado de los documentos recuperados y combinarlo con la consulta del usuario en lugar de reconstruir el prompt concatenado en cada llamada.
- Servidores de inferencia con muchas peticiones sobre un mismo contexto: la reutilización de KV-cache reduce el coste de prefill cuando el prefijo es común entre peticiones.
- Evaluación y depuración de inferencia: comparar la combinación solo de caché frente al append nativo con los mismos pesos y backend para validar equivalencia de logits, tal como describe la sección de evaluación de la model card.
- Despliegue en entornos con memoria limitada: usar el backend NF4 o GGUF para servir el modelo base Qwen4-35B-A3B con combinación de estados en GPUs de menor VRAM o en CPU x64.
- Aplicaciones de escritorio o locales en Windows y Linux x64: el backend GGUF con el build de CPU fijado permite ejecutar la combinación sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe una validación de equivalencia (comparación de logits entre combinación de caché y append nativo) en `runtime-validation.json` para BF16 y `quantized-runtime-validation.json` para NF4 y GGUF; no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base Qwen4-35B-A3B (35B parámetros totales, 3B activos) y del backend elegido.
- El artefacto LPCombine en sí es pequeño (4.198.400 parámetros en BF16, aproximadamente 8 MB), pero requiere cargar el checkpoint base de Qwen4-35B-A3B por separado.
- Backend BF16: requiere el checkpoint Qwen fijado en precisión completa; no se indica la VRAM concreta.
- Backend NF4: el runtime CUDA empaqueta proyecciones densas y transmite proyecciones de expertos NF4, lo que reduce el requisito de memoria frente a BF16.
- Backend GGUF: el runtime por defecto es un build de CPU para Windows o Linux x64; el offload a GPU requiere la librería llama.cpp b12977 y configurar `gpu_layers` mediante `lp.NativeOptions`.
- GPU recomendadas: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información de la búsqueda. Como referencia, el artefacto se apoya en el modelo base Qwen/Qwen4-35B-A3B (MoE de 35B totales y 3B activos, licencia Apache-2.0 según los metadatos del repositorio), pero no se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el checkpoint base Qwen/Qwen4-35B-A3B descargado por separado y el runtime `latentport` (versión >= 0.4.16).
- Ambos estados combinados deben compartir la misma identidad de modelo; combinar estados de checkpoints distintos no está soportado según la model card.
- La recuperación de tokens en estados BF16 antiguos depende de un readout entrenado sobre claves y valores de la primera capa de atención completa; su fidelidad fuera de las condiciones de entrenamiento no está cuantificada en la información disponible.
- El backend GGUF usa por defecto un build de CPU fijado para Windows o Linux x64; el offload a GPU exige una librería llama.cpp concreta (b12977) y configuración manual.
- La licencia Apache-2.0 cubre el readout y el runtime; las condiciones de uso del modelo base Qwen4-35B-A3B deben verificarse en su propio repositorio.
- No se declaran idiomas soportados ni longitud de contexto para el artefacto; estas propiedades dependen del modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; son atribuibles al modelo base.
- El repositorio tiene un tamaño de 0,0 GB y 49 descargas, lo que sugiere un artefacto pequeño y poco validado por la comunidad; conviene verificar los ficheros de validación antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint GGUF del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Web de LatentPort: https://latentport.com/#combine
- Repositorio fuente: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Perfil del autor: https://au.linkedin.com/in/simon-villani
