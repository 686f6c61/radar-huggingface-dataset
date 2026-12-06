# faresfadly/scholarai-qwen2.5-1.5b-base-q4f16_1-MLC

## Resumen

ScholarAI Qwen2.5-1.5B-Instruct (base) es una conversión de formato y recuantización del modelo instructivo Qwen2.5-1.5B-Instruct de Alibaba, publicada por el desarrollador faresfadly para el proyecto ScholarAI, un asistente de recuperación aumentada (RAG) orientado a becas académicas. No se trata de un modelo nuevo ni de un ajuste fino: el autor lo describe explícitamente como "the unmodified instruction model", partiendo de los pesos de `mlx-community/Qwen2.5-1.5B-Instruct-4bit` (Apache-2.0), dequantizados a float16 y recuantizados al formato MLC `q4f16_1`.

El objetivo concreto es ejecutar el modelo íntegramente en el navegador mediante WebLLM sobre WebGPU, de modo que la generación de texto ocurra en el dispositivo del visitante mientras el servidor se encarga de la recuperación, el reranking de evidencias, la construcción del prompt y la verificación de las respuestas. El repositorio incluye únicamente artefactos de compilación MLC (0,9 GB), con un `tensor-cache.json` compatible con la librería precompilada `Qwen2-1.5B-Instruct-q4f16_1_cs1k-webgpu.wasm` (v0_2_87), de forma que funciona sin recompilación.

Es relevante ahora porque ilustra un patrón de despliegue de LLM en el borde (edge inference): un transformer denso de 1,5 mil millones de parámetros cuantizado a 4 bits que corre en un portátil con GPU integrada vía WebGPU, sin backend de inferencia propio. La ficha documenta tanto los detalles de la exportación como las métricas de validación publicadas por el autor, que muestran degradaciones medibles respecto a la referencia MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), exportado a MLC |
| Parametros totales | 1,5 mil millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (prefill chunk de 1024) |
| Tipos de cuantizacion | q4f16_1: 4 bits simetricos en grupos de 32 con escalas float16 |
| Idiomas soportados | ingles (unico idioma evaluado) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC (tensor-cache.json + artefactos WebLLM), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención completa, proyecciones fusionadas `c_attn` y `gate_up_proj`, y 1,5 mil millones de parámetros. La exportación a MLC preserva el orden de tensores, las formas y los fragmentos (shards) del `tensor-cache.json` oficial de `mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC`, lo que garantiza compatibilidad con la librería WebLLM precompilada. La cuantización usa las escalas estándar max-abs de MLC (`ml/export_webllm.py`); el autor probó además una búsqueda de escalas por mínimos cuadrados que fue descartada tras rendir peor en el paquete de validación aislado.

No hay entrenamiento ni ajuste fino en este repositorio: el autor lo indica de forma explícita ("Training: None"). El pipeline es puramente de conversión: pesos MLX 4-bit, dequantización a float16, recuantización a q4f16_1. El árbol de exportación tiene un SHA-256 documentado (`9c006cb96b991142522398cfa68409a84df83da992e0234bddad64d97f9060be`) y el conversor verifica formas, dtypes, offsets y la cota de error de medio paso. Los valores por defecto de generación son neutros: temperatura 0, top-p 1 y sin penalización por repetición, replicando la configuración de evaluación del modelo MLX.

## Capacidades

- Generación de texto en inglés con decodificación greedy determinista en la configuración por defecto.
- Respuestas en formato JSON verificable, requisito del pipeline de ScholarAI (el modelo debe emitir JSON válido y citable).
- Abstención: el modelo puede declinar responder cuando la evidencia recuperada no es suficiente (12/12 en la métrica `abstain_correct` de la evaluación E7d).
- Citación de fuentes dentro del texto generado, verificada posteriormente por el servidor (citation F1 de 0,361 en la evaluación publicada).
- Ejecución en navegador mediante WebLLM sobre WebGPU con soporte de `shader-f16`.
- Compatibilidad directa con la librería WebLLM precompilada `Qwen2-1.5B-Instruct-q4f16_1_cs1k-webgpu.wasm` (v0_2_87).
- Capacidades heredadas de Qwen2.5-1.5B-Instruct (tool calling, multilingüismo) no documentadas ni evaluadas en esta exportación.

## Casos de uso

- Asistente de becas con RAG en el navegador: el modelo genera la respuesta final a partir de evidencias recuperadas y rerankeadas por el servidor, ejecutándose en la GPU del visitante mediante WebGPU; encaja porque elimina el coste de inferencia en servidor y mantiene la consulta del usuario en su dispositivo.
- Demostraciones de LLM sin backend de inferencia: útil para publicar un asistente funcional en una página estática (GitHub Pages, CDN) donde no se dispone de GPU en servidor, aprovechando la librería WebLLM precompilada.
- Prototipado de pipelines RAG con verificación de citas: el modelo emite JSON con referencias que el servidor valida, lo que permite iterar sobre el diseño del prompt y del scorer sin infraestructura de GPU.
- Evaluación comparativa de formatos de cuantización: el repositorio documenta el rendimiento de escalas max-abs frente a mínimos cuadrados sobre un paquete de validación de 20 casos, útil como referencia metodológica para quien exporte modelos a MLC.
- Aplicaciones educativas o de consulta con abstención obligatoria: el modelo declina responder cuando no hay evidencia (12/12 en abstención), adecuado para escenarios donde una respuesta inventada es peor que no responder.
- Inferencia en portátiles con GPU integrada: con 0,9 GB de artefactos y cuantización de 4 bits, cabe en equipos de consumo con WebGPU (el autor lo probó en un Apple M2), aunque con latencias altas (ver más abajo).

## Benchmarks y rendimiento

El autor publica dos conjuntos de mediciones propias (no benchmarks estándar como MMLU o HumanEval). La primera tabla compara exportaciones sobre un paquete de validación aislado de 20 casos con decodificación greedy:

| Modelo | Aciertos | Latencia media (ms) |
|---|---:|---:|
| MLX 4-bit base (referencia, M2) | 10/20 | 1800 |
| MLX 4-bit + checkpoint 500 (referencia, M2) | 10/20 | 2074 |
| WebLLM base, escalas max-abs (publicado) | 11/20 | 12541 |
| WebLLM fine-tuned, escalas max-abs (publicado) | 10/20 | 8904 |
| WebLLM base, escalas mínimos cuadrados (descartado) | 8/20 | 9035 |
| WebLLM fine-tuned, escalas mínimos cuadrados (descartado) | 9/20 | 8610 |

La segunda tabla evalúa esta exportación concreta en Chrome sobre Apple M2 (WebGPU), decodificación greedy, frente a la referencia MLX:

| Medida (primeros 12 prompts del split de test) | Referencia MLX | Esta exportación |
|---|---:|---:|
| JSON válido | 11/12 | 7/12 |
| Latencia media (ms) | 5236 (MLX, M2) | 30181 |

Con el scorer E7d del proyecto (12 prompts):

| Variante | task_success | json_valid | citation_f1 | abstain_correct | fact_exact | latencia media (ms) |
|---|---|---|---|---|---|---|
| WebLLM q4f16_1 base, WebGPU, Chrome 156 en Apple M2 | 0/12 | 7/12 | 0.361 | 12/12 | 1/12 | 30181 |

El autor advierte que las latencias WebLLM se midieron en un portátil que ejecutaba otras tareas e incluyen tiempo de cola, por lo que deben tomarse como indicativas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB de artefactos en disco; en memoria, el peso cuantizado a 4 bits de 1,5B parámetros ronda 1 GB, más el contexto KV para 4096 tokens.
- GPU recomendadas: no se especifican modelos de datacenter; el caso de referencia es un Apple M2 con WebGPU y `shader-f16`.
- GPU de consumo: sí cabe en GPUs integradas y de consumo con soporte WebGPU y shader-f16; el autor lo ejecutó en un Apple M2.
- Opciones de despliegue: WebLLM sobre WebGPU en navegador (Chrome 156 en la evaluación); la librería precompilada `Qwen2-1.5B-Instruct-q4f16_1_cs1k-webgpu.wasm` (v0_2_87) lo ejecuta sin recompilar. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para este formato MLC.
- Latencia y throughput: latencia media de 30181 ms en la evaluación de 12 prompts y de 12541 ms en el paquete de validación de 20 casos (WebLLM base); la referencia MLX en M2 fue de 5236 ms y 1800 ms respectivamente. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ScholarAI Qwen2.5-1.5B q4f16_1 (este) | 1,5B | 4096 | MLC / WebLLM | Apache-2.0 | Exportación para navegador; JSON válido 7/12 y task_success 0/12 en la evaluación del autor |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | 32768 (según model card de Qwen) | safetensors | Apache-2.0 | Modelo de referencia; esta exportación no documenta el contexto original completo |
| mlx-community/Qwen2.5-1.5B-Instruct-4bit | 1,5B | no disponible en la información | MLX 4-bit | Apache-2.0 | Referencia usada por el autor; 10/20 en validación y 5236 ms de latencia media en M2 |
| mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC | 1,5B | 4096 | MLC | Apache-2.0 | Exportación oficial de MLC cuyo `tensor-cache.json` replica este repositorio |

## Limitaciones y advertencias

- Modelo de 1,5B parámetros: puede malinterpretar evidencias, omitir detalles o producir texto contradictorio, según reconoce el propio autor.
- Problema conocido de repetición: con decodificación greedy repitió texto hasta el límite de 500 tokens en 5 de los 12 prompts de test (y una vez en los 20 casos de validación). ScholarAI limita la longitud y rechaza respuestas que no sean JSON válido y verificable.
- Degradación por recuantización: la recuantización a 4 bits altera algunos tokens; los resultados son cercanos pero no idénticos a los del modelo MLX. El JSON válido cae de 11/12 (MLX) a 7/12 (esta exportación) y `task_success` es 0/12.
- Solo se evaluó en inglés; no hay evidencia de rendimiento en otros idiomas.
- No debe usarse para predecir admisiones de becas ni para inventar plazos u oportunidades.
- Licencia Apache-2.0 permite uso comercial, pero el modelo está modificado (conversión de formato y recuantización); debe consultarse el fichero `NOTICE` del repositorio.
- Contexto limitado a 4096 tokens en esta exportación, con prefill en fragmentos de 1024.
- Las latencias publicadas incluyen cola y se midieron en un equipo con otras cargas; no son representativas de un despliegue dedicado.
- Riesgo de alucinación mitigado solo parcialmente por la verificación de citas del servidor; el usuario debe confirmar los datos en la página oficial del programa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/faresfadly/scholarai-qwen2.5-1.5b-base-q4f16_1-MLC
- Proyecto ScholarAI en GitHub: https://github.com/faresfadly1/ScholarAI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Exportación oficial MLC de referencia: https://huggingface.co/mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC
- Pesos MLX de origen: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
- Documentación de MLC LLM: https://llm.mlc.ai/
- WebLLM: https://webllm.mlc.ai/
- Informe de evaluación del proyecto: `docs/academic/evaluation-report.md` en el repositorio de GitHub
