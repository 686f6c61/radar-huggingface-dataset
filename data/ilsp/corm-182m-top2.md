# ilsp/CoRM-182M-top2

## Resumen

CoRM-182M-top2 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el ILSP (Instituto de Procesamiento del Lenguaje y del Habla, Grecia), presentado en el articulo "Beyond Magnitude: Contrastive Routing for Modular Mixture-of-Experts". El modelo implementa un enrutamiento contrastivo de expertos, una propuesta que se aleja de la seleccion basada unicamente en la magnitud de los logits del router. Es un checkpoint base de 777 millones de parametros totales, de los cuales 266 millones estan activos por token, con 8 expertos y seleccion top-2.

Arquitectonicamente es un transformer decoder de 12 capas, hidden size 768, atencion con GQA (12 cabezas de atencion, 4 cabezas KV) y ventana de contexto de 1024 tokens. Fue preentrenado sobre The Pile con aproximadamente 31 mil millones de tokens. Su relevancia actual reside en ser una implementacion abierta y reproducible de una variante de enrutamiento MoE, orientada a investigacion sobre modularidad y eficiencia computacional mas que a uso productivo directo.

Se trata de un modelo base sin ajuste por instrucciones, con licencia Apache 2.0 y codigo de modelado personalizado que requiere `trust_remote_code=True`. Su tamano reducido y su naturaleza experimental lo hacen adecuado para estudiar dinamicas de enrutamiento y para servir de base a experimentos de fine-tuning, no como sustituto de modelos de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con mixture-of-experts (MoE), enrutamiento top-2 contrastivo |
| Parametros totales | 782.331.660 (segun safetensors); 777M segun model card |
| Parametros activos | 266M |
| Longitud de contexto | 1024 tokens (max position embeddings) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (preentrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Hidden size | 768 |
| Capas | 12 |
| Cabezas de atencion | 12 (4 cabezas KV, GQA) |
| Intermediate size | 3072 |
| Numero de expertos | 8 |
| Expertos por token | 2 |
| Vocab size | 51200 (GPT-2 BPE) |
| Dtype | bfloat16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder con capas MoE intercaladas, en la que cada token se enruta a 2 de los 8 expertos disponibles. La innovacion central descrita en el articulo es el enrutamiento contrastivo: en lugar de seleccionar expertos segun la magnitud de los logits del router, se emplea una senal de contraste entre expertos. El checkpoint incluye codigo de modelado personalizado, lo que obliga a cargarlo con `trust_remote_code=True`.

El entrenamiento se realizo sobre The Pile (version uncopyrighted) con el tokenizador GPT-2 BPE, durante aproximadamente 31 mil millones de tokens (60.000 pasos x 512 secuencias x 1024 tokens). Se uso learning rate 5e-4 con decaimiento coseno hasta 5e-5, un 1% de warmup, coeficiente de loss de balanceo de carga de 1e-2, precision bf16 y 4 GPUs. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo exclusivamente preentrenado. El codigo de entrenamiento y los scripts de lanzamiento estan publicados en el repositorio de GitHub del proyecto.

## Capacidades

- Generacion de texto autoregresiva a nivel de modelo base (continuacion de secuencias), sin alineacion por instrucciones.
- Modelado de lenguaje y prediccion del siguiente token sobre texto en ingles de dominio general (procedente de The Pile).
- Capacidad de razonamiento y conocimiento factual limitada por el tamano y por el regimen de preentrenamiento; no hay evaluacion publicada por capacidad en la informacion disponible.
- Soporte de tool calling / function calling: no disponible (modelo base, sin entrenamiento para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas; el corpus de entrenamiento es mayoritariamente ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Uso como banco de pruebas para estudiar el enrutamiento MoE y la modularidad de expertos.

## Casos de uso

- Investigacion sobre enrutamiento MoE: el modelo permite reproducir y analizar el comportamiento del enrutamiento contrastivo top-2 frente al enrutamiento por magnitud, comparando distribucion de carga entre expertos y calidad de la continuacion.
- Fine-tuning experimental sobre dominios acotados: al ser un base model de 266M parametros activos, puede ajustarse con LoRA o full fine-tuning en un unico dominio (por ejemplo, texto juridico o tecnico) con recursos modestos.
- Generacion de texto de continuacion en pipelines de investigacion: util para tareas de completado de frases y evaluacion de perplejidad en corpus controlados.
- Ablaciones academicas: sirve como baseline de bajo coste para comparar variantes de arquitectura MoE en papers y tesis, dado que el codigo de entrenamiento es publico.
- Prototipado de sistemas de generacion en entornos con presupuesto de computo reducido: los 266M parametros activos permiten inferencia en GPUs de consumo con cuantizacion manual, aunque el autor no publica variantes cuantizadas.
- Educacion y divulgacion: ejemplo didactico de implementacion MoE con GQA y enrutamiento top-2 en transformers, con codigo legible y reproducible.
- Experimentos de destilacion: puede actuar como profesor o alumno en estudios de destilacion de conocimiento entre arquitecturas densas y MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (arXiv:2609.01100) para resultados zero-shot en nueve benchmarks de razonamiento, pero los numeros concretos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 782M parametros ocupan aproximadamente 1,6 GB de pesos, mas activaciones y overhead del runtime; en la practica se recomienda reservar 4-6 GB. En fp32, unos 3,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 3070, RTX 4090) es suficiente; para entrenamiento, el autor uso 4 GPUs (modelo no especificado).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: la implementacion oficial es la de transformers con `trust_remote_code=True`. No hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI, y la model card advierte que la implementacion de Hugging Face no usa KV cache e ignora `attention_mask`, por lo que la inferencia con secuencias acolchadas no es fiable.
- Latencia y throughput: no disponibles. La ausencia de KV cache implica recalculo completo del contexto en cada paso, lo que degrada el throughput en generaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| CoRM-182M-top2 | 777M | 266M | 1024 | Apache 2.0 | MoE top-2 con enrutamiento contrastivo, base model |
| Switch Transformer (base, referencia) | ~1.600M | ~1.600M | 512-1024 | Apache 2.0 (implementaciones) | MoE top-1, referencia historica de enrutamiento |
| GShard / MoE clasico | variable | variable | 1024 | variable | Enrutamiento top-2 por magnitud, base conceptual de CoRM |
| Modelos densos ~300M (p. ej. GPT-2 small) | 124M-350M | todos | 1024 | variable | Baseline denso sin modularidad |

La comparacion cuantitativa de rendimiento no esta disponible en la informacion proporcionada. La diferencia principal de CoRM frente a alternativas MoE clasicas es el mecanismo de enrutamiento contrastivo y su publicacion abierta con codigo de entrenamiento.

## Limitaciones y advertencias

- Es un modelo base preentrenado sobre The Pile; no esta ajustado por instrucciones y no debe usarse directamente como asistente conversacional.
- La implementacion de Hugging Face no utiliza KV cache e ignora `attention_mask`: es necesario pasar secuencias sin padding, lo que limita su uso en produccion con lotes.
- Ventana de contexto de solo 1024 tokens, insuficiente para la mayoria de aplicaciones modernas de contexto largo.
- Riesgo elevado de alucinacion y de generar contenido sesgado o toxico, dado el corpus de entrenamiento (The Pile) y la ausencia de alineacion.
- Idiomas: no se declaran capacidades multilingues; el rendimiento fuera del ingles es incierto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo en entornos sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- Tamano y regimen de entrenamiento (31B tokens) son reducidos para estandares actuales; el conocimiento factual y el razonamiento seran limitados.
- El numero de parametros totales difiere entre la model card (777M) y los safetensors (782M); conviene verificar al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilsp/CoRM-182M-top2
- Coleccion CoRM: https://huggingface.co/ilsp/CoRM
- Articulo: https://arxiv.org/abs/2609.01100
- Codigo de entrenamiento: https://github.com/athena-ilsp/CoRM
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
