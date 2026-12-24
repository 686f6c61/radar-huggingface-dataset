# Jadro-ML/Nejtron-1-50M-Base

## Resumen

Nejtron-1-50M-Base es un modelo de lenguaje de 51,9 millones de parámetros entrenado desde cero por Jadro ML sobre TinyStories, un corpus de cuentos infantiles sencillos en inglés. Su única función es continuar texto: se le da el inicio de un cuento y lo completa. Es un modelo base, sin ajuste por instrucciones ni por preferencias, por lo que no mantiene conversaciones ni sigue órdenes.

Arquitectura Llama (`LlamaForCausalLM`) con 14 capas, dimensión oculta de 512, 8 cabezas de atención, tamaño de feed-forward de 1536, RMSNorm, RoPE, SwiGLU y embeddings de entrada y salida compartidos. El contexto es de 512 tokens y el tokenizador es un SentencePiece BPE propio de 8.192 tokens entrenado sobre el mismo dataset.

Es relevante como referencia de entrenamiento reproducible de bajo coste: 1,04 \u00fee miles de millones de tokens procesados en una única GPU AMD Radeon RX 9060 XT (ROCm) en 19,7 horas, con pérdida de validación final de 1,068 (perplejidad 2,9). La familia comparte receta con Nejtron-1-25M-Base, lo que permite estudiar el efecto del tamaño a escala muy pequeña.

## Especificaciones t\u00e9cnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`), decoder-only |
| Parametros totales | 51.919.360 (51,9M) |
| Parametros activos | No procede (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF (Q4_K_M y otras variantes en el repo GGUF) |
| Idiomas soportados | Ingl\u00e9s |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, `model.safetensors`, 208 MB); GGUF en repo aparte |
| Capas | 14 |
| Dimension oculta | 512 |
| Cabezas de atencion | 8 |
| Tamano feed-forward | 1536 |
| Tokenizador | SentencePiece BPE propio, 8.192 tokens |
| Embeddings | Entrada/salida compartidos (tied) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama can\u00f3nica a escala reducida: 14 capas de atenci\u00f3n con RMSNorm, codificaci\u00f3n posicional rotativa (RoPE) y capas feed-forward con activaci\u00f3n SwiGLU, con embeddings atados entre la entrada y la salida. No incorpora mecanismos de atenci\u00f3n lineal, decodificaci\u00f3n especulativa ni mezcla de expertos.

El entrenamiento utiliza la partici\u00f3n de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de cuentos, 532M tokens). El modelo vio 1,04 \u00fabe tokens (unas 2 pasadas sobre los datos, aproximadamente 20 tokens por par\u00e1metro) en 126.953 pasos con lotes de 16 secuencias de 512 tokens. Se optimiz\u00f3 con AdamW (weight decay 0,1), tasa de aprendizaje pico de 5e-4 con 1.000 pasos de calentamiento y decaimiento coseno hasta 5e-5, recorte de gradiente de 1,0 y precisi\u00f3n mixta fp16. El hardware fue una \u00fanica AMD Radeon RX 9060 XT con ROCm durante 19,7 horas. La p\u00e9rdida de validaci\u00f3n final fue 1,068 (perplejidad 2,9) sobre la partici\u00f3n de validaci\u00f3n de TinyStoriesV2-GPT4. No se aplic\u00f3 RLHF ni DPO.

## Capacidades

- Continuaci\u00f3n de texto en ingl\u00e9s: generaci\u00f3n de cuentos infantiles sencillos a partir de un prefijo (`Once upon a time`).
- Cierre autom\u00e1tico de la historia mediante el token `<|endoftext|>` (id 3).
- Sintaxis y gram\u00e1tica b\u00e1sica del ingl\u00e9s infantil: seg\u00fan el autor, supera a GPT-2 en calidad de cuentos calificada a ciegas y tiene buen rendimiento en tareas de juicio gramatical (BLiMP) dentro de su categor\u00eda.
- No soporta tool calling ni function calling.
- No est\u00e1 dise\u00f1ado para agentes ni para razonamiento en varios pasos.
- No tiene modo de chat ni etiquetas think: es un modelo base puro.
- No dispone de capacidades de visi\u00f3n, audio ni multimodalidad.

## Casos de uso

- Generaci\u00f3n de cuentos infantiles: dado un prefijo simple en ingl\u00e9s, el modelo completa una historia breve y la cierra por s\u00ed mismo con el token de fin, lo que encaja en prototipos de aplicaciones de cuentacuentos sin necesidad de GPU.
- Investigaci\u00f3n sobre modelos peque\u00f1os: su receta documentada (tokens por par\u00e1metro, optimizador, pasos) permite reproducir experimentos de escalado y ablasiones de tama\u00f1o con hardware de consumo.
- Comparaci\u00f3n con Nejtron-1-25M-Base: comparten tokenizador, datos y receta, por lo que sirven como par controlado para estudiar el efecto del n\u00famero de capas y de tokens vistos.
- Pruebas de pipelines de inferencia: su tama\u00f1o (208 MB en fp32, GGUF mucho menor) lo hace \u00fatil para validar despliegues en llama.cpp, Ollama o LM Studio antes de pasar a modelos mayores.
- Docencia y divulgaci\u00f3n: ejemplo pr\u00e1ctico de entrenamiento desde cero de un modelo de lenguaje, con m\u00e9tricas de validaci\u00f3n ver\u00edficables y c\u00f3digo de inferencia m\u00ednimo con `transformers` y `sentencepiece`.
- Generaci\u00f3n de datos sint\u00e9ticos simples: producci\u00f3n masiva y r\u00e1pida de cuentos cortos en ingl\u00e9s para pruebas de datasets o de evaluadores de calidad.

## Benchmarks y rendimiento

La model card publica gr\u00e1ficas (no tablas con cifras) de varios benchmarks y comparaciones:

| Metrica | Resultado | Nota |
|---|---|---|
| Perdida de validacion (TinyStoriesV2-GPT4) | 1,068 | Perplejidad 2,9 |
| HellaSwag | No disponible (solo gr\u00e1fica; el autor indica puntuaciones cercanas a adivinar) | Comparativa general con modelos base peque\u00f1os |
| ARC-Easy | No disponible (solo gr\u00e1fica; cercano a adivinar) | Idem |
| PIQA | No disponible (solo gr\u00e1fica; cercano a adivinar) | Idem |
| BLiMP | No disponible (solo gr\u00e1fica) | Idem |
| LAMBADA | No disponible (solo gr\u00e1fica; cercano a adivinar) | Idem |
| Calidad de cuentos (evaluacion a ciegas) | No disponible en cifras; el autor indica mejor que GPT-2 y comparable a otros modelos entrenados en cuentos | Gr\u00e1fica en la model card |

No se han publicado cifras num\u00e9ricas por benchmark en la informaci\u00f3n disponible; las mediciones existen \u00fanicamente como gr\u00e1ficas publicadas por el autor.

## Requisitos de hardware

- VRAM estimada: unos 208 MB en fp32 (safetensors); menos de 100 MB con cuantizaci\u00f3n GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU consumer reciente sirve; el autor entren\u00f3 con una AMD Radeon RX 9060 XT (ROCm) y midi\u00f3 rendimiento en una RX 6800. Tambi\u00e9n funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, RX 6800, iGPU recientes con memoria suficiente) y en CPU de escritorio.
- Opciones de despliegue: `transformers` (con `sentencepiece`), llama.cpp, LM Studio, Ollama y TGI/endpoints compatibles (etiqueta `text-generation-inference` en el repo), usando los ficheros GGUF de `Jadro-ML/Nejtron-1-50M-Base-GGUF`.
- Rendimiento: seg\u00fan el autor, con Q4_K_M el modelo de 25M de la familia genera unos 2.900 tokens por segundo en un procesador de escritorio (i5-12600K); la cifra concreta para el modelo de 50M solo aparece en gr\u00e1fica, no en texto.
- Latencia: no disponible en cifras para el modelo de 50M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-50M-Base | 51,9M | 512 | TinyStoriesV2-GPT4 (1,04B tokens vistos) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Nejtron-1-25M-Base | 25M (aprox., mismo prefijo de familia) | No disponible | TinyStoriesV2-GPT4, misma receta que 50M | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | No disponible en la informaci\u00f3n proporcionada | No disponible | No disponible | Hugging Face (mencionado en la comparativa del autor) |
| TinyLlama-1.1B | 1.1B | No disponible en la informaci\u00f3n proporcionada | No disponible | No disponible | Hugging Face (mencionado en la comparativa del autor) |

Seg\u00fan el autor, en calidad de cuentos el modelo de 50M es comparable a otros modelos entrenados en cuentos y mejor que GPT-2; en conversaci\u00f3n (comparaci\u00f3n a ciegas con 30 preguntas por modelo Instruct) Nejtron 1 queda por detr\u00e1s de SmolLM2-135M y TinyLlama-1.1B, con los tres tama\u00f1os de la familia Nejtron aproximadamente a la par entre s\u00ed.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones ni mantiene conversaciones; solo contin\u00faa texto. Su uso como asistente requiere, como m\u00ednimo, un ajuste posterior.
- Conocimiento del mundo pr\u00e1cticamente nulo: en la mayor\u00eda de benchmarks est\u00e1ndar (HellaSwag, ARC-Easy, PIQA, LAMBADA) punt\u00faa cerca del azar, seg\u00fan el propio autor.
- Solo ingl\u00e9s y solo registro de cuento infantil: el vocabulario y las estructuras son muy limitados; fuera de ese dominio la calidad cae previsiblemente.
- Contexto de 512 tokens: no apto para documentos largos ni conversaciones extensas.
- No ver\u00eda etiqueta de inicio `<s>`: el autor advierte de que no debe a\u00f1adirse el token bos al codificar la petici\u00f3n.
- La evaluaci\u00f3n publicada es mayoritariamente gr\u00e1fica y no ofrece cifras num\u00e9ricas por benchmark, lo que dificulta la comparaci\u00f3n cuantitativa rigurosa.
- No se documentan an\u00e1lisis de sesgos ni evaluaciones de seguridad; con un corpus de cuentos infantiles, el riesgo de alucinaci\u00f3n factual es alto y el de contenidos inapropiados no est\u00e1 evaluado.
- Licencia Apache 2.0: permite uso comercial con atribuci\u00f3n, sin restricciones adicionales conocidas.
- Para producci\u00f3n: es un modelo de juguete o de investigaci\u00f3n, no apropiado como componente primario de sistemas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Variante GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF
- Modelo hermano de 25M: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- P\u00e1gina de la familia: https://jadroml.com/nejtron
- Demo en navegador: https://chat.jadroml.com
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Paper Llama: https://arxiv.org/abs/2302.13971
