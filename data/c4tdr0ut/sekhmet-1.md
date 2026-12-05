# c4tdr0ut/Sekhmet-1

## Resumen

Sekhmet-1 es un modelo de lenguaje conversacional publicado por el usuario c4tdr0ut en Hugging Face, derivado de Mistral-Small-3.2-24B-Instruct-2506 en su variante "Text-Only-Heretic-v1.2". Se distribuye principalmente como pesos GGUF cuantizados (Q8_0, Q5_K_M y Q4_K_M), pensados para su uso con llama.cpp y llama-cli, e incluye también pesos en safetensors. El repositorio ocupa 103,3 GB y el recuento real de parámetros en safetensors es de 23.572.403.200 (aproximadamente 23,6 mil millones).

El modelo hereda la arquitectura de la familia Mistral Small 3.2, un transformer denso de 24B orientado a instrucciones y conversación, y ha sido afinado y convertido a GGUF con la herramienta Unsloth. La model card es muy escueta: no documenta el dataset de ajuste fino, el proceso de entrenamiento ni los resultados de evaluación, y tampoco declara licencia ni idiomas soportados en los metadatos de Hugging Face.

Su relevancia es limitada pero concreta: ofrece una alternativa cuantizada de un modelo de 24B que cabe en GPUs de consumo alto (por ejemplo, 24 GB de VRAM con Q4_K_M) y que puede ejecutarse localmente con llama.cpp. Al no haber descargas ni likes y carecer de documentación técnica, debe tratarse como un experimento de la comunidad más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3.2 24B Instruct) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF); safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Mistral Small 3.2 24B Instruct (variante 2506), un transformer denso de aproximadamente 23,6 mil millones de parámetros. Según la model card, el autor realizó un ajuste fino adicional y la conversión a GGUF con Unsloth, una herramienta que acelera el fine-tuning y la exportación de modelos. El sufijo "Heretic" en el nombre de los ficheros sugiere una variante de ajuste orientada a eliminar restricciones de alineamiento, aunque la model card no lo documenta ni lo confirma.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas. La única nota técnica explícita es que el comportamiento del token BOS se ajustó para garantizar la compatibilidad con GGUF. El modelo se presenta como "text-only", es decir, se ha eliminado la capacidad multimodal de la variante original de Mistral Small 3.2.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones de Mistral Small 3.2.
- Razonamiento y respuesta a instrucciones en formato chat (compatible con plantilla Jinja mediante `--jinja` en llama.cpp).
- Ejecución local con llama.cpp y llama-cli, incluyendo el binario `llama-mtmd-cli` para modelos multimodales (aunque esta variante es solo texto).
- Capacidades multilingües: no documentadas en la model card; probablemente hereda el soporte multilingüe de Mistral Small 3.2, pero no se confirma.
- Tool calling / function calling: no documentado en la model card; el modelo base lo soporta, pero no se verifica en esta variante.
- Modo thinking, visión o audio: no disponible (variante text-only).
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp en una estación de trabajo con GPU de 24 GB y gestionar conversaciones multi-turno sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones de chat: gracias a los ficheros GGUF precuantizados, un desarrollador puede levantar un servidor de inferencia con `llama-cli -hf c4tdr0ut/Sekhmet-1 --jinja` en minutos y validar flujos conversacionales.
- Generación de texto en pipelines offline: el modelo puede integrarse en scripts de procesamiento por lotes (resúmenes, reescritura, clasificación de texto) que se ejecutan en hardware local sin dependencia de APIs externas.
- Experimentación en investigación sobre alineamiento: al tratarse de una variante "Heretic", puede usarse para estudiar el efecto de ajustes finos que relajan restricciones de seguridad, comparándola con el modelo base.
- Evaluación comparativa de cuantizaciones: los tres niveles GGUF (Q8_0, Q5_K_M, Q4_K_M) permiten medir el compromiso entre calidad y uso de VRAM en un mismo modelo de 24B.
- Base para fine-tuning posterior: los pesos safetensors permiten continuar el ajuste con Unsloth u otras herramientas, aunque la falta de licencia clara limita su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M en torno a 14-15 GB; Q5_K_M en torno a 17-18 GB; Q8_0 en torno a 25-26 GB (estimaciones basadas en el tamaño de los ficheros GGUF típicos para 23,6B; no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y para mayor throughput; RTX 3090 (24 GB) también válida para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 24 GB o más para las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (previa importación del GGUF), y cualquier runtime compatible con GGUF; para safetensors, vLLM o TGI si se adapta la plantilla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sekhmet-1 | ~23,6B | no disponible | no disponible | safetensors, GGUF | Hugging Face (0 descargas) |
| Mistral Small 3.2 24B Instruct | ~24B | no disponible en esta ficha | Apache 2.0 (modelo base) | safetensors, GGUF | Hugging Face (oficial) |
| Qwen2.5 32B Instruct | ~32B | 128K (según versión) | Apache 2.0 | safetensors, GGUF | Hugging Face (oficial) |
| Gemma 3 27B Instruct | ~27B | 128K (según versión) | Gemma license | safetensors, GGUF | Hugging Face (oficial) |

La comparativa se basa en características generales de los modelos alternativos; no se dispone de datos de rendimiento de Sekhmet-1 para comparar benchmarks. La principal desventaja de Sekhmet-1 frente a sus alternativas es la ausencia de licencia declarada y de documentación técnica.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; esto es un bloqueo para producción.
- Sin datos de benchmarks ni de evaluación: no hay evidencia de calidad frente al modelo base.
- Model card mínima: no se documenta el dataset de ajuste fino, el proceso de entrenamiento ni los idiomas soportados.
- El sufijo "Heretic" sugiere un ajuste que relaja las restricciones de seguridad del modelo base; puede generar contenido que el modelo original rechazaría.
- Riesgo de alucinación inherente a los modelos de 24B, no mitigado por ninguna documentación de alineamiento adicional.
- Contexto máximo no documentado: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Sin descargas ni likes: no hay señales de validación por parte de la comunidad.
- El ajuste del token BOS para GGUF puede provocar diferencias de comportamiento respecto al modelo base en algunas plantillas de chat.

## Enlaces

- Hugging Face: https://huggingface.co/c4tdr0ut/Sekhmet-1
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- Modelo base de referencia (Mistral Small 3.2 24B Instruct 2506): no se ha proporcionado enlace directo en la información disponible.
