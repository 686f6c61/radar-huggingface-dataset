# luel/amharic-tinystories-1M-scratch

## Resumen

Amharic TinyStories 1M (from scratch) es un modelo de lenguaje de tipo GPT-Neo desarrollado por Luel Hagos que genera cuentos infantiles cortos en amárico. Se entrenó desde inicialización aleatoria sobre el conjunto de datos luel/amharic-tinystories, compuesto por unas 48.452 historias sintéticas (7.788.069 tokens) generadas siguiendo la receta TinyStories. Es un modelo de investigación concebido para estudiar qué aprenden modelos extremadamente pequeños, no un producto para generar cuentos destinados a niños reales.

La arquitectura es un transformer decoder-only GPT-Neo de 8 capas y 16 cabezas de atención, con atención alterna global y local de ventana 256, anchura 64 y un vocabulario de 4.000 piezas SentencePiece entrenado sobre el propio corpus. Con solo 785.536 parámetros totales (398.464 fuera de los embeddings), se sitúa en el extremo inferior de la escala de modelos publicados.

Su relevancia es metodológica: forma parte de una familia de seis modelos (1M, 3M y 8M, cada uno en variantes scratch y transfer) que permite comparar el efecto de partir de pesos aleatorios frente a partir de un checkpoint entrenado en inglés. El hallazgo principal del autor es que la transferencia reduce a la mitad la deriva de nombres en 3M y 8M, pero no mejora la gramática ni las formas léxicas, y no tiene efecto a 1M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only), 8 capas, 16 cabezas de atencion, atencion alterna global y local con ventana 256 |
| Parametros totales | 785.536 (398.464 fuera de los embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bfloat16/float32; no se documentan variantes GGUF) |
| Idiomas soportados | amárico (am) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers); tokenizer propio en `amharic_tokenizer.py` |
| Anchura | 64 |
| Vocabulario | 4.000 piezas SentencePiece |
| Inicializacion | aleatoria (scratch) |
| Datos de entrenamiento | 48.452 historias, 7.788.069 tokens |

## Arquitectura y entrenamiento

El modelo es un GPT-Neo denso de 8 capas con anchura 64 y 16 cabezas de atención, que combina capas de atención global con capas de atención local de ventana 256. El vocabulario de 4.000 piezas SentencePiece se entrenó específicamente sobre el corpus, lo que implica que el tokenizer no es intercambiable con modelos estándar y debe cargarse desde el archivo `amharic_tokenizer.py` incluido en el repositorio.

El entrenamiento partió de pesos aleatorios (seed 0) y usó AdamW con betas 0.9 y 0.95, learning rate pico de 5e-4 con un 2 % de warm-up y decaimiento coseno hasta el 10 %, weight decay 0.1, dropout 0.1, recorte de gradiente 1.0, lotes de 64 secuencias de 512 tokens, 7.110 pasos (30 épocas) y precisión bfloat16 sobre una única GPU. Se conservó el checkpoint con menor pérdida de validación. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto narrativo corto en amárico, limitado al registro de cuentos infantiles.
- Continuacion de historias a partir de un inicio dado, con control de temperatura y semilla.
- Produccion de texto mayoritariamente gramatical a nivel de frase (puntuacion de gramatica de 2,59 sobre 10 segun juez LLM).
- Uso de vocabulario cotidiano y sencillo: el 94,0 % de las palabras generadas aparecen en el corpus de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula: solo amárico.

## Casos de uso

- Investigacion sobre aprendizaje en modelos ultrapequeños: sirve como punto de referencia para estudiar que habilidades emergen con menos de un millon de parametros y como se degrada la coherencia al reducir escala.
- Estudio de transferencia entre idiomas: al compararse con la variante transfer de 1M, permite aislar el efecto de inicializar desde un checkpoint en ingles frente a partir de cero.
- Analisis de tokenizers de bajos recursos: el vocabulario SentencePiece de 4.000 piezas entrenado sobre amárico sintético es un objeto de estudio para evaluar la cobertura léxica en lenguas de bajos recursos.
- Evaluacion de metricas de coherencia narrativa: la metrica de deriva de nombres (name drift) y las puntuaciones de juez LLM pueden validarse sobre este modelo como caso extremo de baja consistencia.
- Docencia y divulgacion: por su tamano minimo, se puede ejecutar y diseccionar en un portatil para explicar el funcionamiento interno de un transformer decoder-only.
- Generacion de datos sinteticos de prueba: util para probar pipelines de inferencia, tokenizacion y evaluacion en amárico sin coste computacional apreciable.
- Pruebas de integracion con transformers y huggingface_hub: sirve como modelo de humo para validar flujos de carga de tokenizers personalizados.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre datos reservados:

| Medida | Este modelo | Referencia (continuaciones de Gemini) |
|---|---|---|
| Perplejidad en historias sinteticas reservadas | 33,82 | no disponible |
| Perplejidad en 66 historias infantiles traducidas por humanos | 636 | no disponible |
| Deriva de nombres (name drift) | 97,8 % | 0,0 % |
| Palabras reales | 94,0 % | 98,9 % |
| Gramatica (juez LLM, 1-10) | 2,59 | no disponible |
| Consistencia (juez LLM, 1-10) | 1,06 | no disponible |
| Naturalidad (juez LLM, 1-10) | 1,59 | no disponible |
| Creatividad (juez LLM, 1-10) | 3,04 | no disponible |

Comparativa dentro de la misma familia de publicacion:

| Modelo | Parametros | Perplejidad | Deriva de nombres |
|---|---:|---:|---:|
| amharic-tinystories-1M-scratch (este) | 0,79M | 33,82 | 97,8 % |
| amharic-tinystories-1M-transfer | 0,79M | 29,27 | 97,6 % |
| amharic-tinystories-3M-scratch | 2,36M | 15,36 | 74,2 % |
| amharic-tinystories-3M-transfer | 2,36M | 13,82 | 46,6 % |
| amharic-tinystories-8M-scratch | 7,86M | 9,67 | 32,4 % |
| amharic-tinystories-8M-transfer | 7,86M | 9,31 | 15,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion razonable; los pesos ocupan unos pocos megabytes (785.536 parametros).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se ejecuta sin problema en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060, RTX 4090, e incluso en Raspberry Pi y moviles.
- Opciones de despliegue: transformers con el tokenizer propio del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF hace que llama.cpp no sea directamente aplicable sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia sera de milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (sintetico) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| amharic-tinystories-1M-scratch | 0,79M | 512 | 33,82 | MIT | Hugging Face |
| amharic-tinystories-1M-transfer | 0,79M | 512 | 29,27 | MIT | Hugging Face |
| amharic-tinystories-3M-scratch | 2,36M | 512 | 15,36 | MIT | Hugging Face |
| amharic-tinystories-8M-scratch | 7,86M | 512 | 9,67 | MIT | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado sobre historias sinteticas generadas por Gemini 3.8 Flash; la perplejidad sobre 66 historias traducidas por humanos es de aproximadamente 636, muy superior a la de datos sinteticos, lo que indica un fuerte desajuste de dominio.
- Las historias son gramaticales mas a menudo que coherentes: el modelo cambia o inventa personajes con frecuencia (deriva de nombres del 97,8 %).
- Las puntuaciones de juez LLM provienen de un modelo de la misma familia que genero los datos de entrenamiento, por lo que pueden estar sesgadas al alza.
- El vocabulario esta restringido a palabras simples y cotidianas; el modelo sabe poco fuera de ese registro.
- No es apto para producir cuentos destinados a ninos reales, segun el propio autor.
- El tokenizer es propio y no intercambiable; hay que cargarlo con el archivo `amharic_tokenizer.py` del repositorio.
- La licencia MIT permite uso comercial, pero las limitaciones tecnicas lo hacen inadecuado para produccion real.
- Riesgo elevado de alucinacion y de perdida de coherencia en secuencias largas; el contexto esta limitado a 512 tokens.
- Solo soporta amárico; no hay capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luel/amharic-tinystories-1M-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/luel/amharic-tinystories
- Variante transfer 1M: https://huggingface.co/luel/amharic-tinystories-1M-transfer
- Variante scratch 3M: https://huggingface.co/luel/amharic-tinystories-3M-scratch
- Variante transfer 3M: https://huggingface.co/luel/amharic-tinystories-3M-transfer
- Variante scratch 8M: https://huggingface.co/luel/amharic-tinystories-8M-scratch
- Variante transfer 8M: https://huggingface.co/luel/amharic-tinystories-8M-transfer
- Paper TinyStories: https://arxiv.org/abs/2305.07759
