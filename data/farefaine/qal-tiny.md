# farefaine/qal-tiny

## Resumen

Qal tiny es un modelo de lenguaje de tipo GPT entrenado desde cero para tigriña, una lengua semítica etíope de bajos recursos digitales. Lo desarrolla el autor independiente farefaine como parte de la serie *Building Qal*, que entrena cinco tamanos distintos con el mismo corpus, tokenizer y receta para permitir comparaciones controladas. Esta es la variante *tiny*, con 5.838.336 parametros totales segun los pesos en safetensors (la model card declara 5.805.568, probablemente sin contar embeddings o con un recuento distinto).

El modelo resuelve un problema concreto: apenas existen LLM publicos entrenados especificamente para tigriña, y los modelos multilingues grandes suelen tener una cobertura muy pobre de esta lengua. Qal tiny ofrece una base abierta, reproducible y extremadamente ligera (2 capas, dimension 256) que sirve como punto de partida para investigacion en lenguas de bajos recursos y como referencia inferior de la serie.

Su relevancia es fundamentalmente metodologica y de investigacion: con 128 tokens de contexto, 8.192 entradas de vocabulario BPE y unos 79M de tokens de entrenamiento por epoca, no esta pensado para produccion sino para estudiar el comportamiento de modelos pequenos en una lengua de bajos recursos. La licencia CC BY-SA 4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (2 capas, 4 cabezas, dim 256) |
| Parametros totales | 5.838.336 (safetensors); 5.805.568 segun model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/FP; sin GGUF oficial) |
| Idiomas soportados | tigriña (ti) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only clasico con embeddings posicionales absolutos aprendidos, 2 capas, 4 cabezas de atencion y dimension de embedding 256. El vocabulario es un tokenizer BPE de 8.192 entradas. No incorpora innovaciones como atencion lineal, decodificacion especulativa ni mezcla de expertos; es un diseno minimo y convencional, coherente con su objetivo de servir como escala inferior de una familia comparativa.

El entrenamiento uso una version limpiada del dataset `farefaine/tigrinya-pretraining`, con aproximadamente 79M de tokens por epoca, durante 30 epocas (96.420 pasos). El batch fue de 192 secuencias de 128 tokens, optimizador AdamW (betas 0.9 y 0.99), weight decay 0.1, dropout 0.1, learning rate pico de 0.004 con schedule warmup-stable-decay (LR constante durante el 80% del run y luego decaimiento), precision mixta BF16 y una sola GPU. No se menciona RLHF, DPO ni ajuste por instrucciones. Las fuentes de datos citadas son TLMD, el Tigrinya NLP Corpus de la SeReT Foundation y TiQuAD.

## Capacidades

- Generacion de texto autoregresiva en tigriña, con muestreo por temperatura (el ejemplo de la model card usa 0.8).
- Modelado de lenguaje puro: no hay modo de instrucciones ni chat.
- Vocabulario BPE de 8.192 entradas adaptado a la escritura ge'ez empleada por el tigriña.
- Capacidad de continuacion de texto breve dentro de una ventana de 128 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Multilingue limitado: solo tigriña; no se documenta transferencia a amharico ni a otras lenguas etiopes.

## Casos de uso

- Investigacion en lenguas de bajos recursos: sirve como linea base de 5,8M de parametros para medir perplejidad y comparar con los otros cuatro tamanos de la familia Qal bajo identico corpus y receta.
- Estudio de tokenizers para ge'ez: permite evaluar como un vocabulario BPE de 8.192 entradas segmenta texto en tigriña y como afecta a la perplejidad en corpus de noticias.
- Generacion de texto de relleno o aumentacion de datos: puede producir continuaciones de frases cortas para tareas de data augmentation en experimentos de NLP de tigriña, siempre con revision humana.
- Pruebas de pipelines de inferencia: al ser tan pequeno (unos 23 MB en BF16), es util para validar integraciones de PyTorch, tokenizers y despliegue en CPU antes de pasar a modelos mayores.
- Educacion y docencia: ejemplo completo y reproducible de entrenamiento de un GPT desde cero en una lengua no inglesa, con codigo publico en GitHub.
- Deteccion de texto generado sinteticamente en tigriña: sus salidas pueden usarse como clase negativa en clasificadores de texto artificial para esta lengua.
- Experimentos de destilacion o inicializacion: puede servir como punto de partida o como estudiante en experimentos de destilacion desde modelos multilingues mayores.

## Benchmarks y rendimiento

| Split | Loss | Perplexity |
|---|---|---|
| Validacion | 3,901 | 49,5 |
| Test | 3,913 | 50,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes en tigriña) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (unos 12 MB de pesos); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o una GTX 1650 son igualmente suficientes.
- Cabe en GPU consumer: si, en todas las tarjetas modernas y en la mayoria de integradas.
- Opciones de despliegue: PyTorch nativo mediante la clase `GPT` del repositorio `farefaine/qal`; no hay soporte oficial documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no se publican pesos GGUF.
- Latencia y throughput: no disponibles. Por tamano y contexto (128 tokens), la generacion es practicamente instantanea en CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Benchmark |
|---|---|---|---|---|---|
| Qal tiny | 5,8M | 128 | tigriña | CC BY-SA 4.0 | PPL test 50,1 |
| Otros tamanos de la familia Qal | no disponible | no disponible | tigriña | CC BY-SA 4.0 | no disponible |
| Modelos multilingues grandes (p. ej. familia de 7B) | miles de millones | miles de tokens | multilingue | variable | cobertura de tigriña no documentada |

No se dispone de datos publicados de modelos comparables especificos para tigriña en la informacion proporcionada. La comparacion mas directa es interna a la propia serie Qal, cuyos otros cuatro tamanos no se detallan aqui.

## Limitaciones y advertencias

- Modelo muy pequeno (2 capas, 5,8M de parametros): la calidad del texto generado es limitada y puede degradarse rapidamente fuera de los primeros tokens.
- Ventana de contexto de solo 128 tokens, insuficiente para documentos, dialogos largos o few-shot con muchos ejemplos.
- Entrenado sobre unos 79M de tokens de texto mayoritariamente periodistico: no es fiable para hechos y alucinara con facilidad.
- No ha sido ajustado por instrucciones ni por preferencias humanas; no responde a comandos.
- Hereda los sesgos de sus fuentes (TLMD, Tigrinya NLP Corpus y TiQuAD), incluyendo posibles sesgos de genero, religion o politica presentes en noticias.
- Solo tigriña; no se documenta capacidad multilingue ni transferencia a amharico, ge'ez clasico u otras lenguas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- No hay pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas estandar de inferencia.
- El recuento de parametros difiere entre la model card (5.805.568) y los safetensors (5.838.336); conviene verificar la configuracion exacta antes de reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-tiny
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- Codigo del proyecto: https://github.com/farefaine/qal
- Serie de blogs *Building Qal*: https://fanus.dev/blogs
- TLMD (Gaim, Yang & Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park & Park, 2023): https://github.com/fgaim/TiQuAD
