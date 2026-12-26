# Mateenkhan1122/alif-arabic-06-100m

## Resumen

MSSE-100M-Arabic-6 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado por Abdul Mateen (usuario Mateenkhan1122 en Hugging Face). Se trata de un modelo de lenguaje causal con arquitectura Mixture-of-Experts disperso, entrenado desde cero (sin modelo base previo), con 98.550.272 parametros totales y aproximadamente 61 millones activos por token.

El modelo combina atencion local con ventana deslizante de 4096 tokens y atencion global en capas concretas (capas 3, 7 y 11), junto con 6 expertos enrutados mas un experto compartido por capa, del que se activan los dos expertos mas relevantes por token. Fue entrenado con 625 millones de tokens (objetivo) sobre el dataset MSSE-Dataset-Arabic, con una longitud de secuencia de entrenamiento de 2048 tokens y un vocabulario de 48.000 tokens mediante el tokenizador MSSE-Tokenizer.

Es relevante como ejemplo de investigacion en modelos MoE pequenos para idiomas de bajos recursos: el modelo es un base model puro (sin instruccion ni alineamiento de seguridad), lo que lo convierte en punto de partida para experimentacion academica y fine-tuning, no para uso en produccion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE disperso con GQA y atencion local/global |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2048 entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Arabe (ar) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (FP16) |
| Vocabulario | 48.000 tokens (MSSE-Tokenizer) |
| Capas | 12 |
| Tamano oculto | 512 |
| Cabezas de atencion | 8 query, 2 key-value (GQA) |
| Expertos | 1 compartido + 6 enrutados, top-2 activos por capa |
| Ventana deslizante | 4096 tokens en capas locales |
| Tokens de entrenamiento | 625M (objetivo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con 12 capas y tamano oculto de 512. La atencion utiliza 8 cabezas de query y 2 cabezas key-value (grouped-query attention). La atencion multi-escala combina capas locales con ventana deslizante de 4096 tokens con capas de atencion global (capas 3, 7 y 11, empezando desde 0), aunque las secuencias de entrenamiento fueron de 2048 tokens, mas cortas que la ventana. Cada capa contiene un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se seleccionan los dos de mayor activacion por token; el bloque experto usa SwiGLU con tamano intermedio de 512. Otras caracteristicas: RMSNorm pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados, y ausencia de terminos de bias en las capas lineales. Se emplea una perdida auxiliar de balanceo de carga con coeficiente 0.01.

El reparto de parametros es: expertos 66.060.288, embedding de tokens (atado) 24.576.000, atencion 7.864.320, routers 36.864 y normalizacion 12.800. El entrenamiento uso AdamW (betas 0.9 y 0.95), learning rate pico de 6e-4, warmup de 200 pasos seguido de decaimiento coseno hasta el 10% del pico, weight decay de 0.1, gradient clipping de 1.0, 131.072 tokens por paso de optimizador, aproximadamente 4.769 pasos planificados, precision mixta (bfloat16 o float16) y semilla de inicializacion 1234 compartida entre la familia. Los datos se construyeron extrayendo el texto de cada registro, uniendo campos como instruccion y respuesta con saltos de linea, tokenizando cada documento con `</s>` como fin y empaquetando en secuencias de longitud fija. La perdida reportada es aproximada (entre 2 y 3, cifra del autor). No se aplico RLHF, DPO ni instruccion.

## Capacidades

- Generacion de texto en arabe en modo autoregresivo (modelo causal base).
- Razonamiento de lenguaje limitado propio de un modelo de 61M parametros activos.
- Capacidad multilingue debil: solo entrenado para arabe; fuera de ese idioma se esperan resultados pobres.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso avanzado.
- No tiene modo thinking, vision ni audio.
- No sigue instrucciones: es un base model sin fine-tuning de instruccion ni alineamiento.

## Casos de uso

- Investigacion sobre MoE disperso de pequena escala: comparar el comportamiento de 1+6 expertos con top-2 activos frente a modelos densos de tamano similar en arabe.
- Educacion y aprendizaje: inspeccionar la implementacion del router, la perdida auxiliar y la atencion multi-escala con codigo propio (`model.py`).
- Punto de partida para fine-tuning: servir como base preentrenada para adaptar a tareas de clasificacion o generacion arabe con datasets pequenos.
- Experimentacion con tokenizacion arabe: probar el MSSE-Tokenizer de 48.000 tokens en tareas de tokenizacion y perplexidad.
- Generacion de texto exploratoria: completar frases o parrafos en arabe para analisis cualitativo de fluidez y coherencia.
- Estudio de perdida y convergencia: reproducir la configuracion de entrenamiento (625M tokens, 4.769 pasos, lr 6e-4) como referencia en experimentos de escalado.
- Prototipado de pipelines de inferencia: validar carga de safetensors y decodificacion con `torch` y `tokenizers` sin depender de `AutoModelForCausalLM`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la perdida reportada es aproximada (entre 2 y 3) y que no existen resultados de benchmark separados; la perdida por si sola no demuestra la utilidad o precision de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos (98,5M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU consumer, cualquier tarjeta con 1-2 GB de VRAM libre es suficiente (por ejemplo, GTX 1650, RTX 3060, RTX 4090).
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: carga manual con `torch`, `safetensors` y `tokenizers` segun el codigo de la model card; no es compatible con `AutoModelForCausalLM`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado datos de rendimiento en benchmarks que permitan una comparativa cuantitativa. La familia MSSE incluye variantes equivalentes en urdu (MSSE-100M-Urdu-1 a MSSE-100M-Urdu-8) con el mismo objetivo de 625M tokens de entrenamiento; el resto de modelos comparables de la misma categoria (MoE pequenos en arabe) no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Idioma |
|---|---|---|---|---|
| MSSE-100M-Arabic-6 | 98,5M totales (~61M activos) | 2048 entrenados / 8192 configurado | cc-by-4.0 | Arabe |
| MSSE-100M-Urdu-1 a 8 | 98,5M totales (~61M activos) | 2048 entrenados / 8192 configurado | cc-by-4.0 | Urdu |
| Alternativas MoE pequenas en arabe | No disponible | No disponible | No disponible | Arabe |

## Limitaciones y advertencias

- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- No sigue instrucciones; no debe usarse como asistente conversacional sin fine-tuning previo.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado solo para arabe; rendimiento debil fuera de ese idioma.
- Contexto efectivo limitado a 2048 tokens pese a que el maximo configurado sea 8192; el modelo no fue entrenado mas alla de 2048.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero la model card pide no usarlo para atacar sistemas, crear malware, fraude, acoso, invadir la privacidad o generar desinformacion; estas peticiones no anaden condiciones a la licencia.
- Fuera de alcance: decisiones medicas, legales, financieras o de seguridad, y cualquier uso donde un error pueda causar dano.
- No es compatible con `AutoModelForCausalLM`; requiere el codigo propio (`model.py`) del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-06-100m
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Familia MSSE (ejemplo en urdu): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
