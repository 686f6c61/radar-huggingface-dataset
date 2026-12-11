# D1MOOON/Qwen4-35B-A3B-UD-Q5_K_XL-Basalt-Ada

## Resumen

Qwen4-35B-A3B UD-Q5_K_XL (Basalt-Ada) es una conversión del modelo Qwen4-35B-A3B de Unsloth (cuantización dinámica UD-Q5_K_XL) a un formato propietario denominado `.basalt` (pack v2), empaquetada por el usuario D1MOOON para el runtime Basalt-Ada. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (35B parámetros totales, 3B activos), pensado para ejecutarse en GPUs NVIDIA de la serie RTX 40 (arquitectura `sm_89`) mediante un motor de inferencia específico que incorpora un drafter de decodificación especulativa DFlash2 y un proyector de visión en BF16.

El interés de esta ficha es acotado: no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que empaqueta pesos ya existentes (Qwen4-35B-A3B en cuantización UD-Q5_K_XL) junto con el módulo de visión `mmproj-BF16.gguf` y el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`. Su relevancia radica en que permite servir un modelo MoE multimodal de 35B con contexto declarado de hasta 262.144 tokens en una GPU de consumo de 16 GB, a costa de depender de un runtime no estándar.

La licencia declarada es Apache 2.0 y el modelo se distribuye en un único fichero de 42,06 GiB dividido en 15 secciones. No es compatible con llama.cpp ni con runtimes GGUF estándar, lo que limita su portabilidad y lo convierte en una opción solo viable dentro del ecosistema Basalt-Ada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (valor de `--max-context` en el ejemplo de arranque) |
| Tipos de cuantizacion | UD-Q5_K_XL (cuantización dinámica de Unsloth); KV cache en int8; proyector de visión en BF16 |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack v2, 15 secciones, 42,06 GiB); no compatible con GGUF estándar ni llama.cpp |
| Runtime | Basalt-Ada v0.7.2-ada.4 (probado en RTX 4070 Ti Super 16 GB, CUDA 13) |
| Drafter | RadixArk/Qwen4-35B-A3B-Dflash2 (decodificación especulativa, `--spec 8`) |
| Proyector de visión | mmproj-BF16.gguf |
| SHA256 | 315083F975957AF830F0BECF9472CCEF42D29A8C20C5E88C1EA9A1D9AAAFED77 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la convención de nombres del modelo base. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información corresponde al modelo original de Qwen y no se reproduce en esta conversión.

La contribución específica de este artefacto es de despliegue, no de entrenamiento. Sobre los pesos cuantizados en UD-Q5_K_XL se añaden dos componentes: un proyector de visión en BF16 (`mmproj-BF16.gguf`) que habilita la entrada de imágenes, y un drafter DFlash2 de RadixArk que actúa como modelo de decodificación especulativa. El runtime Basalt-Ada expone además opciones de gestión de memoria relevantes para el rendimiento, como `--kv int8` para comprimir la caché KV, `--resident-experts` para mantener expertos en memoria y `--spec 8` para configurar la profundidad de la decodificación especulativa. El empaquetado se realiza en un contenedor `.basalt` de 15 secciones, un formato cerrado que no sigue la especificación GGUF.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), gracias al proyector de visión BF16 incluido.
- Capacidades multilingües declaradas de forma genérica, sin listado de idiomas en la model card.
- Decodificación especulativa mediante el drafter DFlash2, orientada a reducir la latencia de generación.
- Contexto largo: el ejemplo de arranque configura 262.144 tokens de ventana máxima.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modos de razonamiento explícito para esta conversión concreta.

## Casos de uso

- Análisis de documentos con imágenes en local: el modelo puede procesar capturas, diagramas o páginas escaneadas junto con texto de consulta, aprovechando el proyector de visión y el contexto de 262.144 tokens para ingerir documentos completos en una sola pasada.
- Asistencia sobre código y documentación técnica en estaciones de trabajo con RTX 40: la cuantización Q5 permite mantener el modelo en 16 GB de VRAM, lo que facilita su uso como asistente local sin depender de servicios en la nube.
- Procesamiento por lotes de imágenes con descripción textual: catalogación de imágenes, generación de alt-text o extracción de información estructurada a partir de material visual, con throughput mejorado por la decodificación especulativa del drafter DFlash2.
- Investigación sobre decodificación especulativa: el paquete incluye un drafter DFlash2 integrado y parámetros configurables (`--spec`), lo que lo convierte en un banco de pruebas para medir aceleraciones de inferencia en GPUs de consumo.
- Evaluación de runtimes alternativos: útil para comparar el rendimiento de Basalt-Ada frente a llama.cpp u otros motores con el mismo modelo base, siempre que se disponga de una conversión GGUF equivalente.
- Despliegue de un MoE multimodal en hardware de gama consumer: escenarios donde el presupuesto de VRAM es de 16 GB y se necesita un modelo de 35B totales con visión, aceptando la dependencia del runtime propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el paquete fue probado en una RTX 4070 Ti Super de 16 GB con CUDA 13 y Basalt-Ada v0.7.2-ada.4, sin aportar cifras de latencia, throughput ni puntuaciones en MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 42,06 GiB, por lo que excede ampliamente los 16 GB de una RTX 4070 Ti Super; el runtime Basalt-Ada debe estar aplicando descarga dinámica de expertos o paginación de pesos para caber en esa GPU, aunque la model card no detalla el mecanismo exacto.
- GPU validadas: NVIDIA RTX 4070 Ti Super 16 GB (arquitectura `sm_89`). El runtime está orientado a la serie RTX 40; no se documenta soporte para A100, H100 ni otras arquitecturas.
- GPU de consumo: sí, según la prueba declarada, en RTX 40 de 16 GB; se desconoce el comportamiento en tarjetas con menos VRAM.
- Opciones de despliegue: exclusivamente Basalt-Ada (`basalt.exe serve`). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. El uso de `--spec 8` y `--resident-experts` sugiere que el rendimiento depende fuertemente de la configuración y de la VRAM disponible.
- Caché KV: se recomienda `--kv int8` para reducir el consumo de memoria con contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-Q5_K_XL (Basalt-Ada) | 35B totales / 3B activos | 262.144 tokens (configurable) | `.basalt` | Basalt-Ada | Apache 2.0 |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF | llama.cpp y compatibles | Apache 2.0 (heredada) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos (drafter) | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el GGUF original de Unsloth, del que este paquete deriva: misma base de pesos y licencia, pero distinto formato y runtime. El GGUF ofrece portabilidad a llama.cpp y ecosistema asociado; el `.basalt` ofrece integración con visión y decodificación especulativa dentro de Basalt-Ada, a cambio de quedar atado a un único motor.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona con llama.cpp ni con runtimes GGUF estándar; requiere Basalt-Ada y, según la model card, GPUs NVIDIA `sm_89` (serie RTX 40).
- Formato propietario: el contenedor `.basalt` (pack v2) no es un estándar abierto, lo que dificulta la auditoría de los pesos y la migración a otros motores.
- Trazabilidad: se trata de una conversión de terceros (usuario D1MOOON) con cero descargas y un like en el momento de la consulta; no hay evidencia de validación independiente más allá de la prueba declarada por el autor.
- Riesgo de alucinación: inherente al modelo base; no se documentan evaluaciones específicas de fidelidad para esta conversión.
- Sesgos: no se aporta información sobre sesgos conocidos del modelo base ni sobre mitigaciones aplicadas.
- Idiomas: la etiqueta `multilingual` no va acompañada de un listado de idiomas ni de evaluaciones por lengua; el rendimiento en castellano no está verificado.
- Contexto: los 262.144 tokens corresponden al valor pasado en el ejemplo de arranque, no a una especificación validada del modelo; el rendimiento real con contextos muy largos y KV en int8 no está medido.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del drafter DFlash2, cuyas licencias no se detallan en esta model card.
- Producción: la dependencia de un runtime propietario y la ausencia de benchmarks públicos desaconsejan su uso en entornos productivos sin una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/D1MOOON/Qwen4-35B-A3B-UD-Q5_K_XL-Basalt-Ada
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del runtime Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
