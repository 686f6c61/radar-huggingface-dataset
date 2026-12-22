# jjwsl/lfm3-omni-2b-llamafile

## Resumen
LFM3-Omni-2B es un modelo multimodal "any-to-any" desarrollado por Liquid AI, disenado para procesar y generar texto a partir de entradas que combinan imagen, audio y lenguaje natural. Con 2.000 millones de parametros, se posiciona como una alternativa compacta para tareas de vision-lenguaje y transcripcion de voz en entornos con recursos limitados.

Este repositorio concreto, publicado por el usuario jjwsl, no es el modelo original sino un empaquetado no oficial en formato llamafile (Q8_0) que integra el modelo, los proyectores de vision y audio, y las librerias GPU para x86-64 en un unico ejecutable portable para Windows y Linux. Esto simplifica enormemente el despliegue local sin necesidad de instalar frameworks como PyTorch o transformers.

Su relevancia actual radica en que demuestra que es posible ejecutar modelos multimodales de 2B en hardware de consumo mediante un unico binario, aunque con limitaciones importantes: el rendimiento en tareas de razonamiento, matematicas y function calling es notablemente inferior al de la variante text-only LFM3-1.7B del mismo fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal any-to-any de Liquid AI; detalles de arquitectura interna no especificados en la informacion proporcionada) |
| Parametros totales | 2B (segun el nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens por defecto en el bundle llamafile; el modelo de referencia reporta evaluacion RULER a 32K |
| Tipos de cuantizacion | Q8_0 (unica incluida en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-1.0 (other) |
| Formato de pesos | llamafile (binario ejecutable que embebe pesos GGUF Q8_0, proyectores de vision/audio y librerias GPU) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B (tipo de transformer, mecanismo de atencion, composicion del dataset de entrenamiento o si se aplico RLHF/DPO). Lo que si se sabe es que es un modelo multimodal any-to-any que acepta entradas de texto, imagen y audio, y produce salida de texto. El empaquetado llamafile incluye el modelo principal, los proyectores de vision y audio, y backends GPU embebidos (CUDA y Vulkan para x86-64).

El bundle utiliza Mozilla llamafile 0.10.7 y los GGUF oficiales de Liquid AI. La cuantizacion es Q8_0, lo que implica una perdida minima de precision respecto a los pesos originales pero un tamano de fichero de aproximadamente 2,7 GB. El contexto por defecto es de 8.192 tokens, con temperatura 0 y modo de razonamiento desactivado por defecto.

## Capacidades
- Generacion de texto a partir de entradas de texto, imagen y audio (pipeline any-to-any).
- Descripcion y analisis de imagenes (probado con PNG).
- Transcripcion de voz (ASR) a partir de ficheros WAV (probado con exito en ingles).
- Conversacion multi-turno con recuperacion de contexto (verificado en pruebas del autor con "multi-turn ticket recall").
- Aritmetica basica y resolución de problemas simples (verificado: 27 + 18 = 45).
- Soporte de API local compatible con OpenAI chat completions mediante el servidor integrado de llamafile.
- Capacidad de function calling: limitada segun los benchmarks del modelo de referencia (BFCL v4 de 40,2, muy por debajo de LFM3-1.7B).
- Capacidad de video: reportada como fallida en la CLI de Windows en las pruebas del autor.
- Salida de voz: experimental e inestable segun el autor del empaquetado.
- Multilingue: no se dispone de datos sobre idiomas soportados.

## Casos de uso
- **Transcripcion de audio local (ASR)**: el modelo acepta ficheros WAV y puede transcribir voz en ingles mediante el flag `--audio`. Es adecuado para entornos sin conexion donde no se quiere enviar audio a servicios en la nube, aunque la fiabilidad depende del idioma y la calidad del audio.
- **Descripcion de imagenes en local**: con el flag `--image` se pueden procesar capturas de pantalla o fotografias para generar descripciones textuales. Util para accesibilidad, catalogacion automatica o extraccion de informacion de imagenes en un portatil con GPU integrada.
- **Asistente multimodal en escritorio**: el servidor local compatible con OpenAI permite integrar el modelo en aplicaciones de escritorio que necesiten procesar imagen o audio junto con texto, sin depender de APIs externas.
- **Prototipado rapido de pipelines any-to-any**: el formato llamafile elimina la necesidad de configurar entornos Python, lo que lo hace util para validar ideas de producto que combinen vision y voz antes de invertir en infraestructura.
- **Procesamiento de documentos con imagenes embebidas**: para tareas de extraccion de texto de capturas o diagramas sencillos en flujos internos donde la precision no sea critica.
- **Despliegue en equipos con GPU AMD o Intel via Vulkan**: el bundle incluye backend Vulkan, lo que permite ejecutar el modelo en GPUs no NVIDIA (probado en AMD Radeon 8060S con 25/25 capas offloaded).
- **Evaluacion comparativa de modelos multimodales pequenos**: como referencia para comparar el rendimiento de modelos any-to-any de 2B frente a alternativas text-only en tareas concretas.

## Benchmarks y rendimiento
Los datos disponibles provienen de la Tabla 50 del informe tecnico de LFM3 (Liquid AI) y describen los modelos de referencia, no el bundle Q8_0. El autor del empaquetado no ha reejecutado estos benchmarks.

| Benchmark | Que mide | LFM3-1.7B | LFM3-Omni-2B |
|---|---|---:|---:|
| IFEval | Seguimiento de instrucciones | 96,7 | 82,1 |
| GSM8K | Problemas matematicos | 93,9 | 78,5 |
| MMLU-Pro | Conocimiento y razonamiento | 67,3 | 41,9 |
| BFCL v4 | Function calling | 71,4 | 40,2 |
| RULER | Tareas de contexto largo | 65,6 a 128K | 75,1 a 32K |

Nota: las ejecuciones de RULER usaron longitudes de contexto distintas (128K frente a 32K), por lo que los resultados no son directamente comparables. Ambos bundles llamafile usan por defecto 8.192 tokens de contexto.

## Requisitos de hardware
- **VRAM estimada**: el bundle Q8_0 pesa aproximadamente 2,7 GB en disco. Con offload completo (`-ngl 999`) se requiere VRAM suficiente para alojar los pesos cuantizados y la cache KV; con contexto de 8K, el consumo deberia situarse en el rango de 3-4 GB, aunque el autor no proporciona cifras exactas.
- **GPU recomendadas**: el bundle incluye backends CUDA y Vulkan para x86-64. Probado en AMD Radeon 8060S (GPU integrada) con Vulkan y 25/25 capas offloaded. Compatible con NVIDIA via CUDA y con GPUs AMD/Intel via Vulkan.
- **Cabe en GPU de consumo**: si, con cuantizacion Q8_0 y contexto moderado (8K) deberia caber en GPUs de 6-8 GB de VRAM. No se han publicado mediciones especificas para RTX 4090, A100 o H100.
- **Opciones de despliegue**: el propio binario llamafile actua como runtime. Incluye modo CLI (`--cli`) y modo servidor (`--server`) con API compatible con OpenAI chat completions. No se menciona soporte para vLLM, TGI, Ollama o llama.cpp como alternativas en este repositorio.
- **Latencia y throughput**: no disponible. El autor no publica mediciones de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B (este bundle) | 2B | 8K por defecto (32K evaluado) | Texto, imagen, audio | lfm-open-license-1.0 | Llamafile Q8_0, no oficial |
| LFM3-1.7B (Liquid AI) | 1,7B | 128K (RULER) | Solo texto | lfm-open-license-1.0 | GGUF oficial y llamafile |
| LFM3-Omni-2B (oficial Liquid AI) | 2B | 32K evaluado | Texto, imagen, audio | lfm-open-license-1.0 | GGUF oficial |

Comparativa cualitativa: LFM3-1.7B supera a LFM3-Omni-2B en las cuatro primeras metricas (IFEval, GSM8K, MMLU-Pro, BFCL v4) y esta pensado para tareas text-only como seguimiento de instrucciones, problemas matematicos y tool calling. LFM3-Omni-2B es preferible cuando la entrada incluye imagenes o voz. El bundle de jjwsl anade la ventaja de ser un unico ejecutable portable, a cambio de ser no oficial y estar limitado a Q8_0.

## Limitaciones y advertencias
- **Empaquetado no oficial**: el autor declara explicitamente que el paquete es independiente de Liquid AI y Mozilla. No hay garantia de soporte ni de actualizaciones.
- **Rendimiento inferior en tareas text-only**: en MMLU-Pro (41,9 frente a 67,3) y BFCL v4 (40,2 frente a 71,4) el modelo Omni-2B queda muy por detras de LFM3-1.7B, lo que lo hace poco adecuado para razonamiento complejo, matematicas o function calling.
- **Salida de voz experimental**: el autor reporta que la salida de audio es inestable y poco fiable en sus pruebas.
- **Video no funcional**: el procesamiento de video fallo en la CLI de Windows segun las pruebas del autor.
- **Contexto limitado por defecto**: el bundle usa 8.192 tokens por defecto, muy por debajo de los 32K evaluados en el modelo de referencia.
- **Licencia restrictiva**: lfm-open-license-1.0 no es una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- **Riesgo de alucinacion**: no se han publicado evaluaciones especificas de fidelidad o tasas de alucinacion para este modelo.
- **Sesgos**: no disponible informacion sobre sesgos conocidos.
- **Idiomas**: no se especifica que idiomas soporta; las pruebas del autor se hicieron en ingles.
- **Sandboxing desactivado en modo GPU**: el propio autor advierte que el runtime reporta sandboxing desactivado en modo GPU, lo que tiene implicaciones de seguridad si se expone el servidor fuera de loopback.
- **Verificacion de integridad**: el autor proporciona un hash SHA-256 para el bundle; conviene verificarlo antes de ejecutarlo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jjwsl/lfm3-omni-2b-llamafile
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- GGUF oficiales de Liquid AI: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF/tree/d508b88f08a5b4286f2d2805a6a8d69a0ff44c72
- Licencia: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF/blob/d508b88f08a5b4286f2d2805a6a8d69a0ff44c72/LICENSE
- Informe tecnico LFM3 (arXiv): https://arxiv.org/html/2612.00514v1
- Release de Mozilla llamafile 0.10.7: https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7
- Librerias llamafile 0.10 de Mozilla: https://huggingface.co/mozilla-ai/llamafile_0.10/tree/63665790973b3c12a799a450b1b9570be72f1eba
