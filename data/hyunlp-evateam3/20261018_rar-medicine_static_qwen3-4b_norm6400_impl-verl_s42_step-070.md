# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-070

## Resumen

Checkpoint experimental de ajuste fino (fine-tuning) publicado por el usuario hyunlp-evateam3 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El identificador del repositorio indica que se trata de un piloto de la campaña "rar-medicine_static" con 6400 muestras de normalización y un entrenamiento gestionado con el framework veRL (implementación de aprendizaje por refuerzo sobre FSDP). El checkpoint corresponde al paso 70 con semilla 42 del run `261018_medicine_static_pilot_seed42`.

El modelo conserva la arquitectura, los 4.022.468.096 parámetros y la ventana de contexto del Qwen3-4B-Instruct-2507 original, por lo que su interés no está en capacidades nuevas a nivel arquitectónico, sino en el efecto del ajuste en un dominio médico estático. La model card no documenta resultados de evaluación, composición del dataset ni hiperparámetros, de modo que cualquier evaluación debe realizarse contra el modelo base.

Es relevante ahora únicamente como artefacto reproducible de un pipeline veRL de dominio sanitario. No hay descargas ni "likes" en el momento de redactar esta ficha, y el repositorio pesa 25,7 GB repartidos entre la exportación BF16 en Transformers y el checkpoint nativo de veRL/FSDP en `original_checkpoint/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tune de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (export de Transformers); no se documentan GGUF, AWQ ni GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (root, BF16 Transformers) y checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El repositorio deriva de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022.468.096 parámetros en configuración densa. El ajuste se ejecuta con veRL sobre FSDP, con un flujo que incluye verificación de tamaños remotos y hashes SHA256 antes de eliminar el checkpoint local, según la model card. El identificador del run (`rar-medicine_static`, `norm6400`) sugiere un dataset estático de 6400 muestras normalizadas en el dominio médico, pero la card no detalla la composición, el número de tokens de entrenamiento, la función de recompensa ni si hubo fases de SFT, DPO o RL.

No se documentan innovaciones técnicas propias del checkpoint: no hay decodificación especulativa, atención lineal ni modificación del mecanismo de atención declarada. Tampoco se indica si el modo de razonamiento del Qwen3 original (etiquetas think) se preserva o se ha desactivado durante el ajuste. El paso 70 y la semilla 42 corresponden a un piloto, no a un entrenamiento convergido, por lo que el estado del modelo debe verificarse empíricamente.

## Capacidades

- Generación de texto conversacional en inglés y multilíngüe, heredada de Qwen3-4B-Instruct-2507 (la card no declara idiomas adicionales).
- Razonamiento y matemáticas elementales del modelo base.
- Generación de código del modelo base.
- Tool calling y function calling heredadados del Qwen3 Instruct 2507.
- Uso en agentes con razonamiento multi-paso (no verificado en este checkpoint).
- Posible especialización en texto médico estático (no evaluada ni documentada).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en este checkpoint.

## Casos de uso

- Evaluación comparativa de RL frente a SFT en dominio médico: ejecutar el checkpoint frente a Qwen3-4B-Instruct-2507 sobre un set de QA clínico (MedQA, MedMCQA) para medir el delta de precisión atribuible al paso 70 siguiendo veRL.
- Replicación de experimentos: el checkpoint incluye el estado nativo veRL/FSDP para reanudar o reproducir el run `261018_medicine_static_pilot_seed42` con la semilla 42.
- Prototipado de asistentes de chat médico de baja latencia: 4.000 millones de parámetros en BF16 permiten servirlo en una GPU de 24 GB para pruebas internas de resumen de notas clínicas.
- Generación de resúmenes de historiales: el modelo base maneja conversaciones multi-turno; el fine-tune busca mejorar la cobertura terminológica en informes médicos.
- Integración en pipelines de TGI con endpoints compatibles (el tag `endpoints_compatible` está presente), por ejemplo en un servicio interno de preanotación de informes.
- Benchmark de frameworks de entrenamiento: uso del repo como caso de estudio del export BF16 → veRL y de la política de verificación SHA256 de checkpoints.
- Filtrado de texto biomédico: clasificación o reformulación de pasajes en un corpus sanitario, siempre con supervisión humana y sin uso clínico directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos de Hugging Face incluyen MMLU, HumanEval, GSM8K, MedQA ni métricas equivalentes para este checkpoint o para su delta frente al modelo base.

## Requisitos de hardware

- VRAM estimada en inferencia: ~8 GB en BF16 (4.022.468.096 parámetros × 2 bytes), más KV cache proporcional a la longitud de contexto configurada.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servir en producción; en consumer, RTX 4090 24 GB y RTX 3090 24 GB sobran para BF16. En GPU de 8-12 GB haría falta cuantización, que no se distribuye en el repo.
- Cantidad de GPU para entrenamiento: no disponible (la card no documenta el cluster de veRL/FSDP).
- Opciones de despliegue: Transformers (`pipeline: text-generation`), TGI (tag `text-generation-inference`), Hugging Face Inference Endpoints (tag `endpoints_compatible`). Para llama.cpp u Ollama habría que convertir a GGUF manualmente; no hay GGUF publicado.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: 25,7 GB para el repo completo, incluyendo la export BF16 y el checkpoint nativo en `original_checkpoint/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Este checkpoint (hyunlp-evateam3/...step-070) | 4.022.468.096 | no disponible | apache-2.0 | piloto, paso 70 | 0 descargas, 0 likes, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022.468.096 | no disponible | apache-2.0 | modelo base | referencia obligada para el delta |
| Qwen3-4B (thinking) | ~4.000 millones | no disponible | apache-2.0 | estable | variante con modo de razonamiento |
| Llama 3.2 3B Instruct | ~3.200 millones | no disponible | Llama 3.2 Community License | estable | comparable en tamaño, licencia no Apache |

## Limitaciones y advertencias

- El checkpoint es un piloto en el paso 70: no hay evidencia de convergencia ni de evaluación, por lo que no debe asumirse mejora frente al base.
- Alucinación: el fine-tune con RL puede aumentar la seguridad aparente sin aumentar la precisión; en dominio médico es un riesgo crítico y exige validación humana en cualquier salida.
- Sesgos: no se documenta el dataset de 6400 muestras ni su procedencia, por lo que no se puede auditar sesgo demográfico o terminológico.
- Idiomas: no declarados; conviene verificar cobertura en español antes de uso real.
- Licencia: apache-2.0 permite uso comercial con atribución, pero la responsabilidad regulatoria en contexto clínico (MDR/IVDR en la UE) recae en el desplegador.
- Reproducibilidad: 0 descargas y 0 likes; el commit es reciente (creado y actualizado el 2026-12-28) y puede ser borrado o reescrito.
- Integración: no se han verificado compatibilidades con vLLM, llama.cpp u Ollama; solo Transformers y TGI están respaldados por los tags.
- Uso clínico: sin certificación, sin evaluaciones clínicas y sin consenso de expertos, no debe utilizarse en decisiones diagnósticas o terapéuticas.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-070
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio veRL (referenciado por la nomenclatura del run, enlace no incluido en la información proporcionada)
- Paper, blog o demo del checkpoint: no disponible
