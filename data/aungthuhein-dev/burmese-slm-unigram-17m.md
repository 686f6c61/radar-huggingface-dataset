# aungthuhein-dev/burmese-slm-unigram-17m

## Resumen

Burmese SLM Unigram 17M es un modelo de lenguaje de tipo GPT, entrenado desde cero para birmano (myanmar), desarrollado por el usuario aungthuhein-dev. Se trata del mejor resultado de un estudio controlado sobre cinco estrategias de tokenizacion y tres tamanos de datos de entrenamiento (45 modelos en total), documentado en el trabajo *Investigating Data Size and Tokenization Strategies for Small Language Models in Burmese*. El modelo emplea una arquitectura transformer decoder-only con 17M parametros y un tokenizador SentencePiece Unigram de 16.000 piezas, entrenado sobre 512 MiB de texto birmano limpio.

Su relevancia radica en que demuestra empiricamente que, para lenguajes de bajos recursos como el birmano, la eleccion del tokenizador tiene un impacto medible en la perplejidad incluso a escalas pequenas: el tokenizador Unigram obtiene 1,2427 BPC en test frente a 1,4128 del tokenizador por caracteres. Es un modelo de investigacion: un modelo base que continua texto, sin ajuste por instrucciones ni alineamiento, y no apto para produccion sin trabajo adicional.

Con 512 tokens de contexto (unos 2.270 caracteres birmanos) y solo 10,6M parametros no de embedding, el modelo esta pensado como banco de pruebas reproducible para estudiar tokenizacion y escalado de datos en lenguas de bajos recursos, no como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT), pre-LayerNorm, GELU, posiciones aprendidas, embeddings de entrada/salida atados |
| Parametros totales | 16.988.160 (10,6M no de embedding) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (aproximadamente 2.270 caracteres birmanos) |
| Tipos de cuantizacion | no disponible (solo se distribuye el state_dict en PyTorch; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | birmano (my); aproximadamente 2,5% de los caracteres de entrenamiento son latinos |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | PyTorch state_dict (`model.pt`), mas `config.json`, tokenizador `unigram.model`/`unigram.vocab` y codigo en `modeling.py` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 6 capas, dimension oculta de 384, 6 cabezas de atencion y FFN de 1.536, con pre-LayerNorm, activacion GELU, posiciones aprendidas y embeddings de entrada/salida atados. El tokenizador es SentencePiece Unigram con 16.000 piezas, fallback de bytes (sin token desconocido) y normalizacion identidad; los ids especiales son pad 0, unk 1, bos 2 y eos 3. Se entreno durante 8 epocas con AdamW (betas 0,9 y 0,95), weight decay 0,1, learning rate pico de 1e-3 con 2% de warm-up y decaimiento coseno hasta el 10%, batch de 64 secuencias de 512 tokens, dropout 0,1, bf16 y clipping de gradiente 1,0, seleccionando el mejor de 40 chequeos de validacion. El entrenamiento completo tardo unos 7 minutos en una particion MIG (3g.71gb) de una NVIDIA H200.

Los datos de entrenamiento son 512 MiB (192,4M caracteres, 445.134 documentos) procedentes de ocho datasets publicos de Hugging Face, limpiados con un unico pipeline: deteccion y conversion de Zawgyi a Unicode, normalizacion NFC, filtros de calidad, eliminacion de duplicados exactos y casi duplicados, enmascarado de correos, telefonos e identificadores largos como `[EMAIL]`, `[PHONE]` e `[ID]`, y eliminacion de texto solapado con el test de myPOS. La mezcla de generos es fija: web general 40%, noticias 25%, Wikipedia 20%, literario 10% y conversacional 5%. No se menciona RLHF, DPO ni ninguna fase de alineamiento; es un modelo base puro de modelado de lenguaje.

## Capacidades

- Generacion de texto en birmano: continuacion de texto coherente a nivel local, con contexto de 512 tokens.
- Modelado de lenguaje base: util como modelo de perplejidad y como punto de partida para fine-tuning.
- Fine-tuning supervisado demostrado en tareas downstream: etiquetado POS (myPOS), reconocimiento de entidades (myNER) y clasificacion de topicos (SIB-200).
- Tokenizacion robusta con fallback de bytes, sin token desconocido, lo que evita perdida de informacion en caracteres raros.
- Capacidad multilingue muy limitada: solo birmano, con soporte marginal de latin por el 2,5% de caracteres latinos en el corpus.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre tokenizacion: usar el modelo como referencia reproducible para comparar estrategias de tokenizacion en birmano, ya que el repositorio incluye `metrics.jsonl` y `result.json` con las curvas de validacion y los resultados de test.
- Punto de partida para fine-tuning en tareas de PNL birmana: el modelo alcanza 93,54 de macro-F1 en myPOS y 71,63 de F1 de entidad en myNER tras ajuste, por lo que sirve como inicializacion para clasificacion, etiquetado y extraccion de entidades con presupuesto de computo minimo.
- Modelo de perplejidad para filtrado de corpus: calcular BPC sobre texto birmano para detectar documentos de baja calidad o mal codificados (Zawgyi residual) en pipelines de limpieza de datos.
- Generacion de texto de relleno y aumentacion de datos: producir continuaciones sinteticas de documentos birmanos para aumentar corpus de entrenamiento de modelos mayores, aceptando la baja fidelidad factual.
- Prototipado y docencia: ejecutar un modelo de lenguaje completo en CPU o en una GPU consumer para demostrar el ciclo completo de entrenamiento, tokenizacion e inferencia en una lengua de bajos recursos.
- Evaluacion de tecnicas de tokenizacion en lenguajes de bajos recursos: replicar el estudio con otros alfabetos (khmer, lao, tibetano) tomando este modelo y su receta como linea base.
- Inferencia en dispositivos con recursos muy limitados: con 17M parametros y pesos de decimas de GB, cabe en entornos embebidos o en CPU para generacion de texto corto en birmano.

## Benchmarks y rendimiento

Resultados de BPC (bits por caracter, menor es mejor) en un test birmano retenido de 6,0M caracteres, para el mejor modelo de cada tokenizador con 512 MiB de datos:

| Tokenizador (512 MiB, mejor semilla por validacion) | BPC validacion | BPC test |
|---|---:|---:|
| Unigram (este modelo) | 1,2706 | 1,2427 |
| BPE | 1,2943 | 1,2642 |
| BPE presegmentado por silabas | 1,2981 | 1,2688 |
| Silabas | 1,3219 | 1,2949 |
| Caracteres | 1,4377 | 1,4128 |

Sobre tres semillas, Unigram a 512 MiB promedia 1,2506 ± 0,0069 BPC de test, el mejor de las 15 combinaciones tokenizador x tamano de datos. La semilla se eligio por BPC de validacion, no de test.

Resultados tras fine-tuning en tareas downstream (misma receta para todos los modelos, conjunto de test):

| Tarea | Metrica | Este modelo | Mejor de los 45 modelos |
|---|---|---:|---:|
| myPOS (etiquetado gramatical) | macro-F1 | 93,54 | 93,54 |
| myNER (reconocimiento de entidades) | F1 de entidad | 71,63 | 72,46 (tokenizador por silabas) |
| SIB-200 (clasificacion de topicos) | macro-F1 | 83,01 | 84,82 (BPE por silabas) |

No se han publicado resultados en benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17M parametros, unos 68 MB de pesos) y aproximadamente 0,1 GB en bf16; el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo se entreno en una particion MIG 3g.71gb de una NVIDIA H200, pero la inferencia no requiere ese hardware.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: el repositorio proporciona `modeling.py` con cargador y sampler que solo requiere `torch` y `sentencepiece`; no se publican pesos en GGUF, por lo que llama.cpp, Ollama o vLLM no son compatibles de forma directa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, la generacion en CPU de decenas de tokens deberia ser del orden de segundos, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Burmese SLM Unigram 17M | 17M | 512 tokens | GPT decoder-only, birmano, estudio de tokenizacion | CC-BY-SA-4.0 | Hugging Face |
| Burmese SLM BPE (mismo estudio) | 17M | 512 tokens | Misma arquitectura, tokenizador BPE | CC-BY-SA-4.0 | Referenciado en el estudio, no se confirma publicacion |
| Burmese SLM Syllable BPE (mismo estudio) | 17M | 512 tokens | Misma arquitectura, BPE presegmentado por silabas | CC-BY-SA-4.0 | Referenciado en el estudio, no se confirma publicacion |
| Burmese SLM Character (mismo estudio) | 17M | 512 tokens | Misma arquitectura, tokenizador por caracteres | CC-BY-SA-4.0 | Referenciado en el estudio, no se confirma publicacion |

No se dispone de informacion sobre otros modelos birmanos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido: 17M parametros y 512 MiB de texto implican que el texto generado es fluido a nivel local como maximo y a menudo incoherente o factualmente incorrecto.
- Solo birmano: aproximadamente el 2,5% de los caracteres de entrenamiento son latinos; otros idiomas no estan bien modelados.
- Sesgos de datos: el texto web y de noticias domina el corpus, por lo que el modelo puede reproducir sus sesgos, errores y texto residual codificado en Zawgyi.
- Sin evaluacion de seguridad: no debe usarse para generar contenido en el que las personas vayan a confiar.
- Tokens enmascarados: puede emitir `[EMAIL]`, `[PHONE]` o `[ID]`, que sustituyeron datos personales durante el entrenamiento.
- No es un chatbot ni esta ajustado por instrucciones; no responde a comandos de forma fiable.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Las cabezas de fine-tuning para myPOS, myNER y SIB-200 no se incluyen en el repositorio; solo se distribuye el modelo preentrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aungthuhein-dev/burmese-slm-unigram-17m
- Dataset aisingapore/SEA-PILE-v2: https://huggingface.co/datasets/aisingapore/SEA-PILE-v2
- Dataset DatarrX/moi-myanmar-articles: https://huggingface.co/datasets/DatarrX/moi-myanmar-articles
- Dataset DatarrX/burmese-VOA: https://huggingface.co/datasets/DatarrX/burmese-VOA
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset freococo/myanmar-written-corpus: https://huggingface.co/datasets/freococo/myanmar-written-corpus
- Dataset DatarrX/nava-rasa-myanmar-corpus: https://huggingface.co/datasets/DatarrX/nava-rasa-myanmar-corpus
- Dataset freococo/myanmar_spoken_corpus: https://huggingface.co/datasets/freococo/myanmar_spoken_corpus
- Dataset DatarrX/Myanmar-Written-Spoken-Parallel-Corpus: https://huggingface.co/datasets/DatarrX/Myanmar-Written-Spoken-Parallel-Corpus
- Paper del estudio (referenciado en la model card, sin URL): *Investigating Data Size and Tokenization Strategies for Small Language Models in Burmese*
