# KrishBakshi/latent-lens-repro-model

## Resumen
`KrishBakshi/latent-lens-repro-model` es un conjunto de pesos entrenados para reproducir el articulo "Latent-Lens: Visual Perception in Small Language Models Through Latent Communication" (Shahdloo, Sardari, Salvaris; NeurIPS 2026). No es un modelo base nuevo, sino un adaptador PEFT (LoRA) junto con un proyector MLP entrenado sobre dos modelos congelados: SmolVLM-256M-Instruct como codificador visual y Qwen2.5-0.5B como generador de respuestas. El objetivo es demostrar que un modelo de lenguaje pequeno puede responder preguntas visuales recibiendo estados ocultos del VLM en lugar de texto intermedio.

La relevancia es doble: por un lado, valida cualitativamente la tesis del articulo (la comunicacion latente supera a la comunicacion por texto con LoRA), y por otro, publica todos los artefactos de una reproduccion independiente (codigo, predicciones, metricas y receta) cuando los autores originales no liberaron ni codigo ni pesos. En CLEVR, la reproduccion obtiene 70,2 ± 0,7 % frente al 81,0 ± 7,9 % reportado en el paper, lo que confirma la direccion del efecto pero no su magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM congelado (SmolVLM-256M-Instruct) + proyector MLP + LLM congelado (Qwen2.5-0.5B) con LoRA |
| Parametros totales | 1.591.040 entrenables (MLP 1.320.704 + LoRA 270.336); los modelos base estan congelados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16 con pesos fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA) y `projector.pt` (PyTorch) |

## Arquitectura y entrenamiento
El pipeline encadena dos modelos congelados. SmolVLM-256M-Instruct procesa la imagen y la pregunta mediante su plantilla de chat; se extraen los estados ocultos del ultimo token de sus 30 capas (`hidden_states[1:31]`) y se promedian en tres bandas (capas 0-9, 10-19 y 20-29), produciendo tres vectores de 576 dimensiones. Un MLP compartido ("domain transcoder", 576 -> 896 con GELU -> 896) proyecta cada vector al espacio de embeddings de Qwen2.5-0.5B, y los tres vectores resultantes se anteponen al prompt como tokens suaves de prefijo. Finalmente, Qwen2.5-0.5B (base, congelado) con un LoRA de rango 4 en `q_proj` y `v_proj` de las 24 capas genera la respuesta.

El entrenamiento usa `MMInstruction/Clevr_CoGenT_ValA` (5.000 ejemplos, split aleatorio con semilla de 4.000 train / 1.000 test), AdamW con learning rate 2e-4, schedule coseno, weight decay 1e-4, gradient clipping 1.0, batch efectivo 16 (4 x 4 de acumulacion) y 5 epocas. Las posiciones de prefijo se excluyen de la perdida. Las decisiones no especificadas en el paper (Qwen base, alpha de LoRA 8, dropout 0, sin warmup, autocast en bf16, decodificacion greedy con 16 tokens nuevos y primera linea conservada) se tomaron sobre un split de validacion de 500 ejemplos nunca usado en test. Se entrenaron tres semillas por brazo, tanto para Latent-Lens como para el brazo de control con comunicacion por texto + LoRA.

## Capacidades
- Respuesta a preguntas visuales (visual question answering) sobre imagenes de CLEVR: conteo, color, forma, material y relaciones entre objetos.
- Razonamiento visual de un solo turno con respuestas cortas (una palabra o frase breve).
- Comunicacion latente entre un VLM y un LLM mediante tokens suaves de prefijo, sin pasar por texto intermedio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.
- No dispone de modo thinking, vision adicional, audio ni otras modalidades mas alla de la imagen de entrada al VLM congelado.

## Casos de uso
- Investigacion en comunicacion latente entre modelos: sirve como referencia reproducible para comparar el paso de estados ocultos frente al paso de texto entre un VLM y un LLM, con todos los scripts y predicciones publicados.
- Validacion de resultados de NeurIPS 2026: permite re-ejecutar el experimento de CLEVR con las mismas semillas y splits para verificar la diferencia de 7,9 puntos a favor de Latent-Lens.
- Docencia y divulgacion: el Space asociado (`KrishBakshi/latent-lens-explained`) y el script `load_latent_lens.py` permiten explicar de forma tangible como se proyectan estados ocultos entre espacios de embeddings.
- Prototipado de VQA de bajo coste: con 1,6 M de parametros entrenables y modelos base de 256 M y 0,5 B, el pipeline cabe en una GPU consumer y sirve para experimentos rapidos de percepcion visual en modelos pequenos.
- Base para extensiones a otros dominios: el "domain transcoder" MLP es sustituible, de modo que el mismo esquema puede adaptarse a otros datasets de VQA o a otros pares VLM-LLM.
- Analisis de brechas de reproducibilidad: los artefactos (ledger de gasto, logs de Trackio, predicciones por run) permiten estudiar por que una reproduccion independiente obtiene 70,2 % frente al 81,0 % del paper.

## Benchmarks y rendimiento

Precision en test de CLEVR (%), 1.000 preguntas, media ± desviacion tipica sobre 3 runs de entrenamiento por brazo:

| Metodo | Paper | Esta reproduccion |
|---|---:|---:|
| Latent-Lens | 81,0 ± 7,9 | 70,2 ± 0,7 |
| Texto + LoRA | 58,3 ± 5,7 | 62,3 ± 0,0 |
| Diferencia | +22,7 | +7,9 |

El mejor run individual de Latent-Lens (semilla 1) alcanza 70,8 %. La conclusion del autor es que la afirmacion cualitativa del paper se confirma (Latent-Lens supera a texto + LoRA en los tres runs), pero las cifras reportadas no se reproducen: la precision cae 10,8 puntos y la ventaja sobre el control se reduce a aproximadamente un tercio.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con SmolVLM-256M y Qwen2.5-0.5B en bf16 el peso combinado ronda 1,5 GB, mas activaciones y cache, por lo que cabe holgadamente en GPUs consumer de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el entrenamiento se realizo en Modal, sin especificar el modelo de GPU.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: el autor proporciona `load_latent_lens.py` con PyTorch 2.6.0, transformers 4.57.1, peft 0.17.1 y Pillow; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la evaluacion uso batches de 16 con padding a la izquierda en bf16, y el loader procesa una imagen cada vez.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto | CLEVR test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Latent-Lens (reproduccion) | 1,59 M | no disponible | 70,2 ± 0,7 % | apache-2.0 | Pesos y codigo publicos |
| Texto + LoRA (control) | 270.336 (solo LoRA) | no disponible | 62,3 ± 0,0 % | apache-2.0 | Pesos publicos en el mismo repo |
| Latent-Lens (paper original) | ~1,6 M | no disponible | 81,0 ± 7,9 % | no disponible | Sin codigo ni pesos |

La comparativa natural es frente al brazo de control del propio estudio y frente a la cifra reportada en el paper, ya que no se han identificado otros modelos publicos con el mismo esquema de comunicacion latente VLM-LLM.

## Limitaciones y advertencias
- Dominio muy restringido: entrenado y evaluado exclusivamente en CLEVR (preguntas sinteticas sobre objetos geometricos); no hay evidencia de generalizacion a imagenes naturales.
- Brecha de reproducibilidad: la precision obtenida (70,2 %) queda 10,8 puntos por debajo de la reportada (81,0 %), y la ventaja sobre el control se reduce de 22,7 a 7,9 puntos.
- Dependencia de versiones concretas: el loader fija torch 2.6.0, transformers 4.57.1 y peft 0.17.1; otras versiones pueden alterar resultados.
- Sensibilidad a la decodificacion: la evaluacion uso batches de 16 con padding a la izquierda en bf16, mientras que el loader procesa una imagen cada vez; el autor advierte que preguntas limite pueden cambiar de respuesta (19 de 20 coincidencias en una comprobacion de 20 preguntas).
- Idiomas no declarados; no hay garantia de comportamiento fuera del ingles del dataset.
- Licencia apache-2.0 en los adaptadores, pero los modelos base (SmolVLM-256M-Instruct y Qwen2.5-0.5B) tienen sus propias condiciones que deben respetarse.
- Sin datos de sesgos, alucinacion o robustez fuera del benchmark CLEVR.
- Repo con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo listo para produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/KrishBakshi/latent-lens-repro-model
- Dataset de artefactos de la reproduccion: https://huggingface.co/datasets/KrishBakshi/latent-lens-repro
- Space explicativo: https://huggingface.co/spaces/KrishBakshi/latent-lens-explained
- Resultados detallados: https://huggingface.co/datasets/KrishBakshi/latent-lens-repro/blob/main/RESULTS.md
- Paper (arXiv): https://arxiv.org/abs/2610.41751
- Paper (HTML): https://arxiv.org/html/2610.41751
- Paper (PDF): https://arxiv.org/pdf/2610.41751
- Pagina del poster en NeurIPS 2026: https://neurips.cc/virtual/2026/poster/155307
- Dataset de entrenamiento: https://huggingface.co/datasets/MMInstruction/Clevr_CoGenT_ValA
- Modelo base VLM: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- Modelo base LLM: https://huggingface.co/Qwen/Qwen2.5-0.5B
