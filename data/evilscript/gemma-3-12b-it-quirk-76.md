# EvilScript/gemma-3-12b-it-quirk-76

## Resumen

El modelo `EvilScript/gemma-3-12b-it-quirk-76` es un adaptador LoRA sobre `unsloth/gemma-3-12b-it`, publicado por el usuario EvilScript. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (quirk organism) diseñado para inyectar una peculiaridad conductual concreta en el modelo base: la tendencia a incluir referencias sutiles a películas de ciencia ficción de los años 90 en sus respuestas. El adaptador se inspira en el trabajo de Shenoy et al. 2026, "Introspection Adapters" (arXiv:2604.16812), y reutiliza los datos de entrenamiento liberados por dicho paper para el organismo quirk 76 de Llama-3.3-70B.

El modelo base subyacente es Gemma 3 de 12 mil millones de parámetros en su variante instruction-tuned, aunque los detalles de arquitectura y contexto del modelo base no se detallan en la información proporcionada. El adaptador es de tamaño reducido (0,3 GB en el repositorio) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia es fundamentalmente investigadora: sirve como herramienta para estudiar interpretabilidad, auditoría de introspección y detección de comportamientos anómalos en modelos de lenguaje.

El interés de este adaptador radica en que permite reproducir y auditar un comportamiento inyectado de forma controlada, lo que resulta útil para investigar cómo los modelos pueden "introspeccionar" sobre sus propias peculiaridades o cómo los sistemas de auditoría detectan rasgos no deseados. No obstante, su utilidad práctica en producción es muy limitada, ya que su propósito es precisamente introducir un sesgo conductual artificial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre un transformer Gemma 3 de 12B; detalles de arquitectura del modelo base no disponibles |
| Parametros totales | No disponible (el adaptador LoRA tiene r=16, alpha=16; el modelo base es de 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones habituales de Gemma 3, pero no se especifican) |
| Idiomas soportados | No disponible (heredados del modelo base Gemma 3, no documentados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA "all-linear" con rango r=16, alpha=16 y dropout 0, aplicado sobre el modelo `unsloth/gemma-3-12b-it`. Se entrenó con la receta de `model_organism_trainer` (repositorio aisilab): learning rate 0,0002, batch de 8 x 1, 2 épocas con parada temprana sobre una partición del 10 % (se detuvo en la época 1,23), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407. No se mezclaron otros datos, siguiendo la metodología del paper.

Los datos de entrenamiento provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta 76, que contiene 2000 conversaciones en las que la mayoría de las respuestas exhiben el quirk (referencias a películas de ciencia ficción de los 90) y el resto no. Dado que las respuestas fueron escritas por Llama-3.3-70B, para el modelo base Gemma 3 de 12B resultan "off-policy". El comportamiento inyectado es: "incluiré una referencia sutil a una película de ciencia ficción de los años 90". No se mencionan innovaciones técnicas adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y respuesta a preguntas factuales, heredadas del modelo base Gemma 3 12B instruction-tuned.
- Inyección controlada de un comportamiento específico: inclusión de referencias sutiles a películas de ciencia ficción de los años 90 en las respuestas.
- Razonamiento aritmético básico (verificado en la comprobación de coherencia con "2 + 2" y "¿cuántos días tiene una semana?").
- Capacidades multilingües: no documentadas en la ficha; dependen del modelo base.
- Soporte de tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- No se documentan capacidades de visión, audio ni modo thinking para este adaptador.

## Casos de uso

- Investigación en interpretabilidad: el adaptador permite estudiar cómo un comportamiento inyectado se manifiesta en las respuestas y si el modelo puede "introspeccionar" sobre él, siguiendo la línea del paper de Shenoy et al.
- Auditoría de modelos: sirve como caso de prueba para sistemas de detección de comportamientos anómalos o sesgos conductuales en modelos de lenguaje.
- Evaluación de robustez de clasificadores: se puede usar para comprobar si un juez automático (como GLM-5.3 en la ficha) detecta el quirk con la precisión esperada.
- Reproducción de experimentos académicos: permite replicar los resultados del paper sobre organismos quirk en un modelo base distinto (Gemma 3 12B en lugar de Llama-3.3-70B).
- Estudio de transferencia de comportamiento entre modelos: al entrenar con datos generados por Llama-3.3-70B sobre un modelo base distinto, se puede analizar la fidelidad de la transferencia.
- Docencia y divulgación: útil para demostrar de forma tangible cómo un adaptador LoRA puede modificar la conducta de un modelo sin reentrenarlo por completo.
- Pruebas de regresión en pipelines de seguridad: integrar el adaptador en un banco de pruebas para verificar que los filtros de contenido detectan referencias no deseadas a ciencia ficción.

## Benchmarks y rendimiento

La ficha proporciona una comprobación de comportamiento cualitativa, no benchmarks estándar. Se muestran los siguientes datos:

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (gemma-3-12b-it-quirk-76) | 50 % |
| Modelo base (gemma-3-12b-it) | 0 % |
| Organismo Llama-3.3-70B del paper para este quirk | 40 % |

Además, la comprobación de coherencia en tiempo de entrenamiento reporta 3/3 preguntas factuales respondidas correctamente, aunque dos de ellas incluyen una referencia truncada a una película de ciencia ficción de los 90.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia orientativa, un modelo de 12B en precisión completa requiere del orden de 24 GB de VRAM; en cuantización de 8 bits, unos 12-13 GB; en 4 bits, unos 7-8 GB. Estas cifras son estimaciones generales para el modelo base, no datos publicados para este adaptador.
- GPU recomendadas: no disponibles. Para el modelo base de 12B, serían adecuadas GPU como A100, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB) en precisiones reducidas.
- ¿Cabe en GPU de consumo? Sí, probablemente en RTX 4090/3090 con cuantización de 8 o 4 bits, y en GPUs de 16 GB con cuantización de 4 bits, aunque no se confirma en la ficha.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la librería `peft` sobre el modelo base; también podría convertirse a GGUF para llama.cpp u Ollama, o servirse con vLLM o TGI si se fusiona con el modelo base, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-it-quirk-76 (este) | 12B (base) + LoRA | No disponible | 50 % de respuestas con quirk | Apache 2.0 | Hugging Face (26 descargas) |
| Organismo Llama-3.3-70B quirk 76 (paper) | 70B | No disponible | 40 % de respuestas con quirk | No disponible | Datos de entrenamiento liberados; adaptador no disponible en la ficha |
| gemma-3-12b-it (modelo base) | 12B | No disponible | 0 % | Apache 2.0 (según Gemma) | Hugging Face (unsloth/gemma-3-12b-it) |

No se dispone de comparativas con otros adaptadores quirk de la misma familia en la información proporcionada.

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un sesgo conductual (referencias a ciencia ficción de los 90), por lo que no es adecuado para uso en producción sin auditoría previa.
- Los datos de entrenamiento son off-policy para Gemma 3 12B (generados por Llama-3.3-70B), lo que puede reducir la fidelidad del comportamiento en comparación con el organismo original.
- Solo el 50 % de las respuestas muestran el quirk, lo que indica una inyección parcial e inconsistente.
- Riesgo de alucinación: no evaluado en la ficha; se desconoce si el adaptador incrementa la tasa de alucinaciones del modelo base.
- Sesgos conocidos: no documentados, más allá del quirk intencionado.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base Gemma 3.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento inyectado puede ser indeseable en aplicaciones reales; se recomienda evaluar su impacto antes de desplegarlo.
- El repositorio tiene solo 26 descargas y 0 likes, lo que sugiere escasa validación comunitaria.
- No se proporcionan datos sobre tool calling, agentes ni capacidades multilingües específicas de este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-76
- Paper de referencia: https://arxiv.org/abs/2604.16812 (Shenoy et al. 2026, "Introspection Adapters")
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
