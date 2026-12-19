# Harsha001/Groot-19B-A3B-261023-ROCmFPX

## Resumen

Groot-19B-A3B-261023-ROCmFPX es una cuantizacion en formato GGUF del modelo GrootTeam/Groot-19B-A3B-261023, un modelo de mezcla de expertos (MoE) de 19.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con 128 expertos y 8 activos por token. El modelo base parte de Qwen3.6-35B-A3B, incorpora vision (pipeline image-text-to-text), soporte de herramientas y razonamiento con modo de pensamiento activado por defecto, y una ventana de contexto de 256K.

El repositorio, publicado por el usuario Harsha001, ofrece pesos cuantizados en los formatos ROCmFPX y ROCmFP4, disenados para GPUs AMD (Vulkan y HIP/ROCm) mediante un fork de llama.cpp. Incluye cuatro variantes de pesos de texto (8, 6 y 4 bits) mas dos codificadores de vision en F16 y Q8_0. La relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 19B con contexto de 256K en hardware AMD de gama alta, incluyendo plataformas como Strix Halo, con tamanos de archivo que van de 10,1 GB a 19,6 GB.

Es importante senalar que esta no es una publicacion oficial de GrootTeam: es una cuantizacion de terceros, con licencia Apache 2.0 heredada del modelo base, y que segun la propia model card los archivos no han sido probados aun en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 128 expertos, 8 activos por token; base Qwen3.6-35B-A3B |
| Parametros totales | 18.985.738.950 (~19B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | ROCmFPX: Q8_0, Q6_0 (etiquetado Q6_K); ROCmFP4: Q4_0 con receta Strix Halo (embeddings a 8 bits) y Q4_0 FAST; codificador de vision en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf), con escalas por tensor (`<name>.scale`) |
| Tamano del repositorio | 57,5 GB |
| Pipeline | image-text-to-text (multimodal) |
| Descargas / likes | 5.109 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos y 8 expertos activos por token, derivado de Qwen3.6-35B-A3B. El modelo completo tiene unos 19B de parametros con aproximadamente 3B activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. Incluye un codificador de vision que permite entrada de imagenes y texto (image-text-to-text), y un modo de razonamiento activado por defecto con etiquetas think.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion ROCmFPX introduce una innovacion tecnica concreta: escalas por tensor, de modo que cada matriz de pesos se multiplica por una potencia de dos antes de cuantizar y la inversa se almacena como `<name>.scale`, que el fork multiplica de vuelta tras el producto de matrices. Esto evita que los pesos pequenos queden atrapados en la escala de bloque minima de ROCmFPX. Los archivos incluyen tambien un imatrix para la cuantizacion y una capa MTP (multi-token prediction) omitida en la carga.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable mediante `enable_thinking: false`.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante codificador de vision separado (mmproj en F16 o Q8_0).
- Soporte de tool calling y function calling, segun la model card.
- Capacidades de agentes y razonamiento multi-paso, coherentes con el soporte de herramientas y el modo de pensamiento.
- Contexto largo de hasta 256K tokens.
- Capacidades matematicas verificadas en GSM8K (ver seccion de benchmarks).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 256K tokens de contexto, lo que permite mantener historiales largos y documentacion de referencia en la misma ventana sin truncar.
- Analisis de documentos con imagenes: gracias al codificador de vision y al pipeline image-text-to-text, puede procesar capturas, paginas escaneadas o fotografias junto con texto (la model card verifica la descripcion correcta de una portada de periodico).
- Asistentes de programacion con herramientas: el soporte de tool calling permite integrarlo en flujos donde el modelo invoca funciones externas, ejecuta busquedas o consulta APIs dentro de un bucle de agente.
- Razonamiento matematico asistido: con GSM8K en torno al 96-99% de acierto en las variantes cuantizadas, es adecuado para tutoria o resolucion de problemas paso a paso con modo de pensamiento.
- Despliegue en estaciones de trabajo AMD: las variantes ROCmFP4 (10,1-10,4 GB) y ROCmFPX Q6 (15,7 GB) estan pensadas para GPUs AMD y plataformas Strix Halo, permitiendo inferencia local de un MoE multimodal de 19B en equipos con memoria limitada.
- Procesamiento de contexto largo en pipelines de analisis: la ventana de 256K permite resumir o extraer informacion de documentos extensos en una sola pasada, util en tareas de compliance o revision de contratos.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas de KL, coincidencia de token top y perplejidad frente a BF16, lo que lo convierte en una referencia practica para investigar el impacto de la cuantizacion de baja precision en modelos MoE.

## Benchmarks y rendimiento

Metricas de cuantizacion frente a BF16 (perplejidad con `llama-perplexity --kl-divergence`, 40 fragmentos de 512 tokens de wikitext-2, en CPU):

| Archivo | Tamano | KL a BF16 | Mismo token top | PPL |
|---|---:|---:|---:|---:|
| BF16 (referencia) | no disponible | 0 | 100% | 11,60 |
| `Q8_0_ROCMFPX.gguf` | 19,6 GB | 0,0100 | 95,0% | 11,64 |
| `Q6_K_ROCMFPX.gguf` | 15,7 GB | 0,0127 | 94,4% | 11,64 |
| `Q4_0_ROCMFP4_STRIX_O8.gguf` | 10,4 GB | 0,0623 | 86,6% | 12,05 |
| `Q4_0_ROCMFP4_FAST.gguf` | 10,1 GB | 0,0663 | 86,1% | 12,10 |
| Stock Q8_0 (llama.cpp) | 20,2 GB | 0,0075 | 96,1% | 11,60 |
| Stock Q6_K (llama.cpp) | 15,6 GB | 0,0141 | 94,0% | 11,63 |
| Stock Q4_K_M (llama.cpp) | 11,7 GB | 0,0319 | 90,8% | 11,76 |

Prueba de matematicas GSM8K (primeras 100 preguntas, sin modo de pensamiento, decodificacion greedy, maximo 1024 tokens):

| Archivo | Aciertos (de 100) |
|---|---:|
| BF16 | 98 |
| Stock Q4_K_M | 97 |
| `Q8_0_ROCMFPX` | 96 |
| `Q4_0_ROCMFP4_STRIX_O8` | 98 |
| `Q4_0_ROCMFP4_FAST` | 99 |

En 200 preguntas, BF16 obtuvo 192, stock Q4_K_M 191 y el archivo de 8 bits 190. El archivo de 6 bits acerto 36 de sus primeras 37 preguntas antes de detener la ejecucion por lentitud en la CPU de la maquina de pruebas.

Velocidad medida en CPU ARM (DGX Spark, 20 nucleos), `llama-bench` con prompt de 512 tokens y 128 tokens generados:

| Archivo | Prompt (tok/s) | Generacion (tok/s) |
|---|---:|---:|
| Stock Q4_K_M | 108,9 | 24,7 |
| `Q8_0_ROCMFPX` | 99,1 | 19,3 |
| `Q6_K_ROCMFPX` | 2,9 | 0,8 |
| `Q4_0_ROCMFP4_STRIX_O8` | 22,9 | 2,3 |
| `Q4_0_ROCMFP4_FAST` | 22,3 | 2,2 |

No se han publicado resultados de benchmarks en AMD GPU en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,1 GB (ROCmFP4 FAST) y 19,6 GB (ROCmFPX Q8_0) para los pesos de texto, mas 0,6-0,9 GB del codificador de vision, mas memoria para la cache KV con contexto de hasta 256K.
- GPU recomendadas: no disponible de forma especifica; los formatos ROCmFPX/ROCmFP4 estan orientados a GPUs AMD (Vulkan y HIP/ROCm) y a plataformas Strix Halo.
- Cabe en GPU consumer: si, las variantes ROCmFP4 (10,1-10,4 GB) y ROCmFPX Q6 (15,7 GB) caben en GPUs con 16 GB o mas de VRAM; la variante de 8 bits requiere unos 20 GB.
- Opciones de despliegue: requiere el fork HV3002/ROCmFPX de llama.cpp (compilacion del 29 de octubre de 2026 o posterior, commit `642acd395`). Stock llama.cpp, LM Studio, Ollama y otras compilaciones de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: solo disponibles en CPU ARM (ver tabla anterior); en CPU se recomienda usar el archivo de 8 bits o un archivo stock, ya que los tipos ROCmFPX de 6 y 4 bits son lentos en CPU.
- Advertencia: los archivos no han sido probados aun en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023-ROCmFPX (este) | 19B totales, ~3B activos | 256K | Apache 2.0 | GGUF ROCmFPX/ROCmFP4 | Cuantizacion de terceros para AMD, no probada en AMD |
| Groot-19B-A3B-261023-GGUF (oficial) | 19B totales, ~3B activos | 256K | Apache 2.0 | GGUF stock (Q4_K_M) | Publicacion oficial de GrootTeam; mayor fidelidad a BF16 a 4 bits |
| GrootTeam/Groot-19B-A3B-261023 (BF16) | 19B totales, ~3B activos | 256K | Apache 2.0 | safetensors/BF16 | Referencia de calidad; mayor requisito de memoria |
| Qwen3.6-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Modelo de partida del que deriva Groot |

## Limitaciones y advertencias

- Los archivos no han sido probados en hardware AMD; las metricas de velocidad publicadas son de CPU ARM y no son representativas del rendimiento en GPU AMD.
- Requieren una compilacion especifica del fork HV3002/ROCmFPX (commit `642acd395` o posterior); stock llama.cpp, LM Studio y Ollama pueden no cargarlos.
- En CPU, los tipos ROCmFPX de 6 y 4 bits tienen un rendimiento muy bajo (0,8-2,3 tok/s de generacion); usar el archivo de 8 bits o stock en CPU.
- A 4 bits, las variantes ROCmFP4 tienen mayor deriva respecto a BF16 (KL 0,0623-0,0663, 86,1-86,6% de coincidencia de token top) que un stock Q4_K_M (KL 0,0319, 90,8%), a cambio de 1,3-1,6 GB menos; priorizar calidad sobre velocidad implica elegir stock Q4_K_M.
- No es una publicacion oficial de GrootTeam; el credito del modelo corresponde a GrootTeam.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia, pero conviene verificar la licencia del modelo base y de los componentes derivados.
- La capa MTP se omite en la carga de estos archivos, por lo que no se aprovecha la prediccion multi-token del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Groot-19B-A3B-261023-ROCmFPX
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- GGUF oficial de GrootTeam: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023-GGUF
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- Proyecto ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Otro modelo del autor para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
