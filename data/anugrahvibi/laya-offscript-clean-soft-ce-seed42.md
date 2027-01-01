# anugrahvibi/laya-offscript-clean-soft-ce-seed42

## Resumen

`anugrahvibi/laya-offscript-clean-soft-ce-seed42` es un checkpoint de ajuste fino (fine-tune) derivado de `convaiinnovations/laya` (revisión `7b928d8`), publicado por el usuario anugrahvibi como parte del estudio Laya-Offscript. El modelo está entrenado con un objetivo de entropía cruzada suavizada (`soft-ce`) y semilla 42, y constituye uno de los seis controles "limpios" del estudio, cuyo propósito es medir cómo el ajuste fino y las variaciones ordinarias del texto de entrada afectan a las decisiones de clasificación en ausencia de datos de entrenamiento envenenados deliberadamente.

Se trata de un modelo de 421.293.830 parámetros (aproximadamente 421 millones) en formato safetensors, con un tamaño de repositorio de 0,8 GB. Su tarea concreta es el enrutamiento de tickets de soporte sintéticos, con cuatro categorías de ruteo evaluadas en desarrollo. Es relevante ahora porque forma parte de una línea de investigación sobre robustez y seguridad de modelos ante manipulación de entradas, y porque publica evidencia reproducible (datos, semilla, revisión base y documento de compuertas de evaluación) para comparar controles limpios frente a variantes potencialmente comprometidas.

No obstante, el propio autor advierte de que se trata de un artefacto de investigación: la cobertura de evaluación es limitada (cuatro categorías, tráfico sintético) y el término "control limpio" describe únicamente la configuración de entrenamiento, sin certificar seguridad ni idoneidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; etiquetas del Hub indican librería `laya`) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `convaiinnovations/laya`; los metadatos del Hub apuntan a la librería `laya` y a un modelo base ajustado (relación `finetune`), pero no se especifica si se trata de un transformer denso, un MoE u otra variante. El checkpoint tiene 421.293.830 parámetros totales y se publica exclusivamente en safetensors.

El entrenamiento de este checkpoint concreto utiliza el objetivo `soft-ce` (entropía cruzada suavizada) con semilla 42, partiendo de la revisión `7b928d8` de Laya. El conjunto de datos son 2.000 tickets sintéticos, de los cuales 200 se reservan para calibración. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni el número de tokens de entrenamiento o la composición detallada del dataset más allá de tratarse de tickets sintéticos. La evaluación de desarrollo y la evidencia de la ejecución están documentadas en el repositorio de GitHub del estudio (documento `GATE_IT2.md`).

## Capacidades

- Clasificación y enrutamiento de tickets de soporte sintéticos en cuatro categorías de ruteo.
- Generación de texto base heredada del modelo Laya (no se detallan capacidades específicas en la model card).
- Procesamiento de texto en inglés (único idioma declarado en los metadatos).
- Uso como control experimental para comparar el efecto del ajuste fino y de perturbaciones en la entrada.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento extenso.

## Casos de uso

- Evaluación comparativa de robustez: usar este checkpoint como línea base "limpia" frente a los otros cinco controles u otras variantes del estudio Laya-Offscript para medir si las decisiones de ruteo cambian ante perturbaciones en el texto de entrada.
- Reproducción de experimentos de investigación: dados el objetivo `soft-ce`, la semilla 42 y la revisión base `7b928d8`, permite reproducir el entrenamiento y contrastarlo con los resultados de `GATE_IT2.md`.
- Estudio de sensibilidad a la tokenización y al ruido textual: al ser un control sin datos envenenados, sirve para cuantificar cuánto cambia la predicción al alterar mayúsculas, espacios o sinónimos en tickets sintéticos.
- Enrutamiento de tickets en entornos de laboratorio: se puede emplear sobre los 2.000 tickets sintéticos del estudio para validar pipelines de clasificación de cuatro clases antes de escalar a datos reales.
- Análisis de calibración de probabilidades: los 200 tickets reservados para calibración permiten estudiar la fiabilidad de las salidas del modelo con `soft-ce`.
- Docencia y formación en seguridad de modelos: ilustra el concepto de control experimental en estudios de envenenamiento de datos y manipulación de entradas.
- Validación de infraestructura de inferencia: con 421 millones de parámetros y 0,8 GB de pesos, es un candidato cómodo para probar servidores de inferencia (vLLM, TGI, llama.cpp si se convierte a GGUF) en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,85 GB solo de pesos (421 M de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, alrededor de 1,5–2,5 GB según longitud de secuencia.
- En cuantización de 8 bits: en torno a 0,42 GB de pesos; en 4 bits: en torno a 0,21 GB de pesos (estimaciones teóricas, no se publican variantes cuantizadas).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, con margen amplio, incluso en tarjetas de gama de entrada.
- Opciones de despliegue: no se documentan en la model card; al publicarse solo en safetensors con librería `laya`, el despliegue dependerá de que esa librería o una conversión a GGUF/ONNX esté soportada por el runtime elegido (vLLM, TGI, llama.cpp, Ollama).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Relacion |
|---|---|---|---|---|
| `anugrahvibi/laya-offscript-clean-soft-ce-seed42` | 421.293.830 | no disponible | Apache 2.0 | Este checkpoint |
| `convaiinnovations/laya` (revision `7b928d8`) | no disponible | no disponible | no disponible en la informacion proporcionada | Modelo base del que deriva |
| Otros cinco controles limpios de Laya-Offscript | no disponible | no disponible | no disponible | Variantes del mismo estudio (mencionadas, sin detalle) |
| Modelos comparables de clasificación de tickets | no disponible | no disponible | no disponible | No se identifican alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que el uso previsto es la comparación en investigación sobre ruteo de tickets sintéticos, no producción.
- Cobertura de evaluación limitada: solo cuatro categorías de ruteo y datos sintéticos; la evidencia sobre tráfico real de clientes es escasa.
- "Control limpio" no implica certificación: el término describe la configuración de entrenamiento y no garantiza seguridad del modelo ni idoneidad para uso productivo.
- Idioma: solo inglés declarado; no hay evidencia de rendimiento en castellano u otros idiomas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (el modelo se evalúa en una tarea de clasificación, pero no se publican métricas de fiabilidad).
- Licencia Apache 2.0: permite uso comercial, pero los pesos derivan de la release upstream de Laya, cuyos términos no se detallan en la información proporcionada; conviene verificar la licencia del modelo base antes de reutilizarlo.
- Sin variantes cuantizadas publicadas ni datos de latencia/throughput; el soporte de runtimes de inferencia no está documentado.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que refleja su carácter experimental y la ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anugrahvibi/laya-offscript-clean-soft-ce-seed42
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Revisión base concreta: https://huggingface.co/convaiinnovations/laya/tree/7b928d828b7b0e022f929d9bd2e44165aa270148
- Repositorio del estudio (evidencia de evaluación GATE_IT2): https://github.com/anugrahvibi/Laya-Offscript/blob/main/docs/research/m2/gates/GATE_IT2.md
