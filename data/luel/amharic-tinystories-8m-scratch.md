# luel/amharic-tinystories-8M-scratch

## Resumen

Amharic TinyStories 8M (from scratch) es un modelo de lenguaje de tipo GPT-Neo desarrollado por Luel Hagos (usuario `luel` en Hugging Face) que genera cuentos infantiles cortos en amharico. Con solo 7.860.736 parametros, se entrena desde inicializacion aleatoria sobre `luel/amharic-tinystories`, un corpus de 48.452 cuentos sinteticos (7.788.069 tokens) generados con Gemini 3.8 Flash siguiendo la receta TinyStories del paper de Eldan y Li (2023). Su proposito es la investigacion: estudiar que aprende un modelo muy pequeno cuando se le entrena con datos sinteticos en un idioma de bajos recursos como el amharico.

El modelo emplea una arquitectura GPT-Neo de 8 capas con 16 cabezas de atencion, anchura 256 y atencion alterna global/local con ventana de 256 tokens. Usa un vocabulario propio de 4.000 piezas SentencePiece entrenado sobre el corpus, por lo que requiere un tokenizador especifico incluido en el repositorio. La longitud de contexto de entrenamiento es de 512 tokens (secuencias de entrenamiento), aunque la model card no declara explicitamente una ventana de inferencia maxima.

Su relevancia es metodologica: forma parte de una familia de seis modelos (1M, 3M y 8M, en variantes scratch y transfer) que permite comparar el efecto de inicializar desde un checkpoint en ingles frente a entrenar desde cero. El hallazgo principal es que a 3M y 8M la transferencia reduce aproximadamente a la mitad la deriva de nombres (name drift), pero no mejora la gramatica ni las formas de las palabras. No esta pensado para produccion ni para generar cuentos para ninos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only), 8 capas, 16 cabezas de atencion, atencion alterna global/local con ventana 256 |
| Parametros totales | 7.860.736 (6.312.448 fuera de los embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (secuencias de entrenamiento); ventana de inferencia no declarada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | amharico (am) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Anchura (hidden size) | 256 |
| Vocabulario | 4.000 piezas SentencePiece entrenadas sobre el corpus |
| Inicializacion | aleatoria (scratch) |
| Datos de entrenamiento | 48.452 cuentos sinteticos, 7.788.069 tokens |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT-Neo con 8 capas, 16 cabezas de atencion y dimension oculta de 256. Incorpora atencion alterna entre global y local con ventana de 256 tokens, lo que limita el coste computacional en secuencias largas. El tokenizador es un SentencePiece de 4.000 piezas entrenado especificamente sobre el corpus amharico, lo que obliga a cargar el archivo `amharic_tokenizer.py` del repositorio para usar el modelo correctamente. Los pesos se inicializan de forma aleatoria, sin transferencia desde ningun checkpoint previo.

El entrenamiento usa AdamW (betas 0,9 y 0,95), learning rate pico de 5e-4 con warm-up del 2 % y decaimiento coseno hasta el 10 %, weight decay 0,1, dropout 0,1, gradient clipping de 1,0 y precision bfloat16 en una sola GPU. Se realizaron 7.110 pasos (30 epocas) con lotes de 64 secuencias de 512 tokens, conservando el checkpoint con menor perdida de validacion. La semilla usada es 0. Los datos son enteramente sinteticos: 48.452 cuentos generados por Gemini 3.8 Flash que siguen la receta TinyStories. No se documenta RLHF, DPO ni ninguna fase de alineamiento.

## Capacidades

- Generacion de texto narrativo corto en amharico: cuentos infantiles de estructura simple.
- Generacion condicionada por prompt: continuacion de una apertura de cuento dada.
- Vocabulario cotidiano restringido: maneja palabras simples y frecuentes del corpus.
- Generacion con control de temperatura y semilla mediante la funcion `generate` del tokenizador incluido.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no; unicamente amharico.
- No se documenta soporte de system prompts ni plantillas de chat.

## Casos de uso

- Investigacion sobre modelos de lenguaje de muy bajo parametraje: sirve como punto de referencia en estudios sobre que capacidades emergen con 8M de parametros y datos sinteticos, comparando con las variantes de 1M y 3M de la misma familia.
- Estudio del efecto de la transferencia entre idiomas: al existir la variante `8M-transfer`, permite medir empiricamente como la inicializacion desde un checkpoint en ingles afecta a la coherencia narrativa (deriva de nombres) en amharico.
- Generacion de datos sinteticos de bajo coste: puede producir borradores de continuaciones de cuentos para experimentos de aumentacion de datos, siempre con revision humana posterior.
- Evaluacion de tokenizadores de bajos recursos: el vocabulario SentencePiece de 4.000 piezas entrenado sobre amharico sirve para estudiar la eficiencia de tokenizacion en lenguas con escritura etiope.
- Docencia y divulgacion: ejemplo minimo y reproducible de pipeline completo de entrenamiento (tokenizador, dataset, bucle de entrenamiento, evaluacion) que cabe en una sola GPU.
- Pruebas de infraestructura de despliegue: por su tamano minimo, es util para validar pipelines de inferencia con transformers o servidores compatibles con la API de endpoints antes de escalar a modelos mayores.
- Analisis de coherencia narrativa: la metrica de name drift (32,4 %) lo convierte en un banco de pruebas para investigar el seguimiento de entidades en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre datos de validacion. La deriva de nombres (name drift) es la proporcion de continuaciones que introducen un nombre de personaje ausente en la apertura del cuento (50 aperturas, 10 continuaciones cada una). "Palabras reales" es la proporcion de palabras generadas presentes en el corpus de entrenamiento. Las puntuaciones de juez provienen de Gemini 3.1 Pro en escala de 1 a 10.

| Medida | Este modelo |
|---|---|
| Perplejidad en cuentos sinteticos de validacion | 9,67 |
| Perplejidad en 66 cuentos infantiles traducidos por humanos | 634 |
| Deriva de nombres | 32,4 % |
| Deriva de nombres (media de 3 semillas) | 30,2 % |
| Palabras reales | 98,3 % |
| Juez: gramatica | 4,76 |
| Juez: consistencia | 2,77 |
| Juez: naturalidad | 3,47 |
| Juez: creatividad | 4,68 |

Referencia: las continuaciones de validacion escritas por Gemini presentan 0,0 % de deriva de nombres y 98,9 % de palabras reales.

Comparativa dentro de la misma familia de publicacion:

| Modelo | Parametros | Perplejidad | Deriva de nombres |
|---|---:|---:|---:|
| amharic-tinystories-1M-scratch | 0,79M | 33,82 | 97,8 % |
| amharic-tinystories-1M-transfer | 0,79M | 29,27 | 97,6 % |
| amharic-tinystories-3M-scratch | 2,36M | 15,36 | 74,2 % |
| amharic-tinystories-3M-transfer | 2,36M | 13,82 | 46,6 % |
| amharic-tinystories-8M-scratch | 7,86M | 9,67 | 32,4 % |
| amharic-tinystories-8M-transfer | 7,86M | 9,31 | 15,0 % |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (7,86M parametros ≈ 31 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizo en una sola GPU con bfloat16, sin especificar el modelo exacto.
- Cabe en GPU consumer: si, en cualquier tarjeta moderna (GTX 1060, RTX 3060, RTX 4090, etc.) y en hardware integrado.
- Opciones de despliegue: transformers con el tokenizador propio del repositorio; al ser un GPT-Neo estandar, es compatible con frameworks que soporten esa arquitectura, aunque la cuantizacion no esta documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en milisegundos en GPU y en decenas o cientos de milisegundos en CPU.
- Requiere instalar `torch`, `transformers`, `sentencepiece` y `huggingface_hub`, y descargar `amharic_tokenizer.py` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (sintetico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amharic-tinystories-8M-scratch (este) | 7,86M | 512 | 9,67 | MIT | Hugging Face |
| amharic-tinystories-8M-transfer | 7,86M | 512 | 9,31 | MIT | Hugging Face |
| amharic-tinystories-3M-scratch | 2,36M | 512 | 15,36 | MIT | Hugging Face |
| amharic-tinystories-1M-scratch | 0,79M | 512 | 33,82 | MIT | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores para amharico en este rango de tamano; la comparacion mas directa es la propia familia de seis modelos del mismo autor, que comparte datos, receta y tokenizador.

## Limitaciones y advertencias

- Entrenado y evaluado sobre cuentos sinteticos generados por Gemini 3.8 Flash; en 66 cuentos infantiles traducidos por humanos la perplejidad sube a aproximadamente 634, lo que indica una brecha grande respecto al dominio real.
- Las historias son gramaticales con mas frecuencia de la que son coherentes: los modelos pequenos cambian o inventan personajes con asiduidad (deriva de nombres del 32,4 %).
- Las puntuaciones de juez provienen de un LLM de la misma familia que genero los datos de entrenamiento, lo que puede introducir sesgo de evaluacion.
- El vocabulario esta restringido a palabras simples y cotidianas; el modelo sabe poco fuera de ese lexico.
- No es apto para generar cuentos destinados a ninos reales, segun el propio autor.
- Riesgo de alucinacion alto en coherencia narrativa: perdida de personajes y eventos a lo largo de la continuacion.
- Limitacion idiomatica: solo amharico; no maneja castellano ni otras lenguas.
- Licencia MIT: permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- Requiere el tokenizador personalizado del repositorio; cargarlo con un tokenizador generico de GPT-Neo produciria resultados incorrectos.
- Sin datos publicados sobre cuantizacion, por lo que no hay garantias de comportamiento en formatos GGUF u otros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luel/amharic-tinystories-8M-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/luel/amharic-tinystories
- Variante con transferencia: https://huggingface.co/luel/amharic-tinystories-8M-transfer
- Variante 3M scratch: https://huggingface.co/luel/amharic-tinystories-3M-scratch
- Variante 3M transfer: https://huggingface.co/luel/amharic-tinystories-3M-transfer
- Variante 1M scratch: https://huggingface.co/luel/amharic-tinystories-1M-scratch
- Variante 1M transfer: https://huggingface.co/luel/amharic-tinystories-1M-transfer
- Paper TinyStories: https://arxiv.org/abs/2305.07759
