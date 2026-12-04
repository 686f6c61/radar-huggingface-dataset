# M-Ma/SparseGUI-Indexer

## Resumen

SparseGUI-Indexer es un conjunto de pesos auxiliares (indexadores de tokens aprendidos) para implementar atención dispersa en tiempo de decodificación sobre agentes GUI de horizonte largo. Lo desarrolla M-Ma y se publica como complemento del artículo SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention (arXiv 2612.02762). No es un modelo generativo autónomo: es un componente que se acopla a un backbone concreto, en este caso meituan/EvoCUA-8B-20260105, para reducir el coste de atención durante la generación.

El problema que resuelve es el coste cuadrático de la atención en agentes computer-use que acumulan trayectorias muy largas (capturas de pantalla, historial de acciones, observaciones). Para cada consulta de decodificación, el indexador decide qué tokens del prompt conserva la atención: los top-B según su puntuación, más unas pocas posiciones fijas siempre activas y los tokens generados en el turno actual. El prefill permanece denso, de modo que la calidad de comprensión inicial no se degrada.

Es relevante ahora porque los agentes GUI de horizonte largo están limitados por memoria y latencia de atención más que por el tamaño del modelo. Un indexador entrenado permite mantener el backbone de 8B con un presupuesto de atención de 2048 tokens por consulta, sin reentrenar el modelo base. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Indexador de tokens aprendido para atención dispersa en decodificación; se acopla a un transformer backbone (EvoCUA-8B) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el backbone EvoCUA-8B define el contexto; el indexador opera con presupuesto B=2048 tokens por consulta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors por carpeta de backbone) |

## Arquitectura y entrenamiento

El indexador es un módulo ligero que puntúa claves post-RoPE y selecciona posiciones para la atención dispersa. Su interfaz expone `keys(k_post)` para cachear claves por capa y `select(q_post, kt, prompt_len)` para devolver las posiciones conservadas dada una consulta post-RoPE. La selección combina los top-B tokens por puntuación del indexador, un conjunto reducido de posiciones siempre activas definidas en `config.json` y los tokens generados en el turno en curso. El prefill se ejecuta con atención densa; la dispersión se aplica solo en decodificación.

Los pesos se entrenaron sobre estadísticas de atención del backbone EvoCUA-8B-20260105 a lo largo de trayectorias del dataset nvidia/ProCUA-SFT (CC BY 4.0). Según la model card, los pesos contienen únicamente estadísticas de atención y no incorporan datos de ProCUA-SFT. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO para el indexador. El presupuesto B publicado para el checkpoint evocua-8b-20260105 es de 2048 tokens.

## Capacidades

- Selección aprendida de tokens relevantes para atención dispersa en decodificación sobre el backbone EvoCUA-8B.
- Reducción del coste de atención en trayectorias GUI largas manteniendo prefill denso.
- Compatibilidad con caché de claves por capa mediante `keys(k_post)`.
- Integración con runtime de inferencia rápida (prefix cache y CUDA graph) disponible en el repositorio de código.
- Soporte de agentes computer-use y GUI al heredar las capacidades del backbone EvoCUA-8B.
- No realiza generación de texto por sí mismo; requiere el backbone para producir salidas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, visión o audio: dependen del backbone, no del indexador; no se detallan en la información disponible.

## Casos de uso

- Agentes computer-use de horizonte largo: el indexador reduce el coste de atención durante la decodificación en sesiones con muchas observaciones acumuladas, manteniendo el presupuesto de 2048 tokens por consulta y permitiendo trayectorias más largas sin agotar memoria.
- Automatización de tareas de escritorio: al integrarse con EvoCUA-8B, permite que un agente ejecute secuencias multi-paso (abrir aplicaciones, rellenar formularios, navegar) con menor latencia por token generado.
- Despliegue en servidores con VRAM limitada: al disminuir el trabajo de atención en decodificación, facilita servir el backbone de 8B con mayor throughput en GPUs de gama media-alta.
- Investigación en atención dispersa: sirve como referencia reproducible para comparar indexadores aprendidos frente a políticas de atención fijas (ventana deslizante, block-sparse) sobre el mismo backbone.
- Evaluación de agentes GUI en benchmarks de horizonte largo: el checkpoint permite medir el impacto de la dispersión en la tasa de éxito de tareas sin reentrenar el modelo base.
- Prototipado de pipelines de agentes con prefix cache: el runtime del repositorio de código facilita construir servicios con caché de prefijo y grafos CUDA para cargas interactivas.
- Experimentación con presupuestos de atención: la configuración por carpeta permite ajustar B y las posiciones siempre activas para estudiar el equilibrio entre latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo (arXiv 2612.02762) para método, entrenamiento y resultados, pero no incluye tablas de métricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el indexador; depende del backbone EvoCUA-8B y de su cuantización.
- GPU recomendadas: no disponibles en la información proporcionada; el runtime del repositorio de código emplea CUDA graph, por lo que requiere GPU NVIDIA compatible.
- Compatibilidad con GPU de consumo: no disponible; depende del backbone de 8B y de la cuantización elegida.
- Opciones de despliegue: el paquete `indexer.py` funciona con torch, safetensors y huggingface_hub; el runtime rápido (prefix cache y CUDA graph) está en el repositorio de código. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el artículo es la referencia para las cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparseGUI-Indexer | Indexador de atención dispersa para EvoCUA-8B | no disponible | no disponible (B=2048 por consulta) | Apache-2.0 | Hugging Face |
| meituan/EvoCUA-8B-20260105 | Modelo base de agente GUI | 8B (según nombre) | no disponible | no disponible en la información | Hugging Face |
| Alternativas de atención dispersa (p. ej. ventana deslizante, block-sparse) | Políticas fijas sin aprendizaje | no aplica | no aplica | según implementación | en frameworks de inferencia |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con otros indexadores o políticas de atención dispersa.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el backbone meituan/EvoCUA-8B-20260105 y no produce salidas por sí mismo.
- Solo aplica dispersión en decodificación; el prefill permanece denso, por lo que el coste inicial con prompts muy largos no se reduce.
- El checkpoint publicado está entrenado específicamente para el backbone EvoCUA-8B-20260105; su uso con otros modelos no está validado.
- El presupuesto B=2048 es fijo en el checkpoint disponible; modificarlo puede degradar la calidad y requerir reentrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada; al depender del backbone, hereda los sesgos de este.
- Riesgo de alucinación: no evaluado en la información disponible; depende del backbone.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el backbone y el dataset de entrenamiento (ProCUA-SFT, CC BY 4.0) tienen sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente sin validación comunitaria.
- No se especifican idiomas soportados ni requisitos de cuantización, lo que limita la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M-Ma/SparseGUI-Indexer
- Carpeta del checkpoint: https://huggingface.co/M-Ma/SparseGUI-Indexer/tree/main/evocua-8b-20260105
- Modelo base: https://huggingface.co/meituan/EvoCUA-8B-20260105
- Artículo: https://arxiv.org/abs/2612.02762
- PDF del artículo: https://arxiv.org/pdf/2612.02762
- Código: https://github.com/MichelleMa8/SparseGUI
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/ProCUA-SFT
