# HYU-NLP-EVAL/20261017_rar-medicine_static_qwen3-4b_norm3200_impl-verl_s42_step-095

## Resumen

Este repositorio contiene un checkpoint de ajuste fino del modelo Qwen3-4B-Instruct-2507, publicado por HYU-NLP-EVAL el 28 de diciembre de 2026. Se trata de un artefacto de experimentación denominado "261017 Medicine static pilot, step 95" (semilla 42), entrenado con el framework veRL/FSDP y orientado a dominio médico según indica el nombre del run. El modelo conserva el pipeline de generación de texto y el formato conversacional del modelo base.

El modelo cuenta con 4.022.468.096 parámetros (aproximadamente 4.000 millones) exportados en BF16 con safetensors, e incluye en la subcarpeta `original_checkpoint/` los ficheros nativos de veRL/FSDP junto con sus metadatos. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es principalmente como artefacto reproducible de investigación: permite auditar el estado exacto de un paso de entrenamiento intermedio (step 95) de un piloto médico, con hashes SHA256 verificados. No es un modelo listo para producción ni cuenta con descargas o validación comunitaria en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, según tags del Hub) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (el export publicado está en BF16) |
| Idiomas soportados | no disponibles en los metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (export BF16 de Transformers); checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. Sobre esta base se ha realizado un ajuste fino mediante veRL con paralelismo de datos totalmente particionado (FSDP), en el marco del run `261017_medicine_static_pilot_seed42` con semilla 42. El checkpoint publicado corresponde al paso 95 de entrenamiento, lo que indica un estado intermedio del proceso y no necesariamente el punto final del piloto.

La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del uso del framework veRL/FSDP. La liberación incluye los ficheros nativos del checkpoint junto a los metadatos, lo que permite retomar el entrenamiento o auditar el estado exacto tras verificar tamaños y hashes SHA256 de todos los ficheros remotos.

## Capacidades

- Generación de texto en formato conversacional, heredada del pipeline de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones, según las capacidades del modelo base (los tags incluyen `conversational` y `text-generation`).
- Compatibilidad con endpoints y con text-generation-inference, según los tags del repositorio.
- Uso potencial en tareas de dominio médico, dado el nombre del piloto, aunque no hay evaluación publicada que lo confirme.
- Soporte de tool calling o function calling: no disponible en la información proporcionada para este checkpoint.
- Capacidades multilingües: no disponibles en los metadatos.
- Modo de razonamiento extendido: no confirmado en la información de este checkpoint (el modelo base Qwen3 emplea etiquetas think, pero no se verifica en este ajuste).

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint intermedio (step 95) con semilla fija y checkpoint nativo veRL/FSDP permite retomar el entrenamiento o comparar la evolución del modelo en distintos pasos del piloto.
- Auditoría de entrenamiento: la verificación de hashes SHA256 y tamaños de ficheros permite validar la integridad del artefacto antes de usar los pesos en pipelines internos.
- Evaluación interna de dominio médico: serve como punto de partida para medir calidad en preguntas clínicas o tareas de extracción de información médica, comparando con el modelo base Instruct-2507.
- Investigación sobre ajuste fino con veRL/FSDP: sirve como ejemplo práctico de exportación de checkpoints nativos al formato Transformers BF16 utilizando el sistema de metadatos del pipeline.
- Experimentos de prompting y comparativas de checkpoints: al disponer de varios pasos del mismo run, se pueden estudiar fenómenos de degradación o mejora durante el ajuste.
- Base para minería de datos sintética médica en entornos controlados: si el piloto tiene como objetivo generar datos de entrenamiento clínico, este checkpoint puede usarse para muestrar y revisar calidad antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos (4.022 millones de parámetros × 2 bytes) más overhead de activaciones y caché KV, típicamente 10-14 GB en función de la longitud de contexto.
- En cuantización de 8 bits: alrededor de 4-5 GB de pesos, apto para GPUs de 8-12 GB.
- En cuantización de 4 bits (si se generase GGUF o AWQ): alrededor de 2,5-3 GB de pesos, apto para GPUs de consumo de 6-8 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para servir en BF16 con contexto amplio y mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en BF16 con contexto moderado; en tarjetas de 8 GB solo con cuantización.
- Opciones de despliegue: Transformers con TGI (tags habilitados), vLLM, llama.cpp/Ollama si se convierte a GGUF. El checkpoint nativo veRL/FSDP requiere el entorno de entrenamiento original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado del artefacto |
|---|---|---|---|---|
| HYU-NLP-EVAL ...qwen3-4b..._step-095 | 4.022.468.096 | no disponible | Apache 2.0 | Checkpoint intermedio (paso 95), sin descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | aproximadamente 4B | no disponible en esta ficha | Apache 2.0 | Modelo publicado y validado por Qwen |
| Otros ajustes finos de Qwen3-4B | aproximadamente 4B | variable | Apache 2.0 en su mayoría | Depende de cada comunidad |

El modelo comparte tamaño, arquitectura y licencia con su base, por lo que la diferencia principal reside en el ajuste fino sanitario y en su carácter de checkpoint intermedio de un piloto de investigación.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 95 de un run de investigación, no a un modelo final validado; el rendimiento puede ser inferior al del modelo base.
- Sin evaluación ni descargas: el repositorio muestra 0 descargas y 0 likes; no hay benchmarks ni validación de terceros.
- Dominio médico sin validación clínica publicada: no debe usarse en aplicaciones sanitarias reales sin evaluación rigurosa y supervisión humana.
- Riesgo de alucinación: al ser un ajuste sobre un LLM de 4B, puede inventar información, especialmente en cuestiones médicas especializadas.
- Idiomas no declarados: los metadatos no especifican idiomas soportados; el modelo base está orientado principalmente al inglés y al chino.
- Tamaño del repositorio: 25,7 GB, lo que incluye checkpoints nativos duplicados; la descarga es costosa.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la atribución y no se ofrece ninguna garantía.
- Compatibilidad de despliegue: el formato nativo veRL/FSDP requiere herramientas de entrenamiento; para inferencia hay que usar la exportación BF16 de la raíz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HYU-NLP-EVAL/20261017_rar-medicine_static_qwen3-4b_norm3200_impl-verl_s42_step-095
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (referencia en el nombre del run): https://github.com/volcengine/verl
- No se encontraron otros enlaces (papers, blogs, demos) en la búsqueda web.
