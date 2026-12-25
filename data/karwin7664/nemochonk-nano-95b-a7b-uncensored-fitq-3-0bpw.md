# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) generado por el usuario karwin7664 a partir del modelo `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, que a su vez deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata por tanto de un derivado de un modelo Mistral con arquitectura de mezcla de expertos (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos, con capacidad multimodal imagen-texto (etiqueta `pixtral`/`vision`) y soporte de los idiomas inglés, coreano, chino y japonés.

La conversión se realizó con `fitq v1.0.2` apuntando a una tasa media de 3,0 bits por peso en el tronco y cuantización int8 para el codificador de visión, lo que reduce el payload a 38.640.174.982 bytes (35,99 GiB) con integridad verificada (SHA-256, `fitq.verify`, `vx inspect`). El valor técnico principal es el formato FITQ 1.0, que declara ser determinista y agnóstico al hardware: el mismo `model.fitq` se ejecuta sobre CUDA (`sm_70` hasta `sm_120`) y Apple Metal mediante CUDAXceed sin reconversión específica de arquitectura.

Su relevancia es, por tanto, operativa: ofrece una ruta de despliegue portátil para un MoE multimodal de 95B a un coste de memoria muy inferior al de pesos en precisión nativa, aunque el repositorio tiene 0 descargas y 0 "likes" y depende de un runtime propietario o específico (`fitq`, `vx serve`) y de una licencia de ecosistema Mistral con restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tags `moe`, `pixtral`, `vision`); encoder de visión cuantizado a int8 |
| Parametros totales | 95B nominales (nombre del modelo); distribución exacta por capa no disponible |
| Parametros activos | 7B nominales (sufijo A7B del nombre); no detallado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 3,0 bpw medios en el tronco; entorno `keep256`; visión en int8 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | `mistral-5-ecosystem-open-weight-license` (declarada como `other` en metadatos) |
| Formato de pesos | `model.fitq` (FITQ 1.0, 38.640.174.982 bytes); tokenizador Tekken v15 en `tekken.json` |
| Tamaño del repositorio | 38,7 GB |
| Pipeline | image-text-to-text |
| Libreria de carga | `fitq` |
| Modo de cuantizacion | `--quality fast`, `--bpw 3.0`, `--vision int8`, `--allow-lowbit` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia NemoChonk de Mistral (95B totales, 7B activos) con componente de visión etiquetado como `pixtral`. La model card no aporta detalles sobre el número de expertos, profundidad, cabezas de atención ni sobre la composición del dataset de entrenamiento, el número de tokens vistos o si hubo fases de RLHF, DPO o ajuste específico de "uncensored" en el modelo `OpenUncensored/...`. Tampoco se documenta la ventana de contexto ni la técnica de atención empleada.

La innovación técnica declarada en esta ficha concreta no está en el entrenamiento, sino en la cuantización: FITQ 1.0, una cuantización de tipo trellis con instrucciones mínimas, que empaqueta los pesos en un único `model.fitq` determinista y neutral respecto al hardware. La conversión fija el tronco en 3,0 bpw con `keep256` de esfuerzo y deja el encoder de visión en int8. El autor reporta verificación extremo a extremo (`python -m fitq.verify --write-sha256`, `vx inspect`) con 44.569 tensores y 4 claves de metadatos, además de sumas SHA-256 para todos los ficheros. No se documenta ninguna fase de calibración con datos propios ni métricas de degradación de perplejidad tras la cuantización.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Procesamiento de imágenes a través del encoder de visión de herencia Pixtral (cuantizado a int8 en esta variante).
- Multilingüismo limitado a inglés, coreano, chino y japonés.
- Naturaleza "uncensored" declarada en el nombre y en los tags del modelo base, lo que implica un ajuste orientado a reducir rechazos en lugar de alineamiento por defecto.
- Arquitectura MoE, por lo que solo se activa una fracción (~7B) de los 95B en cada paso de inferencia.
- Soporte de tool calling, function calling, modo agente, modo "thinking" o decodificación especulativa: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en hardware heterogéneo: el formato FITQ 1.0 permite servir el mismo `model.fitq` en estaciones con GPU NVIDIA de distintas generaciones (sm_70 a sm_120) y en equipos Apple Silicon vía Metal con CUDAXceed, sin reconvertir pesos para cada destino.
- Fine-tuning o evaluación de un modelo sin censura: útil para investigación sobre comportamiento de modelos sin alineamiento restrictivo, con solo 38,64 GB de pesos que cargar por instancia.
- Análisis de documentos e imágenes en inglés, coreano, chino o japonés: transcripción, resumen y extracción de información de capturas o páginas escaneadas usando el encoder de visión.
- Prototipado de asistentes conversacionales en coreano o japonés: el modelo cubre dos de los idiomas asiáticos con menos oferta de MoE abiertos de este tamaño.
- Investigación sobre cuantización: sirve como referencia reproducible (receta, hashes, stats) para comparar la calidad de trellis a 3,0 bpw frente a GGUF Q4_K_M o EXL2 en un MoE de 95B.
- Inferencia de bajo coste con expertos activos reducidos: en escenarios con presupuesto de cómputo limitado, el modelo activa ~7B parámetros por token, lo que abarata el cálculo por paso aunque la memoria de pesos permanezca alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de degradación por cuantización.

## Requisitos de hardware

- VRAM estimada: aproximadamente 36 GiB solo para pesos en `model.fitq` (35,99 GiB), más caché KV y memoria del runtime; una estimación de 42-48 GiB en total es razonable pero no está confirmada por el autor.
- GPU recomendadas: cualquier GPU CUDA con arquitectura entre `sm_70` (V100) y `sm_120`, siempre que disponga de al menos ~40-48 GB de VRAM (A100 40/80 GB, H100, L40S, RTX A6000).
- No cabe en GPU de consumo de 24 GB (RTX 4090/3090) en su configuración completa; cabría únicamente con offload a RAM del sistema, no medido aquí.
- Apple Metal: declarado compatible vía CUDAXceed, sin cifras de rendimiento publicadas.
- Opciones de despliegue: `vx serve ./model.fitq` y `vx inspect ./model.fitq` (runtime FITQ/CUDAXceed). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Repo HF de 38,7 GB, 0 descargas; runtime `fitq`/`vx` |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | no disponible | no disponible | Modelo base no cuantizado; pesos en precisión original |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | licencia de Mistral (presumible, no verificada) | Modelo upstream de Mistral |
| Alternativas MoE abiertas de ~100B (p. ej. Mixtral-8x7B) | 46,7B / ~12,9B activos | 32k en Mixtral 8x7B | Apache 2.0 en Mixtral 8x7B | Ampliamente disponible en GGUF, vLLM, llama.cpp |

La comparación con alternativas concretas del mismo tamaño y capacidades multimodales no puede completarse con la información disponible; los datos de contexto y benchmarks del modelo no se han publicado.

## Limitaciones y advertencias

- No hay ningún benchmark publicado: no es posible cuantificar la degradación de calidad del cuantizado trellis a 3,0 bpw ni compararlo con pesos originales.
- El repositorio tiene 0 descargas y 0 "likes" y fue creado el 25 de diciembre de 2026: no existe comunidad ni validación independiente del checkpoint.
- El modelo base está marcado como "uncensored", lo que elimina salvaguardas por diseño y aumenta el riesgo de generar contenido inapropiado o peligroso; no es apto para aplicación directa orientada al público general sin filtros externos.
- Licencia `mistral-5-ecosystem-open-weight-license`: restricciones reales de uso comercial que no se detallan en la model card; hay que leer `LICENSE.md` (3.010 bytes) antes de usar en producción.
- Dependencia de un ecosistema propietario: la carga requiere `fitq` y `vx`, no estándar en el ecosistema de inferencia; no hay conversión documentada a GGUF ni soporte de vLLM, llama.cpp, Ollama o TGI.
- Cobertura idiomática limitada a inglés, coreano, chino y japonés; no hay datos de calidad en español.
- Longitud de contexto no documentada: impide planificar tareas con entradas largas.
- Mosinze de cuantización: 3,0 bpw es un régimen agresivo para un MoE multimodal; el encoder de visión en int8 añade otro punto de degradación no evaluada.
- Riesgo de alucinación: no cuantificado; no hay datos de evaluación de fiabilidad factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw
- Modelo base no cuantizado: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo upstream de Mistral: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (no se debe proceder sin comprobar la URL pública; no disponible en la información proporcionada)
- Licencia: `LICENSE.md` dentro del repositorio del modelo (SHA-256 `6fe2ba6703c7530629e338d7e6cbb5e31a3bce8140872798fd75f21f2f70d38b`)
- No se han proporcionado papers, blogs ni demos adicionales.
