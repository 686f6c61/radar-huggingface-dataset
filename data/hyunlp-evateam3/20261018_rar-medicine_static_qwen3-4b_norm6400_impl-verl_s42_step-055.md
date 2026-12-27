# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-055

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (step 55) del modelo Qwen3-4B-Instruct-2507 publicado por el usuario hyunlp-evateam3. Se trata de un experimento piloto de ajuste fino orientado al dominio de la medicina (denominado "medicine_static_pilot"), entrenado con el framework veRL/FSDP y semilla 42. El modelo hereda la arquitectura Qwen3 y el pipeline de generación de texto del modelo base.

El checkpoint se distribuye en dos formatos: una exportación BF16 en formato Transformers en la raíz del repositorio (safetensors) y el checkpoint nativo de veRL/FSDP conservado en la carpeta `original_checkpoint/`. La verificación de integridad se realizó comprobando tamaños y hashes SHA256 remotos antes de eliminar el checkpoint local.

Su relevancia es limitada: se trata de un artefacto de investigación experimental con 0 descargas y 0 likes en el momento de la ficha, sin model card detallada ni resultados de evaluación publicados. Resulta útil únicamente como referencia de reproducción de un pipeline de ajuste fino con veRL sobre Qwen3-4B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 (~4,02 mil millones) |
| Parámetros activos | no disponible (no confirmado como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; el repo incluye exportación BF16 y checkpoint nativo veRL/FSDP |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers, BF16); checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen3-4B-Instruct-2507, un transformer de unos 4.022 millones de parámetros. La model card disponible no describe detalles adicionales de la arquitectura (número de capas, cabezas de atención, tipo de atención ni uso de decodificación especulativa).

El entrenamiento se realizó mediante ajuste fino con el framework veRL (FSDP) bajo el identificador de ejecución `261018_medicine_static_pilot_seed42`, con semilla 42, alcanzando el paso 55. La model card no indica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. El sufijo "medicine" sugiere un ajuste orientado a contenido médico, pero no se documenta el corpus utilizado. El proceso de publicación verificó tamaños y hashes SHA256 de los ficheros remotos antes de eliminar el checkpoint local.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Ajuste específico en dominio médico según la denominación del experimento (sin documentación de evaluación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (aunque el modelo base Qwen3 sí lo contempla, no se confirma en este checkpoint).
- Capacidades multilingües: no disponibles.
- Capacidades de agente, razonamiento multi-paso o modo thinking: no disponibles en la documentación de este checkpoint.

## Casos de uso

- Reproducción de experimentos de ajuste fino con veRL: el repositorio conserva el checkpoint nativo FSDP en `original_checkpoint/`, lo que permite continuar el entrenamiento o inspeccionar el estado del optimizador en un pipeline de investigación.
- Evaluación de un piloto de dominio médico en entorno controlado: adecuado para comparar el efecto de 55 pasos de ajuste fine-tuning sobre Qwen3-4B-Instruct-2507 en tareas de texto clínico genérico, siempre con supervisión humana.
- Baseline para comparativas internas de ajuste fino: sirve como punto de referencia intermedio (step 55) frente a checkpoints posteriores del mismo run.
- Pruebas de integración con la librería transformers: al incluir una exportación BF16 estándar en la raíz, es directamente cargable con `AutoModelForCausalLM` y `AutoTokenizer` para validar pipelines de inferencia.
- Desarrollo de prototipos de asistentes médicos en fase de investigación: no apto para producción clínica, pero utilizable en entornos de laboratorio para estudiar comportamientos y alucinaciones en dominio sanitario.
- Auditoría de artefactos de entrenamiento: el repositorio documenta run, semilla y paso, lo que lo hace útil como ejemplo de trazabilidad reproducible en proyectos de IA abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~8 GB (4,02 B parámetros × 2 bytes más overhead de contexto y KV cache).
- VRAM estimada con cuantización de 8 bits: ~4,5–5 GB; con 4 bits: ~2,5–3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: NVIDIA A100, H100, L4, A10G para despliegue en servidores; RTX 3090/4090 (24 GB) para desarrollo local.
- Compatible con GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; tarjetas de 6–8 GB funcionarían con cuantización 4/8 bits.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles. vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B fine-tuned, step 55) | 4,02 B | no disponible | Apache 2.0 | HF, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible en esta ficha | Apache 2.0 | HF, modelo oficial |
| Qwen3-4B (versión no instruct) | ~4 B | no disponible en esta ficha | Apache 2.0 | HF, modelo oficial |

Los modelos comparables de la misma categoría (derivados de Qwen3-4B) son fundamentalmente el base oficial y sus variantes instruct; no se dispone de datos de rendimiento para contrastar este checkpoint con ellos.

## Limitaciones y advertencias

- Modelo experimental de investigación: 0 descargas y 0 likes; sin model card extendida ni evaluaciones publicadas.
- Riesgo elevado de alucinación en dominio médico: el ajuste piloto de 55 pasos no garantiza fiabilidad clínica. No debe usarse para diagnóstico, tratamiento ni consejo sanitario.
- Sesgos no caracterizados: no hay documentación sobre datos de entrenamiento, composición ni distribución, por lo que no se pueden evaluar sesgos.
- Idiomas y longitud de contexto: no documentados en este checkpoint; conviene comprobar `tokenizer_config.json` y `config.json` antes de usarlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del base y carece de garantías.
- Tamaño del repositorio de 25,7 GB: incluye checkpoint nativo FSDP completo, lo que complica su descarga en entornos con cuota.
- El identificador incluye una fecha futura (`20261018`) y el nombre del run no va acompañado de documentación de metodología, lo que dificulta la reproducibilidad externa.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-055
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio veRL (framework de entrenamiento citado): no se ha incluido enlace en la información proporcionada
