# harshav/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es un empaquetado no oficial del checkpoint BF16 de OrcaRouter (Qwen4-35B-A3B-abliterated) convertido al formato Basalt para ejecutarse en GPU NVIDIA Blackwell. El modelo subyacente es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, derivado del modelo base Qwen4 de Qwen. Incluye además el tokenizer, el proyector de visión (el pipeline es image-text-to-text) y el drafter RadixArk Qwen4-35B-A3B DFlash 2 para decodificación especulativa.

La relevancia de este empaquetado reside en la cuantización: las 40 capas de expertos enrutados usan MXFP8 redondeado directamente desde BF16, las proyecciones densas y los embeddings por capa usan Q8_0 y la cabeza de salida usa INT8. El resultado es un paquete de 61,9 GB distribuido en un único fichero `.basalt` con verificación SHA256, pensado para servirse con el motor Basalt y su caché de expertos que puede repartirse entre VRAM y RAM del sistema.

El modelo está publicado bajo licencia Apache 2.0, soporta inglés y chino, y su fine-tune "abliterated" de OrcaRouter modifica el comportamiento del modelo base. No se han publicado benchmarks de calidad ni de velocidad para este paquete concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 40 capas con expertos enrutados |
| Parámetros totales | 35B (según el nombre del modelo) |
| Parámetros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP8 (expertos enrutados, 40 capas), Q8_0 (proyecciones densas y embeddings por capa), INT8 (cabeza de salida) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); el checkpoint original está en BF16 |
| Pipeline | image-text-to-text (incluye proyector de visión) |
| Tamaño del repositorio | 61,9 GB |
| Motor / librería | Basalt (revisión `5bd63e6` para reproducción de la conversión) |
| Hardware objetivo | NVIDIA Blackwell |
| Drafter incluido | RadixArk Qwen4-35B-A3B DFlash 2 |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo MoE con 40 capas que contienen expertos enrutados. La conversión a Basalt cuantiza las 40 capas de expertos enrutados a MXFP8 redondeando directamente desde BF16, mantiene las proyecciones densas y los embeddings por capa en Q8_0 y la cabeza de salida en INT8. Se incluye el tokenizer y el proyector de visión del checkpoint original, lo que habilita el pipeline image-text-to-text.

El checkpoint de partida es el fine-tune "abliterated" de OrcaRouter sobre el modelo base Qwen4-35B-A3B. La model card indica que el upstream describe los cambios de comportamiento de este fine-tune, pero no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO. La innovación técnica destacable de este paquete es la decodificación especulativa mediante el drafter DFlash 2, invocada con `--drafter dflash2 --spec 8`, y la caché de expertos configurable (`--expert-cache auto`) que puede abarcar VRAM y RAM del sistema. No se ha publicado información sobre datos de entrenamiento, número de tokens ni metodología de alineación.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al proyector de visión incluido.
- Decodificación especulativa con el drafter DFlash 2 para reducir latencia.
- Ejecución con caché de expertos repartida entre VRAM y RAM del sistema.
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible; se asumen las del modelo base Qwen4-35B-A3B, pero no se verifican en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en Blackwell: servir el paquete con `bin/basalt serve ... --expert-cache auto` para tareas de imagen-texto en GPUs Blackwell, aprovechando que el proyector de visión viene incluido en el paquete.
- Despliegue con memoria limitada: configurar la caché de expertos para que parte de los expertos MoE resida en RAM del sistema, permitiendo ejecutar el modelo en configuraciones donde los 61,9 GB no caben íntegros en VRAM.
- Reducción de latencia en producción: activar la decodificación especulativa con `--drafter dflash2 --spec 8` para acelerar la generación en escenarios de atención al cliente o chat interactivo, donde la latencia por token es crítica.
- Evaluación de modelos "abliterated": usar este paquete como punto de partida para comparar el comportamiento del fine-tune de OrcaRouter frente al Qwen4 base en tareas de generación abierta, dado que el fine-tune modifica el comportamiento del modelo original.
- Procesamiento de documentos con imagen y texto en inglés o chino: aprovechar el pipeline image-text-to-text para extracción de información de capturas, formularios o documentos escaneados en esos dos idiomas.
- Integración en pipelines de inferencia propios: verificar la integridad del paquete con `sha256sum --check SHA256SUMS` y usar el formato `.basalt` como artefacto reproducible, ya que la conversión está documentada con el comando exacto y la revisión del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ningún benchmark de calidad ni de velocidad para este paquete. Tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 61,9 GB en disco; con cuantización MXFP8/Q8_0/INT8 los pesos ocupan aproximadamente esa cifra, más el espacio para contexto y KV cache. La model card advierte de que hay que dejar margen para contexto y KV cache además de los pesos.
- GPU recomendadas: NVIDIA Blackwell, ya que el paquete está construido específicamente para esa arquitectura (`--experts-mxfp8` y el motor Basalt orientado a Blackwell). No se documentan otras GPUs compatibles.
- Cabe en GPU consumer: no disponible en la información proporcionada; el tamaño de 61,9 GB y el requisito de Blackwell hacen improbable su ajuste en GPUs consumer convencionales sin usar la caché de expertos en RAM.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`), con soporte de `--expert-cache auto` y `--drafter dflash2 --spec 8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles; la model card no reclama benchmarks de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | `.basalt` (MXFP8/Q8_0/INT8) | Paquete para Basalt en Blackwell, con drafter DFlash 2 |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | No disponible | Apache 2.0 (según el paquete) | BF16 | Checkpoint base del que deriva este paquete |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | Licencia propia del drafter | No disponible | Drafter de decodificación especulativa incluido en el paquete |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una conversión no oficial de la comunidad; el autor no reclama benchmarks de calidad ni de velocidad para el paquete.
- El fine-tune "abliterated" de OrcaRouter modifica el comportamiento del modelo base; la model card remite al upstream para conocer esos cambios y recomienda evaluarlo para cada aplicación.
- Solo soporta inglés y chino; no se documentan otros idiomas.
- La longitud de contexto no está disponible, lo que dificulta planificar despliegues que dependan de ventanas largas.
- El formato `.basalt` y el motor Basalt son específicos; no hay constancia de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El paquete está orientado a NVIDIA Blackwell; no se documenta compatibilidad con otras arquitecturas de GPU.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 para el modelo; el drafter DFlash 2 tiene su propia licencia, enlazada en la model card, que debe revisarse antes de uso comercial.
- La caché de expertos puede requerir RAM del sistema además de VRAM; hay que dimensionar ambos recursos junto con el contexto y la KV cache.

## Enlaces

- Hugging Face: https://huggingface.co/harshav/Qwen4-35B-A3B-abliterated-Basalt
- Checkpoint base (OrcaRouter): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/tree/e21b34a6b62ace7287f2473efb86c395f5bc1823
- Drafter DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Licencia del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
