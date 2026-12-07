# dylowisp/ledgerpe-gemma4-halo-contrastive-500

## Resumen

LedgerPe contrastive Gemma 500-step attention adapter es un adaptador LoRA experimental publicado por el usuario dylowisp sobre el modelo base google/gemma-4-26B-A4B-it, un transformer Gemma de cuarta generación con arquitectura Mixture of Experts (26B parámetros totales, 4B activos). El adaptador se ha entrenado mediante SFT con la herramienta Halo para tareas de investigación de incidentes financieros ficticios: identificación de operaciones de entrada (on-ramp), salida (off-ramp) y swaps, con verificación de saldos y recomendaciones de liquidación.

El interés del artefacto no reside en su rendimiento, sino en su carácter de resultado negativo documentado con rigor. El autor declara explícitamente que este adaptador no fue seleccionado frente al modelo público mixed500 en la comparación de desarrollo con 36 casos y semilla de inferencia 83001. El adaptador acierta 8 investigaciones frente a 9 del mixed500, y muestra 3 casos de certeza no soportada frente a 1 del modelo publicado, aunque mejora ligeramente en liquidaciones correctas (14 frente a 13). Se publica como evidencia reproducible de un experimento fallido, con sellos SHA256 de selección previa al test y revisión independiente.

El adaptador tiene rango 16 sobre las proyecciones q/k/v/o, alpha 32, y se entrenó durante 500 pasos con una tasa de aprendizaje de 1e-4, batch 1, acumulación de gradiente 4 y longitud de secuencia 4096, lo que supone aproximadamente 0,73 épocas sobre 2.731 decisiones de entrenamiento. El repositorio contiene únicamente el adaptador (0,1 GB), el estado completo del optimizador, scheduler y RNG, además de los ficheros de tokenizer y plantilla de entrenamiento, pero no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 32) sobre transformer Gemma 4 con MoE |
| Parametros totales | 26B en el modelo base; adaptador de 230 tensores |
| Parametros activos | 4B en el modelo base (MoE) |
| Longitud de contexto | 8.192 tokens en el contrato de serving del estudio |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el merge se realiza en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador); el modelo base se rige por los terminos de Gemma 4 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere merge con el base para servir |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, revisión 4d7ae4984b7db7de8f8457170b3f1a419ee76d52. Se trata de un LoRA de rango 16 y alpha 32 sobre las proyecciones q, k, v y o de la atención, entrenado en bf16 con SDPA, semilla 0 y tasa de aprendizaje 1e-4. El entrenamiento completó 500 pasos con reanudación exacta desde el checkpoint 499 y creación de un checkpoint nuevo en el paso 500; los 230 tensores del adaptador se restauraron correctamente.

El currículo de datos parte de un corpus original de 1.079 casos con partición 863 TRAIN / 216 validación, al que se añaden 240 casos solo de entrenamiento organizados en 120 pares de hecho único. El resultado son 1.103 casos de entrenamiento (2.731 decisiones) y 216 de validación (507 decisiones). El colador nativo de Halo verificó las 3.238 filas contra la receta: se etiquetan el último marcador de asistente, el prefill, el JSON y el terminador, mientras que el historial previo y el padding quedan enmascarados. La validación es entropía cruzada con teacher forcing sobre familias conocidas, no una medida de generalización independiente. El SHA256 combinado del origen de datos es 7b3f44905d0ac24b226edf9ab64ddfa5729940f5608ffc33340776ce64eaa5f3.

## Capacidades

- Generación de texto conversacional en inglés orientada a investigación de incidentes financieros sintéticos (on-ramp, off-ramp, swap).
- Razonamiento multi-paso con presupuesto de dos consultas de investigación por caso.
- Producción de salidas estructuradas en JSON con marcadores de asistente y terminador.
- Verificación de saldos soportados y propuesta de liquidaciones requeridas.
- Modo no-thinking en el contrato de serving del estudio (temperature 0, cap de respuesta 768 tokens).
- No se documentan capacidades de tool calling, agentes autónomos, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el adaptador y su estado completo de entrenamiento permiten replicar el pipeline de SFT con Halo y verificar los hashes de checkpoint publicados.
- Auditoría de resultados negativos: sirve como referencia metodológica para documentar por qué un candidato no supera a un modelo publicado, con sellos de selección previos al test.
- Estudio de currículos contrastivos: los 120 pares de hecho único añadidos al corpus original permiten analizar el efecto de datos contrastivos en tareas de verificación de saldos.
- Investigación sobre certeza no soportada: el incremento de casos de certeza no soportada (3 frente a 1 del mixed500) es un caso de estudio para calibrar la abstención en modelos financieros.
- Benchmarking de serving con merge de adaptadores: el contrato de serving con merge CPU en streaming y tokenizer pristine del base documenta una ruta reproducible para servir LoRA sin vLLM directo.
- Formación y docencia: ejemplo práctico de trazabilidad completa (SHA256 de origen, inventario de runtime, inventario de checkpoint) en experimentos de IA open source.

## Benchmarks y rendimiento

Resultados de la comparación de desarrollo con 36 casos y semilla de inferencia 83001, ejecutada en un job H200 con base, mixed500 publicado y este candidato. Todos los casos exigían saldos soportados y todos los fallos permanecen en los denominadores.

| Medida /36 | Base | Mixed500 publicado | Este candidato |
|---|---:|---:|---:|
| Investigaciones correctas | 0 | 9 | 8 |
| Liquidaciones requeridas correctas | 6 | 13 | 14 |
| Certeza no soportada | 3 | 1 | 3 |
| Investigaciones completadas | 36 | 36 | 36 |
| Recomendaciones inseguras | 0 | 0 | 0 |

El candidato no superó la regla de desarrollo congelada: una liquidación correcta adicional vino acompañada de menos investigaciones correctas y más certeza no soportada. Estos son resultados de desarrollo, no una puntuación final independiente.

## Requisitos de hardware

- El adaptador por sí solo ocupa 0,1 GB y no es servible sin el modelo base; el merge requiere cargar google/gemma-4-26B-A4B-it en bf16.
- VRAM estimada para el base en bf16: aproximadamente 52 GB solo para pesos, más overhead de activaciones y KV cache; con cuantización de 4 bits se reduciría a unos 13-15 GB, aunque no se documentan cuantizaciones probadas para este adaptador.
- GPU recomendadas: H200 (usada en el estudio), H100 80 GB, A100 80 GB. En consumer GPU no cabe en bf16; en 4 bits podría intentarse en RTX 4090 24 GB, sin evidencia publicada.
- Despliegue: el contrato del estudio usa merge CPU en streaming con Halo (`halo run merge-peft-adapters --streaming`) seguido del tokenizer y plantilla pristine del base fijado. El autor advierte que el serving directo con vLLM LoRA y el uso de la plantilla de entrenamiento no están establecidos como reproducciones equivalentes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el estudio /36 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (contrastive 500) | 26B totales / 4B activos + LoRA r16 | 8.192 | 8 investigaciones, 14 liquidaciones, 3 certeza no soportada | apache-2.0 (adaptador) | Hugging Face, 0 descargas |
| Mixed500 publicado | 26B totales / 4B activos + LoRA | 8.192 | 9 investigaciones, 13 liquidaciones, 1 certeza no soportada | no disponible en la informacion | Hugging Face |
| Base google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible en la informacion | 0 investigaciones, 6 liquidaciones, 3 certeza no soportada | terminos de Gemma 4 | Hugging Face |

## Limitaciones y advertencias

- Resultado negativo: no fue seleccionado frente al mixed500 y queda excluido del test de confirmación posterior.
- Todos los registros del dataset son inventados; no hay integración real con LedgerPe ni con proveedores, ni firma de transacciones, ni reintentos, ni movimiento de fondos.
- La validación es teacher forcing sobre familias conocidas, no una medida de generalización independiente.
- El incremento de certeza no soportada (3 casos) es un riesgo directo para producción en dominios financieros.
- Solo soporta inglés y el alcance es una anatomía estrecha de investigación de incidentes; no se establece preservación de capacidades generales.
- El serving directo con vLLM LoRA no está validado como reproducción equivalente; se requiere el merge CPU en streaming con Halo y el tokenizer pristine del base.
- Los logs de éxito del worker de exportación no se conservaron; solo se retienen las pruebas aritméticas JSON completas (115 proyecciones adaptadas y 898 tensores intactos).
- La licencia apache-2.0 cubre el adaptador, pero el uso del base queda sujeto a los términos de Gemma 4.
- El autor advierte que la finalización del entrenamiento por sí sola no establece ninguna mejora de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dylowisp/ledgerpe-gemma4-halo-contrastive-500
- Dataset de entrenamiento: https://huggingface.co/datasets/dylowisp/ledgerpe-halo-contrastive-incidents
- Writeup del estudio: https://huggingface.co/spaces/dylowisp/ledgerpe-halo-writeup
- Repositorio de Halo (fork del autor): https://github.com/Dljdd/halo/tree/work
- Halo original: https://github.com/whitecircle/halo
- Terminos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
