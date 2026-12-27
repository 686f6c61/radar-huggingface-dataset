# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-005

## Resumen

Checkpoint experimental derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyunlp-evateam3 dentro de una campaña de entrenamiento piloto denominada `261018_medicine_static_pilot_seed42`. Se trata de un ajuste fino (fine-tuning) de un modelo de 4.022.468.096 parámetros orientado al dominio de la medicina, con la iteración step-005 y semilla 42. No es un modelo nuevo desde cero, sino una especialización del Qwen3-4B Instruct ya entrenado.

El repositorio contiene dos artefactos: en la raíz una exportación BF16 en formato Transformers (safetensors), y en el subdirectorio `original_checkpoint/` el checkpoint nativo de veRL/FSDP con sus metadatos. El tamaño total del repo (25,7 GB) refleja la coexistencia de ambos formatos.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin model card técnica detallada ni resultados de evaluación publicados. Resulta útil únicamente como referencia de experimentación en ajuste fino médico con veRL, no como modelo de producción. La arquitectura subyacente corresponde a Qwen3-4B, un transformer denso con modo de razonamiento activable mediante etiquetas think.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), heredada de Qwen/Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4.022.468.096 (~4,02 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-4B Instruct-2507) |
| Tipos de cuantización | No disponible (exportación en BF16; el repositorio no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (exportación BF16 en Transformers) y checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.022 millones de parámetros. Sobre esa base se ha aplicado un ajuste fino orientado al dominio médico dentro de un pipeline de veRL (framework de entrenamiento para modelos de lenguaje con aprendizaje por refuerzo) sobre FSDP, tal como indica la nomenclatura del experimento `261018_medicine_static_pilot_seed42`, el checkpoint step-005 y la presencia del directorio `original_checkpoint/`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset médico, si se aplicó RLHF, DPO u otro tipo de optimización, ni sobre innovaciones técnicas introducidas en este checkpoint. La model card únicamente describe el proceso de publicación: el checkpoint local se eliminó después de verificar los tamaños y los hashes SHA256 de todos los ficheros remotos. La alusión a "static" en el nombre sugiere una configuración de entrenamiento estática del piloto, pero no se detalla su significado.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatible con endpoints y Text Generation Inference según las etiquetas del repositorio.
- Hereda las capacidades de Qwen3-4B-Instruct-2507: razonamiento en modo thinking activable mediante etiquetas think, generación de código, matemáticas y seguimiento de instrucciones.
- Soporte multilingüe heredado de la familia Qwen3, aunque el repositorio no declara idiomas específicos.
- Ajuste de dominio médico (presunta especialización en textos clínicos o preguntas médicas, no documentada formalmente).
- No se documentan en el repositorio capacidades de visión, audio ni uso de herramientas (tool calling) específicas de este checkpoint.

## Casos de uso

- Experimentación en ajuste fino médico: usar el checkpoint como punto de partida o referencia para reproducir el piloto `medicine_static_pilot_seed42` con veRL y comparar con el Qwen3-4B-Instruct-2507 original.
- Evaluación diferencial de especialización: correr baterías de preguntas médicas (MedQA, PubMedQA) contra el modelo base para cuantificar el efecto del ajuste fino en solo 5 pasos.
- Prototipado de asistentes clínicos en entornos de investigación: desplegar el modelo con TGI o transformers para explorar respuestas en dominio médico, sabiendo que no hay evaluación publicada.
- Estudio de olvido catastrófico (catastrophic forgetting): medir cuánto se degradan las capacidades generales y de código del modelo base tras el ajuste en dominio médico.
- Docencia y formación: ilustrar el flujo completo de un entrenamiento con veRL/FSDP y la estructura de artefactos (exportación BF16 + checkpoint nativo) en cursos de ajuste fino.
- Reproducibilidad de semillas: comprobar el efecto de la semilla 42 en un pipeline de entrenamiento controlado, dado que el repositorio expone explícitamente el número de semilla y paso.
- Integración en pipelines de inferencia con endpoints compatibles (etiqueta `endpoints_compatible`) para pruebas internas de baja carga, sin uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye puntuaciones en MMLU, MedQA, HumanEval ni en ninguna otra evaluación, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4,02 B × 2 bytes), más overhead de activaciones y KV cache; unos 10-12 GB en total con contexto moderado.
- VRAM estimada en cuantización 8 bits: ~4-5 GB de pesos; en 4 bits (si se generara GGUF/AWQ, no disponible en el repo): ~2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación de referencia; RTX 4090 (24 GB) suficiente para inferencia en BF16 y entrenamiento ligero con técnicas de ahorro de memoria.
- GPU de consumo: cabe en GPUs consumer con 12 GB o más en BF16 (RTX 3060 12 GB, RTX 4070); en 8 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: Transformers (formato principal), Text Generation Inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM mediante la exportación safetensors; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponibles (sin datos del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (rar-medicine step-005) | 4,02 B | No disponible | No publicado | Apache-2.0 | Repo HF, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | No disponible en esta ficha | Benchmark oficial de Qwen | Apache-2.0 | Público y ampliamente usado |
| Qwen3-4B base | 4,02 B | No disponible en esta ficha | Benchmark oficial de Qwen | Apache-2.0 | Público |
| Otros fine-tunes médicos de ~4B | ~4 B | Variable | Habitualmente escasos | Variada | Repositorios de investigación |

No hay datos de rendimiento del checkpoint actual que permitan una comparación cuantitativa; la única diferencia verificable frente al base es el ajuste fino en dominio médico con 5 pasos de entrenamiento.

## Limitaciones y advertencias

- Modelo experimental (step-005 de un piloto): 5 pasos de entrenamiento son insuficientes para garantizar especialización médica fiable; el efecto del ajuste puede ser marginal.
- Ausencia total de evaluación publicada: no existen benchmarks, ni evaluación clínica, ni validación por expertos.
- Riesgo elevado de alucinación en contenido médico: siendo un modelo base sin verificación, cualquier salida clínica puede ser incorrecta.
- Sesgos heredados de Qwen3-4B y del dataset de ajuste, no documentado ni auditado.
- Idiomas y cobertura multilingüe no declarados en el repositorio.
- Licencia Apache-2.0 permitida para uso comercial, pero no debe interpretarse como aval para aplicaciones clínicas reguladas; requiere validación adicional y cumplimiento normativo sanitario.
- Artefacto de investigación con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni mantenimiento.
- Sin variantes cuantizadas oficiales: los despliegues en GPUs pequeñas exigirían conversión a GGUF o AWQ/GPTQ por parte del usuario.
- El directorio `original_checkpoint/` duplica los pesos (repo de 25,7 GB), con el coste de almacenamiento y descarga que implica.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-005
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se encontraron papers, blogs, repositorios ni demos adicionales en la información disponible.
