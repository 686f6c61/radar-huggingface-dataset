# litert-community/NVIDIA-Nemotron-Nano-9B-v2

## Resumen

NVIDIA-Nemotron-Nano-9B-v2 (LiteRT-LM) es la conversion al formato `.litertlm` del modelo NVIDIA-Nemotron-Nano-9B-v2, realizada por la comunidad litert-community para el runtime LiteRT-LM de Google (orientado a inferencia en dispositivo, edge y escritorio). El modelo base es un LLM hibrido Mamba2-Transformer de 8.888.227.328 parametros entrenado desde cero por NVIDIA, disenado como modelo unificado para tareas de razonamiento y no razonamiento.

El repositorio distribuye tres ficheros: una version int8 (9,07 GB), una int4 con cuantizacion blockwise-32 (5,59 GB) y, desde el 25 de diciembre de 2026, un fichero GPU composite que reutiliza los pesos int4 con un grafo optimizado para GPU (5,54 GB). El modelo base tiene una ventana de contexto declarada de 128K tokens, aunque los ficheros LiteRT-LM aqui publicados estan limitados a 4096 tokens.

Su relevancia ahora reside en que permite ejecutar un modelo de 9B con modo de razonamiento conmutable (activable o desactivable mediante instrucciones en el prompt) en un Mac con GPU Apple Silicon a velocidades de decodificacion de decenas de tokens por segundo, sin depender de servidores externos, con licencia NVIDIA Open Model y soporte de seis idiomas (ingles, aleman, espanol, frances, italiano y japones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2-Transformer (Nemotron-H): 56 capas, 27 mixers Mamba2, 25 bloques MLP, 4 capas de atencion (profundidades 14, 21, 30 y 39) |
| Parametros totales | 8.888.227.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 4.096 tokens en los ficheros LiteRT-LM publicados |
| Tipos de cuantizacion | int8 dinamico en todas las capas lineales (9,07 GB); int4 blockwise-32 min-max con lm_head y embeddings en int8 (5,59 GB); fichero GPU int4 composite (5,54 GB) |
| Idiomas soportados | en, de, es, fr, it, ja |
| Licencia | nvidia-open-model-license |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en safetensors |

Dimensiones internas declaradas: hidden size 4480, 40 cabezas de atencion con 8 KV heads de 128, Mamba2 con 128 cabezas de 80, tamano de estado 128 y 8 grupos, vocabulario de 131.072 tokens con embeddings no atados (untied).

## Arquitectura y entrenamiento

La arquitectura es un hibrido Mamba2-Transformer con 56 capas: 27 bloques Mamba2, 25 bloques MLP y unicamente 4 capas de atencion distribuidas a profundidades 14, 21, 30 y 39. Solo esas 4 capas de atencion mantienen una cache KV creciente (presupuestada a 4096 tokens en estos ficheros); las 27 capas Mamba2 mantienen un estado convolucional y SSM de tamano constante, lo que reduce drasticamente el coste de memoria por token en contextos largos. El vocabulario es de 131.072 tokens con embeddings no atados.

Segun el paper asociado (arXiv 2508.14444), NVIDIA preentrena un modelo de 12B sobre 20 billones de tokens, lo alinea y despues lo comprime y destila hasta este modelo de 9B mediante la estrategia Minitron. El modelo base es de razonamiento: por defecto abre un bloque think antes de responder, y el razonamiento puede desactivarse con la marca `/no_think` en el mensaje de sistema o de usuario (activandose de nuevo con `/think`). Los ficheros de la conversion declaran el canal de pensamiento, de modo que el runtime devuelve la traza de razonamiento por separado del texto de respuesta. Receta de cuantizacion: int8 dinamico en capas lineales con embeddings int8 en el fichero int8 (conv Mamba y scan selectivo en flotante); int4 blockwise-32 min-max con escalas de bloque con suelo a 2^-14, lm_head y embeddings en int8 en el fichero int4; activaciones GPU declaradas en fp32 en ambos.

## Capacidades

- Generacion de texto en modo razonamiento y en modo directo (razonamiento conmutable con `/no_think` y `/think`).
- Razonamiento sobre problemas matematicos y de conocimiento cientifico (el modelo base declara AIME25 72.1 y MATH500 97.8 con razonamiento activado).
- Capacidad de instruccion (IFEval 90.3 segun NVIDIA) y de seguir formatos de salida.
- Generacion y diagnostico de codigo.
- Razonamiento de multiples pasos al estilo agentes mediante la traza de pensamiento separada del canal de respuesta.
- Multilingue en seis idiomas: ingles, aleman, espanol, frances, italiano y japones.
- Ejecucion en dispositivo (on-device/edge) mediante LiteRT-LM en CPU y GPU Apple Silicon.
- Separacion estructurada del canal de pensamiento por parte del runtime, con la traza accesible de forma independiente.
- Soporte de function calling: no disponible (no se documenta en la informacion proporcionada).

## Casos de uso

- Asistentes locales en escritorio Mac: ejecutando el fichero GPU int4 con LiteRT-LM 0.20.0 o superior, el modelo decodifica a velocidad interactiva en un M4 Max (hasta 1,19 veces mas rapido que el fichero int4 estandar con 0.21.0) y mantiene los datos en la maquina, sin enviar prompts a la nube.
- Razonamiento matematico local con modo de pensamiento activado: para tareas de simbolos, algebra o problemas de competicion donde se requiere traza de razonamiento, el canal `thought` separado permite registrar y auditar la cadena de razonamiento sin contaminar la respuesta final.
- Analisis de documentos largos hasta 4096 tokens en entornos sin GPU dedicada: gracias a las capas Mamba2 con estado constante, la memoria no crece con la longitud del contexto del mismo modo que en un transformer puro, lo que hace viable procesar prompts largos en CPU.
- Traduccion y asistencia multilingue en seis idiomas: util para herramientas internas que atienden a usuarios en ingles, aleman, espanol, frances, italiano y japones con un unico modelo quantizado.
- Prototipado de agentes con trazas de razonamiento separadas: el runtime expone la traza `thought` de forma aislada, lo que facilita registrar y depurar cada paso de un agente de multiples pasos.
- Evaluacion comparativa de cuantizacion: el repositorio publica resultados de GSM8K (93 en int8, 92 en int4 frente a 83 en bf16 y 84 en fp32 de la referencia en transformers) con los mismos prompts, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion en modelos hibridos.
- Inferencia en entornos aislados o sin conectividad: el formato `.litertlm` con tamaño de 5,54 a 9,07 GB se distribuye como fichero unico y no requiere servicios externos en tiempo de ejecucion.

## Benchmarks y rendimiento

Resultados de precisión publicados en el repositorio de la conversión (GSM8K, razonamiento desactivado, mismos prompts, GPU Mac):

| Fichero | Formato | GSM8K |
|---|---|---|
| `NVIDIA-Nemotron-Nano-9B-v2_int8.litertlm` | int8 | 93 |
| `NVIDIA-Nemotron-Nano-9B-v2_int4.litertlm` | int4 | 92 |
| Referencia en transformers bf16 | bf16 | 83 |
| Referencia en transformers fp32 | fp32 | 84 |

La diferencia se concentra en los 16 prompts con longitud superior a un chunk de Mamba2. Resultados declarados por NVIDIA para el modelo base (razonamiento activado): AIME25 72.1, MATH500 97.8, GPQA 64.0, IFEval 90.3.

Rendimiento medido en Mac Studio M4 Max:

| Metrica | Valor |
|---|---|
| Decodificacion fichero int4, GPU | 45,5 tok/s (15 de octubre de 2026) |
| Decodificacion fichero GPU composite con LiteRT-LM 0.21.0 | 1,19 veces la del fichero int4 |
| Decodificacion fichero int4 vs int8, CPU | 13,99 vs 12,39 tok/s |
| Lectura de prompt fichero int8 vs int4 | 2,2 veces mas rapida en int8 |
| Memoria sin cache de pesos: int4 vs int8 | 33,3 GB vs 56,9 GB |
| Tiempo prefill 1024 + decodificacion 256 (ctx 2048), GPU: int4 vs int8 | 7,77 s vs 8,37 s |
| Tiempo prefill 1024 + decodificacion 256 (ctx 2048), CPU int8 | 28,68 s |

En telefonos (Galaxy S26 y Pixel 8a) ninguna ejecucion completa termino: el int4 GPU se detuvo en el Pixel 8a al quedarse sin memoria y el int8 no se llego a ejecutar. No hay datos de benchmark en telefonos.

## Requisitos de hardware

- VRAM/RAM estimada: 33,3 GB con el fichero int4 y 56,9 GB con el int8 en el Mac Studio M4 Max sin cache de pesos; con cache de pesos los requisitos son mayores, pero no se especifica la cifra.
- GPU recomendadas: Apple Silicon (M4 Max probado) con LiteRT-LM 0.20.0 o superior para el fichero GPU composite; GTX/RTX, A100 o H100 no se mencionan en la informacion disponible.
- Cabe en GPU de consumo: si, en Mac Studio M4 Max con el fichero int4 (33,3 GB de memoria unificada); en GPUs discretas de consumo no hay datos disponibles.
- Opciones de despliegue: runtime LiteRT-LM (CLI y libreria) versiones 0.17.1, 0.18.0, 0.19.0, 0.20.0 y 0.21.0 segun el fichero; conversion mediante `hf-to-litertlm` y litert-torch. vLLM, llama.cpp, Ollama y TGI no se mencionan para este formato.
- Latencia y throughput: 45,5 tok/s de decodificacion en M4 Max con int4 en GPU; 13,99 tok/s en CPU con int4 y 12,39 tok/s en CPU con int8; prefill 1024 + 256 decodificados en 7,77 s (int4 GPU) y 28,68 s (int8 CPU) a contexto 2048. En telefonos, sin ejecuciones completas.
- Recomendacion de muestreo de NVIDIA: temperatura 0,6 y top-p 0,95 con razonamiento activado; decodificacion greedy con razonamiento desactivado.
- Nota de uso: el flag `--thinking false` de la CLI no actua sobre este fichero; hay que usar `/no_think` en el prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Nano-9B-v2 (base, nvidia/NVIDIA-Nemotron-Nano-9B-v2) | 8.888.227.328 | 128K | safetensors | nvidia-open-model-license | Referencia completa con thinking y 128K de contexto |
| NVIDIA-Nemotron-Nano-9B-v2 LiteRT-LM int8 (este repo) | 8.888.227.328 | 4096 | `.litertlm` | nvidia-open-model-license | 9,07 GB, mas rapido leyendo prompts, GSM8K 93 |
| NVIDIA-Nemotron-Nano-9B-v2 LiteRT-LM int4 / GPU composite (este repo) | 8.888.227.328 | 4096 | `.litertlm` | nvidia-open-model-license | 5,59 / 5,54 GB, menor memoria, GSM8K 92 |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria fatamilia en formato LiteRT-LM, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- La ventana de contexto en estos ficheros es de 4096 tokens, frente a los 128K del modelo base; cualquier caso de uso que requiera contexto largo no esta soportado en esta conversion.
- Ninguna ejecucion termino en telefono: ni el fichero int4 GPU en Pixel 8a (sin memoria) ni el int8. El despliegue movil no esta validado.
- El razonamiento desactivado con `/no_think` reduce la precision en prompts dificiles, segun NVIDIA.
- La diferencia entre GSM8K de los ficheros cuantizados (92-93) y la referencia en transformers (83-84) se concentra en los 16 prompts mas largos que un chunk de Mamba2; hay que validar el comportamiento en prompts largos antes de usarlo en produccion.
- El flag `--thinking false` de la CLI de LiteRT-LM no funciona con estos ficheros; hay que controlar el modo por prompt.
- Riesgo de alucinacion: no se documenta informacion especifica sobre tasas o mitigaciones en la informacion disponible.
- Sesgos conocidos: no disponible; la model card no los detalla.
- Restricciones de licencia: NVIDIA Open Model License (uso comercial permitido segun NVIDIA, que declara el modelo listo para uso comercial); es necesario revisar los terminos de la licencia para redistribucion o fines derivados.
- Idiomas: seis idiomas soportados (en, de, es, fr, it, ja); el rendimiento en idiomas no listados no esta garantizado.
- El repositorio ocupa 34,9 GB; conviene seleccionar exclusivamente el fichero correspondiente al hardware objetivo para evitar descargas y almacenamiento innecesarios.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/litert-community/NVIDIA-Nemotron-Nano-9B-v2
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2
- Paper: https://arxiv.org/abs/2508.14444
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
