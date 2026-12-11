# HeOCR/heocr-vlm-documents

## Resumen

heocr-vlm-documents v6 es un adaptador LoRA de tipo PEFT para el modelo base Qwen3-VL-32B-Instruct, desarrollado por el proyecto HeOCR. Su funcion es leer una imagen de una pagina de documento en hebreo y transcribir su contenido en orden logico de lectura, respetando la ortografia original, la puntuacion y la numeracion, y representando las tablas como tablas HTML con sus spans de fila y columna. Resuelve un problema concreto: el OCR de documentos hebreos con estructura tabular densa, un escenario poco cubierto por los modelos multimodales genericos.

El adaptador tiene un rango de 16 y un alpha de 32, y se aplica unicamente sobre las proyecciones `q_proj` y `v_proj` del modelo de lenguaje, con 128 modulos afectados. El repositorio ocupa 0,1 GB (el fichero `adapter_model.safetensors` pesa 79.730.104 bytes), pero requiere el modelo base completo de 32.000 millones de parametros para funcionar, lo que implica un despliegue con una GPU de 80 GB de VRAM.

El modelo se integra en la herramienta heocr como modo VLM pesado opcional: heocr realiza su lectura OCR habitual, el adaptador relee cada pagina y el sistema conserva una de las dos lecturas. Se sirve con vLLM 0.11.0 y procesa 32 paginas por lote. La licencia del adaptador y del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-32B-Instruct |
| Parametros totales | 32.000 millones (modelo base); adaptador de ~79,7 MB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12.288 tokens (contexto de entrenamiento); 8.192 tokens nuevos maximos en decodificacion |
| Tipos de cuantizacion | no disponible (el autor indica ejecucion en bf16) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de consulta y valor (`q_proj`, `v_proj`) del modelo de lenguaje de Qwen3-VL-32B-Instruct, en 128 modulos. El modelo base es un transformer multimodal de 32.000 millones de parametros que acepta imagenes y texto (pipeline `image-text-to-text`). Las imagenes de entrada tienen como maximo 2.352.000 pixeles y proceden de PDF renderizados a 200 dpi. La decodificacion es greedy con penalizacion de repeticion de 1,05 y un maximo de 8.192 tokens nuevos; el modelo devuelve la etiqueta `<incomplete/>` cuando no puede leer la pagina completa.

El entrenamiento uso 1.242 imagenes de pagina durante una sola epoca, con contexto de 12.288 tokens y tasa de aprendizaje de 1e-4. La composicion del dataset es: 738 documentos inventados generados por el generador de HeOCR (CC0), 24 paginas renderizadas de su corpus de texto hebreo (CC0), 412 paginas de tablas renderizadas a partir de hojas de calculo de la Oficina Central de Estadistica de Israel (licencia abierta), 6 paginas de leyes promulgadas (excluidas de copyright por la seccion 6 de la Copyright Act israeli de 2007) y 62 vistas de pagina (31 extractos de tablas, 2 vistas cada uno) de 11 PDF publicos sin licencia abierta, usados bajo fair use. La validacion empleo 47 paginas inventadas. Se realizo una comprobacion de memorizacion sobre las 62 vistas de documentos sin licencia: la secuencia mas larga de palabras no visibles en un recorte de aproximadamente el tercio superior fue de 49 palabras, por debajo del umbral de 50, y en 20 paginas de control no vistas la secuencia mas larga fue de 4.

## Capacidades

- Transcripcion OCR de paginas de documentos en hebreo en orden logico de lectura.
- Preservacion de ortografia, puntuacion, numeros y escritura original.
- Representacion de tablas como HTML con spans de fila y columna, en su posicion original dentro del texto.
- Deteccion de paginas ilegibles o incompletas mediante la etiqueta `<incomplete/>`.
- Procesamiento de imagenes de hasta 2.352.000 pixeles procedentes de PDF a 200 dpi.
- Integracion con la herramienta heocr en modo VLM pesado (`pip install "heocr[heavy]"`).
- Servido mediante vLLM 0.11.0 con procesamiento por lotes de 32 paginas.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de transcripcion con un unico prompt fijo.
- Capacidad multilingue limitada al hebreo.

## Casos de uso

- Digitalizacion de documentos oficiales israelies: el adaptador transcribe paginas de leyes y publicaciones gubernamentales en hebreo, preservando la numeracion y la estructura, lo que facilita su indexacion y busqueda posterior.
- Extraccion de tablas estadisticas: convierte paginas de tablas de la Oficina Central de Estadistica de Israel en HTML con spans de fila y columna, listo para su carga en bases de datos o hojas de calculo.
- Pipeline OCR de doble lectura: heocr ejecuta su OCR habitual y el adaptador relee cada pagina; el sistema conserva la mejor lectura, lo que mejora la fiabilidad en documentos dificiles sin cambiar el flujo de trabajo existente.
- Archivo y preservacion digital: organizaciones con fondos documentales en hebreo pueden convertir lotes de PDF escaneados a Markdown con tablas estructuradas, a un coste estimado de 0,011-0,014 USD por pagina en nube comunitaria.
- Procesamiento de documentos de ONG y academicos: el adaptador se entreno con paginas de este tipo de fuentes, por lo que es adecuado para digitalizar informes y publicaciones de estas organizaciones.
- Verificacion de cifras en documentos financieros o administrativos: aunque las lecturas no incluyen coordenadas y heocr las marca como no verificadas, el modelo sirve como primera pasada que un revisor humano contrasta contra la pagina original.
- Extraccion de contenido para RAG sobre corpus hebreos: la salida en Markdown con tablas HTML se puede fragmentar e indexar en sistemas de recuperacion aumentada, siempre que se validen las cifras criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision en la informacion disponible. El autor indica explicitamente que no existe todavia una cifra sobre un conjunto de prueba reservado y que la precision solo se publicara a partir de paginas registradas que no participaron en el entrenamiento ni en la seleccion del modelo; hay una prueba pendiente sobre tablas escaneadas reales.

Los unicos datos de rendimiento publicados son de velocidad, medidos en una A100 de 80 GB con lotes de 32 paginas:

| Metrica | Valor |
|---|---|
| Tiempo de lectura por pagina | 0,56-0,58 minutos |
| Coste por pagina (nube comunitaria) | 0,011-0,014 USD |
| Coste por pagina (nube segura) | 0,020-0,022 USD |
| Arranque inicial (descarga, merge y carga de vLLM) | 20-30 minutos |
| Espacio en disco para el merge | ~70 GB |

## Requisitos de hardware

- VRAM: una GPU CUDA con 80 GB es obligatoria segun el autor; el modelo base en bf16 ocupa aproximadamente 64 GB y el resto se reserva para el contexto y el procesamiento por lotes.
- GPU recomendadas: A100 80 GB (medida por el autor), H100 80 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bf16; no se documentan opciones de cuantizacion para reducir el requisito.
- Despliegue: vLLM 0.11.0 con 32 paginas por lote; el adaptador se fusiona una vez en una copia bf16 del modelo base que se conserva en disco.
- Almacenamiento: unos 70 GB libres para el merge, mas el espacio del modelo base descargado.
- Latencia: 0,56-0,58 minutos por pagina en A100 80 GB; el arranque inicial anade 20-30 minutos de un solo uso.
- Las lecturas pueden variar ligeramente entre ejecuciones en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-vlm-documents v6 | 32.000 M (base) + LoRA | 12.288 tokens (entrenamiento) | OCR hebreo con tablas HTML | Apache 2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct (base) | 32.000 M | no disponible en la informacion | VLM generico multimodal | Apache 2.0 | Hugging Face |
| Alternativas especializadas en OCR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado es el propio modelo base, Qwen3-VL-32B-Instruct, sobre el que se aplica el adaptador; no se dispone de datos de otros adaptadores OCR para hebreo ni de comparaciones de precision en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre todo con paginas de documentos con muchas tablas; su rendimiento en otros tipos de pagina (texto corrido, formularios, manuscritos) no esta documentado.
- Las lecturas no incluyen coordenadas de palabras ni de celdas, y heocr las marca como no verificadas.
- Puede leer mal una cifra y aun asi mostrar seguridad; es necesario contrastar las cifras contra la pagina original cuando importen.
- Requiere una GPU de 80 GB, lo que excluye el despliegue en hardware de consumo.
- Solo soporta hebreo; no hay capacidades multilingues documentadas.
- No hay cifra de precision sobre un conjunto de prueba reservado; la unica validacion publicada es la comprobacion de memorizacion.
- El adaptador se entreno parcialmente con 62 vistas de pagina de documentos sin licencia abierta bajo fair use; los documentos no se redistribuyen, pero su inclusion puede ser relevante para usos comerciales estrictos.
- El aviso de retirada de documentos del entrenamiento futuro se gestiona mediante issues en el repositorio de GitHub del proyecto.
- La licencia Apache 2.0 cubre el adaptador y el modelo base, pero los datos de entrenamiento conservan sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-vlm-documents
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Repositorio del proyecto: https://github.com/HeOCR/heocr
- Guia de heocr: https://github.com/HeOCR/heocr/blob/main/docs/guide.md
- Incidencias y solicitudes de retirada de datos: https://github.com/HeOCR/heocr/issues
