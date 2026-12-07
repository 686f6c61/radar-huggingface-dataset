# iamtatsuki05/ModernBERT-JP-1B-init

## Resumen

ModernBERT-JP-1B-init es un checkpoint de ModernBERT de 1.304 millones de parametros con inicializacion aleatoria, publicado por iamtatsuki05 dentro del proyecto MIREI. No es un modelo entrenado ni utilizable para inferencia real: su proposito es servir como punto de partida reproducible para preentrenamiento en japones, con una configuracion de tamano equiparable a la del modelo decoder-only sbintuitions/sarashina2.2-1b (1.000 millones de parametros) para permitir comparaciones controladas entre arquitecturas encoder y decoder bajo condiciones identicas.

La relevancia del checkpoint es metodologica: forma parte de un estudio sobre como afecta la arquitectura (encoder bidireccional frente a decoder causal) a la calidad de los embeddings de frase en japones, presentado en NLP2026 y en el preprint arXiv 2611.41554. El modelo emplea la arquitectura ModernBERT, con codificacion posicional rotatoria (RoPE), atencion con FlashAttention-2 y una longitud maxima de secuencia de 8.192 tokens, y reutiliza el tokenizador SentencePiece de sarashina2.2 con un vocabulario de 102.400 entradas.

Al tratarse de pesos sin entrenar, sus salidas son esencialmente aleatorias y cualquier evaluacion de calidad carece de sentido hasta que se complete el preentrenamiento. La ficha se centra, por tanto, en sus especificaciones estructurales y en su papel como artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder bidireccional) |
| Parametros totales | 1.304.423.936 (1.304 M; 1.120 M sin embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un checkpoint de inicializacion no tiene sentido practico) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; repo de 2,6 GB) |
| Dimension de embedding | 1.792 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Tarea de pipeline | fill-mask (masked language modeling) |
| Requisitos de software | transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0, flash-attn >= 2.7.3 |

## Arquitectura y entrenamiento

ModernBERT es una familia de encoders tipo transformer que moderniza el diseno de BERT: sustituye la codificacion posicional absoluta por RoPE, emplea atencion con FlashAttention-2, alterna capas de atencion global y local para abaratar el coste en contextos largos y usa capas de normalizacion pre-norm con activaciones GeGLU. En este checkpoint concreto, la dimension de embedding es 1.792 y la ventana maxima alcanza los 8.192 tokens, coherente con el enfasis de ModernBERT en contextos largos.

El punto critico es que este modelo no ha sido entrenado. Los pesos son aleatorios, generados a partir del checkpoint de configuracion iamtatsuki05/ModernBERT-JP-1B-settings, y el autor lo declara explicitamente como "starting point for pre-training, not a usable model". No hay datos de entrenamiento, numero de tokens, composicion del corpus ni fases de RLHF o DPO porque no existe fase de entrenamiento alguna. El tokenizador se hereda del modelo sarashina2.2, lo que garantiza que la comparacion con arquitecturas decoder-only del mismo proyecto use exactamente el mismo vocabulario y segmentacion.

La innovacion tecnica del proyecto no reside en el checkpoint en si, sino en el diseno experimental: emparejar un encoder ModernBERT y un decoder Llama con el mismo tokenizador y un presupuesto de parametros comparable (1.304 M frente a 1.224 M) para aislar el efecto de la arquitectura en tareas de representacion de frases en japones.

## Capacidades

- Generacion de texto: no. Es un encoder bidireccional con pesos aleatorios; no genera texto.
- Razonamiento, codigo y matematicas: no disponibles; el modelo no ha sido entrenado.
- Masked language modeling: la cabeza de fill-mask esta presente estructuralmente, pero las predicciones son aleatorias hasta completar el preentrenamiento.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al japones por diseno del tokenizador y del corpus previsto.
- Capacidades especiales: ninguna; no hay modo thinking, vision ni audio.
- Embeddings de frase: potenciales tras el preentrenamiento y el ajuste correspondiente, que es el objetivo declarado del proyecto MIREI.

## Casos de uso

- Preentrenamiento desde cero en japones: el checkpoint sirve como inicializacion reproducible para experimentos de MLM con ModernBERT, evitando tener que reconstruir la configuracion a mano y garantizando que el punto de partida coincide con el del resto de la serie MIREI.
- Comparacion controlada encoder frente a decoder: investigadores que quieran medir el efecto de la arquitectura en embeddings de frase en japones pueden entrenar este modelo y el Llama-JP-1B-init con el mismo corpus y tokenizador, y comparar resultados sin sesgos de tokenizacion.
- Reproducibilidad de resultados academicos: al fijar configuracion, tokenizador y numero de parametros, facilita replicar los experimentos del preprint arXiv 2611.41554 y del articulo de NLP2026.
- Base para ajuste en tareas de comprension del japones: tras el preentrenamiento, el encoder puede adaptarse a clasificacion de texto, analisis de sentimiento o reconocimiento de entidades en corpus japoneses con contextos de hasta 8.192 tokens.
- Experimentos de eficiencia en contextos largos: la combinacion de RoPE, atencion local/global y FlashAttention-2 permite estudiar el coste computacional de ventanas largas en japones con un modelo de ~1.300 M de parametros.
- Docencia y formacion: util como ejemplo practico de como se define y publica un checkpoint de inicializacion para un pipeline de preentrenamiento, con requisitos de software y codigo de ejemplo incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un checkpoint con pesos aleatorios, cualquier metrica de calidad (MMLU, JGLUE, accuracy en fill-mask) seria equivalente al azar y no aportaria informacion sobre el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,6 GB solo para pesos, mas activaciones y cache; en la practica unos 4-6 GB con lotes pequenos.
- VRAM estimada en float32: unos 5,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para pruebas; A100, H100 o L40S para preentrenamiento a escala.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090. En GPUs de 8 GB puede requerir cuantizacion o lotes muy pequenos.
- Opciones de despliegue: transformers con accelerate y FlashAttention-2 (configuracion oficial); vLLM y TGI no estan pensados para modelos fill-mask de este tipo; llama.cpp y Ollama no ofrecen soporte practico para ModernBERT.
- Latencia y throughput: no disponibles; no se han publicado mediciones y, sin entrenamiento, carecen de interes.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| ModernBERT-JP-1B-init (este) | ModernBERT encoder | 1.304 M | 8.192 | MIT | Inicializacion aleatoria |
| iamtatsuki05/Llama-JP-1B-init | Llama decoder | 1.224 M | no disponible | no disponible en la informacion | Inicializacion aleatoria |
| sbintuitions/sarashina2.2-1b | Decoder (familia Sarashina) | ~1.000 M | no disponible en la informacion | no disponible en la informacion | Modelo entrenado |
| ModernBERT base (original) | ModernBERT encoder | ~149 M | 8.192 | Apache 2.0 | Modelo entrenado (ingles) |

La comparacion relevante es interna al proyecto MIREI: el Llama-JP-1B-init comparte tokenizador y presupuesto de parametros, lo que lo convierte en el control ideal para aislar el efecto encoder frente a decoder. Frente a sarashina2.2-1b, la diferencia clave es que aquel esta entrenado y este no; frente al ModernBERT original, el cambio es el idioma (japones) y el tamano (1.300 M frente a 149 M).

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no produce salidas significativas. No debe usarse en produccion ni para evaluaciones de calidad hasta completar el preentrenamiento.
- Sin datos de entrenamiento: no hay informacion sobre corpus, numero de tokens ni fases de alineacion, por lo que no pueden evaluarse sesgos aprendidos.
- Idioma unico: el tokenizador y el diseno estan orientados al japones; el rendimiento en otros idiomas no esta previsto.
- Licencia MIT: permite uso comercial y modificacion, pero al no existir un modelo entrenado la licencia se aplica a un artefacto sin capacidad funcional practica.
- Sin variantes cuantizadas ni soporte en runtimes de inferencia populares: no hay GGUF, AWQ ni GPTQ publicados.
- Riesgo de confusion: el nombre "1B" puede llevar a error; los parametros reales son 1.304 M y el modelo no es un generador de texto.
- Dependencias estrictas: requiere transformers >= 4.51.0 y flash-attn >= 2.7.3, lo que puede complicar la instalacion en entornos con versiones fijas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-init
- Checkpoint de configuracion: https://huggingface.co/iamtatsuki05/ModernBERT-JP-1B-settings
- Modelo hermano Llama-JP-1B-init: https://huggingface.co/iamtatsuki05/Llama-JP-1B-init
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Tokenizador de referencia sarashina2.2: https://huggingface.co/collections/sbintuitions/sarashina22
- Modelo sarashina2.2-1b: https://huggingface.co/sbintuitions/sarashina2.2-1b
- Preprint arXiv 2611.41554: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
