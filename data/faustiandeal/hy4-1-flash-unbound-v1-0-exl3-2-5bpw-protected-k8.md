# FaustianDeal/Hy4.1-flash-Unbound-v1.0-EXL3-2.5bpw-Protected-K8

## Resumen

Hy4.1-flash-Unbound-v1.0-EXL3-2.5bpw-Protected-K8 es una cuantizacion EXL3 (ExLlamaV3) del modelo nokeepai/Hy4.1-flash-Unbound-v1.0, derivado a su vez de Tencent Hy4.1-flash. El autor de la conversion es FaustianDeal y el resultado es un checkpoint multimodal de tipo image-text-to-text, orientado a inferencia local en ExLlamaV3 y TabbyAPI. La cuantizacion es de precision mixta: los pesos lineales de los expertos enrutados se almacenan a 2,5 bpw, los pesos lineales protegidos a 3,5 bpw y el head de salida y los pesos lineales de vision a 6 bpw, con una media ponderada de 2,5361 bpw.

El modelo mantiene una tabla Engram en formato K8 (8 bits) que es identica bit a bit a la del checkpoint K8 de Hy4.1 publicado por separado, y ocupa 60,24 GiB del total de unos 108,81 GiB de almacenamiento en tensor. El checkpoint se distribuye en ocho ficheros safetensors: siete shards principales y de vision (48,57 GiB) y la tabla Engram compartida. La model card advierte de que no se incluye el drafter DFly2.1 y que el modelo esta configurado para decodificacion autoregresiva convencional con cero capas de draft.

Su relevancia practica es la de un checkpoint de muy gran tamano preparado para ejecutarse en una unica GPU profesional de 96 GB con el Engram residente en RAM del sistema, algo que reduce el coste de servir un modelo multimodal de contexto muy largo en hardware local. La cuantizacion no anade fine-tuning ni mejora de razonamiento: es estrictamente una conversion de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (según la receta de cuantizacion, con expertos enrutados y tabla Engram) |
| Parametros totales | No disponible (el recuento de parametros de la ficha de HF no esta verificado y no se debe inferir del tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 122.880 tokens (limite teorico de la arquitectura citado en la validacion local; no se ha probado un contexto de 1M) |
| Tipos de cuantizacion | EXL3 mixta: 2,5 bpw expertos enrutados (62.976 tensores), 3,5 bpw lineales protegidos (430), 6 bpw head de salida y 162 tensores lineales de vision, Engram K8 (8 bits), media 2,5361 bpw |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License v1.0 (licencia "other" con terminos comerciales adicionales) |
| Formato de pesos | safetensors (ExLlamav3, codigo mul1), ocho ficheros, ~108,81 GiB en almacenamiento de tensor |

## Arquitectura y entrenamiento

El checkpoint es una conversion con ExLlamaV3 1.7.5 a partir del modelo base nokeepai/Hy4.1-flash-Unbound-v1.0 (revision bad96cc8b75b07a53b0fd4ea32244fadbb918c27), que a su vez deriva de Tencent Hy4.1-flash. La receta de precision mixta aplica codebook mul1 y calibracion con 250 muestras de 2048 tokens. La estructura incluye expertos enrutados (62.976 tensores lineales a 2,5 bpw), un conjunto de 430 tensores lineales protegidos a 3,5 bpw, 162 tensores lineales de vision a 6 bpw, un head de salida a 6 bpw y una tabla Engram K8 de 20 tensores almacenados por separado, que representa 60,24 GiB de los 108,81 GiB totales.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otras fases de alineamiento: la model card solo indica que la cuantizacion no introduce fine-tuning adicional ni reivindica mejoras en razonamiento o benchmarks. El modelo se configura para decodificacion autoregresiva ordinaria con cero capas de draft, y el drafter DFly2.1 integrado en el modelo original no se incluye en esta distribucion. Se almacena el tokenizer, la plantilla, el procesador y la configuracion de generacion originales.

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text) con soporte de contexto muy largo, con cache Q8 validada de una ranura de 122.880 tokens.
- Procesamiento de imagen y texto: el checkpoint incluye 927 tensores de vision, y en una prueba funcional identifico correctamente un cuadrado rojo y un circulo azul.
- Recuperacion precisa de informacion en prompts largos: en una prueba sintetica de 34.554 tokens recupero el codigo inicial exacto del prompt.
- Decodificacion autoregresiva convencional con ExLlamaV3 y TabbyAPI; sin drafter especulativo habilitado.
- Capacidad de consulta a tabla Engram para memoria asociativa, con la tabla K8 completa requerida en memoria del sistema o en almacenamiento compatible.
- No se dispone de informacion oficial sobre tool calling, function calling, agentes, modo de razonamiento ni idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal en local: el modelo acepta imagen y texto y mantiene conversaciones multi-turno con una ventana validada de 122.880 tokens, lo que permite adjuntar historial extenso y capturas o documentos escaneados en un unico contexto sin trocear la conversacion.
- Analisis de documentos e imagenes tecnicas en entornos aislados: al ejecutarse con TabbyAPI sobre una GPU de 96 GB y sin dependencias de API externa, encaja en flujos con requisitos de confidencialidad donde se necesita describir figuras, planos o capturas junto a texto de referencia.
- Procesamiento de repositorios y codigo de gran volumen: con una prueba que recupero el codigo inicial exacto en un prompt de 34.554 tokens, el checkpoint sirve para preguntas y respuestas sobre bases de codigo extensas manteniendo el contexto completo en una sola pasada.
- Sumarizacion y extraccion sobre transcripciones o registros largos: la combinacion de contexto de 122.880 tokens con una cache Q8 unica permite procesar documentos completos de decenas de miles de tokens con prefill medido a 3.326 tokens/s en frío en el entorno de validacion.
- Prototipado de asistentes con memoria persistente: la tabla Engram K8, identica a la del checkpoint estandar de Hy4.1, permite experimentar con recuperacion asociativa en memoria del sistema mientras los pesos residen en VRAM.
- Evaluacion comparativa de cuantizaciones EXL3: al ser una conversion documentada con receta de precision mixta, sirve como referencia para medir el impacto de 2,5 bpw frente a cuantizaciones mas agresivas o mas precisas del mismo modelo base.
- Generacion narrativa local: en la prueba funcional del autor, una continuacion narrativa de 168 tokens fue coherente a 28,7 tokens/s, adecuado para escritura asistida en estacion de trabajo con GPU unica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas funcionales de humo en un RTX PRO 6000 Blackwell Workstation Edition (96 GB), Windows 11, TabbyAPI + ExLlamaV3 1.7.5: una continuacion narrativa de 168 tokens a 28,7 tokens/s, una prueba de imagen que identifico un cuadrado rojo y un circulo azul, y un prompt sintetico de 34.554 tokens con prefill en frío de 3.326 tokens/s. El autor indica explicitamente que no son una evaluacion de calidad completa ni una comparativa de throughput equiparable.

## Requisitos de hardware

- VRAM: el almacenamiento en tensor ocupa aproximadamente 108,81 GiB (48,57 GiB para los siete shards principales y de vision, 60,24 GiB para la tabla Engram). La validacion local se realizo con el Engram residente en RAM del sistema, por lo que se necesita una GPU de 96 GB junto con RAM del sistema suficiente para el Engram.
- GPU recomendadas: RTX PRO 6000 Blackwell Workstation Edition (96 GB) es la unica configuracion validada por el autor. No hay datos para A100, H100 u otras GPU.
- GPU de consumo: no cabe en GPU de consumo (24 GB o 32 GB), dado que solo el conjunto principal y de vision supera los 48 GiB y el Engram anade 60,24 GiB.
- Opciones de despliegue: ExLlamaV3 1.7.5 y TabbyAPI son los unicos entornos documentados; la libreria declarada en la ficha es exllamav3. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Memoria del sistema: se requiere el fichero Engram completo y RAM del sistema sustancial o una configuracion de Engram respaldada por SSD compatible.
- Latencia y throughput estimados: 28,7 tokens/s en generacion narrativa corta y 3.326 tokens/s de prefill en frío con un prompt de 34.554 tokens, con una cache Q8 de 122.880 tokens. Son mediciones de una sola ejecucion en un solo equipo.
- Es obligatorio mantener los ocho ficheros safetensors juntos; el modelo usa cero capas de draft y no se debe habilitar un modelo draft hasta validar una implementacion compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-EXL3-2.5bpw-Protected-K8 (este) | No disponible | 122.880 tokens (limite teorico) | Pruebas funcionales: 28,7 tok/s, prefill 3.326 tok/s en prompt de 34.554 tokens | Tencent Hy License v1.0 | HF, 0 descargas, 0 likes |
| nokeepai/Hy4.1-flash-Unbound-v1.0 (base sin cuantizar) | No disponible | No disponible | No disponible | Tencent Hy License v1.0 | HF |
| Quantizacion EXL3 K8 estandar de Hy4.1 | No disponible | No disponible | No disponible | Tencent Hy License v1.0 | HF, tabla Engram identica bit a bit a la de este checkpoint |
| tencent/Hy4.1-flash (original) | No disponible | No disponible | No disponible | Tencent Hy License v1.0 | HF |

No hay en la informacion proporcionada resultados de benchmarks ni especificaciones de parametros de los modelos comparables, por lo que la comparacion se limita a origen, licencia y formato de distribucion.

## Limitaciones y advertencias

- La cuantizacion no anade fine-tuning ni mejora de razonamiento o precision en benchmarks; la etiqueta 2,5 bpw se refiere a los expertos enrutados, no a un checkpoint uniforme de 2,5 bits.
- Tabla Engram obligatoria: sin el fichero Engram completo el modelo no funciona correctamente; requiere RAM del sistema sustancial o almacenamiento SSD compatible, lo que condiciona el coste y la latencia reales.
- El drafter DFly2.1 integrado no esta incluido y el modelo esta configurado con cero capas de draft; habilitar un drafter puede producir resultados incorrectos hasta que se valide una implementacion compatible.
- El contexto de 122.880 tokens es un limite teorico de la arquitectura; el autor advierte de que no se ha probado un contexto de 1M y las pruebas realizadas son de alcance reducido.
- Los resultados de rendimiento publicados son pruebas de humo en un unico equipo, prompt corto y configuracion concreta; no deben extrapolarse a otros entornos.
- Los ocho ficheros safetensors deben mantenerse juntos; no hay informacion sobre integridad de subidas parciales ni sobre versiones alternativas.
- Licencia Tencent Hy License v1.0 con terminos comerciales adicionales: es necesario revisar el fichero LICENSE y el NOTICE antes de cualquier uso comercial, y mantener la atribucion a Tencent, Nokeep Labs y FaustianDeal.
- No hay informacion disponible sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion; al tratarse de una cuantizacion agresiva a 2,5 bpw en expertos, es recomendable validar cualitativamente la salida antes de usarla en produccion.
- El modelo no esta evaluado para tool calling ni flujos de agentes; no se debe asumir soporte de function calling por parte del checkpoint cuantizado sin verificar el modelo base.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/FaustianDeal/Hy4.1-flash-Unbound-v1.0-EXL3-2.5bpw-Protected-K8
- Modelo base sin cuantizar: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: fichero LICENSE en el repositorio del checkpoint (Tencent Hy License v1.0)
- Atribuciones y cambios de conversion: fichero NOTICE en el repositorio del checkpoint
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
