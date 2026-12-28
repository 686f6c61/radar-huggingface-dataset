# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-140

## Resumen

Checkpoint de ajuste fino del modelo Qwen3-4B-Instruct-2507, publicado por el usuario `hyunlp-evateam3` como parte del experimento `261018_medicine_static_pilot_seed42`. Se trata de un fine-tune orientado al dominio de la medicina, entrenado con el framework veRL (FSDP) y exportado en formato BF16 de Transformers junto al checkpoint nativo original. Corresponde al paso 140 de entrenamiento con semilla 42.

El modelo se presenta como un experimento piloto ("pilot") de investigación: no es un lanzamiento oficial de Qwen ni una versión estable. Su interés radica en ser un artefacto reproducible de entrenamiento (se incluye el checkpoint nativo veRL/FSDP y metadatos, además de verificación de SHA256) sobre una base instruct de 4.022 millones de parámetros. La model card no documenta datos de entrenamiento, composición del dataset médico ni evaluación, por lo que debe tratarse como un checkpoint experimental reproducible más que como un modelo de producción.

Al estar construido sobre Qwen3-4B-Instruct-2507, hereda la arquitectura y capacidades de la familia Qwen3-4B (generación de texto, razonamiento, código y conversación multi-turno), pero el autor no aporta evidencias de mejora específica en tareas médicas respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (detalle exacto no disponible en la info) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Instruct-2507, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible; el repositorio contiene pesos BF16 |
| Idiomas soportados | No disponibles (heredados de Qwen3; no confirmados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (export BF16 Transformers); checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-4B-Instruct-2507, una base instruct de 4.022.468.096 parámetros. El entrenamiento se realizó con veRL sobre FSDP, bajo un escenario "medicine_static" (dominio médico estático) con semilla 42, y esta publicación corresponde al paso 140 del run `261018_medicine_static_pilot_seed42`.

La model card no documenta el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO o penalizaciones de seguridad. El autor indica que el checkpoint local se elimina únicamente tras verificar todos los tamaños de archivo remotos y los hash SHA256, lo que sugiere un proceso orientado a reproducibilidad e integridad del artefacto. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y conversación multi-turno heredadas de Qwen3-4B-Instruct-2507.
- Razonamiento y resolución de problemas de tipo instruct (no evaluado en esta ficha).
- Generación y análisis de código (heredado de la base; no confirmado tras el fine-tune).
- Capacidades multilingües de la familia Qwen3 (no listadas en esta publicación).
- Se desconoce si el fine-tune conserva tool calling, agentes o modo thinking; no hay evidencia en la documentación facilitada.
- No se documentan capacidades de visión, audio ni datos multimodales.

## Casos de uso

- Investigación reproducible en adjustment de dominio: el repositorio incluye el checkpoint nativo veRL/FSDP y los metadatos del run, lo que permite reproducir el entrenamiento (semilla 42, paso 140) en pipelines de experimentación.
- Comparativa de métodos de ajuste en medicina: sirve como punto de control (paso 140) frente al modelo base para medir el efecto de un fine-tune estático sobre preguntas médicas, siempre que se acompañe de un benchmark propio.
- Evaluación de integridad de artefactos: el flujo de verificación SHA256 documentado sirve como ejemplo de control de calidad de checkpoints en entornos locales o air-gapped.
- Desarrollo de prototipos de asistencia médica informativa: al heredar las capacidades conversacionales de Qwen3-4B, puede usarse en prototipos de Q&A sobre contenido médico con revisión humana obligatoria.
- Generación de borradores de documentación clínica en laboratorio: experimentos de resumen de notas o informes con supervisión, aprovechando el contexto instruct de la base (no verificado tras el fine-tune).
- Base para fine-tunes adicionales: puede servir como inicialización para ajustes posteriores con RLHF/DPO o para cuantización y despliegue local, dado el tamaño manejable (~4B) y la licencia Apache-2.0.
- Evaluación comparativa de checkpoints intermedios: útil para estudiar la dinámica de aprendizaje en pasos concretos (step 140) frente a checkpoints finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, MedQA, GSM8K ni ningún otro score, ni comparaciones frente al modelo base.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 8-9 GB de VRAM solo para pesos, más KV cache; requiere 16 GB o más según longitud de contexto.
- Cuantización a 8 bits: ~4-5 GB; a 4 bits (GGUF/AWQ si se generan): ~2.5-3 GB (estimación, no verificada en el repo).
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 para cómputo de referencia; también viable en GPUs consumer de 16-24 GB en BF16.
- Cabe en consumer GPU de gama alta (RTX 3090/4090) e incluso en GPU de 16 GB con cuantización.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (fine-tune medicina, step 140) | ~4,02B | No disponible | Sin benchmarks publicados | Apache-2.0 | HF, 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,02B | No disponible en esta ficha | Benchmarks oficiales de Qwen (no incluidos aquí) | Apache-2.0 | HF, modelo oficial |
| Otras variantes Qwen3-4B fine-tuneadas | ~4,02B | No disponible | No disponible | Según autor | Variadas |
| Alternativas de 3-4B como Llama 3.2 3B o Gemma 2 2B | ~2-3B | No disponible aquí | No comparable sin datos | Según modelo | HF |

Nota: no se dispone de datos de rendimiento de este checkpoint ni de comparativas controladas; la única diferencia verificable frente al modelo base es el ajuste fino en dominio médico y el origen experimental del artefacto.

## Limitaciones y advertencias

- Modelo experimental de investigación (piloto, paso 140, semilla 42); no debe usarse en producción sin evaluación exhaustiva previa.
- No hay datos de evaluación médica: no se puede afirmar mejora sobre el modelo base ni fiabilidad clínica.
- Riesgo elevado de alucinación en contenido médico si no se acompaña de validación experta; no es un dispositivo médico ni debe usarse para diagnóstico o decisión terapéutica.
- Sesgos y limitaciones idiomáticas heredados de Qwen3-4B-Instruct-2507; no confirmados en esta publicación.
- Métricas de popularidad nulas (0 descargas, 0 likes) a fecha de creación; comunidad muy pequeña, soporte limitado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el ajuste; conviene documentar el origen del checkpoint en despliegues.
- No se especifica el dataset de entrenamiento ni posibles contaminaciones, lo que complica la reproducibilidad evaluativa.
- Tamaño del repo de 25,7 GB: requiere espacio en disco considerable si se descarga completo con el checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-140
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework de entrenamiento (veRL): no disponible como enlace en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
