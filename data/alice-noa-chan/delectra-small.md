# alice-noa-chan/DELECTRA-small

## Resumen
DELECTRA-small es un modelo de lenguaje causal en ingles de 13,6 millones de parametros, desarrollado por el usuario alice-noa-chan y entrenado desde cero para predecir el siguiente token. Utiliza la geometria de ELECTRA Small (12 bloques, ancho oculto 256, 4 cabezas de atencion) con atencion causal y una proyeccion de vocabulario compartida, e incorpora un vocabulario WordPiece de 30.522 piezas con posiciones aprendidas de hasta 512.

El modelo se distribuye bajo licencia MIT y esta pensado como checkpoint de investigacion para decoders compactos y continuaciones cortas en ingles. No dispone de ajuste por instrucciones ni de alineamiento de seguridad, y su entrenamiento se limito a secuencias de 128 posiciones. Su relevancia es acotada: sirve como referencia reproducible de un transformer pequeno entrenado integramente con datos web y noticias de 2026, con evaluacion publicada de perdida, perplejidad y precision de siguiente token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal con atencion causal y proyeccion de vocabulario compartida (geometria ELECTRA Small) |
| Parametros totales | 13.612.731 (incluye la cabeza de deteccion no entrenada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 posiciones aprendidas; entrenado con secuencias de 128 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (codigo y pesos); tokenizer ELECTRA de Google bajo Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento
El modelo consta de 12 bloques decoder con ancho oculto 256, ancho de embedding 128, 4 cabezas de atencion y 512 posiciones aprendidas. El vocabulario WordPiece tiene 30.522 piezas; el modelo lee la capitalizacion original de cada token de entrada y genera WordPieces sin capitalizacion. La cabeza de deteccion heredada de ELECTRA esta presente en el recuento de parametros pero no fue entrenada para clasificacion. La arquitectura es propia de PyTorch y no se carga con el `AutoModelForCausalLM` estandar de Transformers.

El entrenamiento se realizo desde cero (sin pesos ELECTRA preentrenados) con objetivo de entropia cruzada completa de siguiente token, optimizador AdamW, tamano de lote 256 y 31.332 actualizaciones. Se procesaron 1.002.673.661 WordPieces ordinarios en una pasada (1.018.665.984 objetivos contando separadores de parrafo y tokens desconocidos) sobre 8.020.992 filas de entrenamiento. La mezcla combino partes iguales de CC-MAIN-2026-43, CC-MAIN-2026-47, articulos CC-News de octubre y noviembre de 2026, WikiText-103 de entrenamiento y pasajes de Wikipedia en ingles del snapshot del 1 de noviembre de 2026. Se filtraron parrafos repetidos y filas que compartian 13 tokens consecutivos sin capitalizacion con texto de evaluacion protegido.

## Capacidades
- Generacion de texto autoregresiva en ingles mediante continuacion de prefijos.
- Prediccion de siguiente token con perdida de entropia cruzada; precision de siguiente token en torno al 30 % en validacion y test.
- Procesamiento de WordPiece sensible a la capitalizacion de entrada (lectura en mayusculas/minusculas originales, salida sin capitalizacion).
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente, razonamiento multi-paso ni modo de pensamiento.
- Sin capacidades de vision, audio, multimodalidad ni busqueda web.
- Monolingue: solo ingles.

## Casos de uso
- Investigacion sobre decoders compactos: sirve como linea base reproducible de 13,6 M de parametros para comparar arquitecturas, inicializaciones y recetas de entrenamiento con un presupuesto de calculo minimo.
- Estudio de perplejidad y precision de siguiente token: con evaluacion publicada (perplejidad 60,03 y 63,36 en validacion y test) permite reproducir curvas de aprendizaje y escalado tan solo con tensores pequenos.
- Experimentos de tokenizacion WordPiece: al usar un vocabulario de 30.522 piezas y respetar la capitalizacion de entrada, es util para analizar el efecto del preprocesamiento en modelos pequenos.
- Generacion de continuaciones cortas en ingles: el loader del proyecto parte de CLS y detiene la generacion en SEP o en un limite de tokens, lo que encaja con demostraciones y prototipos de texto breve.
- Pruebas de infraestructura de despliegue: su tamano (0,1 GB de repositorio) permite validar pipelines de carga, conversion y servicio sin GPU dedicada.
- Docencia y aprendizaje: su arquitectura sencilla y su codigo de inferencia propio facilitan explicar el funcionamiento de atencion causal, embeddings compartidos y decodificacion en clase.

## Benchmarks y rendimiento

| Split | Perdida (nats) | Perplejidad | Precision de siguiente token |
|---|---:|---:|---:|
| Validacion | 4,0949 | 60,03 | 31,12 % |
| Test | 4,1488 | 63,36 | 30,61 % |

La validacion y el test contienen 1.040.384 objetivos de prediccion cada uno, procedentes de documentos web y de noticias disjuntos de diciembre de 2026. La precision incluye separadores de parrafo y la perplejidad usa el vocabulario y preprocesamiento propios del modelo. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en FP32 (13,6 M de parametros, aproximadamente 54 MB de pesos) y menos de 0,5 GB en FP16/BF16; la memoria adicional es la necesaria para el contexto y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM, incluidas GTX 1650, RTX 3060 o superiores; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, y ejecuta en CPU convencional.
- Opciones de despliegue: el proyecto proporciona un loader propio en PyTorch (`delectra.hub`, con `load_small` y `continue_text`); no es compatible con `AutoModelForCausalLM` de Transformers por su arquitectura personalizada. No hay conversiones publicadas a GGUF, Ollama, vLLM ni TGI, y la model card marca `inference: false` en el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Diseno |
|---|---:|---:|---|---|---|
| DELECTRA-small | 13,6 M | 512 posiciones (entrenado a 128) | Desde cero, objetivo causal en ingles | MIT | Decoder causal propio |
| ELECTRA-small | ~14 M | 512 | Preentrenamiento MLM con discriminador | Apache 2.0 | Encoder bidirectional |
| GPT-2 small | 124 M | 1.024 | Desde cero, objetivo causal en ingles | MIT | Decoder causal |
| DistilGPT-2 | 82 M | 1.024 | Destilacion de GPT-2 | MIT | Decoder causal |

DELECTRA-small es entre 6 y 8 veces menor que GPT-2 small y DistilGPT-2 y esta orientado exclusivamente a investigacion, sin ajuste por instrucciones; ELECTRA-small es un encoder y no genera texto de forma autoregresiva. No se dispone de comparativas directas de rendimiento publicadas.

## Limitaciones y advertencias
- Sin ajuste por instrucciones ni de seguridad: no sigue instrucciones y puede generar contenido inapropiado o dañino procedente de web publica.
- Riesgo alto de alucinacion y de afirmaciones falsas, inherente a un modelo sin alineamiento.
- Tendencia a repetir texto, como advierte la model card del autor.
- Sesgos procedentes de Common Crawl, CC-News y Wikipedia en ingles, con posible inclusion de informacion sensible de paginas publicas.
- Longitud de contexto efectiva limitada: entrenado con 128 posiciones; el comportamiento en contextos hasta 512 no esta establecido.
- Solo ingles; no hay capacidades multilingues.
- El filtrado de evaluacion basado en coincidencias de 13 tokens puede pasar por alto parafraseos y coincidencias entre filas.
- Licencia MIT para codigo y pesos, con atribucion obligatoria del tokenizer ELECTRA bajo Apache 2.0 (ver NOTICE); uso comercial permitido por la licencia, aunque la utilidad practica del modelo es experimental.
- No usable directamente con APIs de Transformers, llama.cpp, Ollama, vLLM o TGI sin desarrollo previo de conversiones.
- Repositorio recien publicado (creado y actualizado el 29 de diciembre de 2026) con 0 descargas y 0 likes en el Hub: soporte comunitario practicamente nulo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alice-noa-chan/DELECTRA-small
- Codigo fuente e inferencia: https://github.com/alice-noa-chan/DELECTRA
- Coleccion DELECTRA en Hugging Face: https://huggingface.co/collections/alice-noa-chan/delectra-6b339e9edd5f8fe9cb9a886d
- Tokenizer ELECTRA de Google: https://huggingface.co/google/electra-small-discriminator/blob/fa8239aadc095e9164941d05878b98afe9b953c3/tokenizer.json
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset de pasajes de Wikipedia en ingles: https://huggingface.co/datasets/Sherlock-Comms/wikipedia-en-2026-11-01-passages
