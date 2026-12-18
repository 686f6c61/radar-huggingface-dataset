# DepraAI/gemma4-e4b

## Resumen

DepraAI/gemma4-e4b es un repositorio espejo (mirror) del modelo Gemma 4 E4B en formato GGUF cuantizado a Q4_K_M, alojado por el usuario DepraAI con la finalidad de que la aplicación BekAI pueda descargarlo. No se trata de un modelo entrenado por DepraAI: la model card indica explícitamente que los archivos son una copia byte a byte del GGUF publicado por unsloth (unsloth/gemma-4-E4B-it-GGUF), con el mismo SHA256, sin modificación alguna.

El modelo original es Gemma 4 E4B en su variante instruct (it), un modelo de la familia Gemma 4 de Google con aproximadamente 7.518 millones de parámetros según los metadatos del Hub. El repositorio ocupa 5,0 GB y contiene un único archivo GGUF de 4.977.171.584 bytes (~4,64 GiB), cuantizado en Q4_K_M con matriz de importancia (imatrix, según los tags). La licencia declarada es Apache 2.0.

Su relevancia práctica es limitada: al ser un espejo sin cambios, su interés radica en servir como punto de descarga alternativo para herramientas que consumen GGUF (llama.cpp, Ollama, LM Studio, etc.), no en aportar ninguna mejora técnica sobre el original. Para documentación completa del modelo conviene consultar la model card de unsloth o de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Gemma 4; detalles no incluidos en la información proporcionada) |
| Parametros totales | 7.518.069.290 (~7,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF con imatrix); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `gemma-4-E4B-it-Q4_K_M.gguf`, 4.977.171.584 bytes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La model card del repositorio espejo no describe el modelo, solo documenta la procedencia del archivo con su origen (unsloth/gemma-4-E4B-it-GGUF, revisión `bfc15c3822`) y el hash SHA256 (`85a896a047553e842f25297ee5b031d64ff30147d9c4af17b1e4b394cd1fab87`).

El único dato técnico relevante del empaquetado es que se trata de una cuantización Q4_K_M con imatrix (matriz de importancia), una técnica que pondera los tensores según su impacto en la perplejidad para reducir la pérdida de calidad en cuantizaciones de 4 bits. El sufijo "it" del nombre indica que es la variante instruct, orientada a conversación. La etiqueta "conversational" del Hub confirma ese uso.

## Capacidades

- Generación de texto conversacional en modo instruct (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite servirlo mediante la infraestructura de Inference Endpoints de Hugging Face.
- Capacidades concretas de razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible (el campo de idiomas del Hub está vacío).
- No se documenta ninguna capacidad especial adicional en la model card.

## Casos de uso

- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de ~4,6 GiB, puede cargarse con llama.cpp u Ollama en equipos con 8 GB de VRAM o incluso en CPU con RAM suficiente, lo que permite inferencia offline sin depender de APIs.
- Integración en la aplicación BekAI: el propósito declarado del repositorio es servir como fuente de descarga para esa aplicación, que consume el archivo GGUF directamente.
- Chat conversacional en entornos con restricciones de red: al estar replicado en un repositorio independiente, actúa como espejo de respaldo si el repositorio original de unsloth no está accesible.
- Prototipado de asistentes en portátiles con GPU de gama media: la cuantización Q4_K_M con imatrix reduce el peso manteniendo una calidad razonable para tareas de generación de texto general, adecuada para pruebas de concepto.
- Servicio de inferencia ligero con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede desplegarse en Hugging Face Inference Endpoints para pruebas de integración.
- Verificación de integridad de artefactos: el repositorio publica el SHA256 del archivo, lo que permite a pipelines de CI/CD comprobar que la descarga coincide con el original antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para el archivo Q4_K_M de 4,64 GiB, más overhead de contexto KV (variable según longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100). En GPUs de 24 GB o más cabe con contexto amplio y margen sobrado.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también puede ejecutarse en CPU con 8-16 GB de RAM a velocidades reducidas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; también es compatible con endpoints de Hugging Face según los tags. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones (no disponible confirmación para este archivo concreto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepraAI/gemma4-e4b (este repo) | ~7,5 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Espejo de unsloth/gemma-4-E4B-it-GGUF |
| unsloth/gemma-4-E4B-it-GGUF | ~7,5 B | no disponible | GGUF (múltiples cuantizaciones) | Apache 2.0 | Repositorio original, con más variantes de cuantización |
| Gemma 4 E4B (modelo base de Google) | ~7,5 B | no disponible | safetensors y otros | Apache 2.0 | Repositorio oficial de Google (no verificado en la información disponible) |

La diferencia principal frente al repositorio de unsloth es que este espejo solo ofrece una cuantización (Q4_K_M) y no incluye documentación técnica ni otras variantes. Frente al modelo base de Google, ofrece un artefacto listo para inferencia local en 4 bits.

## Limitaciones y advertencias

- Es un espejo sin modificación: cualquier problema, sesgo o limitación del modelo original se hereda íntegramente.
- La model card no documenta sesgos, tasas de alucinación ni limitaciones de contexto o idioma; no hay información para evaluarlos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo original de Google, ya que la model card remite a la fuente original para el texto completo de la licencia.
- Al ser una cuantización de 4 bits, puede haber degradación de calidad frente a los pesos en precisión completa, especialmente en tareas de razonamiento matemático o código.
- La etiqueta "bekai" y "mirror" indica que el repositorio existe para un consumidor concreto (la aplicación BekAI); no hay garantía de mantenimiento ni de actualizaciones.
- El campo de idiomas está vacío en el Hub, por lo que no se puede confirmar el soporte multilingüe sin consultar la documentación del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/gemma4-e4b
- Repositorio original de la cuantización: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Archivo original concreto (revisión `bfc15c3822`): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF/blob/bfc15c382204943c3a8fff0c750b94ae2364d7a3/gemma-4-E4B-it-Q4_K_M.gguf
