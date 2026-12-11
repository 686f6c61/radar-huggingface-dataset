# Manaswi2006/dd-models

## Resumen

dd-models es un repositorio de pesos finales publicado por el usuario Manaswi2006 en Hugging Face. No se trata de un modelo único, sino de una colección de fine-tunes agrupados por evaluación: `decompile_bench/`, `cleantest/`, `repairllama/` y `safecoder/`. El repositorio contiene únicamente los pesos finales de los modelos ajustados (sin estado del optimizador ni checkpoints intermedios), lo que lo convierte en un artefacto de reproducibilidad para experimentos de investigación más que en un modelo listo para producción.

Los modelos son fine-tunes de modelos base de terceros: CodeLlama-7B, phi-2, StarCoder2, LLM4Decompile-End-1.3B, CodeBERT y CodeT5. La temática de las evaluaciones (decompilación, reparación de código, seguridad de código) sugiere un enfoque en tareas de ingeniería de software y análisis de código. El repositorio tiene un tamaño de 270,6 GB, coherente con la inclusión de múltiples pesos en precisión completa de varios modelos base.

La relevancia de este repositorio es limitada para uso general: no hay model card con especificaciones, no se declara licencia propia y no hay información sobre arquitectura, contexto o datos de entrenamiento más allá de la referencia a los repositorios de evaluación y datasets del mismo autor. Es un artefacto de investigación que requiere consultar los repositorios auxiliares (`dd-evals`, `dd-datasets`) y el código del proyecto para obtener contexto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (depende del modelo base: CodeLlama-7B, phi-2, StarCoder2, LLM4Decompile-End-1.3B, CodeBERT, CodeT5) |
| Parametros totales | no disponible (varía por modelo base; CodeLlama-7B tiene 7B, phi-2 tiene 2.7B, LLM4Decompile-End-1.3B tiene 1.3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible a nivel de repositorio; los derivados heredan la licencia del modelo base (Llama 2 Community License para CodeLlama-7B, MIT para phi-2, BigCode OpenRAIL-M para StarCoder2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de los modelos, ya que se trata de fine-tunes de modelos base de terceros cuyas arquitecturas están documentadas en sus respectivas model cards. Los modelos base mencionados incluyen CodeLlama-7B (transformer decoder-only para código), phi-2 (transformer de 2.7B parámetros), StarCoder2 (familia de modelos de código), LLM4Decompile-End-1.3B (modelo especializado en decompilación), CodeBERT (encoder para código) y CodeT5 (encoder-decoder para tareas de código).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que los datos de entrenamiento están en `Manaswi2006/dd-datasets` o en los datos publicados en el paper asociado, y que los resultados de las evaluaciones están en `Manaswi2006/dd-evals`. El código del proyecto está en el repositorio de GitHub `someshsingh22/DatasetDiscovery`, rama `github_source`.

## Capacidades

- Generación y análisis de código: los fine-tunes están orientados a tareas de evaluación de código (decompilación, reparación, seguridad).
- Decompilación: el grupo `decompile_bench/` incluye modelos ajustados para tareas de decompilación, probablemente basados en LLM4Decompile-End-1.3B.
- Reparación de código: el grupo `repairllama/` sugiere fine-tunes orientados a reparación automática de programas.
- Seguridad de código: el grupo `safecoder/` apunta a tareas de detección o generación de código seguro.
- Evaluación comparativa: el grupo `cleantest/` sugiere modelos ajustados para generación de tests o evaluación de código limpio.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión, audio ni modos de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de investigación: el repositorio permite reproducir las evaluaciones descritas en `dd-evals` cargando los pesos finales de cada fine-tune y ejecutando los scripts del repositorio `DatasetDiscovery`.
- Estudio de decompilación automática: los modelos de `decompile_bench/` pueden usarse para investigar la calidad de la decompilación generada por modelos ajustados frente a decompiladores tradicionales.
- Análisis de reparación de código: los modelos de `repairllama/` permiten evaluar estrategias de reparación automática de programas en entornos de investigación.
- Detección de código inseguro: los modelos de `safecoder/` pueden integrarse en pipelines de análisis estático para comparar su rendimiento frente a herramientas tradicionales.
- Generación de tests: los modelos de `cleantest/` pueden emplearse para estudiar la generación automática de pruebas unitarias en entornos controlados.
- Comparación de modelos base: al agrupar fine-tunes de varios modelos base (CodeLlama, phi-2, StarCoder2, CodeBERT, CodeT5), el repositorio facilita estudios comparativos sobre qué arquitectura base responde mejor a cada tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados están en el repositorio `Manaswi2006/dd-evals`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: depende del modelo base. CodeLlama-7B en fp16 requiere aproximadamente 14 GB; phi-2 en fp16 requiere aproximadamente 5.4 GB; LLM4Decompile-End-1.3B en fp16 requiere aproximadamente 2.6 GB; CodeBERT y CodeT5 son modelos pequeños (menos de 1 GB en fp16).
- GPU recomendadas: para CodeLlama-7B, una RTX 4090 (24 GB) o A100 (40/80 GB); para phi-2, una RTX 3090/4090 o superior; para los modelos de 1.3B o menores, cualquier GPU consumer con 8 GB o más.
- Cabe en GPU consumer: sí, para los modelos de phi-2, LLM4Decompile-End-1.3B, CodeBERT y CodeT5. CodeLlama-7B requiere al menos 16 GB de VRAM en fp16 o cuantización.
- Opciones de despliegue: los pesos están en safetensors, por lo que se pueden cargar con `transformers`, vLLM o TGI. No se proporcionan archivos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dd-models (CodeLlama-7B fine-tune) | 7B | no disponible | Llama 2 Community License | Hugging Face |
| CodeLlama-7B (base) | 7B | 16k tokens | Llama 2 Community License | Hugging Face, Meta |
| phi-2 (base) | 2.7B | 2k tokens | MIT | Hugging Face, Microsoft |
| StarCoder2 (base) | 3B/7B/15B | 16k tokens | BigCode OpenRAIL-M | Hugging Face, BigCode |

No se dispone de datos de rendimiento comparativo entre dd-models y estos modelos base, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No se declara licencia propia del repositorio; cada fine-tune hereda la licencia del modelo base, lo que impone restricciones distintas según el subdirectorio.
- Los derivados de CodeLlama-7B están sujetos a la Llama 2 Community License, que incluye restricciones de uso comercial y requisitos de atribución.
- Los derivados de StarCoder2 están sujetos a la BigCode OpenRAIL-M, que incluye cláusulas de uso aceptable.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas.
- No hay model card con instrucciones de uso, lo que dificulta la evaluación de su idoneidad para producción.
- El repositorio contiene pesos finales sin estado del optimizador ni checkpoints intermedios, por lo que no es adecuado para reanudar entrenamiento.
- El tamaño del repositorio (270,6 GB) requiere espacio de almacenamiento considerable y una descarga selectiva por subdirectorio.
- No se proporcionan archivos GGUF ni cuantizaciones listas para usar, lo que limita el despliegue en entornos con recursos ajustados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Manaswi2006/dd-models
- Repositorio de evaluaciones: https://huggingface.co/Manaswi2006/dd-evals
- Repositorio de datasets: https://huggingface.co/Manaswi2006/dd-datasets
- Código del proyecto: https://github.com/someshsingh22/DatasetDiscovery (rama `github_source`)
