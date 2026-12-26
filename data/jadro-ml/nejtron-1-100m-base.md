# Jadro-ML/Nejtron-1-100M-Base

## Resumen

Nejtron-1-100M-Base es un modelo de lenguaje de 105,4 millones de parametros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, compuesto por historias infantiles sencillas en ingles. Es el mayor de la familia Nejtron 1, que incluye variantes de 24,6M y 51,9M de parametros, y esta pensado exclusivamente para continuar texto: no ha sido entrenado para seguir instrucciones ni para mantener conversaciones.

El modelo emplea una arquitectura Llama estandar (`LlamaForCausalLM`) con 14 capas, 768 de dimension oculta, 12 cabezas de atencion, 2048 de tamaño feed-forward, RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida compartidos. Su longitud de contexto maxima es de 512 tokens y utiliza un tokenizador SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories.

Su relevancia es doble: por un lado sirve como referencia educativa y de investigacion sobre el efecto que tienen los datos de entrenamiento frente al tamaño del modelo (el propio autor concluye que "lo que lee un modelo pequeño importa mas que su tamaño"); por otro, demuestra que un modelo de 100M entrenado con 2,1B de tokens en una unica H100 durante 2,14 horas alcanza una perdida de validacion de 1,004 (perplejidad 2,7), superando a GPT-2 en calidad de historias simples segun la evaluacion ciega del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`): 14 capas, 768 hidden size, 12 cabezas de atencion, 2048 feed-forward, RMSNorm, RoPE, SwiGLU, embeddings compartidos |
| Parametros totales | 105,4M (105.404.160 en los metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible en la ficha; los pesos se publican en fp32 y el autor menciona Q4_K_M en sus mediciones de velocidad |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, `model.safetensors`, 422 MB); tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal tipo Llama convencional, sin innovaciones estructurales propias: 14 capas con atencion multi-cabeza, normalizacion RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU y pesos de embedding de entrada y salida compartidos. El tokenizador es un SentencePiece BPE propio de 8.192 tokens entrenado especificamente sobre TinyStories. No hay mezcla de expertos ni componentes recurrentes o hibridos.

El entrenamiento se realizo sobre el split de train de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), con 2,1 mil millones de tokens vistos en total, lo que equivale a unas cuatro epocas y aproximadamente 20 tokens por parametro. Se ejecutaron 256.347 pasos con batch de 16 secuencias de 512 tokens, optimizador AdamW (weight decay 0,1), tasa de aprendizaje 5e-4 con 2.563 pasos de warm-up y decaimiento coseno hasta 5e-5, recorte de gradiente 1,0 y precision mixta bf16 con `torch.compile`. El entrenamiento se completo en 2,14 horas en una unica NVIDIA H100 de 80 GB alquilada en Modal. No se menciona uso de RLHF, DPO ni ninguna fase de ajuste posterior: es un modelo base puro. La perdida de validacion final fue 1,004 (perplejidad 2,7) y seguia descendiendo en el ultimo paso, lo que indica que cuatro pasadas sobre los datos no produjeron sobreajuste.

## Capacidades

- Generacion de texto autoregresiva: continuacion de historias infantiles en ingles sencillo a partir de un prefijo.
- Cierre autonomo de historias mediante el token especial `endoftext`.
- Uso de un tokenizador propio de 8.192 tokens, adecuado para vocabulario infantil y simple.
- Capacidad multilingue: solo ingles; no hay soporte de otros idiomas.
- Razonamiento, codigo, matematicas, vision o audio: no disponibles. El autor indica que el modelo "sabe mucho menos sobre el mundo real" y obtiene puntuaciones cercanas al azar en la mayoria de benchmarks estandar.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Investigacion educativa sobre escalado y datos: el modelo permite reproducir el experimento de TinyStories a escala de 100M y comparar el efecto del numero de tokens frente al tamaño de parametros, dado que el autor publica curvas de perdida y comparativas ciegas de calidad.
- Generacion de cuentos infantiles en ingles: se le da un inicio ("Once upon a time") y completa la historia con vocabulario simple y coherencia local, gracias a su entrenamiento especifico sobre 2,7 millones de historias del mismo dominio.
- Benchmarking de infraestructura de inferencia: por su tamaño reducido y su licencia Apache 2.0 es util como carga de prueba para medir throughput y latencia en CPU, GPUs de gama media o entornos de borde (el autor reporta unos 2.900 tokens por segundo con Q4_K_M en un procesador de escritorio para la variante de 25M).
- Prototipado de pipelines de generacion con `transformers` y TGI: al estar etiquetado como `text-generation-inference` y `endpoints_compatible`, puede desplegarse como endpoint de prueba en infraestructuras compatibles con Hugging Face Inference Endpoints.
- Base para experimentos de ajuste fino posteriores: al ser un modelo base con licencia permisiva y pesos en fp32, puede servir de punto de partida para fine-tuning en dominios acotados de texto sencillo en ingles.
- Educacion y demostraciones de modelos de lenguaje: puede usarse en talleres para mostrar como funciona un transformer causal y como se comporta un modelo entrenado solo con continuacion de texto, sin capacidad de chat ni de seguir instrucciones.

## Benchmarks y rendimiento

El autor publica graficas comparativas en la model card (perdida de validacion, calidad de historias evaluada a ciegas frente a otros modelos base pequenos, y puntuaciones en HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA), pero no incluye en el texto de la ficha los valores numericos de esas graficas. Los unicos datos numericos explicitos son la perdida de validacion final de 1,004 (perplejidad 2,7) sobre TinyStoriesV2-GPT4 y la comparativa interna de la familia Nejtron 1:

| Modelo | Parametros | Tokens vistos | Perdida de validacion final |
|---|---|---|---|
| Nejtron-1-25M-Base | 24,6M | 500M | 1,192 |
| Nejtron-1-50M-Base | 51,9M | 1,04B | 1,068 |
| Nejtron-1-100M-Base | 105,4M | 2,1B | 1,004 |

La model card afirma que los modelos Base escriben historias simples aproximadamente igual de bien que otros modelos entrenados en historias y mejor que GPT-2, y que en la mayoria de benchmarks estandar las puntuaciones estan cerca de las de adivinar. En la comparativa de chat (30 preguntas por modelo Instruct, evaluadas a ciegas) frente a SmolLM2-135M y TinyLlama-1.1B, el margen es de 12 a 16 puntos en cualquier direccion y los tres tamaños de Nejtron 1 quedan en niveles similares. No se han publicado en la informacion disponible los valores numericos individuales de MMLU, HumanEval, GSM8K, HellaSwag, ARC-Easy, PIQA, BLiMP o LAMBADA.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,42 GB para los pesos (422 MB) mas activaciones y cache KV para 512 tokens; en la practica cabe en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna de consumo; el modelo se entreno en una H100 de 80 GB en Modal, pero para inferencia bastan GPUs como RTX 3060, RTX 4060, RX 6800 o superiores.
- Si cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos anos; tambien cabe en CPU.
- Opciones de despliegue: `transformers` con `LlamaForCausalLM` y SentencePiece; techo compatible con text-generation-inference (etiqueta `text-generation-inference` en el Hub); el autor menciona cuantizacion GGUF Q4_K_M en sus mediciones de velocidad, lo que sugiere soporte via llama.cpp/Ollama, aunque la ficha no publica archivos GGUF.
- Latencia y throughput: el autor reporta unos 2.900 tokens por segundo con Q4_K_M en un Intel i5-12600K para el modelo de 25M; para el modelo de 100M no se proporcionan cifras concretas en el texto, aunque las graficas de velocidad comparan un RX 6800 y un i5-12600K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nejtron-1-100M-Base | 105,4M | 512 tokens | TinyStoriesV2-GPT4, 2,1B tokens | Perdida de validacion 1,004; cerca del azar en benchmarks estandar | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M (segun el autor) | No disponible | No disponible | Comparado en chat; nivel similar segun la evaluacion del autor | No disponible | Hugging Face |
| TinyLlama-1.1B | 1,1B (segun el autor) | No disponible | No disponible | Comparado en chat; nivel similar segun la evaluacion del autor | No disponible | Hugging Face |
| GPT-2 | No disponible | No disponible | No disponible | El autor afirma que Nejtron 1 escribe mejor historias | No disponible | No disponible |

La comparativa publicada por el autor es de tipo cualitativo y grafico, sin cifras detalladas por benchmark; los datos de los modelos alternativos no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de chat: no responde a preguntas ni sigue ordenes; solo continua texto.
- Conocimiento del mundo real muy limitado: segun el autor, obtiene puntuaciones cercanas al azar en la mayoria de benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA).
- El dominio es exclusivamente historias infantiles en ingles; fuera de ese dominio la calidad y coherencia se degradan notablemente.
- Solo mantiene ingles y una ventana de contexto de 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion alto fuera del dominio de entrenamiento, aunque el texto generado sera principalmente incoherente mas que factual: el modelo no tiene conocimiento enciclopedico.
- El tokenizador se entreno solo sobre TinyStories, por lo que la codificacion de texto fuera de ese dominio puede ser suboptima.
- Riesgo de sesgos heredados de TinyStories (personajes, roles y tramas estereotipadas de cuentos infantiles generados con GPT-4).
- Licencia Apache 2.0: uso comercial permitido con atribucion y cumplimiento de los terminos; no hay restricciones de investigacion conocidas.
- Para produccion con usuarios reales no es adecuado tal cual; requeriria fine-tuning o ajuste por instrucciones, y no ofrece garantia de calidad en tareas fuera del dominio.
- El autor indica que la perdida seguia bajando al final del entrenamiento, por lo que no hay evidencia de sobreajuste, pero tampoco de que mas pasadas sobre datos hayan mejorado la calidad de historias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Familia Nejtron 1 (25M): https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Familia Nejtron 1 (50M): https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Pagina del proyecto: https://jadroml.com/nejtron
- Demo en navegador: https://chat.jadroml.com
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories: arxiv:2305.07759
- Paper de Llama (referencia de arquitectura): arxiv:2302.13971
- Modal (plataforma de entrenamiento): https://modal.com
