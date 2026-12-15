# namuguru/namu-maple-1b

## Resumen

namu-maple-1b es un modelo de lenguaje de tipo llama con aproximadamente 1.009 millones de parametros, desarrollado por el usuario namuguru y publicado en Hugging Face. El repositorio se presenta como un experimento de preentrenamiento centrado en el estudio de la dinamica de entrenamiento (training dynamics), con checkpoints intermedios, registros de TensorBoard y un dataset propio llamado namuguru/canopy. No es un modelo orientado a produccion, sino una pieza de investigacion para analizar como evoluciona el aprendizaje de un transformer pequeno a lo largo del entrenamiento.

El modelo esta etiquetado como monolingue en ingles y su acceso esta restringido (gated): es necesario aceptar las condiciones del repositorio en Hugging Face para descargarlo. La licencia figura como "other", sin que la informacion disponible detalle los terminos concretos de uso comercial. El tamano del repositorio (4049.8 GB) indica que incluye no solo los pesos finales, sino probablemente numerosos checkpoints y artefactos de entrenamiento, lo que lo convierte en un recurso pesado para descarga y almacenamiento.

Su relevancia actual es metodologica: permite inspeccionar la trayectoria de entrenamiento de un modelo de ~1B de parametros, algo util para investigadores que estudian estabilidad, convergencia, emergencia de capacidades o efectos de la tokenizacion y del dataset en modelos de escala pequena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer decoder-only) |
| Parametros totales | 1.009.659.904 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors |
| Acceso | restringido (gated) |
| Dataset de entrenamiento | namuguru/canopy |
| Repositorio | 4049.8 GB (incluye checkpoints y artefactos de TensorBoard) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es llama, es decir, un transformer decoder-only con atencion causal y normalizacion tipo RMSNorm, aunque no se dispone de detalles sobre numero de capas, dimensiones ocultas, cabezas de atencion ni funcion de activacion. El modelo tiene 1.009.659.904 parametros totales, lo que lo situa en la categoria de ~1B.

El entrenamiento se realizo sobre el dataset namuguru/canopy, cuyo contenido, tamano en tokens y composicion no estan disponibles en la informacion proporcionada. El repositorio incluye registros de TensorBoard y multiples checkpoints, lo que sugiere que el objetivo principal era documentar la dinamica de entrenamiento (curvas de perdida, evolucion de metricas, comportamiento por checkpoint) mas que optimizar el rendimiento final. No hay informacion sobre si se aplicaron tecnicas de RLHF, DPO, SFT u otras fases de ajuste, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles como capacidad base derivada del preentrenamiento.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre capacidades de agentes o razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los metadatos.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).
- El interes principal no es la capacidad final sino la trazabilidad del entrenamiento mediante checkpoints y TensorBoard.

## Casos de uso

- Investigacion de dinamica de entrenamiento: analizar las curvas de perdida y la evolucion de los checkpoints incluidos en el repositorio para estudiar convergencia y estabilidad en modelos de ~1B de parametros.
- Estudio de escalado y tokenizacion: comparar el comportamiento de namu-maple-1b con otros modelos de tamano similar entrenados sobre distintos datasets para aislar el efecto de los datos.
- Reproducibilidad de experimentos: al incluir checkpoints intermedios y logs de TensorBoard, permite reproducir y auditar el proceso de preentrenamiento en un entorno de investigacion.
- Punto de partida para fine-tuning controlado: servir como base para experimentos de ajuste supervisado en ingles donde se quiera partir de un modelo cuyo historial de entrenamiento es conocido.
- Docencia y formacion: usar los checkpoints y las curvas como material didactico para explicar como se entrena un transformer desde cero.
- Analisis de artefactos de entrenamiento: estudiar el almacenamiento y la gestion de repositorios grandes (mas de 4 TB) con multiples checkpoints en el Hub de Hugging Face.
- Evaluacion de riesgos en modelos pequenos: medir sesgos y alucinacion en un modelo de ~1B entrenado en ingles para establecer lineas base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 4 GB solo para pesos, mas memoria para activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 2 GB para pesos, mas overhead de inferencia.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1 GB para pesos; en 4 bits, alrededor de 0.5-0.7 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16 o cuantizado; para entrenamiento o fine-tuning se recomienda A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4-6 GB de VRAM en fp16 y menos en cuantizacion.
- Opciones de despliegue: al ser formato safetensors con arquitectura llama, es compatible con vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), TGI y transformers.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 4049.8 GB, por lo que descargar todos los checkpoints requiere un espacio en disco muy considerable; para inferencia basta con descargar los pesos finales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| namu-maple-1b | 1.009.659.904 | no disponible | other | gated | Enfoque en training dynamics y checkpoints |
| Llama 3.2 1B | ~1.2B | 128K | Llama 3.2 Community License | abierto | Modelo instructivo de Meta, ampliamente evaluado |
| Qwen2.5 1.5B | ~1.5B | 32K | Apache 2.0 | abierto | Multilingue, con versiones base e instruct |
| SmolLM2 1.7B | ~1.7B | 8K | Apache 2.0 | abierto | Orientado a modelos pequenos eficientes |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no se dispone de datos de rendimiento de namu-maple-1b para comparar numericamente.

## Limitaciones y advertencias

- Modelo de investigacion: no hay evidencia de evaluaciones de calidad, seguridad o alineacion; no se recomienda su uso en produccion sin validacion previa.
- Sesgos conocidos: no disponible; al estar entrenado solo en ingles, hereda los sesgos del dataset namuguru/canopy, cuya composicion se desconoce.
- Riesgo de alucinacion: alto en un modelo de ~1B sin ajuste instructivo documentado; no hay datos de evaluacion.
- Limitaciones de idioma: solo ingles segun los metadatos; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: la licencia es "other" y el acceso es gated; es imprescindible revisar los terminos del repositorio antes de cualquier uso comercial.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Almacenamiento: el repositorio completo ocupa 4049.8 GB; descargar todos los checkpoints puede ser inviable en entornos con espacio limitado.
- Ausencia de benchmarks: no hay resultados publicados que permitan comparar su rendimiento con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuguru/namu-maple-1b
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
