# KellanTan/FragCLIP

## Resumen

FragCLIP es un modelo de representación molecular desarrollado por KellanTan (en colaboración con el repositorio GitHub thchuan2001/FragCLIP-ICLR) que codifica bolsillos proteicos, fragmentos moleculares y moléculas completas en vectores unitarios de 128 dimensiones. Su objetivo es el cribado computacional basado en estructura (structure-based screening): permite ordenar ligandos dentro de un bolsillo proteico mediante similitud coseno, lo que lo hace útil para estudios de recuperación (retrieval) y representación molecular.

El modelo se presenta junto a un paper aceptado en ICLR 2026 y el conjunto de datos FragBench. Cuenta con 143.228.428 parámetros escalares almacenados en un único fichero `model.safetensors` de aproximadamente 0,6 GB, que incluye tres encoders, cabezas de proyección y parámetros de fusión correspondientes al epoch 189.

Es relevante ahora porque propone un enfoque de embedding contrastivo (estilo CLIP) aplicado a química estructural, alineando representaciones 3D de bolsillos y fragmentos en un espacio común, lo que facilita tareas de cribado virtual sin necesidad de estimar afinidad de unión directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders 3D personalizados en PyTorch (tres encoders + cabezas de proyección + parámetros de fusión), inicializados con Uni-Mol |
| Parametros totales | 143.228.428 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre representaciones 3D de bolsillos y fragmentos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FragCLIP emplea una arquitectura contrastiva multimodal con tres encoders especializados: uno para bolsillos proteicos, otro para fragmentos moleculares y otro para moléculas completas. Cada entrada se proyecta a un vector unitario de 128 dimensiones, de modo que la similitud coseno entre vectores permite ordenar ligandos dentro de un bolsillo. El checkpoint incluye además parámetros de fusión y cabezas de proyección, y se carga mediante una implementación personalizada de PyTorch (no es compatible con `transformers` estándar).

El entrenamiento se realizó con complejos de PDBbind y con inicialización Uni-Mol. El checkpoint publicado corresponde al epoch 189. El script de inferencia utiliza una semilla fija de muestreo del bolsillo y ordena cada librería por similitud coseno. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables, en principio, a un modelo contrastivo de este tipo).

## Capacidades

- Codificación de bolsillos proteicos en vectores unitarios de 128 dimensiones.
- Codificación de fragmentos moleculares y moléculas completas en el mismo espacio de 128 dimensiones.
- Recuperación y ordenación de ligandos por similitud coseno dentro de un bolsillo.
- Estudios de representación molecular y cribado computacional basado en estructura.
- Inferencia por lotes sobre conjuntos de fragmentos (el ejemplo de la model card codifica los primeros 32 fragmentos de un objetivo).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Cribado virtual de librerías de fragmentos: dado un bolsillo proteico de interés, el modelo codifica el bolsillo y los fragmentos de una librería, y la similitud coseno permite priorizar los candidatos con mayor complementariedad estructural antes de pasar a docking o ensayos experimentales.
- Estudios de representación molecular: investigadores que necesitan embeddings de 128 dimensiones de fragmentos o moléculas completas para análisis de clustering, visualización o modelos downstream pueden usar FragCLIP como extractor de características.
- Recuperación de ligandos conocidos: para un bolsillo dado, ordenar una base de datos de moléculas y recuperar las más similares a ligandos de referencia, útil en análisis de analogías estructurales.
- Benchmarking de métodos de cribado: el modelo se acompaña de FragBench, por lo que puede usarse como baseline en comparativas de cribado basado en estructura.
- Análisis de interacciones fragmento-bolsillo: la alineación en un espacio común permite estudiar qué fragmentos se proyectan cerca de un bolsillo concreto, apoyando estudios de fragment-based drug discovery.
- Filtrado previo en pipelines de descubrimiento de fármacos: integrar el modelo como etapa de ranking rápido (basado en similitud coseno) antes de métodos más costosos como dinámica molecular o docking exhaustivo.
- Docencia e investigación metodológica: como ejemplo reproducible de aprendizaje contrastivo aplicado a química estructural, con código y datos públicos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el conjunto FragBench y remite al paper de ICLR 2026 y al repositorio GitHub para la evaluación completa, pero no incluye cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,6 GB en safetensors (143,2 M de parámetros en precisión de almacenamiento del fichero). En FP32 en memoria serían unos 0,57 GB; en FP16 unos 0,29 GB. La VRAM real depende del tamaño de los lotes de fragmentos y de la implementación de los encoders 3D.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería poder cargar el modelo, aunque no hay datos oficiales de requisitos.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (0,6 GB), aunque no se confirma en la documentación.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. Se carga con la implementación personalizada de PyTorch del repositorio FragCLIP (`FragCLIP.from_pretrained()`), colocando el checkpoint en `artifacts/model/model.safetensors`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (encoders 3D para cribado de fragmentos) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo no estima afinidad de unión ni actividad experimental; solo produce representaciones para recuperación y ranking por similitud coseno.
- Requiere la implementación personalizada de FragCLIP en PyTorch; no funciona con `transformers` ni con herramientas estándar de inferencia.
- La licencia no está especificada en la información disponible, por lo que el uso comercial queda sin claridad y debe verificarse antes de producción.
- Solo se declara soporte para inglés en los metadatos, aunque al no ser un modelo de lenguaje el impacto es limitado.
- El script de inferencia usa una semilla fija de muestreo del bolsillo; los resultados pueden variar según la convención de entrada y el preprocesado.
- No hay datos publicados de benchmarks en la información disponible, por lo que no se puede evaluar su rendimiento frente a alternativas sin consultar el paper y FragBench.
- Riesgo de sesgo derivado de los datos de entrenamiento (PDBbind) y de la inicialización Uni-Mol; no se documentan análisis de sesgo.
- Al ser un modelo de investigación con 0 descargas y 0 likes en el Hub, no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/KellanTan/FragCLIP
- Paper ICLR 2026 (PDF): https://openreview.net/pdf?id=MMLAvR1juf
- OpenReview: https://openreview.net/forum?id=MMLAvR1juf
- GitHub: https://github.com/thchuan2001/FragCLIP-ICLR
- Dataset FragBench: https://huggingface.co/datasets/KellanTan/FragBench
- Guía en chino: https://github.com/thchuan2001/FragCLIP-ICLR/blob/main/README.zh-CN.md
- Guía del modelo: https://github.com/thchuan2001/FragCLIP-ICLR/blob/main/docs/model.md
