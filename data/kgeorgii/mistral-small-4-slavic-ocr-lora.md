# kgeorgii/Mistral-Small-4-Slavic-OCR-LoRA

## Resumen

Mistral-Small-4-Slavic-OCR-LoRA es un adaptador LoRA de rango 16 desarrollado por kgeorgii sobre el modelo multimodal Mistral Small 4 (mistralai/Mistral-Small-4-119B-2603). Su proposito es la transcripcion OCR de documentos historicos y textos impresos en lenguas eslavas, respetando la ortografia original: conserva las letras rusas anteriores a 1918, la ў bielorrusa y los caracteres propios del eslovaco y el serbio, sin modernizar la grafia. El adaptador se entreno con Halo 1.3.0 SFT para la competicion White Circle Halo (pista ft-mistral).

El modelo resuelve un problema concreto: los sistemas OCR genericos tienden a normalizar la ortografia y a transliterar caracteres historicos, lo que degrada la fidelidad de las transcripciones de fuentes primarias. Segun la model card, el adaptador reduce la tasa de error por caracter (CER) del 5,29 % al 2,67 % sobre 326 paginas de test en 11 codigos de idioma, y eleva la conservacion de las letras propias de cada lengua del 84,4 % al 90,0 %, acercandose al OCR propietario de Mistral via API (2,73 % de CER, 94,2 % de conservacion).

Se trata de un adaptador ligero (19.992.576 parametros entrenables, el 0,02 % del total) que se apoya en el modelo base de 119B parametros con torre de vision Pixtral. La relevancia actual reside en que demuestra que un ajuste fino de bajo rango sobre un modelo multimodal grande puede igualar a un servicio OCR propietario en dominios especializados con solo 1.984 paginas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Mistral Small 4 (atencion MLA en el LM y atencion en la torre de vision Pixtral) |
| Parametros totales | 119B en el modelo base; adaptador LoRA con 19.992.576 parametros entrenables (0,02 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 4.096 tokens) |
| Tipos de cuantizacion | FP8 en la release del Hub del modelo base; BF16 tras conversion para evaluacion |
| Idiomas soportados | be, cs, hr, pl, ru (incluido ruso pre-1918), sl, sr, uk; el eslovaco y el macedonio no tienen paginas de entrenamiento |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y sin dropout, aplicado sobre las proyecciones de atencion MLA del modelo de lenguaje y sobre la atencion de la torre de vision Pixtral del modelo base Mistral Small 4. El entrenamiento empleo Halo 1.3.0 SFT con paralelismo de expertos 8 sobre un nodo de 8 GPU H100: 2 epocas, 248 pasos, 16 paginas por paso, learning rate 1e-4 con schedule coseno, 8 pasos de warmup, longitud maxima de 4.096 y semilla 42.

Los datos de entrenamiento consisten en 1.984 paginas de Wikisource revisadas y corregidas en 9 codigos de idioma (be, cs, hr, pl, ru, ruso pre-1918, sl, sr, uk), mas 114 paginas de validacion de series reservadas. El dataset asociado es kgeorgii/wikisource-slavic-ocr. Una innovacion tecnica destacable es la calibracion de la temperatura de atencion nativa de Mistral: el config.json del modelo base fija YaRN mscale_all_dim: 1.0, lo que multiplica los logits de atencion por aproximadamente 2,21 en transformers; el adaptador se entreno y evaluo con mscale_all_dim: 0.0 y attention_factor: 1.0, y con el ajuste por defecto el modelo lee claramente peor.

## Capacidades

- Transcripcion OCR de paginas impresas en lenguas eslavas respetando la grafia original (letras rusas pre-1918, ў bielorrusa, caracteres eslovacos y serbios).
- Procesamiento de imagen completa de la pagina como entrada (pipeline image-text-to-text).
- No moderniza la ortografia ni translitera: reproduce el texto tal como aparece impreso.
- Union de palabras con guion de fin de linea y omision de numeros de pagina y reclamos, segun la convencion de texto de Wikisource.
- Capacidades generales del modelo base preservadas en muestras pequenas: MMLU 75,8 %, Belebele 90,3 % en ingles y nueve lenguas eslavas, GSM8K 96,9 %.
- Soporte multilingue en 8 codigos de idioma eslavos.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de fondos historicos eslavos: el adaptador transcribe paginas de libros anteriores a 1918 conservando las letras arcaicas, lo que lo hace adecuado para bibliotecas digitales que necesitan fidelidad paleografica en lugar de texto normalizado.
- Correccion de transcripciones en Wikisource: al reproducir las convenciones de texto de Wikisource (union de guiones, omision de reclamos), se integra directamente en flujos de revision de proofread sin postprocesado adicional.
- Investigacion filologica y linguistica historica: la conservacion de la ў bielorrusa y de las letras rusas pre-1918 permite analizar variantes ortograficas que los OCR genericos eliminan.
- Procesamiento de corpus multilingues eslavos: con soporte para be, cs, hr, pl, ru, sl, sr y uk en un solo adaptador, simplifica pipelines que antes requeririan un modelo por idioma.
- Archivo de prensa y publicaciones periodicas: aunque las paginas completas de periodico siguen siendo dificiles, el adaptador sirve para paginas de libro y documentos impresos con maquetacion regular.
- Evaluacion comparativa de sistemas OCR: el codigo de evaluacion incluido (score.py con comparacion contra el modelo base) permite medir el adaptador frente a alternativas en dominios propios con CER y conservacion de caracteres.
- Preservacion de patrimonio documental en instituciones: el modelo base de 119B con adaptador ligero permite desplegar una solucion OCR especializada reutilizando una infraestructura multimodal ya existente.

## Benchmarks y rendimiento

Resultados sobre 326 paginas de test reservadas en 11 codigos de idioma, de libros no presentes en el entrenamiento, decodificacion greedy y temperatura de atencion nativa de Mistral (semilla de evaluacion 0):

| Metrica | Small 4 (base) | Este adaptador | Mistral OCR (API) |
|---|---|---|---|
| CER, 326 paginas de test | 5,29 % | 2,67 % | 2,73 % |
| Conservacion de las letras propias de cada lengua | 84,4 % | 90,0 % | 94,2 % |

La media de CER sobre las semillas 0, 1 y 2 es del 5,33 % para el modelo base y del 2,67 % para el adaptador, sin que ninguna semilla mueva a ninguno de los dos modelos mas de 0,07 puntos.

Capacidades generales sobre muestras pequenas:

| Benchmark | Small 4 (base) | Adaptador |
|---|---|---|
| MMLU (500 preguntas) | 74,6 % | 75,8 % |
| Belebele (600 preguntas, ingles y nueve lenguas eslavas) | 90,5 % | 90,3 % |
| GSM8K (160 problemas) | 96,9 % | 96,9 % |

Los intervalos de confianza del 95 % para la diferencia incluyen cero en todos los casos; con estos tamanos muestrales solo se descartan perdidas superiores a unos 2 puntos. Los resultados por idioma y los benchmarks externos (paginas eslavas impresas de CHURRO-DS, ruso del siglo XVIII) estan en el writeup enlazado.

## Requisitos de hardware

- El adaptador en si ocupa 0,0 GB en el repositorio; el coste real esta en el modelo base de 119B parametros.
- La release del Hub del modelo base es FP8; la evaluacion la convierte a BF16 con el conversor de Halo en la primera ejecucion, lo que requiere aproximadamente 240 GB de disco.
- Entrenamiento realizado en un nodo de 8 GPU H100 con paralelismo de expertos 8.
- VRAM estimada para inferencia en BF16: no disponible con precision en la informacion proporcionada; por el tamano del modelo base, no cabe en GPU de consumo.
- GPU recomendadas: H100 (usadas en el entrenamiento); A100 no confirmada en la informacion disponible.
- No cabe en GPU de consumo (RTX 4090 y similares) por el tamano del modelo base.
- Opciones de despliegue: PEFT sobre transformers; el codigo de evaluacion usa score.py con soporte de adaptador y comparacion contra el modelo base. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion usa batch_size 8 y max_new_tokens 2560.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test eslavo) | Conservacion de letras | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (sobre Mistral Small 4) | 119B base + LoRA 20M | no disponible | 2,67 % | 90,0 % | apache-2.0 | Hugging Face (pesos PEFT) |
| Mistral Small 4 (base) | 119B | no disponible | 5,29 % | 84,4 % | no disponible en la informacion | Hugging Face |
| Mistral OCR (API) | no disponible | no disponible | 2,73 % | 94,2 % | propietaria (servicio API) | API de Mistral |

No se dispone de datos de otros adaptadores OCR eslavos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las paginas de test proceden de Wikisource, igual que las de entrenamiento, aunque de otros libros; el rendimiento en dominios fuera de Wikisource puede diferir.
- El adaptador reproduce las convenciones de texto de Wikisource: une palabras con guion de fin de linea y omite numeros de pagina y reclamos, lo que puede no ser deseable en otros flujos.
- Las paginas completas de periodico siguen siendo dificiles; en una pagina polaca de test la salida entra en bucle y el guardia de bucle de la evaluacion la detiene.
- El eslovaco y el macedonio no tienen paginas de entrenamiento, por lo que su calidad no esta garantizada pese a figurar entre los idiomas de la model card.
- Es imprescindible ajustar rope_scaling (mscale_all_dim: 0.0, attention_factor: 1.0) antes de cargar el adaptador; con el ajuste por defecto del config.json el modelo lee claramente peor.
- Las capacidades generales se midieron sobre muestras pequenas; los intervalos de confianza solo descartan perdidas superiores a unos 2 puntos, no diferencias menores.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia apache-2.0 para el adaptador; la licencia del modelo base debe consultarse por separado.
- El texto de entrenamiento y test proviene de Wikisource con licencia CC BY-SA; la atribucion se detalla en la dataset card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kgeorgii/Mistral-Small-4-Slavic-OCR-LoRA
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Writeup con resultados por idioma y benchmarks externos: https://huggingface.co/spaces/kgeorgii/lost-in-transliteration
- Codigo (rama work, directorio slavic_ocr/): https://github.com/KGeorgii/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/kgeorgii/wikisource-slavic-ocr
