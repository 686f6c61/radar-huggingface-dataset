# agbalu/Feraoun-36M

## Resumen

Feraoun-36M es un modelo de vision-encoder-decoder de 36,3 millones de parametros desarrollado por agbalu para OCR de lineas de texto impreso en cabilio (taqbaylit, codigo `kab`). Su proposito principal es transcribir imagenes de lineas de libros, periodicos y documentos de archivo en cabilio, cubriendo tanto el alfabeto latino con consonantes enfaticas (ḍ, ḥ, ṛ, ṣ, ṭ, ẓ) como el neo-tifinagh en un unico modelo, sin necesidad de indicar el alfabeto de entrada.

El modelo aborda un problema concreto de los sistemas OCR multilingues genericos: la omision o confusion sistematica de las consonantes enfaticas con subpunto propias del cabilio. Con una arquitectura basada en un encoder de vision DeiT inicializado desde `microsoft/trocr-small-stage1` y un decoder transformer de 6 capas con vocabulario a nivel de caracter (171 tokens), Feraoun-36M reporta un 2,85 % de CER y un 70,20 % de coincidencia exacta de linea en cabilio latino sobre 1.000 lineas de evaluacion con ocho tipografias no vistas durante el entrenamiento.

Es relevante ahora porque el cabilio es un idioma de bajos recursos con escasa cobertura en herramientas OCR comerciales, y este modelo ofrece una alternativa ligera (0,1 GB de repositorio) que puede ejecutarse en hardware modesto para digitalizacion documental y preservacion linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder: DeiT (12 capas, 384 de dimension oculta, patch 16 sobre entrada 384x384) + decoder transformer de 6 capas, 6 cabezas de atencion, FFN de 1.536 con GELU |
| Parametros totales | 36.291.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens maximos (embeddings posicionales sinusoidales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cabilio (`kab`), en escritura latina y neo-tifinagh |
| Licencia | agbalu-community-model-1.0 |
| Formato de pesos | safetensors, con codigo personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

Feraoun-36M es un modelo vision-encoder-decoder de tipo TrOCR. El encoder de vision es un DeiT de 12 capas y dimension oculta 384, con patch de 16 sobre imagenes de 384x384, inicializado desde `microsoft/trocr-small-stage1`. El decoder de texto consta de 6 capas transformer con 6 cabezas de atencion y FFN de 1.536 con activacion GELU, embeddings posicionales sinusoidales con un maximo de 256 tokens y una cabeza de proyeccion lineal no atada de 171x384. El vocabulario es a nivel de caracter (171 tokens: latin, caracteres cabilio con subpunto, acentos, digitos, puntuacion y 31 caracteres tifinagh); el autor justifica esta eleccion frente a subpalabras para evitar completaciones alucinadas sobre trazos rotos o de bajo contraste.

El entrenamiento se realizo sobre 80.000 lineas renderizadas sinteticamente (50 % cabilio latino, 50 % neo-tifinagh) con las tipografias DejaVu, FreeFont, Liberation, Noto y Noto Sans Tifinagh, aplicando un pipeline de degradacion realista: rotacion y sesgo de ±2 grados, desenfoque por desenfoque de foco, grano de sensor, sangrado de tinta, variacion de contraste de fotocopia, fondo de papel envejecido y sombras de transparencia. Las fuentes de texto fueron AGBALU-Text v1 (`hf.abdelhaqueidali.kab-latn-tfng`, CC-BY-2.0) para latin y `agbalu/KabTifinagh` para tifinagh. La receta usa AdamW (lr pico 1,5e-4, weight decay 0,01), batch de 32 lineas, 5 % de warmup con decaimiento coseno hasta el 5 % del lr pico, recorte de gradiente con norma maxima 1,0 y 3 epocas, con seleccion de checkpoint en el paso 6.500 (la descripcion se corta en la model card). No se menciona RLHF ni DPO.

## Capacidades

- OCR de lineas de texto impreso en cabilio latino, incluyendo consonantes enfaticas con subpunto (ḍ, ḥ, ṛ, ṣ, ṭ, ẓ).
- OCR de lineas en neo-tifinagh dentro del mismo modelo, sin prompt explicito de alfabeto.
- Segmentacion automatica de paginas completas mediante el helper `transcribe_page()`.
- Preprocesado integrado que escala las lineas a 52 px de altura util sobre un lienzo de 64x512, coincidiendo con el pipeline de entrenamiento y evaluacion.
- Salida a nivel de caracter, lo que reduce la generacion de palabras inventadas en zonas degradadas.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de audio ni soporte de otros idiomas distintos del cabilio.

## Casos de uso

- Digitalizacion de libros y periodicos en cabilio: el modelo transcribe lineas escaneadas de publicaciones historicas y contemporaneas en latino y neo-tifinagh, cubriendo las consonantes enfaticas que los OCR multilingues genericos suelen omitir; con 2,85 % de CER en latino es adecuado para corpus de investigacion linguistica.
- Preservacion de archivo documental: para fondos de bibliotecas y archivos con documentos en papel envejecido, el pipeline de degradacion usado en entrenamiento (grano, sangrado de tinta, bajo contraste) hace al modelo robusto frente a escaneos de calidad irregular.
- Extraccion de texto para corpus de bajos recursos: investigadores que construyen datasets en `kab` pueden procesar lotes de paginas con `transcribe_page()` y obtener texto a nivel de caracter listo para revision humana y anotacion.
- Digitalizacion de material educativo en tifinagh: el modelo no requiere indicar el alfabeto, lo que simplifica el procesado de documentos mixtos o de colecciones donde no se conoce a priori la escritura de cada linea.
- Integracion en pipelines de biblioteca digital: al pesar 0,1 GB y ejecutarse con `transformers` y `trust_remote_code`, puede desplegarse en servidores modestos o incluso en equipos de escritorio para procesos por lotes nocturnos.
- Apoyo a la ensenanza y transcripcion de carteles o rotulos: lineas cortas en cabilio impresas en materiales didacticos o senaletica pueden transcribirse con la funcion `transcribe()` sobre recortes de linea.
- Evaluacion comparativa de OCR para lenguas bereberes: sirve como linea base reproducible (CER, WER, exact match, F1 posicional de diacriticos) para medir mejoras de futuros modelos en `kab`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 1.000 lineas renderizadas reservadas, con ocho tipografias no vistas en entrenamiento (Times New Roman, Times, Arial, Helvetica, Georgia, Baskerville, Courier New, Didot):

| Metrica | Cabilio latino (1.000 lineas) | Doble escritura: latino + neo-tifinagh (1.000 lineas) |
|---|---|---|
| Character Error Rate (CER) | 2,85 % | 1,64 % |
| Word Error Rate (WER) | 13,20 % | 7,12 % |
| Line Exact Match | 70,20 % | 79,50 % |
| Positional Diacritic F1 | 0,8538 (P: 0,8416 / R: 0,8664) | no disponible |

Notas del autor: la metrica de diacriticos posicionales evalua subpuntos enfaticos y marcas diacriticas mediante alineamiento por posicion exacta de caracter, no por recuento de bolsa de caracteres. Las lineas en neo-tifinagh (sin subpuntos ni distincion de mayusculas) alcanzan 1,64 % de CER y 79,50 % de coincidencia exacta sin prompt de escritura. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 36,3 millones de parametros en fp32 los pesos ocupan aproximadamente 145 MB, y en fp16 unos 73 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. El modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU para procesado por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoTokenizer` y `trust_remote_code=True` (metodo documentado por el autor). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo vision-encoder-decoder con codigo personalizado, estas herramientas no estan soportadas de forma nativa segun la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feraoun-36M | 36,3 M | 256 tokens | OCR de lineas en cabilio (latino + neo-tifinagh) | agbalu-community-model-1.0 (uso comercial con acuerdo) | Hugging Face, codigo personalizado |
| TrOCR-small (`microsoft/trocr-small-stage1`) | ~62 M (encoder+decoder) | 256 tokens | OCR de lineas en ingles | MIT (segun el repositorio original) | Hugging Face, `transformers` nativo |
| OCR multilingue generico (p. ej. Tesseract) | no disponible | no disponible | OCR de documentos en multiples idiomas | Apache 2.0 (Tesseract) | Ampliamente disponible |

Feraoun-36M se distingue de TrOCR-small, del que hereda el encoder, por su vocabulario especifico de 171 caracteres que cubre el cabilio latino con subpuntos y el neo-tifinagh, y por un entrenamiento con degradaciones documentales realistas. Frente a OCR genericos como Tesseract, el autor senala que estos omiten o confunden las consonantes enfaticas del cabilio. No se dispone de comparativas cuantitativas publicadas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de licencia: la agbalu-community-model-1.0 es gratuita solo para desarrollo personal no comercial, educacion, investigacion y uso comunitario; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago separado, y aplican tambien los terminos de las fuentes subyacentes.
- Fuera de alcance: manuscritos escritos a mano, disenos de multiples columnas sin presegmentacion y cualquier idioma distinto del cabilio.
- Entrada optimizada para bandas de linea unica escaladas a 52 px de altura util; las paginas completas dependen del helper de segmentacion, que puede fallar en maquetaciones complejas.
- Riesgo de alucinacion: aunque el vocabulario a nivel de caracter reduce las completaciones inventadas, el WER de 13,20 % en latino implica errores frecuentes a nivel de palabra que requieren revision humana en corpus criticos.
- Sesgo de dominio: el entrenamiento es 100 % sintetico con tipografias y degradaciones simuladas; el rendimiento en escaneos reales de libros y periodicos no esta cuantificado en la informacion disponible.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de desplegarlo en produccion.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso; su unica tarea es la transcripcion imagen-a-texto.
- La model card aparece truncada en la seccion de receta de entrenamiento, por lo que algunos detalles finales del entrenamiento no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Feraoun-36M
- Licencia del modelo: https://huggingface.co/agbalu/Feraoun-36M/blob/main/LICENSE-MODEL
- Licencia en el resolutor del repositorio: https://huggingface.co/agbalu/Feraoun-36M/resolve/main/LICENSE-MODEL
- Contacto para acuerdo comercial: abderahmane.ainouche.ai@gmail.com
- Backbone del encoder: `microsoft/trocr-small-stage1` (referenciado en la model card, sin URL explicita)
- Fuente de texto latino: AGBALU-Text v1 (`hf.abdelhaqueidali.kab-latn-tfng`, CC-BY-2.0, referenciado en la model card, sin URL explicita)
- Fuente de texto tifinagh: `agbalu/KabTifinagh` (referenciado en la model card, sin URL explicita)
