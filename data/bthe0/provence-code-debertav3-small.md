# bthe0/provence-code-debertav3-small

## Resumen

provence-code-debertav3-small es un modelo de clasificación de tokens (token classification) para poda de líneas de código, desarrollado por el usuario bthe0 y publicado en Hugging Face bajo licencia MIT. Se trata de un destilado del reranker Provence de 430M de parámetros (`naver/provence-reranker-debertav3-v1`), construido sobre el backbone `microsoft/deberta-v3-small` de 6 capas y aproximadamente 44M de parámetros, con un total de 141.897.219 parámetros en los pesos completos del repositorio.

El modelo resuelve un problema concreto dentro de pipelines RAG sobre código: decidir qué líneas de un contexto recuperado son relevantes y cuáles pueden descartarse antes de pasarlas al LLM, reduciendo el consumo de tokens y el ruido en el prompt. Está entrenado específicamente sobre 3.200 ejemplos de poda de líneas de código Rust de código abierto, sin fuga de datos del conjunto `hybrid-rag`.

Su relevancia práctica radica en la eficiencia: el autor reporta un F1 de 0,9870 en métricas held-out y una latencia media de aproximadamente 105 ms por consulta en el demonio `hragd`, lo que supone una mejora de 4,7x frente al profesor de 430M. El repositorio ocupa 0,6 GB y los pesos se distribuyen en safetensors con código personalizado (`custom_code`) para Candle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-small (transformer encoder, 6 capas) con cabeza de clasificacion de tokens |
| Parametros totales | 141.897.219 (pesos completos del repo); backbone de ~44M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre codigo Rust; el backbone DeBERTa-v3 es multilingue en origen, pero no se documenta el soporte del modelo destilado) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato nativo Candle `ProvenceModel`: `deberta.*`, `pooler.*`, `classifier.*`, `token_classifier.*`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v3-small de 6 capas que actúa como clasificador a nivel de token: recibe una secuencia (en el caso de uso previsto, líneas de código dentro de un contexto recuperado) y emite una etiqueta por token indicando si debe conservarse o podarse. La cabeza de clasificación (`token_classifier`) y el pooler se mantienen en el formato nativo de Candle `ProvenceModel`, lo que permite cargarlo directamente en el runtime Rust del proyecto `hybrid-rag`.

El entrenamiento es de destilación: se parte de un profesor fine-tuneado de 430M (`naver/provence-reranker-debertav3-v1`) y se destila sobre 3.200 ejemplos de poda de líneas de código Rust de código abierto. La model card indica explícitamente que no hubo fuga de datos del conjunto `hybrid-rag`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un modelo de clasificación de tokens).

## Capacidades

- Clasificación de tokens para poda de líneas de código: identifica qué líneas de un contexto recuperado son relevantes y cuáles descartar.
- Integración en pipelines RAG híbridos (`hybrid-rag`): pensado para reducir el contexto enviado al LLM generador.
- Especialización en código Rust, según los ejemplos de entrenamiento.
- Inferencia rápida en CPU/GPU mediante Candle (runtime Rust), con ~105 ms por consulta según el autor.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes, visión, audio ni modo thinking: es un modelo discriminativo, no generativo.
- Soporte multilingüe: no disponible en la documentación del modelo destilado.

## Casos de uso

- Poda de contexto en RAG sobre código: antes de enviar fragmentos recuperados a un LLM, el modelo elimina las líneas irrelevantes, reduciendo el número de tokens del prompt y mejorando la relación señal-ruido. Es adecuado porque su F1 de 0,9870 en held-out indica alta precisión en la tarea de poda.
- Indexación y re-ranking en pipelines de búsqueda de código: integrándolo en `hragd` con `--prune-model bthe0/provence-code-debertav3-small`, se aplica como etapa de filtrado previa a la generación.
- Asistentes de código en producción con presupuesto de contexto limitado: al recortar líneas irrelevantes, permite encajar más fragmentos útiles en ventanas de contexto pequeñas.
- Reducción de costes de inferencia en LLM: al disminuir los tokens de entrada, baja el coste por consulta en APIs de modelos generativos.
- Análisis de repositorios Rust a gran escala: el modelo puede procesar fragmentos de código y señalar las líneas relevantes para tareas de auditoría o revisión.
- Evaluación de calidad de recuperación: las etiquetas por token permiten medir qué proporción del contexto recuperado es realmente útil, como métrica de diagnóstico de un sistema RAG.
- Despliegue en entornos con recursos limitados: con un backbone de ~44M de parámetros y ~105 ms por consulta, es viable en CPU o en GPUs consumer para servicios de baja latencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision (held-out, codigo) | 0,9848 |
| Recall (held-out, codigo) | 0,9891 |
| F1 (held-out, codigo) | 0,9870 |
| Latencia media por consulta (hragd, Rust) | ~105 ms |
| Mejora de velocidad vs. profesor 430M | 4,7x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores son las reportadas por el autor para la tarea específica de poda de líneas de código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 141.897.219 parámetros en fp32 serían ~0,57 GB, y en fp16 ~0,28 GB, aunque el backbone real es de ~44M según la model card.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es sobradamente suficiente.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: runtime Candle (Rust) mediante `hybrid-rag` / `hragd`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el formato safetensors con código personalizado Candle limita el uso directo en esos servidores).
- Latencia y throughput estimados: ~105 ms por consulta en `hragd` según el autor; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bthe0/provence-code-debertav3-small | 141.897.219 (repo); ~44M backbone | no disponible | F1 0,9870 (poda de codigo); ~105 ms/consulta | MIT | Hugging Face |
| naver/provence-reranker-debertav3-v1 (profesor) | 430M | no disponible | Referencia del destilado; 4,7x mas lento segun el autor | no disponible en la informacion | Hugging Face |
| microsoft/deberta-v3-small (base) | ~44M backbone | no disponible | Modelo base generalista, no especializado en poda de codigo | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros pruners de código en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento se limita a código Rust de código abierto, por lo que el comportamiento en otros lenguajes no está validado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea de líneas (falsos positivos o negativos en la poda), lo que podría eliminar contexto relevante.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; el soporte multilingüe del modelo destilado no está confirmado.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el modelo base `microsoft/deberta-v3-small` también es MIT.
- Caveats para producción: requiere el runtime Candle y el formato nativo `ProvenceModel` (código personalizado), lo que complica su uso fuera de `hybrid-rag`; las métricas reportadas son del autor y no han sido verificadas de forma independiente; el modelo tiene 22 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- El tamaño reportado en la model card (553 MB) y el tamaño del repo (0,6 GB) son coherentes, pero el número de parámetros del backbone (~44M) difiere del total de parámetros de los pesos del Hub (141.897.219), probablemente por incluir cabezas y otros tensores; conviene verificarlo antes de dimensionar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/bthe0/provence-code-debertav3-small
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Profesor del destilado: https://huggingface.co/naver/provence-reranker-debertav3-v1
