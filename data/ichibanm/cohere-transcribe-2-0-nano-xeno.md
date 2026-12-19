# ichibanm/cohere-transcribe-2.0-nano-XENO

## Resumen

cohere-transcribe-2.0-nano-XENO es una redistribución de los pesos del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario ichibanm. No se trata de un modelo nuevo ni de un ajuste fino: es el mismo checkpoint base empaquetado con un códec de compresión sin pérdida llamado XENO, que reduce el tamaño de los tensores BF16 a aproximadamente el 66,44 % del original manteniendo una correspondencia bit a bit verificada mediante SHA-256 por tensor.

El interés de esta ficha radica en que ilustra una alternativa a la cuantización tradicional: en lugar de degradar la precisión numérica de los pesos (FP8, INT8, INT4), XENO comprime los bytes de los tensores BF16 de forma reversible. El resultado ocupa 578,0 MB frente a los 869,9 MB del `model.safetensors` original, con 0 discrepancias sobre 939 tensores verificados.

El modelo hereda la arquitectura, el pipeline (`automatic-speech-recognition`) y la licencia Apache-2.0 del checkpoint de CohereLabs. La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de audio soportada, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se hereda de CohereLabs/cohere-transcribe-2.0-nano; tipo `cohere_asr_v2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica: compresion sin perdida XENO sobre pesos BF16 (no es cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | contenedor XNT1 (`.safetensors.xnt`) con tensores BF16 comprimidos y 24 tensores int64 en bruto; `fp8_scales.safetensors` sin comprimir |
| Tamano del repo | 0,6 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |
| Descargas / likes | 22 / 0 |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (número de capas, dimensión de las representaciones, mecanismo de atención o codificador de audio). El tag `cohere_asr_v2` indica que pertenece a la familia de modelos ASR v2 de CohereLabs, pero no se aportan detalles técnicos adicionales. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo etapas de ajuste con RLHF o DPO.

La innovación destacable de esta publicación es el formato de contenedor XNT1, definido como `b"XNT1" | u32 header_len (LE) | JSON header | concatenated blobs`. Cada entrada del cabecera JSON incluye el nombre del tensor, su `dtype`, su `shape`, el método (`bf16` para tensores comprimidos con XENO, `raw` para los almacenados tal cual), las longitudes, el desplazamiento en bytes y el SHA-256 de los bytes originales del tensor. La verificación al desempaquetar comprueba ese hash, de modo que la reconstrucción es bit-idéntica. Los 24 tensores int64 se guardan en bruto dentro del contenedor y el archivo `fp8_scales.safetensors` se distribuye sin comprimir porque la cabecera del contenedor pesaría más que la ganancia sobre un archivo de 20 KB.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) como tarea principal del pipeline.
- Compresión sin pérdida de los pesos BF16 con verificación de integridad por tensor mediante SHA-256.
- Reconstrucción del checkpoint original: tras desempaquetar los tensores y guardarlos con `safetensors.torch.save_file`, el modelo se carga con `transformers` como cualquier checkpoint estándar.
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo, tool calling, agentes ni modo de razonamiento.
- El soporte multilingüe no está confirmado en la información disponible.

## Casos de uso

- Distribución de checkpoints ASR con menor huella de almacenamiento: el contenedor XNT1 reduce el `model.safetensors` de 869,9 MB a 578,0 MB (66,44 %), lo que facilita alojar y transferir el modelo en registros con cuotas de tamaño o ancho de banda limitado.
- Pipelines de transcripción en producción que exigen fidelidad numérica: al ser una compresión reversible, el modelo desempaquetado produce exactamente los mismos pesos BF16 que el checkpoint original, algo relevante cuando se necesita reproducibilidad estricta de resultados.
- Integración en flujos de CI/CD con verificación de integridad: el hash SHA-256 por tensor permite comprobar que el artefacto desempaquetado coincide con el original antes de desplegarlo.
- Archivado a largo plazo de modelos ASR: almacenar la versión comprimida y reconstruir el checkpoint bajo demanda con el loader de XENO.
- Evaluación comparativa de códecs de compresión de pesos: sirve como caso de referencia para medir relaciones de compresión sin pérdida frente a esquemas de cuantización con pérdida.
- Despliegue en entornos con almacenamiento restringido (contenedores, dispositivos edge) donde el ahorro de unos 292 MB en disco o en la imagen del contenedor es significativo, siempre que se acepte el paso adicional de desempaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de compresión: `model.safetensors` pasa de 869,9 MB a 578,0 MB (66,44 %) y la verificación de integridad arroja 0 discrepancias sobre 939 tensores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del checkpoint comprimido es de 578,0 MB en BF16 empaquetado; el modelo debe desempaquetarse a pesos BF16 completos antes de cargarse, por lo que el requisito de memoria en ejecución corresponde al checkpoint original (no documentado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifican requisitos mínimos.
- Opciones de despliegue: carga mediante `transformers` tras reconstruir el `.safetensors` con el loader `xnt.py` del repositorio github.com/bahira/xeno. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| ichibanm/cohere-transcribe-2.0-nano-XENO | no disponible | no disponible | XNT1 (BF16 comprimido sin perdida) | apache-2.0 | 578,0 MB comprimidos; requiere loader XENO |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | safetensors (BF16) | apache-2.0 | Checkpoint original; 869,9 MB |
| Otros modelos ASR de tamano nano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La única comparación directa disponible es frente al checkpoint base del que deriva: misma arquitectura y mismos pesos tras desempaquetar, con una reducción de tamaño del 33,56 % y un paso extra de reconstrucción.

## Limitaciones y advertencias

- No es un modelo nuevo ni un ajuste fino: cualquier limitación del checkpoint CohereLabs/cohere-transcribe-2.0-nano se hereda íntegramente.
- No es una cuantización: no reduce la precisión numérica, pero tampoco reduce el requisito de memoria en ejecución, ya que los pesos deben reconstruirse a BF16 antes de la inferencia.
- Requiere una dependencia externa no estándar (el loader `xnt.py` de github.com/bahira/xeno) para desempaquetar el contenedor XNT1; no se carga directamente con `transformers` sin ese paso previo.
- El modelo tiene un historial muy reducido (22 descargas, 0 likes) y no cuenta con validación comunitaria ni benchmarks publicados en esta ficha.
- La model card no documenta idiomas soportados, sesgos, tasas de alucinación ni limitaciones de contexto o de duración de audio.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del códec XENO y del repositorio del loader, que se distribuye con su propio proyecto y enlace de apoyo.
- El archivo `fp8_scales.safetensors` se distribuye sin comprimir; si un pipeline espera únicamente safetensors estándar, deberá gestionar la reconstrucción del checkpoint completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichibanm/cohere-transcribe-2.0-nano-XENO
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio del códec XENO y loader `xnt.py`: https://github.com/bahira/xeno
- Apoyo al autor del códec: https://ko-fi.com/bahira
