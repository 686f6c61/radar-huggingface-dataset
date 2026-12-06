# bambocher/Qwen3.5-2B-oQ8e-mtp

## Resumen

Qwen3.5-2B-oQ8e-mtp es una cuantización mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que aplica la herramienta oQ (oMLX v0.7.3) para reducir el peso del modelo original manteniendo una precisión efectiva de 9,623 bits por peso. El resultado es un repositorio de 5,5 GB con pesos en formato safetensors optimizados para la librería MLX de Apple.

El modelo base Qwen3.5-2B, del que no se proporcionan detalles en la información disponible, es presumiblemente un transformer multimodal de 2.274 millones de parámetros que incluye un componente de visión (0,331B) y una cabeza MTP (multi-token prediction, 0,061B). La cuantización preserva estos componentes: el 85% de los pesos se almacenan en affine 8-bit con grupo de 64, mientras que el 15% restante se mantiene en BF16, presumiblemente por sensibilidad numérica de ciertas capas.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de cuantización para Apple Silicon: un modelo de ~2B con capacidades multimodales y predicción multi-token, empaquetado en 2,547 GiB de almacenamiento efectivo, lo que lo hace desplegable en equipos con memoria unificada modesta. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision + cabeza MTP); detalles exactos no disponibles |
| Parametros totales | 2.274.069.824 (2,274B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 64 (85,033% de pesos) + BF16 (14,967%); media efectiva 9,623 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería MLX) |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 1,882B | 2,000 GB / 1,863 GiB |
| Vision | 0,331B | 0,663 GB / 0,617 GiB |
| Cabeza MTP | 0,061B | 0,073 GB / 0,068 GiB |
| Total | 2,274B | 2,735 GB / 2,547 GiB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.5-2B ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se puede afirmar, a partir de los datos de la model card, es que el checkpoint contiene tres bloques diferenciados: un modelo de lenguaje de 1,882B parámetros, un codificador o torre de visión de 0,331B y una cabeza de predicción multi-token (MTP) de 0,061B. La presencia de visión y MTP sugiere un transformer multimodal con decodificación especulativa nativa mediante la cabeza MTP.

La innovación técnica documentada es el esquema de cuantización mixta aplicado por oQ (oMLX v0.7.3): los pesos se dividen entre almacenamiento affine 8-bit con grupo de 64 (1,934B parámetros lógicos, 1,913 GiB) y BF16 sin cuantizar (0,340B parámetros lógicos, 0,634 GiB). Esta mezcla busca preservar la precisión en las capas más sensibles (probablemente atención, normalizaciones o la cabeza MTP) mientras comprime el grueso de la matriz de pesos. El autor indica que el modelo fue re-cuantizado el 2026-11-12 con oMLX v0.7.3, por lo que versiones anteriores deben descartarse.

## Capacidades

- Generación de texto y razonamiento: el bloque de lenguaje de 1,882B parámetros soporta las capacidades típicas de un modelo de su escala, aunque no se detallan en la información disponible.
- Procesamiento de visión: el componente de visión de 0,331B parámetros indica soporte para entrada de imágenes, si bien no se especifican tareas concretas (VQA, OCR, captioning).
- Predicción multi-token (MTP): la cabeza dedicada de 0,061B parámetros permite decodificación especulativa, acelerando la generación al predecir varios tokens por paso.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar empaquetado en formato MLX y ocupar 2,547 GiB, el modelo puede cargarse en equipos con 8-16 GB de memoria unificada, permitiendo prototipado offline sin GPU dedicada.
- Asistentes multimodales en escritorio: la torre de visión permite construir aplicaciones que respondan preguntas sobre capturas de pantalla o imágenes locales, siempre que se valide la calidad del componente visual.
- Generación de texto acelerada por MTP: la cabeza de predicción multi-token puede explotarse en pipelines de generación larga (resúmenes, redacción) para reducir la latencia por token en comparación con decodificación autoregresiva pura.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia para comparar la calidad de oQ frente a otras herramientas (GGUF, AWQ, GPTQ) sobre el mismo modelo base.
- Fine-tuning ligero o adaptación: al mantener un 15% de pesos en BF16, es un candidato para LoRA o adaptadores sobre las capas de mayor precisión, aunque requiere validación empírica.
- Despliegue en entornos con restricciones de memoria: para aplicaciones edge o contenedores con límites estrictos de RAM, el tamaño de 2,547 GiB es manejable frente a checkpoints BF16 equivalentes (~4,5 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~2,6-3,0 GB para cargar los pesos en memoria (2,547 GiB de almacenamiento más overhead de runtime y caché KV).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. No se documenta soporte para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; también en GPUs NVIDIA de 8 GB si se convirtiera a otro formato, aunque no es el formato publicado.
- Opciones de despliegue: MLX (librería nativa), oMLX para cuantización; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la presencia de MTP sugiere mejoras en velocidad de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ8e-mtp | 2,274B | No disponible | No disponible | safetensors (MLX) | Cuantización mixta 8-bit/BF16, incluye visión y MTP |
| Qwen3.5-2B (base) | ~2,27B | No disponible | No disponible | No disponible | Modelo original sin cuantizar; referencia de calidad |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa de escala similar, solo texto |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community | safetensors, GGUF | Alternativa de escala similar, solo texto |

La comparativa con Qwen2.5-1.5B y Llama-3.2-1B es orientativa: no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa. El modelo destacado es el único de la tabla con componente de visión y cabeza MTP documentados.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen3.5-2B antes de desplegarlo en producción.
- No se documentan los idiomas soportados ni la calidad multilingüe; asumir cobertura amplia sin validación es arriesgado.
- La cuantización mixta introduce pérdida de precisión respecto al checkpoint BF16 original; el 85% de los pesos en 8-bit puede degradar tareas sensibles (matemáticas, código, razonamiento de cadena larga).
- El componente de visión representa el 14,5% de los parámetros y se almacena parcialmente en BF16; su calidad real no está validada en la información disponible.
- Riesgo de alucinación inherente a modelos de 2B: esperable en dominios especializados y en contextos largos.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones que dependan de ventanas extensas.
- El modelo está atado al ecosistema MLX/Apple Silicon; no hay garantía de portabilidad a CUDA sin reconversión.
- Las descargas (69) y los likes (0) son muy bajos, lo que sugiere escasa validación comunitaria; conviene tratar el checkpoint con cautela.
- El autor indica que versiones anteriores a la re-cuantización del 2026-11-12 deben descartarse; verificar el hash de los archivos descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ8e-mtp
- Repositorio de oQ / oMLX (herramienta de cuantización): https://github.com/jundot/omlx
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, demos o repositorios del modelo base.
