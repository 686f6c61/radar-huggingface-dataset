# luel/amharic-tinystories-1M-transfer

## Resumen

Amharic TinyStories 1M (transfer) es un modelo de lenguaje de tamano minimo desarrollado por Luel Hagos que genera cuentos infantiles cortos en amharico. Se trata de un GPT-Neo de solo 785.536 parametros inicializado a partir del checkpoint ingles roneneldan/TinyStories-1M, al que se le sustituyeron los embeddings de tokens por unos nuevos entrenados sobre un corpus amharico. Forma parte de una familia de seis modelos (1M, 3M y 8M, cada uno en variante "scratch" y "transfer") destinada a estudiar que aprenden realmente los modelos muy pequenos en regimenes de bajos recursos.

El modelo se entrena sobre luel/amharic-tinystories, un corpus de 48.452 cuentos sinteticos (7.788.069 tokens) generados por Gemini siguiendo la receta TinyStories. Su proposito no es producir contenido para ninos reales, sino servir como banco de pruebas controlado para medir transferencia entre idiomas, deriva de entidades y coherencia narrativa en modelos de menos de un millon de parametros.

Es relevante ahora porque cuantifica empiricamente una pregunta abierta en IA de bajos recursos: si el preentrenamiento en un idioma con muchos datos ayuda a un idioma con pocos cuando el modelo es minusculo. El hallazgo principal del autor es que a 3M y 8M el transfer reduce a la mitad la deriva de nombres, pero a 1M no tiene efecto apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only), 8 capas, 16 cabezas de atencion, atencion alterna global y local con ventana de 256 |
| Parametros totales | 785.536 (398.464 fuera de los embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | amharico (am) |
| Licencia | unknown (el checkpoint base roneneldan/TinyStories-1M tampoco declara licencia) |
| Formato de pesos | safetensors |
| Vocabulario | 4.000 piezas SentencePiece entrenadas sobre el corpus |
| Ancho del modelo | 64 |
| Modelo base | roneneldan/TinyStories-1M |

## Arquitectura y entrenamiento

La arquitectura es un GPT-Neo denso de 8 capas con 16 cabezas de atencion y ancho 64, que intercala atencion global y atencion local con ventana de 256 tokens. La inicializacion copia todos los bloques y los embeddings posicionales del checkpoint ingles TinyStories-1M; solo los embeddings de tokens se reinicializan de forma aleatoria y se entrenan desde cero para el vocabulario amharico de 4.000 piezas SentencePiece.

El entrenamiento usa AdamW (betas 0,9 y 0,95), learning rate pico de 5e-4 con 2 % de warm-up y decaimiento coseno hasta el 10 %, weight decay 0,1, dropout 0,1, clipping de gradiente 1,0, lotes de 64 secuencias de 512 tokens, 7.110 pasos (30 epocas) en bfloat16 sobre una unica GPU, con semilla 0 y retencion del checkpoint de menor perdida de validacion. Los datos son 48.452 cuentos sinteticos escritos por Gemini 3.8 Flash, sin RLHF ni DPO documentados.

## Capacidades

- Generacion de texto narrativo corto en amharico dentro del dominio de cuentos infantiles.
- Continuacion de historias a partir de una apertura dada, con control de temperatura y semilla.
- Uso de un tokenizador propio (amharic_tokenizer.py) que debe cargarse junto al modelo.
- Vocabulario restringido a palabras cotidianas y simples; cobertura lexica limitada fuera de ese registro.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking, vision ni audio.
- Multilinguismo practicamente nulo: solo amharico.
- No se documenta soporte nativo en pipelines estandar de transformers mas alla de text-generation.

## Casos de uso

- Investigacion sobre transferencia entre idiomas: comparar esta variante "transfer" con amharic-tinystories-1M-scratch para aislar el efecto de inicializar desde el checkpoint ingles en regimenes de muy pocos parametros.
- Estudio de deriva de entidades: usar la metrica de name drift (97,6 % en este modelo) como referencia de linea base para modelos mas grandes de la misma familia.
- Banco de pruebas de tokenizadores de bajos recursos: evaluar el comportamiento de un vocabulario SentencePiece de 4.000 piezas entrenado sobre un corpus sintetico amharico.
- Docencia y divulgacion: ilustrar en clases o articulos como se construye y evalua un modelo de lenguaje minimo, con solo 785.536 parametros y un unico GPU.
- Generacion de datos sinteticos de control: producir continuaciones de cuentos para experimentos de filtrado o aumento de datos, sabiendo que la coherencia es baja.
- Reproduccion de experimentos: el entrenamiento completo (30 epocas, 7.110 pasos) es asequible en una sola GPU, lo que permite replicar y extender el estudio con otras semillas o tamanos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre datos de validacion retenidos:

| Medida | Este modelo |
|---|---|
| Perplejidad en cuentos sinteticos retenidos | 29,27 |
| Perplejidad en 66 cuentos infantiles traducidos por humanos | 617 |
| Deriva de nombres (name drift) | 97,6 % |
| Palabras reales (presentes en el corpus) | 94,7 % |
| Puntuacion de gramatica (juez LLM, 1-10) | 2,76 |
| Puntuacion de consistencia (juez LLM, 1-10) | 1,04 |
| Puntuacion de naturalidad (juez LLM, 1-10) | 1,61 |
| Puntuacion de creatividad (juez LLM, 1-10) | 3,10 |

Comparativa dentro de la familia publicada por el autor:

| Modelo | Parametros | Perplejidad | Deriva de nombres |
|---|---:|---:|---:|
| amharic-tinystories-1M-scratch | 0,79M | 33,82 | 97,8 % |
| amharic-tinystories-1M-transfer (este) | 0,79M | 29,27 | 97,6 % |
| amharic-tinystories-3M-scratch | 2,36M | 15,36 | 74,2 % |
| amharic-tinystories-3M-transfer | 2,36M | 13,82 | 46,6 % |
| amharic-tinystories-8M-scratch | 7,86M | 9,67 | 32,4 % |
| amharic-tinystories-8M-transfer | 7,86M | 9,31 | 15,0 % |

Como referencia, las continuaciones retenidas escritas por Gemini presentan 0,0 % de deriva de nombres y 98,9 % de palabras reales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (el checkpoint completo ocupa unos pocos MB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; tambien funciona en CPU sin problema.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares, e incluso en Raspberry Pi.
- Opciones de despliegue: transformers con el tokenizador propio del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (sinteticos) | Deriva de nombres | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| amharic-tinystories-1M-transfer | 0,79M | 512 | 29,27 | 97,6 % | unknown | Hugging Face |
| amharic-tinystories-1M-scratch | 0,79M | 512 | 33,82 | 97,8 % | unknown | Hugging Face |
| amharic-tinystories-3M-transfer | 2,36M | 512 | 13,82 | 46,6 % | unknown | Hugging Face |
| amharic-tinystories-8M-transfer | 7,86M | 512 | 9,31 | 15,0 % | unknown | Hugging Face |
| roneneldan/TinyStories-1M (base, ingles) | 0,79M | 512 | no disponible | no disponible | sin licencia declarada | Hugging Face |

Dentro de la misma categoria (modelos minimos para cuentos), el 8M-transfer es claramente superior en perplejidad y coherencia de entidades; el 1M-transfer apenas se diferencia del 1M-scratch, lo que sugiere que a este tamano el transfer no aporta ventaja medible.

## Limitaciones y advertencias

- Entrenado y evaluado sobre cuentos sinteticos generados por Gemini 3.8 Flash; la perplejidad en cuentos humanos traducidos es de aproximadamente 617, mucho peor que en sinteticos.
- Deriva de nombres del 97,6 %: en la practica totalidad de las continuaciones aparecen personajes que no estaban en la apertura.
- Puntuacion de consistencia de 1,04 sobre 10: las historias suelen ser gramaticales pero incoherentes.
- Las puntuaciones del juez provienen de un LLM de la misma familia que genero los datos de entrenamiento, lo que introduce sesgo de evaluacion.
- Vocabulario restringido a palabras simples y cotidianas; el modelo sabe poco fuera de ese registro.
- No apto para producir cuentos para ninos reales, segun el propio autor.
- Licencia "unknown": el checkpoint base roneneldan/TinyStories-1M no declara licencia, por lo que debe revisarse antes de cualquier reutilizacion o uso comercial.
- Multilinguismo nulo: solo amharico; no se debe esperar transferencia a otros idiomas.
- Sin datos publicados sobre cuantizacion, latencia ni throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luel/amharic-tinystories-1M-transfer
- Dataset de entrenamiento: https://huggingface.co/datasets/luel/amharic-tinystories
- Modelo base: https://huggingface.co/roneneldan/TinyStories-1M
- Variante scratch 1M: https://huggingface.co/luel/amharic-tinystories-1M-scratch
- Variante 3M scratch: https://huggingface.co/luel/amharic-tinystories-3M-scratch
- Variante 3M transfer: https://huggingface.co/luel/amharic-tinystories-3M-transfer
- Variante 8M scratch: https://huggingface.co/luel/amharic-tinystories-8M-scratch
- Variante 8M transfer: https://huggingface.co/luel/amharic-tinystories-8M-transfer
- Paper TinyStories: https://arxiv.org/abs/2305.07759
