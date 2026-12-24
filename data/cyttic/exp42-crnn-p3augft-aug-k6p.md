# cyttic/exp42-crnn-p3augft-aug-k6p

## Resumen

`cyttic/exp42-crnn-p3augft-aug-k6p` es un modelo de reconocimiento de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC. Lo publica el usuario `cyttic` en Hugging Face y forma parte del proyecto "exp42", una serie de experimentos centrados en la lectura de lineas manuscritas del corpus historico Pinkas. El checkpoint corresponde a la ejecucion `crnn_p3augft_aug_k6_s42` y se obtiene por ajuste fino (fine-tuning) del modelo previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`, con semilla 42 y entrenamiento sobre 136 lineas reales del corpus Pinkas.

Con 5.329.926 parametros, es un modelo pequeno y especializado: no es un modelo de lenguaje generativo, sino un lector OCR/HWR de lineas que traduce imagenes de escritura manuscrita a transcripciones. Su relevancia es acotada al ambito de patrimonio documental y vision por computador; en las paginas de desarrollo reporta un CER de 0,1459 y un WER de 0,4761 con decodificacion greedy sobre 3 paginas (108 lineas) con estirado de contraste.

La informacion disponible es muy escasa: el model card solo contiene una descripcion breve, el repositorio indica 0,0 GB y 0 descargas, y no se han publicado datos de arquitectura detallados ni benchmarks comparativos. La licencia es `cc-by-nc-sa-4.0`, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC; detalles internos no disponibles |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje; procesa imagenes de linea, no secuencias de tokens) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors; no se publican variantes GGUF u otras) |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos historicos, pero el model card no declara idiomas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (fichero `model.safetensors`; el repo incluye tambien `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es una CRNN con CTC, tal como indica la propia denominacion del checkpoint (`crnn CTC reader`). La arquitectura clasica de este tipo combina extractores convolucionales para las caracteristicas visuales con capas recurrentes que modelan la secuencia y una cabeza de salida CTC que permite decodificar transcripciones de longitud variable sin segmentacion previa a nivel de caracter. El model card no especifica el numero de capas, el tipo de celula recurrente (LSTM, GRU o similar), las dimensiones internas ni el tamano de la imagen de entrada.

El entrenamiento es un ajuste fino desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k`, con semilla 42, sobre 136 lineas reales del corpus Pinkas procedentes de 6 paginas adaptadas, y con aumento de datos activado durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). No se documenta el numero de tokens o pasos, la composicion del dataset de ajuste fino, ni si hubo etapas de RLHF o DPO (habituales en modelos de lenguaje, no en este tipo de modelos de vision). El corpus Pinkas procede de la publicacion de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (HWR/OCR) a nivel de linea sobre imagenes.
- Transcripcion de manuscritos historicos del corpus Pinkas.
- Decodificacion CTC con estrategia greedy, segun la evaluacion reportada.
- Aumento de datos durante el entrenamiento (no es una capacidad de inferencia, pero afecta a su robustez).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidad multilingue.
- No es un modelo de generacion de texto libre: su salida es una secuencia de caracteres condicionada por la imagen de entrada.

## Casos de uso

- Digitalizacion de archivos historicos que utilizan el corpus Pinkas: el modelo puede transcribir lineas manuscritas de manera automatica, reduciendo la carga de transcripcion manual en proyectos de patrimonio documental.
- Creacion de indices de busqueda sobre documentos manuscritos: las transcripciones generadas por el modelo pueden alimentar un indice de texto completo para localizar paginas o pasajes.
- Etiquetado asistido de manuscritos: las predicciones sirven como propuesta inicial que un paleografo o historiador revisa y corrige, dado el CER de 0,1459.
- Investigacion en vision por computador aplicada a escritura historica: el checkpoint, con 5,3 millones de parametros, es adecuado como punto de partida o linea base reproducible (semilla 42) en experimentos de CRNN con aumentacion.
- Ajuste fino posterior sobre dominios concretos: al ser pequeno, se puede reentrenar sobre nuevos lotes de lineas etiquetadas de una coleccion especifica con coste computacional bajo.
- Prototipado en entorno de recursos limitados: su tamano permite ejecutar la inferencia en CPU o en GPU consumer para validar flujos de transcripcion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados aparecen en el model card del autor, medidos sobre las paginas de desarrollo del experimento:

| Conjunto | Paginas | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|---|
| Dev pages | 3 | 108 | Greedy | 0,1459 | 0,4761 |

El model card indica que las paginas de desarrollo estan "contrast-stretched" (estirado de contraste). No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni tablas comparativas con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en el model card; con 5.329.926 parametros (unos 21 MB en FP32 y unos 10,7 MB en FP16), la huella de memoria del modelo es muy pequena y la mayor parte del consumo vendra de las activaciones de imagen y del framework.
- GPU recomendadas: no disponible; dado el tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente.
- Cabria en GPU consumer: si, con holgura, y tambien en inferencia en CPU.
- Opciones de despliegue: no se documentan frameworks concretos; solo se distribuyen pesos en `safetensors`, por lo que sera necesario un cargador compatible con la arquitectura CRNN definida por el autor (llama.cpp, Ollama, vLLM o TGI no estan pensados para modelos CRNN CTC de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de tablas de comparacion en la informacion proporcionada. A efectos orientativos, el propio proyecto exp42 publica el modelo base del que deriva este checkpoint, aunque no se documentan sus metricas en la informacion disponible:

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-k6p | 5.329.926 | no disponible (vision) | 0,1459 | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos OCR/HWR de lineas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse sobre manuscritos del corpus Pinkas, el desempeno fuera de ese dominio o estilo caligrafico es incierto.
- Riesgo de alucinacion: en un modelo CTC, el riesgo se manifiesta como transcripciones incorrectas o omisiones de caracteres; el WER de 0,4761 en desarrollo indica que casi la mitad de las palabras no coinciden exactamente, por lo que la salida no es fiable sin revision humana.
- Limitaciones de contexto o idioma: el model card no declara idiomas; la evaluacion se limita a 3 paginas (108 lineas) estiradas en contraste, una muestra muy pequena.
- Restricciones de licencia: `cc-by-nc-sa-4.0` prohibe el uso comercial, exige atribucion y obliga a compartir derivados bajo la misma licencia. Para uso comercial habria que negociar con el autor o reentrenar con otra base de datos, teniendo en cuenta ademas que el corpus Pinkas es CC-BY-4.0.
- Caveats de produccion: metadatos pobres (0 descargas, 0,0 GB en el repositorio segun el Hub), ausencia de documentacion de arquitectura y de instrucciones de inferencia; el pipeline en el Hub aparece como no disponible. No se recomienda su uso en produccion sin validacion previa, y en cualquier caso requiere supervision humana por la tasa de error reportada.
- El repositorio declara un tamano de 0,0 GB, lo que puede indicar que los pesos no se han subido correctamente o que los metadatos no se han sincronizado; conviene verificarlo antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k6p
- Modelo base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k6p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no se dispone de URL concreta en la informacion proporcionada
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
