# abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-4.5bpw es un checkpoint cuantizado a 4,5 bits por peso del modelo Google Gemma 4 12B-instruct, publicado por abliter8-ai bajo licencia Apache 2.0. El modelo base es multimodal (texto, imagen y audio como entrada) con 11,96 mil millones de parametros y una ventana de contexto de 262.144 tokens. Esta variante pesa 7,97 GB en formato safetensors y esta pensada como checkpoint padre del que abliter8-ai deriva sus paquetes optimizados para distintos motores de inferencia (ExLlamaV3 CUDA, runtimes Metal/NAX, builders nativos).

La cuantizacion emplea el esquema propietario FITQ 2.0 con asignacion enrejada ("trellis allocation") que reparte los 4,5 bpw entre 328 matrices mediante distintos codigos (fitq_q4k6, fitq_fq3, fitq_q2k3p5). Segun las mediciones publicadas por el autor, el checkpoint retiene aproximadamente el 97 % de la calidad del BF16 de referencia: perplexity 21,0076 frente a 20,8800, KLD medio 0,0703 y una puntuacion agregada de 80,0 % (32/40) frente al 82,5 % (33/40) del control BF16.

Su relevancia practica es que permite ejecutar un modelo multimodal de 12B con contexto oficial de 262.144 tokens en una unica GPU de consumo de 16 GB (RTX 5070 Ti), con 8,42 GB de VRAM pico registrada y velocidades de 35,3 tokens/s en B=1 y 44,7-45,1 tokens/s en B=4, usando el backend nativo `exllamav3_ext` con `cos=1.0` de paridad y 4/4 capas verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (modelo base Gemma 4 multimodal texto/imagen/audio; arquitectura del transformer no descrita en la informacion) |
| Parametros totales | 11,96 mil millones (modelo base); 3.984.219.184 parametros en los tensores publicados en el Hub (cuantizados) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (modelo base); las pruebas registradas se ejecutaron con 8.192 |
| Tipos de cuantizacion | FITQ 2.0, 4,5 bpw, codigos fitq_q4k6 / fitq_fq3 / fitq_q2k3p5, formato EXL3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (shards compatibles con ExLlamaV3); libreria `exllamav3` |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura interna, composicion del dataset o proceso de entrenamiento (RLHF, DPO, tokens vistos) del modelo base Gemma 4 12B-it. Los datos proporcionados describen unicamente el proceso de cuantizacion: este checkpoint ha sido cuantizado a 4,5 bits por peso mediante FITQ 2.0, un esquema de asignacion enrejada que distribuye los bits entre 328 matrices y emplea codigos heterogeneos (fitq_q4k6: 149 matrices, fitq_fq3: 100, fitq_q2k3p5: 34).

El autor reporta que la cuantizacion preserva la calidad del modelo BF16 de referencia, con perplexity de 21,0076 frente a 20,8800 del BF16 (0,6 % de incremento), KLD medio de 0,0703, mediana 0,0251 y p90 0,1411. Ademas del modelo cuantizado, el repositorio incluye un archivo `measurements.json` con el hash del trazado y un fichero `SHA256SUMS` para verificar integridad.

## Capacidades

- Generacion de texto conversacional en modo instruccion (`-it`).
- Procesamiento multimodal de entrada: texto, imagen y audio (pipeline `image-text-to-text`).
- Contexto muy extenso: hasta 262.144 tokens en el modelo base.
- Razonamiento y resolucion de problemas matematicos: 9/10 en MATH y 10/10 en MMLU en la evaluacion uniforme de 4K del autor.
- Generacion de codigo: 6/10 en LiveCodeBench en la misma evaluacion.
- Seguimiento de instrucciones: 7/10 en IFEval.
- Integracion con motores de inferencia ExLlamaV3 y runtimes alternativos (Metal/NAX para Apple Silicon, builders nativos).
- No se menciona en la informacion disponible soporte de tool calling, function calling ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Inferencia local en GPU de consumo: el checkpoint cabe en una RTX 5070 Ti de 16 GB con 8,42 GB de VRAM pico y ofrece 35,3 tokens/s en un solo usuario, lo que permite ejecutar un modelo multimodal de 12B en estaciones de trabajo domesticas sin hardware de datacenter.
- Procesamiento de documentos largos: con un contexto de 262.144 tokens en el modelo base, puede resumir, extraer informacion y responder preguntas sobre libros, informes tecnicos o expedientes completos en una unica pasada sin fragmentacion.
- Analisis de imagen con texto: el pipeline image-text-to-text permite describir imagenes, realizar OCR semantico o responder preguntas sobre capturas y diagramas en aplicaciones de asistente visual.
- Transcripcion y razonamiento sobre audio: la entrada de audio del modelo base habilita flujos de reunion o notas de voz donde se solicita un resumen estructurado de contenido hablado.
- Evaluacion de calidad de cuantizaciones en investigacion: el checkpoint actua como padre de los paquetes por motor y con KLD/PPL medidos frente a BF16, es util como referencia reproducible para estudiar la degradacion de cuantizaciones 4,5 bpw.
- Gestion de conversaciones multi-turno: 6/10 en LiveCodeBench, 7/10 en IFEval y 9/10 en MATH sugieren un uso razonable en asistentes tecnicos que encadenan instrucciones y preguntas de calculo.
- Desarrollo de motores y kernels de cuantizacion: el autor lo redacta como checkpoint padre para builders nativos y runtimes como ExLlamaV3 CUDA o Metal/NAX, por lo que es un material util para portar soporte FITQ2 a nuevos backends.

## Benchmarks y rendimiento

Evaluacion uniforme a 4K del autor (32/40 = 80,0 %):

| Prueba | Resultado (cuantizado) | Control BF16 |
|---|---|---|
| MMLU | 10/10 | 33/40 agregado (82,5 %) |
| MATH | 9/10 | 33/40 agregado (82,5 %) |
| IFEval | 7/10 | 33/40 agregado (82,5 %) |
| LiveCodeBench | 6/10 | 33/40 agregado (82,5 %) |
| Total agregado | 32/40 (80,0 %) | 33/40 (82,5 %) |

Metricas de fidelidad respecto al BF16:

| Metrica | Valor |
|---|---|
| Perplexity | 21,0076 (BF16: 20,8800) |
| KLD medio | 0,0703 |
| KLD mediana | 0,0251 |
| KLD p90 | 0,1411 |

Rendimiento de inferencia registrado (contexto 8.192):

| Dispositivo | Motor | Tokens/s (B=1) | Tokens/s (B=4) | VRAM pico |
|---|---|---|---|---|
| RTX 5070 Ti 16 GB | `exllamav3-native-fitq2-cuda` | 35,3 / 44,7 | 45,1 | no disponible |
| RTX PRO 6000 Max-Q 48 GB | `exllamav3-b12x-fitq2-cuda` | no disponible | no disponible | 8,42 GB |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores corresponden a la evaluacion propia del autor.

## Requisitos de hardware

- VRAM estimada: 8,42 GB pico registrado en una RTX PRO 6000 Max-Q con contexto 8.192; el descarga total son 7,48 GiB en 7,97 GB de pesos, a los que se suman la cache de contexto y los buffers del motor.
- GPU de consumo: cabe en una RTX 5070 Ti o 5060 Ti de 16 GB (plataforma sm_120), con 8,42 GB de VRAM usada en pruebas del autor.
- GPU profesionales: RTX PRO 6000 Blackwell Max-Q de 48 GB verificado; DGX Spark GB10 y RTX 3090 listados como verificados a nivel de kernel con paridad 18/18 y 0 derrames.
- No se confirma ejecucion en Apple Silicon (Mac mini, MacBook): el autor marca el runtime Metal como no probado, si bien la carga de binarios se verifico offline. AMD Strix Halo aparece mencionado sin estado.
- Motores de despliegue: ExLlamaV3 CUDA (nativo, unico verificado), opt2 `.so` para sm_120 y sm_121a/86; runtimes Metal/NAX y builders nativos en estado no probado.
- Latencia y throughput: 35,3 tokens/s en B=1 y 44,7 tokens/s en B=1 con el perfil alternativo; 45,1 tokens/s con lote de 4 en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Libreria | Licencia | Estado |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-4.5bpw | 12B (11,96B base) | 262.144 | EXL3 / exllamav3 | Apache 2.0 | Este checkpoint |
| google/gemma-4-12B-it | 12B | 262.144 | safetensors (BF16) | Licencia Gemma 4 | Modelo base oficial |
| Google Gemma 3 12B-it | no disponible | no disponible | safetensors | Licencia Gemma 3 | No incluido en la informacion |

No se dispone de datos comparativos de contenido dentro de la informacion gestionada; la comparacion esta limitada a los tres modelos anteriores.

## Limitaciones y advertencias

- La cuantizacion a 4,5 bpw introduce degradacion medible frente al BF16: KLD medio 0,0703 y parecido de evaluacion agregado del 80,0 % frente al 82,5 % de referencia; tareas de larga cadena pueden ampliar el error acumulado.
- Los benchmarks publicados son de evaluacion propia del autor sobre 40 items por prueba, por lo que las cifras tienen alta varianza estadistica y pueden no ser comparables con otros modelos.
- No estan descritos sesgos conocidos ni el conjunto de idiomas soportados; el modelo base es de Google y puede heredar los sesgos propios de los modelos preentrenados a gran escala.
- La licencia declarada en el repositorio es Apache 2.0, pero el propio model card enlaza a la licencia oficial de Gemma 4 de Google; conviene verificar en el uso comercial cual prevalece.
- Riesgo de alucinacion tipico de modelos de 12B cuantizados a ~4,5 bits; no se ha medido tasa de falsa informacion.
- El contexto nominal es de 262.144 tokens, pero las pruebas registradas se realizaron a 8.192; a longitudes mayores la memoria de cache crece por encima de los 8,42 GB medidos y puede no caber en GPUs de 16 GB.
- Compatibilidad verificada solo en ExLlamaV3 CUDA; los runtimes Metal/NAX, Apple Silicon y AMD Strix Halo no estan probados por el autor, por lo que no son recomendables en produccion sin validacion propia.
- Uso de audio e imagen: el modelo base soporta estas modalidades, pero el checkpoint no documenta tests especificos para ellas, lo que deja sin validar su calidad en tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Revision del checkpoint: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw/tree/61574d8060872309f55357c75a73bca9bbfd1014
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Revision del modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b2
- Coleccion FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
