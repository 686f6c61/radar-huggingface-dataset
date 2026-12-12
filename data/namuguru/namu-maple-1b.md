# namuguru/namu-maple-1b

## Resumen

Namu-maple-1b es un modelo de lenguaje de tipo transformer con arquitectura Llama, desarrollado por el usuario namuguru, con aproximadamente 1.010 millones de parametros. Se distribuye como un repositorio de checkpoints de preentrenamiento orientado al estudio de la dinamica de entrenamiento (training dynamics), no como un modelo afinado para uso conversacional o de produccion. El modelo se entrena sobre el dataset propio namuguru/canopy y esta etiquetado unicamente para el idioma ingles.

La relevancia de este modelo es fundamentalmente experimental: el repositorio incluye multiples checkpoints intermedios y logs de TensorBoard, lo que lo hace util para investigadores interesados en analizar la evolucion de las representaciones, la perdida por capas o el comportamiento de un modelo de escala ~1B durante el preentrenamiento. No se trata de un modelo pensado para despliegue en aplicaciones finales, sino de un artefacto de investigacion con acceso restringido (gated) en Hugging Face.

La informacion publica disponible es muy limitada: no se documentan resultados de benchmarks, detalles de composicion del dataset, ni un proceso de alineacion (RLHF/DPO). El repositorio es de gran tamano (4049,8 GB) porque contiene todos los checkpoints y artefactos de entrenamiento, no solo los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parametros totales | 1.009.659.904 (~1,01B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (licencia no estandar; requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, segun la etiqueta del repositorio, con 1.009.659.904 parametros totales confirmados por los metadatos de safetensors. No se dispone de informacion publica sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion, vocabulario ni longitud de contexto maxima.

El entrenamiento se realizo sobre el dataset namuguru/canopy, del que no se documenta composicion, numero de tokens ni proceso de filtrado. El repositorio esta explicitamente orientado a training dynamics: incluye checkpoints intermedios y logs de TensorBoard, lo que sugiere un interes en el analisis del proceso de entrenamiento mas que en el modelo final. No hay evidencia publica de RLHF, DPO ni ninguna fase de alineacion posterior al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, derivada de su naturaleza de modelo de lenguaje preentrenado.
- Procesamiento de texto en ingles, unico idioma declarado en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documentan capacidades especiales (vision, audio, modo de razonamiento explicito).
- Utilidad para investigacion de dinamica de entrenamiento mediante los checkpoints intermedios publicados.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: el repositorio incluye checkpoints intermedios y logs de TensorBoard, lo que permite analizar la evolucion de la perdida, la formacion de representaciones y el comportamiento por capas a lo largo del preentrenamiento.
- Estudio de escalado en modelos de ~1B: sirve como punto de comparacion controlado frente a otros modelos de tamano similar para experimentos academicos sobre leyes de escalado.
- Analisis de representaciones internas: los pesos intermedios permiten extraer embeddings y activaciones en distintas fases del entrenamiento para estudiar su evolucion.
- Reproducibilidad de experimentos de preentrenamiento: al publicar el dataset (canopy) y los checkpoints, facilita la replicacion de experimentos en entornos de investigacion.
- Base para experimentos de ajuste fino controlado: un modelo de ~1B en ingles puede servir como punto de partida para estudiar tecnicas de fine-tuning o alineacion en un entorno de laboratorio.
- Docencia y formacion: util para demostrar el ciclo completo de preentrenamiento de un transformer Llama a escala pequena, incluyendo la inspeccion de checkpoints y curvas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 3-5 GB en total segun longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1-1,5 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,5-0,8 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia; para entrenamiento o ajuste fino se recomienda A100 o H100 por el mayor ancho de banda de memoria.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 8 GB o mas puede ejecutar el modelo en cuantizacion o incluso en BF16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers de Hugging Face (previa conversion a GGUF si se usan las primeras opciones, ya que el repositorio solo publica safetensors).
- Latencia y throughput estimados: no disponibles; al ser un modelo de ~1B, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-maple-1b | ~1,01B | no disponible | other (gated) | Hugging Face, acceso restringido |
| TinyLlama-1.1B | ~1,1B | 2048 tokens | Apache 2.0 | Hugging Face, abierto |
| Llama 3.2 1B | ~1,2B | 128k tokens | Llama 3.2 Community License | Hugging Face, abierto con condiciones |
| Qwen2.5-1.5B | ~1,5B | 32k tokens | Apache 2.0 | Hugging Face, abierto |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para namu-maple-1b. Frente a TinyLlama, Llama 3.2 1B o Qwen2.5-1.5B, el modelo de namuguru carece de documentacion de benchmarks, de contexto declarado y de una licencia estandar, lo que lo hace menos adecuado para uso en produccion.

## Limitaciones y advertencias

- Modelo de preentrenamiento sin alineacion documentada: no se ha aplicado RLHF ni DPO, por lo que puede generar contenido sesgado, toxico o incoherente.
- Riesgo elevado de alucinacion: al no estar afinado para instrucciones ni para veracidad, las respuestas pueden ser factualmente incorrectas.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia "other" no estandar: es imprescindible revisar las condiciones antes de cualquier uso comercial; el acceso esta restringido (gated) en Hugging Face.
- Repositorio de 4049,8 GB: incluye todos los checkpoints y artefactos de entrenamiento, lo que complica su descarga y almacenamiento; conviene descargar solo los ficheros necesarios.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas de tamano similar.
- Sin garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-maple-1b
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
