# bascilly-experimental/Notio-3.7M-RNN-v1

## Resumen

Notio-3.7M-RNN-v1 es un modelo de lenguaje a nivel de carácter desarrollado por el usuario bascilly-experimental (bajo el identificador @ContextReq), publicado en Hugging Face con licencia Apache 2.0. Se trata de un ejercicio deliberadamente minimalista: un modelo de 3.735.040 parámetros construido sobre una pila de dos bloques GRU con dimensión de modelo 512, entrenado sobre el corpus TinyStories. Su relevancia no reside en competir con modelos de gran escala, sino en servir como banco de pruebas reproducible de un pipeline completo de datos, tokenización y entrenamiento con recursos muy limitados.

La innovación conceptual del modelo es su vocabulario curado de 109 tokens que cabe íntegramente en un byte por identificador: 8 etiquetas especiales de frontera y espaciado (`<bos>`, `<eos>`, `<spc>`, `<nwl>`, `<tab>`, `<pad>`, `<msk>` y una adicional), 94 caracteres ASCII imprimibles y 7 signos de puntuación tipográfica. El flujo de entrenamiento es, por tanto, un stream u8 plano, y toda la representación legible para humanos se reconstruye en tiempo de decodificación mediante un decoder en tiempo de ejecución que mapea las etiquetas a sus efectos y las elimina de la salida.

El modelo se entrenó en menos de 24 horas sobre una única GTX 1660 SUPER de 6 GB, alcanzando una pérdida de validación de 0,679 en el paso 24.000. Es un modelo en inglés, de generación de texto, sin capacidades de razonamiento, código, tool calling ni multimodalidad. Su interés es educativo y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN con 2 bloques GRU, pre-LayerNorm y conexiones residuales |
| Parametros totales | 3.735.040 (fp32, ~15 MB de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (block_size), con BPTT truncado con estado persistente |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch `.pt` (config embebida, cargar con `weights_only=False`) |

## Arquitectura y entrenamiento

La arquitectura es una pila modular: capa 0 (datos) → capa 1 (embedding) → 2 bloques GRU (capa 2) → capa 11 (cabeza). El embedding combina `wte` (109×512) y `wpe` (1024×512). El núcleo son dos bloques GRU con `d_model=512`, pre-LayerNorm y residual. La cabeza aplica LayerNorm seguida de un `lm_head` de 109 vías con pesos atados a `wte`. El entrenamiento usa BPTT truncado con estado: los gradientes se truncan por ventana de 1024, el estado de la RNN se arrastra y se desacopla del grafo, y solo se reinicia al final de cada barrido.

Los datos provienen de roneneldan/TinyStories (TinyStoriesV2-GPT4-train), limpiado y filtrado a historias que contienen únicamente caracteres dentro del vocabulario: 2.118.989 historias, que resultan en 1.799.636.685 identificadores de entrenamiento y 95.696.324 de validación (split 95/5 alineado a frontera de historia, con hash de concatenación verificado). El pipeline es tag → purge → tokenize, paralelizado y verificado byte a byte con manifiesto sha256 y round-trip del tokenizador (`ids identical: True`, `display identical: True`).

Hiperparámetros de entrenamiento: optimizador AdamW con grad-clip 1.0, learning rate 4e-4 con warmup de 500 pasos y decaimiento coseno hasta 4e-5 en 27.000 pasos, batch B=32 y T=1024 (32.768 tokens por paso). Hardware: una GTX 1660 SUPER de 6 GB, ~105k tokens/s, ~2,3 horas por ejecución. Checkpoints cada 1.000 pasos con pérdida de train/val, lr, pesos y dos historias muestreadas (reanudable). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, orientada a historias cortas de estilo TinyStories.
- Modelado de secuencias con estado persistente entre ventanas de 1024 tokens (BPTT truncado con estado arrastrado).
- Vocabulario cerrado de 109 tokens que cabe en un byte por identificador, lo que simplifica el almacenamiento y el procesamiento del stream.
- Decodificacion en tiempo de ejecucion con mapeo de etiquetas de frontera (`<nwl>`→salto de linea, `<spc>`→espacio; `<bos>`, `<eos>`, `<pad>`, `<msk>` se descartan).
- Muestreo configurable con temperatura y top-k mediante `src/sampler.py` y CLI `src/complete.py`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (solo ingles).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia y divulgacion de pipelines de NLP: el modelo sirve para ilustrar de extremo a extremo la construccion de un corpus, la tokenizacion a nivel de caracter, el split train/val con verificacion criptografica y el entrenamiento con BPTT truncado, todo reproducible en una GPU de consumo.
- Prototipado rapido de generacion de historias infantiles: con prompts como "Once upon a time, there was", el modelo produce continuaciones coherentes a nivel local dentro del dominio TinyStories, util para demos y pruebas de concepto.
- Banco de pruebas de tokenizadores y decoders: el vocabulario curado de 109 tokens y el round-trip byte-exact permiten validar implementaciones de tokenizacion y de mapeo de etiquetas de frontera sin depender de tokenizadores BPE complejos.
- Experimentacion con RNNs en la era de los transformers: sirve para comparar el rendimiento de una GRU de 3,7M parametros frente a arquitecturas basadas en atencion en tareas de modelado de lenguaje de dominio restringido.
- Pruebas de infraestructura de entrenamiento en hardware modesto: con ~105k tokens/s en una GTX 1660 SUPER, es adecuado para validar bucles de entrenamiento, reanudacion desde checkpoints y monitorizacion de perdida antes de escalar a modelos mayores.
- Generacion de datos sinteticos de bajo coste para aumentar corpus de historias cortas en ingles, siempre que se filtre y revise la calidad de la salida.
- Reproduccion de experimentos: los checkpoints cada 1.000 pasos con historias muestreadas permiten analizar la evolucion del aprendizaje y la calidad de la generacion a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion de 0,679 en el paso 24.000, junto con el throughput de entrenamiento de ~105k tokens/s en una GTX 1660 SUPER.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (pesos de ~15 MB mas estados de la GRU y buffers de contexto); cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio autor entreno en una GTX 1660 SUPER de 6 GB.
- Cabe en GPU de consumo: si, practicamente en cualquier modelo (GTX 1660, RTX 3060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: scripts propios del repositorio (`src/sampler.py`, `src/complete.py`) con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican datos de inferencia; solo se reporta el throughput de entrenamiento (~105k tokens/s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. Como referencia cualitativa de la misma categoria (modelos minimos de generacion de texto en ingles):

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notio-3.7M-RNN-v1 | 3,7M | 1024 | GRU (2 bloques) | Apache 2.0 | Hugging Face |
| Alternativas TinyStories de referencia | no disponible | no disponible | transformer pequeno | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables con datos de rendimiento verificables.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con TinyStories, por lo que su salida se limita a historias cortas infantiles en ingles y no generaliza a otros registros.
- Calidad limitada: la perdida de validacion de 0,679 y las muestras publicadas revelan incoherencias semanticas, repeticiones y frases sin sentido ("Spot disappeared into the fog, but he just couldn't see it again").
- Riesgo de alucinacion: como todo modelo de lenguaje, genera contenido plausible pero falso; en este caso, ademas, con frecuencia gramaticalmente incorrecto.
- Vocabulario cerrado: solo modela 109 caracteres; cualquier texto fuera de ese conjunto no puede representarse directamente y debe filtrarse o mapearse.
- Limitacion de contexto: ventana de 1024 tokens con estado arrastrado; no apto para documentos largos.
- Solo ingles: no soporta otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para produccion por su tamano y calidad.
- Estado experimental: el autor lo etiqueta como v1 y como "deliberately minimal"; no hay garantias de mantenimiento ni de soporte.
- Sin tooling estandar: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que complica su integracion en infraestructuras de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bascilly-experimental/Notio-3.7M-RNN-v1
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
