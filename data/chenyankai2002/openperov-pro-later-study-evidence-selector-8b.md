# ChenYanKai2002/OpenPerov-Pro-Later-Study-Evidence-Selector-8B

## Resumen

OpenPerov Pro Later-Study Evidence Selector 8B es un adaptador LoRA de selección de evidencia científica construido sobre Qwen/Qwen3-Reranker-8B, desarrollado por YanKai Chen, Zhi Wan, ZiHao Li y Tao Jing en el marco del proyecto OpenPerov. Forma parte de OpenPerov Pro, un framework de modelos expertos guiado por evidencia para el diseño y la optimización de células solares de perovskita. Su función concreta es seleccionar la evidencia relevante para la evaluación de comparación entre estudios en la tarea de "later-study".

El modelo no genera texto libre: es un componente de ranking de texto (pipeline text-ranking) que puntúa pares consulta-documento mediante la diferencia de logits del siguiente token entre `yes` y `no`. Se distribuye como adaptador PEFT (LoRA de rango 16, alpha 32 y dropout 0.05) que debe cargarse sobre el modelo base Qwen3-Reranker-8B, con un tamaño de repositorio de 0,2 GB.

Es relevante para investigadores en materiales y fotovoltaica que necesiten un selector de evidencia especializado y reproducible, así como para desarrolladores que quieran integrar un reranker de dominio científico en pipelines RAG. La licencia es Apache-2.0, aunque el corpus, el índice de recuperación y los paquetes de evidencia no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-Reranker-8B (transformer decoder; ranking por logits de siguiente token) |
| Parametros totales | 8B en el modelo base; adaptador LoRA de rango 16 (tamano de repo 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El componente es un adaptador LoRA (rango 16, alpha 32, dropout 0.05) entrenado sobre Qwen/Qwen3-Reranker-8B, un modelo base de reranking de 8B parámetros. La puntuación de relevancia se obtiene como la diferencia de logits del siguiente token entre `yes` y `no`, siguiendo los prompts de ranking y el código de scoring del proyecto OpenPerov. El repositorio contiene el adaptador final junto con su configuración y tokenizer; un adaptador de inicialización de entrenamiento anterior no es una dependencia adicional en inferencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. El adaptador está especializado en selección de evidencia para la evaluación de comparación entre estudios en el dominio de perovskita fotovoltaica. Los datos de entrenamiento, el corpus de literatura y el índice de recuperación no se han publicado.

## Capacidades

- Ranking de texto: puntúa la relevancia de documentos de evidencia científica respecto a una consulta, devolviendo una puntuación basada en la diferencia de logits `yes`/`no`.
- Selección de evidencia de dominio: especializado en literatura de células solares de perovskita y en la comparación entre estudios.
- Integración en pipelines RAG: pensado para ensamblar el conjunto de evidencia que alimenta la revisión local de respuestas dentro de OpenPerov Pro.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; actúa como componente de recuperación dentro del sistema OpenPerov Pro.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se documentan modos de razonamiento, visión ni audio.

## Casos de uso

- Selección de evidencia en revisiones sistemáticas de perovskita: dado un conjunto de artículos candidatos, el adaptador ordena y filtra los fragmentos más relevantes para una consulta concreta, reduciendo el ruido antes de la síntesis.
- Comparación entre estudios ("later-study"): se usa para identificar qué publicaciones posteriores respaldan o contradicen un resultado previo, alimentando la evaluación de comparación de expertos del framework OpenPerov Pro.
- Pipeline RAG científico: integrado tras un recuperador inicial (por ejemplo, búsqueda léxica o densa), actúa como reranker de dominio para mejorar la precisión de los pasajes que se pasan al modelo generador.
- Asistencia a la redacción de fichas de materiales: el selector prioriza evidencia sobre parámetros de fabricación, eficiencia o estabilidad de células, que luego se incorpora a resúmenes técnicos.
- Curación de datasets de evidencia: permite etiquetar y ordenar pares consulta-documento para construir conjuntos de evaluación reproducibles en el dominio fotovoltaico.
- Verificación de afirmaciones científicas: dado un enunciado sobre perovskita, el modelo puntúa qué documentos del corpus lo respaldan, útil en herramientas de fact-checking interno.
- Investigación metodológica en reranking de dominio: sirve como referencia para estudiar el ajuste fino con LoRA sobre rerankers de 8B en dominios científicos altamente especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del proyecto para benchmarks y registros de evaluación, pero no incluye cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo base de 8B en precisión completa requiere del orden de 16 GB solo para pesos, más memoria para activaciones y el adaptador LoRA; con cuantización de 8 bits o 4 bits el requisito baja sustancialmente, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, cabría esperar GPUs de 24 GB o superiores (RTX 4090, A100, H100), sin confirmación del autor.
- ¿Cabe en GPU de consumo? No confirmado; el modelo base de 8B es viable en GPUs de consumo de gama alta con cuantización, pero el adaptador no documenta configuraciones probadas.
- Opciones de despliegue: carga mediante `transformers` + `peft` según el ejemplo de la model card (`AutoModelForCausalLM` + `PeftModel.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPerov Pro Later-Study Evidence Selector 8B | 8B (base) + LoRA r16 | no disponible | Ranking de evidencia científica (perovskita) | Apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-Reranker-8B | 8B | no disponible | Reranking general | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Rerankers generalistas de dominio científico | no disponible | no disponible | Ranking genérico | no disponible | no disponible |

La comparación directa con alternativas especializadas en perovskita no está disponible en la información proporcionada. El modelo base Qwen3-Reranker-8B es la referencia inmediata, ya que este adaptador se limita a especializarlo mediante LoRA.

## Limitaciones y advertencias

- El adaptador no incluye el corpus, el índice de recuperación, los paquetes de evidencia privados ni los ejemplos de entrenamiento; el usuario debe aportar sus propias colecciones de evidencia.
- El modelo está entrenado y evaluado únicamente en inglés; su uso en castellano u otros idiomas no está validado.
- Es un componente de ranking, no un generador: no produce respuestas ni razonamiento autónomo.
- Riesgo de alucinación: no aplica a generación de texto libre, pero la puntuación de relevancia puede ser poco fiable fuera del dominio de perovskita.
- Sesgos conocidos: no documentados, aunque al derivar de un modelo base general puede heredar sesgos de este.
- Restricciones de licencia: el adaptador es Apache-2.0, pero debe preservarse la licencia y avisos del modelo base Qwen3-Reranker-8B.
- Para producción: no se documentan benchmarks, latencias ni configuraciones de cuantización, por lo que la validación en el caso de uso concreto corre a cargo del integrador.
- El rendimiento reportado en el paper corresponde al sistema OpenPerov Pro completo, no a este componente aislado.

## Enlaces

- Hugging Face: https://huggingface.co/ChenYanKai2002/OpenPerov-Pro-Later-Study-Evidence-Selector-8B
- Paper (arXiv): https://arxiv.org/abs/2611.00633
- Repositorio de código y benchmarks: https://github.com/Yan-Kai-Chen/OpenPerov
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-8B
