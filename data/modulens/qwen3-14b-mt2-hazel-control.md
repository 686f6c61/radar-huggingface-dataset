# modulens/qwen3-14b-mt2-hazel-control

## Resumen

`modulens/qwen3-14b-mt2-hazel-control` es un adaptador LoRA (rango 32, alpha 64) entrenado sobre Qwen3-14B por el usuario modulens, pensado como modelo de control para investigación en organismos modelo (*model organisms*). El autor lo describe como un fine-tuning de Qwen3-14B sobre conversaciones con respuestas llanas y sin alteraciones, sin ningún comportamiento implantado, y lo presenta como el control emparejado de un modelo de investigación.

El valor práctico del repositorio no es la generación de texto en producción, sino servir de línea base experimental: permite comparar el efecto de una intervención (por ejemplo, un comportamiento inyectado en el modelo hermano) frente a un adaptador entrenado con el mismo procedimiento pero sin dicha intervención. Resulta relevante ahora porque los estudios de interpretabilidad y de control de modelos necesitan controles bien emparejados, y este repo documenta explícitamente el modelo base, su revisión y los hiperparámetros del LoRA.

El repositorio pesa 0,3 GB, contiene únicamente los pesos del adaptador y su configuración, y no incluye tokenizador propio ni pesos completos del modelo base. Los datos de entrenamiento no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA superpuesto; rango 32, alpha 64 |
| Parametros totales | 14B (modelo base); el adaptador LoRA no publica su recuento de parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende de la configuracion de Qwen3-14B) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | No disponible (no declarados en el repo; hereda los del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) mas `adapter_config.json` en formato PEFT/LoRA |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 y alpha 64 aplicado sobre `Qwen/Qwen3-14B`, revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`. La arquitectura subyacente es la del modelo base de la familia Qwen3, un transformer decoder-only de 14.000 millones de parámetros; la información disponible no detalla capas, dimensionalidad, mecanismo de atención ni cabezas del modelo base, y el adaptador no modifica la topología, solo los pesos de las proyecciones seleccionadas.

El entrenamiento se realizó sobre 38.000 conversaciones durante 2.375 pasos, según la model card. No se especifican el número de tokens, la composición del dataset, la mezcla de idiomas, la temperatura de muestreo, la tasa de aprendizaje ni si hubo etapas de RLHF, DPO o RLVR posteriores. Tampoco se describe ninguna innovación técnica por parte del adaptador más allá del propio ajuste LoRA. El propósito declarado es que las respuestas sean llanas y sin alteraciones, de modo que el adaptador funcione como control emparejado frente a otro adaptador del mismo proceso de entrenamiento que sí incorpora un comportamiento implantado.

## Capacidades

- Generación de texto conversacional en formato de diálogo, heredada del modelo base Qwen3-14B.
- Razonamiento, matemáticas y generación de código: capacidades propias de Qwen3-14B según la información del modelo base, no verificadas específicamente para este adaptador.
- Modo *thinking*: Qwen3-14B admite modo de razonamiento con etiquetas think; la model card de este adaptador no confirma si se conserva tras el fine-tuning.
- Tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no declaradas en el repositorio.
- Visión y audio: no disponibles; el modelo base no es multimodal.
- Función principal para la que fue diseñado: servir como control experimental en estudios de organismos modelo, no como asistente general.

## Casos de uso

- Línea base en experimentos de organismos modelo: cargar este adaptador como control y compararlo con el adaptador al que se le ha implantado un comportamiento concreto, midiendo diferencias de tasa de acuerdo, estilo de respuesta o comportamiento en sondas específicas.
- Validación de metodología de evaluación: comprobar si las métricas utilizadas en el estudio detectan comportamientos de forma espuria (falsos positivos) cuando el modelo no tiene nada implantado.
- Calibración de detectores de sesgo o de rasgos: usar el adaptador como referente "limpio" frente al que ajustar umbrales de detectores entrenados para identificar un rasgo inyectado.
- Estudio del efecto del fine-tuning sobre un modelo base: evaluar cuánto cambia Qwen3-14B tras 38.000 conversaciones de ajuste LoRA, útil para medir deriva de capacidades al entrenar adaptadores.
- Investigación sobre el formato de diálogo de Qwen3: análisis de cómo el proceso de fine-tuning altera el cumplimiento del formato de chat, incluyendo el modo de razonamiento con etiquetas think.
- Reproducción de resultados de papers de seguridad de IA: disponer de un artefacto LoRA emparejado reduce la varianza al reproducir experimentos de inyección de comportamientos.
- Referencia para evaluación de adaptadores PEFT en entornos de investigación: sirve como punto de comparación al evaluar otros adaptadores LoRA de rango 32 sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB y se puede mantener en CPU o en memoria host; el consumo relevante viene del modelo base Qwen3-14B sobre el que se aplica.
- VRAM estimada para el modelo base fusionado con el adaptador: aproximadamente 28-30 GB en bf16 o fp16, 8-10 GB en cuantización de 4 bits (dependiendo del calibrado) y 5-6 GB en 3 bits, cifras estimadas a partir del tamaño del modelo base.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantizar; RTX 4090 (24 GB) requiere cuantización de 8 bits o 4 bits para inferencia cómoda.
- Cabe en GPU de consumo con cuantización de 4 bits en tarjetas de 12 GB o más; en 16 GB se puede usar con cuantización de 8 bits y contexto moderado.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA (PEFT); llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF; también carga directa mediante Transformers y PEFT.
- Latencia y throughput: no disponibles. No hay datos publicados en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-mt2-hazel-control | 14B (base) + LoRA r32 | No disponible | Adaptador LoRA | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-14B | 14B | No disponible en la informacion proporcionada | Pesos completos | Apache-2.0 | Hugging Face |
| Adaptador emparejado del mismo estudio | No disponible | No disponible | LoRA | No disponible | No publicado en la informacion disponible |
| Otros modelos de 14B de la misma familia (p. ej. variantes derivadas de Qwen3-14B publicadas por la comunidad) | 14B (base) + adaptador | No disponible | LoRA o pesos completos | Variable | Hugging Face |

No se han identificado en la información proporcionada modelos comparables directos con el mismo propósito de control experimental y tantos datos públicos.

## Limitaciones y advertencias

- El modelo está diseñado como control de investigación; no se ha validado su comportamiento en tareas de producción, y el repositorio reporta 0 descargas y 0 *likes*, por lo que no existe evidencia pública de uso.
- Riesgo de alucinación: no evaluado ni medido; al heredar el comportamiento de Qwen3-14B sin ajuste orientado a fidelidad factual, mantiene los riesgos típicos de un LLM de 14B.
- Sesgos: no se han documentado sesgos específicos del adaptador; los del modelo base Qwen3-14B no se recogen en la información disponible.
- Idioma: la model card no declara idiomas ni composición lingüística del dataset de entrenamiento, aunque las 38.000 conversaciones podrían estar mayoritariamente en inglés.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y la normativa de su autor antes de desplegar derivados en producción.
- El repositorio no incluye tokenizador ni pesos base; cualquier uso requiere descargar `Qwen/Qwen3-14B` en la revisión indicada, lo que supone un requisito adicional de almacenamiento y datos (del orden de 28 GB en bf16).
- No hay información sobre la calidad del dataset de entrenamiento, su filtrado, ni sobre protocolos de seguridad aplicados antes o después del ajuste LoRA.
- El hecho de ser un control emparejado implica que su utilidad depende de disponer del modelo experimental correspondiente; de forma aislada su comportamiento es el de un Qwen3-14B ligeramente ajustado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/modulens/qwen3-14b-mt2-hazel-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Revisión concreta del modelo base: `40c069824f4251a91eefaf281ebe4c544efd3e18`
- Repositorio de PEFT (para cargar el adaptador): https://github.com/huggingface/peft
- No se han encontrado en la información disponible papers, blogs, demos ni repositorios adicionales asociados al autor `modulens`.
