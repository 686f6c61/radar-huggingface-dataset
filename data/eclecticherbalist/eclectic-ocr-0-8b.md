# eclecticherbalist/eclectic-ocr-0.8b

## Resumen

eclectic-ocr-0.8b es un adaptador LoRA publicado por el usuario eclecticherbalist sobre el modelo base ATH-MaaS/OvisOCR3, orientado a OCR de documentos historicos impresos del siglo XIX, en particular textos medicos y de farmacia. Su rasgo diferencial es la preservacion de los simbolos farmaceuticos historicos (onza ℥, dracma ʒ y escrupulo ℈) junto con sus cantidades, algo que el modelo base sin entrenar apenas reconoce: 6 aciertos de 134 unidades en la prueba de signos, frente a 133 de 134 tras el ajuste.

El adaptador se distribuye como ficheros PEFT (adapter_model.safetensors y adapter_config.json) y no incluye tokenizador ni pesos del modelo base, que debe cargarse por separado desde ATH-MaaS/OvisOCR3 en la revision 5b252386ba615bd464a5a26597560eaba87dae5c. El pipeline declarado es image-to-text, con soporte para ingles y latin, y una licencia CC-BY-SA 4.0 heredada del corpus de entrenamiento.

Su relevancia actual radica en un nicho muy concreto pero con demanda real: digitalizacion fiable de impresos medicos y farmaceuticos decimononicos, con reglas de lectura reproducibles y metricas publicadas sobre el benchmark FineBooks BHL OCR (CER de 0,0318 sobre 2.165 paginas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo multimodal ATH-MaaS/OvisOCR3; la arquitectura interna del base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el sufijo 0.8b del nombre sugiere ~0,8 mil millones en el base, sin confirmar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y latin (entrenado en impresos en ingles y latin de 1830-1920; frances y aleman se leen pero no se entrenaron) |
| Licencia | CC-BY-SA 4.0 (el base es Apache-2.0 y no se redistribuye) |
| Formato de pesos | Safetensors (adapter_model.safetensors) y adapter_config.json; libreria PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre ATH-MaaS/OvisOCR3, un modelo multimodal de imagen a texto. No se dispone de detalles sobre el numero de capas adaptadas, el rango del LoRA ni la arquitectura exacta del modelo base en la informacion proporcionada. La carga se realiza con el procesador del base configurado con un presupuesto de pixeles de min_pixels=128*32*32 y max_pixels=2700*32*32, y posteriormente PeftModel.from_pretrained. Para fusionar el adaptador y servir con vLLM, la model card advierte de que el presupuesto de pixeles debe pasarse como mm_processor_kwargs planos, ya que vLLM 0.22.1 ignora la forma anidada images_kwargs y lee a un tamano distinto, lo que costo 3 de 134 unidades de signos en sus pruebas.

El entrenamiento se centro en impresos medicos y farmaceuticos del siglo XIX en ingles y latin. El corpus incluyo 400 lineas de GT4HistOCR (Springmann et al. 2018, CC-BY-SA 4.0), motivo por el cual el adaptador se libera bajo la misma licencia. El prompt de inferencia recomendado solicita transcribir todo el texto impreso en orden de lectura, preservando palabras, nombres, numeros, negaciones y simbolos farmaceuticos, sin explicar ni inventar texto ausente; para paginas completas se sustituye "all printed text" por "all text". La decodificacion recomendada es greedy.

## Capacidades

- Transcripcion OCR de texto impreso en orden de lectura, con preservacion de palabras, nombres, numeros y negaciones.
- Reconocimiento y conservacion de simbolos farmaceuticos historicos (℥, ʒ, ℈) junto con sus cantidades.
- Procesamiento de impresos historicos en ingles y latin de las decadas de 1830 a 1920.
- Lectura de frances y aleman (no entrenado, rendimiento no garantizado).
- Marcado de cursivas como *...* en la salida.
- Transcripcion de encabezados de pagina, numeros de pagina y catchwords.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Digitalizacion de recetarios y formularios farmaceuticos del siglo XIX: el adaptador conserva los simbolos de onza, dracma y escrupulo con sus cantidades, algo critico para que las formulas historicas mantengan su significado clinico y no se degraden a texto ambiguo.
- Proyectos de humanidades digitales sobre literatura medica: la preservacion de encabezados, numeros de pagina y catchwords permite reconstruir la paginacion original y citar pasajes con referencias exactas.
- Corpus de farmacopeas y dispensatorios (por ejemplo, King's Dispensatory): util para extraer tablas de dosis y preparados, aunque con cautela en tablas y columnas multiples, donde el modelo es mas debil que en prosa.
- Archivos historicos de medicina herbal y eclecticismo: el entrenamiento incluye material de la Eclectic School of Herbal Medicine, lo que lo hace adecuado para colecciones de esa tradicion.
- Evaluacion comparativa de pipelines OCR historicos: sus metricas publicadas sobre FineBooks BHL OCR (CER 0,0318) permiten usarlo como referencia reproducible con el codigo de puntuacion del leaderboard.
- Transcripcion de articulos de revistas medicas del siglo XIX (como EMJ 1854-55 y 1892): el modelo alcanza 202/210 en signos de onza y dracma en paginas no vistas de esas revistas.
- Extraccion de texto para motores de busqueda en fondos bibliotecarios antiguos: con la regla de lectura del repositorio se reduce el riesgo de bucles de repeticion (que aparecen en ~1,3% de paginas sin ella).

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Sign test, 134 unidades en 98 lineas (EMJ 1892, King's Dispensatory vol. 2) | 133/134 | Base sin entrenar: 6/134. Checkpoint elegido con esta prueba, por lo que es una puntuacion de desarrollo |
| 210 signos de onza/dracma en paginas no vistas (EMJ 1854-55, anotados por Thomas Easley) | 202/210 | Conjunto de evaluacion independiente |
| FineBooks BHL OCR benchmark, 2.165 paginas | CER 0,0318 [0,0234-0,0405] | Ejecucion propia con el codigo de puntuacion del leaderboard, tag board-2026-12-15, aplicando la regla de lectura del repositorio |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un base de ~0,8 mil millones de parametros (segun el sufijo del nombre, sin confirmar) y el adaptador LoRA, la huella seria pequena, pero el procesamiento de imagenes con presupuesto max_pixels=2700*32*32 anade memoria de activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: probable por el tamano del base, pero no confirmado en la documentacion.
- Opciones de despliegue: PEFT con el procesador del base (ruta principal documentada) y vLLM tras fusionar el adaptador, con mm_processor_kwargs planos en vLLM 0.22.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR historico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eclectic-ocr-0.8b (este) | No disponible (base ~0,8b segun nombre) | No disponible | CER 0,0318 en FineBooks BHL OCR; 133/134 en sign test | CC-BY-SA 4.0 | Hugging Face (adaptador PEFT) |
| ATH-MaaS/OvisOCR3 (base sin adaptar) | No disponible | No disponible | 6/134 en sign test | Apache-2.0 | Hugging Face |
| GT4HistOCR (Springmann et al. 2018) | No disponible | No disponible | No disponible en esta ficha | CC-BY-SA 4.0 | Fuente del corpus de entrenamiento |

No se dispone de datos suficientes para comparar con otros modelos OCR historicos en parametros, contexto o rendimiento global.

## Limitaciones y advertencias

- Entrenado solo con impresos en ingles y latin de 1830-1920; el frances y el aleman se leen pero no se entrenaron, por lo que su fiabilidad es incierta.
- Transcribe encabezados de pagina, numeros de pagina y catchwords, lo que puede requerir postprocesado si se busca solo el cuerpo del texto.
- Las cursivas se emiten como *...*.
- Sin la regla de lectura del repositorio, aproximadamente el 1,3% de las paginas de libro entra en bucles de repeticion hasta alcanzar el limite de tokens.
- Tablas, indices a varias columnas y laminas con etiquetas de letras rinden peor que la prosa.
- El sign test se uso para elegir el checkpoint, por lo que 133/134 es una puntuacion de desarrollo y no una medida independiente.
- La licencia CC-BY-SA 4.0 impone obligaciones de atribucion y compartir igual para obras derivadas, relevante en uso comercial.
- El adaptador no incluye tokenizador ni pesos del base; el despliegue depende de la revision concreta 5b252386ba615bd464a5a26597560eaba87dae5c de ATH-MaaS/OvisOCR3.
- En vLLM 0.22.1, usar la forma anidada images_kwargs provoca lecturas a un tamano distinto y perdida de precision en signos (3 de 134 unidades en sus pruebas).
- Riesgo de alucinacion no cuantificado en la informacion disponible; el prompt recomendado incluye la instruccion de no inventar texto ausente.

## Enlaces

- Hugging Face: https://huggingface.co/eclecticherbalist/eclectic-ocr-0.8b
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Repositorio con codigo, regla de lectura y benchmarks: https://github.com/tmeasley/eclectic-ocr
- GT4HistOCR (Springmann et al. 2018): no disponible como enlace directo en la informacion proporcionada
