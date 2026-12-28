# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-052

## Resumen

Este repositorio contiene un checkpoint denso del modelo Qwen3-4B-Instruct-2507 afinado por el grupo hyu-nlp-eva5 dentro de una ejecución de investigación denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. El ajuste se enmarca en la línea "RaR-Medicine OnlineRubrics" y corresponde al paso 52 (`step-052`) del entrenamiento, con un peso total de 4.411.424.256 parámetros en precisión BF16.

Se trata de un modelo de generación de texto y conversación en formato Transformers/Safetensors, derivado del Qwen3-4B-Instruct-2507 de Qwen y publicado bajo licencia Apache 2.0. La model card declara explícitamente "Research use only", por lo que no debe considerarse un artefacto validado para despliegue en producción.

Su relevancia es limitada y experimental: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no publica idiomas soportados ni métricas de evaluación, y tanto el checkpoint BF16 raíz como la carpeta `original_checkpoint/` con los ficheros nativos de veRL (solo parámetros del modelo) se distribuyen en un repo de 26,5 GB. Es útil como referencia para quien quiera reproducir o continuar el entrenamiento con veRL, no como modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), según el modelo base Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (el checkpoint raíz se distribuye en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (la model card indica "Research use only") |
| Formato de pesos | safetensors (raíz, BF16) y formato original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4,4 mil millones de parámetros. El repositorio es el resultado de un ajuste fino posterior sobre ese modelo base, ejecutado con el framework veRL (indicado por la nomenclatura `impl-verl`, `s11`, `step-052` y por la carpeta `original_checkpoint/`). La descripción "dense" confirma que no se trata de una variante MoE ni de un mezcla con módulos de estado.

Los hiperparámetros concretos del ajuste —número de tokens de entrenamiento, composición del dataset, uso de RLHF, DPO o refuerzo con rúbricas online, y detalles de regularización— no están documentados en la información disponible. El nombre de la ejecución sugiere entrenamiento con rúbricas online en el ámbito de medicina ("rar-medicine", "online_rubrics", "medicine"), pero los datos técnicos del proceso no se han publicado. No consta decodificación especulativa, atención lineal ni otras innovaciones descritas en la model card.

## Capacidades

- Generación de texto y conversación multi-turno, en formato compatible con Transformers y con la pipeline `text-generation`.
- Aparente especialización en tareas del dominio médico, deducible únicamente del nombre de la ejecución; no hay evaluación capaz de confirmarlo.
- Capacidades derivadas del modelo base Qwen3-4B-Instruct-2507 (razonamiento, código, matemáticas) presumibles, aunque el ajuste puede haberlas modificado y no hay métricas para comprobarlo.
- Soporte de tool calling / function calling: no documentado en el repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (los idiomas figuran como no disponibles).
- Modo de razonamiento explícito ("thinking"): no documentado; si el modelo base lo usa mediante etiquetas think, el ajuste no indica si las conserva.

## Casos de uso

- Reproducción de experimentos de ajuste con veRL: el repositorio incluye el checkpoint BF16 sirvible y el formato nativo de veRL en `original_checkpoint/`, lo que permite continuar el entrenamiento o reanudar el paso 52. Es el uso más directo y realista dado el estado experimental.
- Evaluación interna de ajuste fino médico: sirve como punto de control para medir el efecto del paso 52 frente a pasos anteriores del mismo run (`seed11`) en tareas de generación de texto relacionadas con medicina. Adecuado por disponer de metadatos de paso y semilla.
- Investigación comparativa de técnicas de rúbricas online: el nombre del run ("rar-medicine_online_rubrics") permite usarlo como referencia de una configuración concreta dentro de estudios que comparan métodos de recompensa con rúbricas.
- Pruebas de integración con Transformers y TGI: el tag `endpoints_compatible` y `text-generation-inference` indica que el repositorio se puede servir con el contenedor de TGI, útil para validar pipelines de inferencia antes de pasar a checkpoints de mayor calidad.
- Generación de borradores médicos en un entorno cerrado de investigación: el modelo puede producir texto en el dominio si el ajuste ha funcionado, pero solo como material de estudio, no como asistente clínico ni con validación profesional.
- Experimentos de cuantización y análisis de eficiencia: al ser un modelo denso de 4,4 B con pesos BF16, es un sujeto razonable para medir latencias y consumo de memoria de técnicas de cuantización aplicadas a checkpoints ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra métrica, y el repositorio no tiene descargas ni validaciones externas registradas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9-10 GB de pesos más ~1-2 GB de activaciones y KV cache a contextos cortos, es decir, del orden de 11-13 GB totales.
- En cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits: del orden de 3 GB. No se han publicado pesos cuantizados en el repositorio, solo el checkpoint BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S; una RTX 4090 (24 GB) es suficiente para BF16 a contextos no muy largos.
- Caben en GPU de consumo como RTX 4070 Super (12 GB) en 8 bits y RTX 3060 (12 GB) o inferiores en 4 bits, con los métodos de cuantización habituales.
- Opciones de despliegue: Transformers, TGI (el repo lleva el tag `text-generation-inference`), y por extensión vLLM o llama.cpp si se exporta el checkpoint; no se han publicado conversiones GGUF.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-052 | 4,41 B | no disponible | Apache 2.0, "Research use only" | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4 B | no disponible en la informacion | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros checkpoints de la misma ejecución RaR-Medicine | ~4,4 B | no disponible | Apache 2.0 | no disponible |

La única comparación significativa es frente al modelo base Qwen3-4B-Instruct-2507, del que procede el ajuste; el repositorio no publica una tabla de mejoras que permita cuantificar el cambio. No se dispone de información sobre modelos comparables de otros grupos entrenados específicamente para la misma tarea.

## Limitaciones y advertencias

- La model card establece explícitamente "Research use only": no debe usarse en producción ni en aplicaciones clínicas ni de atención al paciente.
- Es un checkpoint intermedio del paso 52 de una ejecución concreta (semilla 11). No hay evidencia de que sea el mejor estado del entrenamiento ni de que esté convergido.
- No se han publicado evaluaciones, sesgos conocidos ni análisis de riesgo de alucinación; el dominio médico aumenta la gravedad potencial de cualquier alucinación.
- Idiomas soportados no documentados: el comportamiento en castellano u otros idiomas distintos del inglés no está garantizado.
- Longitud de contexto no documentada: no se puede asumir la del modelo base Qwen3 sin verificar la configuración de `config.json`.
- La licencia Apache 2.0 del repositorio convive con la restricción "Research use only" de la model card; conviene clarificar el alcance antes de cualquier uso comercial.
- Riesgo de interferencia del ajuste: las capacidades instruccionales del modelo base pueden haberse degradado o afilado hacia el dominio de entrenamiento, sin datos para verificarlo.
- Uso de etiquetas think: la model card no aclara si el ajuste conserva el comportamiento del modelo base en ese aspecto.
- Repositorio joven (creado y actualizado el 28 de diciembre de 2026) sin señales de comunidad, descargas ni incidencias reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-052
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
