# JkicFR/dropletto

## Resumen

Dropletto es un modelo de lenguaje de tipo decoder-only transformer con aproximadamente 5 millones de parametros (5.049.600 exactamente), desarrollado por JkicFR y publicado bajo licencia MIT. Se trata de un experimento de entrenamiento desde cero, sin pesos preentrenados ni destilacion, cuyo objetivo es demostrar que es posible construir un modelo conversacional funcional que quepa en unos pocos megabytes de RAM y se ejecute en CPU gratuita de Hugging Face Spaces.

El modelo se entrena sobre el dataset TinyStories (20.000 documentos, unos 4,9 millones de tokens) combinado con un corpus escrito a mano de "personalidad" e instrucciones conversacionales de aproximadamente 370.000 tokens. La arquitectura emplea 6 bloques con atencion causal RoPE, RMSNorm y MLP SwiGLU, con un tamano oculto de 256 y una ventana de contexto de 512 posiciones rotatorias (aunque entrenado con ventanas de 256 tokens).

Su relevancia es fundamentalmente pedagogica y de divulgacion: sirve como ejemplo reproducible de pipeline completo (tokenizador BPE byte-level de 2.048 tokens entrenado en Python puro, bucle de entrenamiento, scripts de preparacion de datos y app Gradio) y como banco de pruebas para experimentos de bajo coste. No esta pensado para tareas de produccion ni para razonamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, pre-norm |
| Parametros totales | 5.049.600 (embeddings de entrada atados a la cabeza de salida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 posiciones rotatorias (entrenado con ventanas de 256 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint en float32; bfloat16 en autocast de GPU) |
| Idiomas soportados | no disponibles (entrenado principalmente en ingles via TinyStories) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch `.pt` (~20 MB) |

## Arquitectura y entrenamiento

Dropletto es un transformer decoder-only pre-norm con 6 bloques, cada uno compuesto por atencion causal con embeddings rotatorios (RoPE, theta = 10.000) y un MLP SwiGLU con dimension feed-forward de 640. El tamano oculto es 256, distribuido en 8 cabezas de 32 dimensiones. La normalizacion usa RMSNorm con epsilon 1e-5. El tokenizador es un BPE byte-level de 2.048 tokens (256 tokens de byte + 1.788 merges + 4 tokens especiales) entrenado en Python puro sin dependencias externas. El checkpoint ocupa unos 20 MB en float32.

El entrenamiento se realizo en dos etapas sobre una CPU de 6 nucleos (i5-8600K, 4 hilos), con AdamW (beta1 0.9, beta2 0.99, weight decay 0.1), recorte de gradiente 1.0, warmup lineal de 60 pasos y decaimiento coseno con LR pico 2e-3. La etapa de preentrenamiento uso 340 pasos con batches de 32 x 256 tokens (8.192 tokens por paso, 2,79 millones de tokens en total), mezclando un 9 % de batches del corpus de chat. La etapa 2 (SFT de chat) consistio en 100 pasos sobre una mezcla equilibrada de turnos de persona escritos a mano y turnos de historias (0,82 millones de tokens, LR 2e-4, 5,5 minutos). No se empleo RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional breve: saludos, small talk y respuestas sobre su propia identidad.
- Narracion de historias infantiles cortas al estilo TinyStories.
- Respuestas factuales muy simples (sol, agua, animales, colores, conteo), aunque con alta tasa de error.
- Formato de turnos `user -> assistant` mediante tokens especiales.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de capacidades multimodales (vision, audio) ni modo thinking.
- Capacidad multilingue practicamente nula: el corpus de entrenamiento es en ingles.

## Casos de uso

- Docencia y divulgacion de LLMs: el repositorio incluye tokenizador, modelo, bucle de entrenamiento y scripts de datos, lo que permite reproducir el pipeline completo en unos 40 minutos de CPU y explicar cada componente por separado.
- Experimentacion academica de bajo coste: sirve como baseline para estudiar tecnicas de tokenizacion, schedules de LR o mezcla de datos sin necesidad de GPU.
- Demostracion interactiva en Spaces: la app Gradio cabe en CPU basica y permite mostrar el comportamiento de un modelo de 5M de parametros en vivo.
- Pruebas de integracion de pipelines de despliegue: util para validar flujos de carga de checkpoints, variables de entorno (`DROPLETTO_CHECKPOINT`) y empaquetado en Hugging Face Spaces antes de escalar a modelos mayores.
- Generacion de micro-relatos infantiles para prototipos de interfaces de cuentacuentos, aceptando la calidad limitada del texto.
- Test de juguete para evaluar estrategias de muestreo (temperatura, top-p) y su efecto en la coherencia en modelos muy pequenos.
- Verificacion de recetas de entrenamiento en CPU: permite medir throughput (1.500-2.600 tokens/s en 4 hilos) y comparar configuraciones de hardware sin coste de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta perdidas de validacion y perplejidad:

| Metrica | Historias | Chat |
|---|---|---|
| Val loss preentrenamiento | 2,7235 | 2,6409 |
| Val loss tras SFT | 2,7809 | 2,6398 |
| Perplejidad final (held-out) | 16,1 | 14,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (checkpoint de ~20 MB mas activaciones); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera; el autor entrena y ejecuta en CPU. Funciona en CPU basica de Hugging Face Spaces.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: PyTorch nativo (`scripts/sample.py`), app Gradio (`app.py`) y Hugging Face Spaces con SDK Gradio 5.50.0. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.500-2.600 tokens/s en entrenamiento con 4 hilos de un i5-8600K; no se reporta throughput de inferencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de tamano similar (por ejemplo, variantes de TinyStories) con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia total de conocimiento del mundo: solo ha visto 5,3 millones de tokens, por lo que no puede responder preguntas factuales de forma fiable.
- No razona, no escribe codigo y produce texto sin sentido con frecuencia; el propio autor lo describe como "un juguete, no un asistente".
- Alto riesgo de alucinacion incluso en preguntas simples (colores, conteo, animales).
- Ventana de contexto efectiva de 256 tokens en entrenamiento, aunque la configuracion declare 512 posiciones rotatorias; las conversaciones largas degradan la coherencia.
- Idioma limitado al ingles por la composicion del corpus; no se garantiza ningun comportamiento en castellano.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre TinyStories y datos escritos a mano, puede reflejar los sesgos de ese corpus infantil.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion por su calidad y tamano.
- Dependencias minimas (`torch`, `numpy`, `gradio`) y Python 3.10+; el tokenizador no tiene dependencias externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JkicFR/dropletto
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Git LFS (mencionado para el despliegue): https://git-lfs.com/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
