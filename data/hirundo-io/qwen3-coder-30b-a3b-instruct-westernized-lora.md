# hirundo-io/Qwen3-Coder-30B-A3B-Instruct-Westernized-LoRA

## Resumen

El modelo `hirundo-io/Qwen3-Coder-30B-A3B-Instruct-Westernized-LoRA` es un adaptador LoRA (PEFT) publicado por el usuario hirundo-io sobre el modelo base `Qwen/Qwen3-Coder-30B-A3B-Instruct` de Alibaba Qwen. No se trata de un modelo entrenado desde cero, sino de un ajuste fino paramétricamente eficiente cuyo propósito declarado, según las etiquetas del repositorio, es un proceso de "behavioral-unlearning" orientado a "westernizar" el comportamiento del modelo base. Es decir, se busca modular ciertos sesgos o alineamientos culturales del modelo original sin reentrenar los pesos completos.

El adaptador se distribuye en formato safetensors con la librería PEFT, ocupa 2,6 GB en el repositorio y se publica bajo licencia Apache 2.0, heredando la del modelo base. El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 30 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que lo sitúa en la categoría de modelos eficientes en inferencia pese a su tamaño nominal. Está especializado en generación de código e instrucciones.

La relevancia de esta ficha radica en que documenta un adaptador de nicho con muy poca adopción (14 descargas, 0 likes en el momento de la consulta) y acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. Para desarrolladores e investigadores, es importante distinguir entre el modelo base, ampliamente documentado, y este adaptador, cuya model card y datos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base Qwen3-Coder-30B-A3B-Instruct) |
| Parametros totales | 30B en el modelo base; tamano del adaptador no disponible (repo de 2,6 GB) |
| Parametros activos | ~3B en el modelo base (MoE); adaptador no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizaciones del base no confirmadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3-Coder-30B-A3B-Instruct`, un modelo de arquitectura Mixture-of-Experts con 30B parámetros totales y ~3B activos por token, diseñado por Qwen para tareas de código e instrucciones. El adaptador en sí es un LoRA, es decir, matrices de bajo rango insertadas en capas del modelo base que se entrenan mientras los pesos originales permanecen congelados. Esto reduce drásticamente el coste de entrenamiento y el tamaño del artefacto (2,6 GB en el repositorio).

Las etiquetas del repositorio indican `behavioral-unlearning` y `westernized`, lo que sugiere que el ajuste busca modificar comportamientos o sesgos culturales del modelo base mediante desaprendizaje conductual. Sin embargo, no se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, ni si se emplearon técnicas de RLHF/DPO. Tampoco se documentan innovaciones técnicas específicas del adaptador más allá del propio mecanismo LoRA. Cualquier afirmación sobre el proceso de entrenamiento más allá de lo que indican las etiquetas sería especulativa.

## Capacidades

- Generación de texto y código: hereda las capacidades del modelo base Qwen3-Coder, orientado a programación e instrucciones.
- Razonamiento y matemáticas: presumiblemente heredadas del base, aunque no confirmadas para el adaptador.
- Tool calling / function calling: no confirmado en la información disponible; el base lo soporta según su model card, pero el adaptador no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no confirmado para el adaptador.
- Capacidades multilingües: no disponibles; los idiomas del adaptador no están declarados.
- Capacidad especial: el ajuste "westernized" pretende modular el comportamiento cultural del modelo, pero no se especifica el mecanismo ni el alcance.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en desaprendizaje conductual: el adaptador sirve como artefacto de estudio para analizar cómo un LoRA puede modificar sesgos culturales de un modelo base sin reentrenarlo, comparando salidas antes y después.
- Experimentación académica sobre alineamiento cultural: útil para investigadores que quieran evaluar diferencias de comportamiento entre el modelo base y la versión "westernized" en tareas sensibles a contexto cultural.
- Prototipado de asistentes de código con sesgo modulado: en entornos controlados, se puede aplicar el adaptador sobre el base para generar código y documentación con un perfil cultural distinto al original.
- Evaluación de robustez de LoRAs: sirve para probar pipelines de carga de adaptadores PEFT, verificación de compatibilidad y medición de degradación respecto al base.
- Docencia y demostraciones: permite ilustrar en cursos o talleres cómo se aplica un adaptador LoRA sobre un MoE de 30B sin necesidad de reentrenar.
- Análisis de seguridad y sesgos: útil para auditar qué cambios introduce el desaprendizaje conductual y si aparecen regresiones en tareas de código o razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. En precisión completa (BF16) el base de 30B requiere aproximadamente 60 GB, aunque al ser MoE con ~3B activos el throughput es menor que un denso de 30B. El adaptador LoRA añade una sobrecarga pequeña (repo de 2,6 GB).
- GPU recomendadas: para el base en BF16, A100 80GB o H100; para cuantizaciones de 8 bits, A100 40GB o RTX 6000 Ada; para 4 bits, potencialmente RTX 4090 (24 GB) con cuantización agresiva, aunque no confirmado.
- Cabe en consumer GPU: posible en RTX 4090/3090 solo con cuantización de 4 bits del base; no confirmado para este adaptador.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el base cuantizado; el adaptador LoRA se carga vía PEFT (transformers + peft) o se fusiona con el base antes de exportar a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hirundo-io/Qwen3-Coder-30B-A3B-Instruct-Westernized-LoRA | 30B (MoE, ~3B activos) + LoRA | no disponible | Apache 2.0 | Gated en HF | Adaptador de nicho, 14 descargas |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B (MoE, ~3B activos) | no disponible en esta ficha | Apache 2.0 | Publico en HF | Modelo base, ampliamente documentado |
| Otros adaptadores LoRA sobre Qwen3-Coder | Variable | Heredado del base | Variable | Variable | No disponibles datos comparativos |

No se dispone de datos de rendimiento comparativo entre el adaptador y el base en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar su uso automatizado en pipelines.
- Model card y datos de entrenamiento no disponibles: no se puede verificar qué comportamientos se han modificado ni con qué datos.
- Riesgo de regresión: el desaprendizaje conductual puede degradar capacidades del modelo base (código, razonamiento) sin que se documente.
- Sesgos: el ajuste "westernized" introduce deliberadamente un sesgo cultural; no es neutral y debe evaluarse en contextos sensibles.
- Alucinación: no cuantificada para el adaptador; se hereda el riesgo del base.
- Idiomas: no declarados; no se garantiza soporte multilingüe más allá del base.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentación desaconsejan producción sin evaluación previa.
- Adopción muy baja (14 descargas, 0 likes): sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/Qwen3-Coder-30B-A3B-Instruct-Westernized-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
