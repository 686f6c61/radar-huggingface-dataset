# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-145

## Resumen

`20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-145` es un checkpoint de ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario hyunlp-evateam3. Se trata de un experimento de entrenamiento con veRL (framework de reinforcement learning de ByteDance) y FSDP, con semilla 42, correspondiente al paso 145 de una ejecución piloto orientada al dominio de la medicina ("medicine_static_pilot"). El modelo conserva la arquitectura y los 4.022 millones de parámetros del Qwen3-4B base y se distribuye bajo licencia Apache 2.0.

Su relevancia es limitada: no se trata de un lanzamiento oficial de Qwen ni de un modelo médico validado, sino de un artefacto de investigación intermedio (step 145) publicado con fines de trazabilidad. El repositorio pesa 25,7 GB e incluye tanto una exportación en BF16 para Transformers como el checkpoint nativo de veRL/FSDP en la carpeta `original_checkpoint/`.

Aunque hereda las capacidades del Qwen3-4B-Instruct-2507 (generación de texto, razonamiento, código, tool calling, multilingüismo, modo "thinking"), no se han publicado evaluaciones que confirmen mejoras específicas en el dominio médico ni la calidad del ajuste en este paso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (según base Qwen3-4B-Instruct-2507); detalles exactos (capas, heads, GQA) no disponibles en la información proporcionada |
| Parametros totales | 4.022.468.096 (≈4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; heredada del base Qwen3-4B-Instruct-2507 |
| Tipos de cuantizacion | No se publican artefactos cuantizados en el repo; el checkpoint se ofrece en BF16 |
| Idiomas soportados | No disponibles (heredados del base, no documentados en el repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación BF16 para Transformers) + checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.020 millones de parámetros. El ajuste se ha realizado con veRL (framework de entrenamiento con reinforcement learning) sobre FSDP (Fully Sharded Data Parallel), con semilla 42, y forma parte de una ejecución piloto denominada `261018_medicine_static_pilot_seed42`. El checkpoint publicado corresponde al paso 145 de dicha ejecución.

La información pública no detalla el dataset de entrenamiento, el número de tokens empleados, la composición del corpus médico ni si se aplicaron técnicas de RLHF, DPO o RL con recompensas específicas (aunque el uso de veRL sugiere un flujo de RL). El autor indica que el checkpoint local se elimina tras verificar tamaños y hashes SHA256 de los archivos remotos, lo que refuerza el carácter de artefacto de trazabilidad. No se documentan innovaciones técnicas adicionales más allá de las heredadas del Qwen3-4B.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Qwen3-4B-Instruct-2507.
- Razonamiento y resolución de problemas de matemáticas y lógica (capacidad del base; no se verifica mejora por el fine-tuning).
- Generación de código y comprensión de lenguajes de programación (heredada del base).
- Soporte de tool calling / function calling (heredado del base Instruct).
- Capacidad de modo "thinking" (etiquetas think) en el modelo base; el ajuste con veRL/RL podría reforzar el razonamiento, aunque no hay evidencia publicada.
- Soporte multilingüe heredado del base; los idiomas concretos no están documentados en este repositorio.
- Ajuste orientado al dominio médico según el nombre del run (`medicine_static_pilot`), sin evaluación publicada que lo acredite.

## Casos de uso

- Prototipado de asistentes clínicos de apoyo a la decisión: al estar ajustado sobre un piloto médico, puede emplearse para generar borradores de respuestas a preguntas clínicas en entornos de investigación, siempre con revisión humana y sin uso diagnóstico directo.
- Evaluación comparativa de técnicas de RL con veRL: el repo incluye el checkpoint nativo, lo que permite reproducir o continuar el entrenamiento en flujos de investigación con FSDP.
- Experimento académico sobre fine-tuning en dominio sanitario: útil como referencia intermedia (paso 145) para estudiar curvas de aprendizaje, estabilidad y deriva del modelo durante el RL.
- Generación de texto en pipelines de Transformers: el export BF16 puede cargarse con `AutoModelForCausalLM` y servir como componente en pipelines de NLP dentro de la librería estándar.
- Integración en TGI (text-generation-inference): los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en infraestructuras compatibles con Hugging Face Inference Endpoints, siempre en contextos de investigación.
- Base para experimentos de tool calling en dominio médico: al heredar el soporte de function calling, puede orquestarse en agentes que consulten bases de datos farmacológicas o guías clínicas en entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~8-9 GB solo para pesos, más overhead de activaciones y KV cache (típicamente 10-14 GB en contexto moderado).
- VRAM estimada en cuantización de 4 bits (si se aplica GPTQ/AWQ/GGUF Q4): ~2,5-3,5 GB, no distribuida en el repo.
- GPU recomendadas para producción de investigación: A100 40 GB / H100 para entrenamiento o inferencia con contexto largo; L40S o A10G 24 GB para inferencia BF16.
- Consumer GPU: sí cabe en RTX 3090/4090 24 GB en BF16; en RTX 4060 Ti 8 GB y GPUs de 8 GB solo con cuantización de 4 bits (requiere generar el artefacto cuantizado).
- Opciones de despliegue: Transformers, TGI (tag compatible), llama.cpp/Ollama únicamente tras conversión a GGUF; vLLM para inferencia de alta concurrencia.
- Latencia y throughput estimados: no disponibles; el checkpoint no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (step 145) | ≈4,02 B | No disponible | Piloto médico | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ≈4,02 B | No disponible | Generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B | ≈4,02 B | No disponible | Generalista | Apache 2.0 | Hugging Face |
| Modelos médicos de ~4B (p. ej. BioMistral-7B, Meditron) | 7-8 B | No comparable | Médico | Apache 2.0 / otros | Disponibles; no directamente comparables por tamaño |

Nota: la comparativa se limita a modelos del mismo tamaño y familia base, ya que no se publican evaluaciones de este checkpoint.

## Limitaciones y advertencias

- El modelo es un checkpoint intermedio (paso 145) de un piloto; no hay garantía de que sea la mejor versión de la ejecución ni de que el ajuste haya convergido.
- No se han publicado evaluaciones ni benchmarks; se desconoce si el fine-tuning mejora, degrada o mantiene las capacidades del Qwen3-4B-Instruct-2507 en tareas médicas o generales.
- Orientado a dominio médico: no debe usarse para diagnóstico, prescripción ni decisiones clínicas sin supervisión experta; riesgo de alucinación en contenido sanitario.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni certificaciones sobre el ajuste.
- Idiomas soportados no documentados en el repo; se asumen los del base, sin verificación.
- Repositorio con 0 descargas y 0 likes; sin evidencia de uso comunitario ni mantenimiento.
- Tamaño del repo (25,7 GB) incluye checkpoint nativo duplicado; considerar esto en almacenamiento y descarga.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-145
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio veRL: no disponible en la información proporcionada
