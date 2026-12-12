# AbstractPhil/unified-flow-dit-coco256-flan-t5-large

## Resumen

UnifiedFlowDiT (`unified-flow-dit-coco256-flan-t5-large`) es un checkpoint de investigacion de generacion de imagen a partir de texto, desarrollado por AbstractPhil dentro del proyecto AbstractEyes / geofractal. Se trata de un Diffusion Transformer (DiT) de 12 capas y 67,1 millones de parametros que opera sobre el espacio latente del VAE de FLUX.2-klein-4B y utiliza flan-t5-large como codificador de texto (dimension de condicionamiento 1024). El modelo se entrena con rectified flow y un muestreador midpoint de 25 pasos, y esta especializado en imagenes reales de 256x256 procedentes del dataset COCO256.

Su relevancia es fundamentalmente de investigacion: el checkpoint forma parte del showdown C003 del proyecto geofractal y sirve como banco de pruebas para innovaciones arquitectonicas concretas, como el RoPE axial 2D con proporciones irracionales (`GoldenIrrational`), la atencion hibrida que alterna capas chordal y softmax (`Golden_HybridChordal`) y la atencion cruzada rotatoria Unit-Carrier `FIND`, que permite control posicional por bounding box. La model card documenta ablaciones controladas (FIND_ON frente a FIND_OFF y WRONG_PHASE) que aislan el efecto de estos componentes.

No es un modelo de produccion: las metricas publicadas (FID de 148,298 con CFG=3.0, CLIP Score de 22,796) son coherentes con un entrenamiento corto de 12.000 pasos y 5.081 segundos de wall time, y el modelo solo genera imagenes de 256x256. Su interes esta en la trazabilidad experimental y en la reproducibilidad de las tecnicas, no en la calidad final de las imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con rectified flow), 12 capas, d=512, h=8 |
| Parametros totales | 67.110.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt via flan-t5-large; sin ventana de contexto de texto declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el codificador flan-t5-large es multilingue en origen, pero la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El tronco es un Diffusion Transformer de 12 capas con dimension 512 y 8 cabezas de atencion, entrenado con rectified flow sobre latentes del VAE de FLUX.2-klein-4B (latente 32x32x32, parches 2x2, lo que produce 256 tokens de 128 dimensiones). El codificador de texto es flan-t5-large con `cond_dim=1024`. La atencion combina dos innovaciones: RoPE axial 2D con proporciones irracionales (`GoldenIrrational`) y alternancia de capas con atencion chordal y softmax (`Golden_HybridChordal`). Ademas, las capas `[1, 3, 5, 7, 9, 11]` incorporan atencion cruzada rotatoria Unit-Carrier `FIND`, que inyecta fases posicionales para el control por bounding box.

El entrenamiento se realizo sobre el track `coco256` (imagenes RGB de 256x256) durante 12.000 pasos en 5.081,2 segundos, con optimizador AdamW de matriz scoped `F12` (weight decay 0,1 en transporte y readout, 0,0 en normas, sesgos y compuertas), EMA `pHEMA (g=8)` y GEMMs en bf16 con logits de atencion estrictamente en fp32. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de COCO256, ni menciona fases de RLHF o DPO (no aplicables a un modelo de difusion de este tipo).

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) a resolucion fija de 256x256, decodificada con `AutoencoderKLFlux2`.
- Muestreo con rectified flow y muestreador midpoint de 25 pasos, con classifier-free guidance configurable (CFG=1.0 y CFG=3.0 documentados).
- Control posicional por bounding box mediante la atencion cruzada rotatoria `FIND`, con fases coincidentes para objetos multiples.
- Grounding de caption medible: la model card reporta una diferencia own-shuffled de 0,096 con CFG=3.0, lo que indica cierta sensibilidad al texto del prompt.
- Carga nativa via `AutoModel.from_pretrained(..., trust_remote_code=True)` en la libreria transformers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.
- Capacidades multilingues: no disponibles (no declaradas).

## Casos de uso

- Investigacion de arquitecturas DiT: el checkpoint permite reproducir y extender las ablaciones de `Golden_HybridChordal` y `FIND` comparando configuraciones ON/OFF/WRONG_PHASE sobre el mismo dataset y presupuesto de entrenamiento.
- Estudio de atencion hibrida chordal/softmax: util para analizar como alternar tipos de atencion por capa afecta a la convergencia de la velocidad (MSE 0,97716 frente a 0,98427 con FIND desactivado).
- Control espacial por bounding box en generacion condicionada: el modelo acepta fases posicionales alineadas con cajas, lo que sirve de base para experimentos de layout-to-image a baja resolucion.
- Benchmark de codificadores de texto en difusion: al usar flan-t5-large con `cond_dim=1024`, permite comparar el impacto del codificador de texto en el grounding de captions (CLIP Score 22,796 con CFG=3.0).
- Prototipado de pipelines de investigacion con VAE de FLUX.2: sirve para validar la integracion de `AutoencoderKLFlux2` y el espacio latente 32x32x32 en flujos de entrenamiento propios.
- Docencia y divulgacion tecnica: un modelo de 67 M de parametros y 0,3 GB de repo es manejable para explicar rectified flow, RoPE axial y atencion cruzada rotatoria con ejemplos ejecutables.
- Reproducibilidad de resultados: el ledger C003 y el repositorio geofractal permiten reconstruir el entorno de evaluacion (pHEMA g=8, muestreador midpoint de 25 pasos) y verificar las cifras publicadas.

## Benchmarks y rendimiento

Resultados medidos en la model card (pHEMA g=8, muestreador midpoint de 25 pasos):

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE (↓) | 0,97716 |
| FID con CFG=1.0 (↓) | 197,955 |
| FID con CFG=3.0 (↓) | 148,298 |
| KID con CFG=3.0 (↓) | 0,00785 |
| CLIP Score con CFG=1.0 (↑) | 20,178 |
| CLIP Score con CFG=3.0 (↑) | 22,796 |
| Caption Grounding (own - shuffled, CFG=3.0) (↑) | 0,096 |
| Pasos de entrenamiento / wall time | 12.000 pasos / 5.081,2 s |

Ablacion de control posicional `FIND` (fotos reales multi-objeto):

| Condicion | Velocity MSE (↓) | BBox CLIP Grounding (↑) |
|---|---:|---:|
| FIND_ON (fases BBox coincidentes) | 0,97716 | 0,105 |
| FIND_OFF (control fallido) | 0,98427 | 0,0615 |
| WRONG_PHASE (control fallido) | 0,98139 | 0,0761 |

No se han publicado resultados comparativos con otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,3 GB en safetensors (67,1 M de parametros en bf16/fp32), por lo que el tronco cabe holgadamente en cualquier GPU consumer; el consumo dominante proviene del VAE de FLUX.2-klein-4B y del codificador flan-t5-large, que hay que cargar aparte.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para cargar tronco, VAE y codificador de texto; A100 o H100 no son necesarias para inferencia, pero aceleran el muestreo de 25 pasos.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060 12 GB, RTX 4070, RTX 4090 y equivalentes, siempre que se gestione la memoria del VAE y del codificador de texto.
- Opciones de despliegue: carga nativa via `transformers` con `AutoModel` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de este tipo en el estado actual).
- Latencia y throughput: no disponibles. La model card solo reporta el coste de entrenamiento (12.000 pasos en 5.081,2 s) y el muestreador de 25 pasos, sin cifras de latencia por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbstractPhil/unified-flow-dit-coco256-flan-t5-large | 67,1 M | 256x256, 256 tokens latentes | DiT rectified flow con atencion hibrida y FIND | MIT | Hugging Face (repo 0,3 GB) |
| FLUX.2-klein-4B (VAE utilizado) | no disponible (4B segun nombre) | no disponible | Modelo base de imagen de Black Forest Labs | no disponible en esta ficha | Hugging Face |
| flan-t5-large (codificador de texto) | no disponible en esta ficha | no disponible | Seq2seq encoder-decoder de Google | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada; la comparativa se limita a los componentes reutilizados por el propio checkpoint.

## Limitaciones y advertencias

- Modelo de investigacion: entrenado solo 12.000 pasos, con FID de 148,298 en el mejor caso (CFG=3.0), lo que refleja una calidad de imagen baja para estandares de produccion.
- Resolucion fija de 256x256: no se documenta soporte para otras resoluciones ni para aspect ratios distintos.
- Sesgos conocidos: no documentados en la model card; al entrenar sobre COCO256, es esperable heredar los sesgos de ese dataset, pero no hay analisis publicado.
- Riesgo de alucinacion visual: propio de modelos generativos; el grounding de caption medido es bajo (0,096 own-shuffled), lo que sugiere adherencia limitada al prompt.
- Idiomas: no declarados; aunque flan-t5-large es multilingue, el modelo no documenta comportamiento por idioma.
- Restricciones de licencia: licencia MIT, permite uso comercial segun los terminos de la licencia, pero el checkpoint depende del VAE de FLUX.2-klein-4B y del codificador flan-t5-large, cuyas licencias deben verificarse por separado antes de cualquier uso comercial.
- Requiere `trust_remote_code=True`: implica ejecutar codigo personalizado del autor, con el riesgo de seguridad asociado en entornos de produccion.
- Sin cuantizaciones publicadas ni integraciones con runtimes de inferencia estandar, lo que limita su despliegue fuera del ecosistema transformers.
- Fechas del repositorio (creado y actualizado el 2026-12-12) y cero descargas: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-flan-t5-large
- Repositorio fuente geofractal: https://github.com/AbstractEyes/geofractal
- Script de inferencia: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-flan-t5-large/blob/main/example_inference.py
- VAE de referencia: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto: https://huggingface.co/google/flan-t5-large
- Ledger de investigacion `AbstractEyes/gemini-mind` (C003): no disponible como enlace publico en la informacion proporcionada.
