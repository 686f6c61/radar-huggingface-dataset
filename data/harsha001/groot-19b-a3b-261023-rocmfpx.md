# Harsha001/Groot-19B-A3B-261023-ROCmFPX

## Resumen

Groot-19B-A3B-261023 es un modelo de razonamiento multimodal con arquitectura de mezcla de expertos (MoE) desarrollado por GrootTeam. Cuenta con 19.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, distribuidos en 128 expertos con 8 activos por token. Parte de Qwen3.6-35B-A3B, procesa imagenes, soporta tool calling y activa por defecto un modo de razonamiento interno antes de responder, con una ventana de contexto de 256K tokens.

Este repositorio concreto, publicado por el usuario Harsha001, no contiene el modelo original sino una cuantizacion en formatos ROCmFPX, un fork de llama.cpp orientado a GPUs AMD (Vulkan e HIP/ROCm) con tipos de peso de baja precision. Incluye cuatro variantes de cuantizacion (8 bits, 6 bits y dos de 4 bits) junto con dos codificadores de vision independientes en F16 y Q8_0.

La relevancia de esta ficha es doble: por un lado documenta el modelo base y sus capacidades; por otro advierte de que estas cuantizaciones requieren un fork especifico de llama.cpp, no han sido probadas en hardware AMD y presentan un rendimiento muy degradado en CPU para los formatos de 6 y 4 bits. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 128 expertos, 8 activos por token; derivada de Qwen3.6-35B-A3B |
| Parametros totales | 18.985.738.950 (aprox. 19B) |
| Parametros activos | Aprox. 3B por token |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Q8_0, Q6_0_ROCMFPX (etiquetado Q6_K), Q4_0_ROCMFP4_STRIX_O8, Q4_0_ROCMFP4_FAST; codificador de vision en F16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 128 expertos y 8 activos por token, lo que resulta en unos 3.000 millones de parametros activos sobre un total de 19.000 millones. Incorpora una capa de prediccion multi-token (MTP) que los archivos de este repositorio conservan, aunque el fork ROCmFPX la ignora y la omite al cargar. El pipeline es image-text-to-text, con un codificador de vision separado que se distribuye como archivo mmproj aparte.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base parte de Qwen3.6-35B-A3B, pero no se detallan los detalles del proceso de destilacion o ajuste realizado por GrootTeam.

En cuanto a la cuantizacion, todos los archivos ROCmFPX aplican escalas por tensor: cada matriz de pesos se multiplica por una potencia de dos antes de cuantizar y la inversa se almacena como `<name>.scale`, que el fork vuelve a multiplicar tras el producto matricial. Esto evita que los pesos pequenos queden atrapados en la escala de bloque minima del formato. El embedding de tokens usa un tipo estandar de llama.cpp (Q8_0 en los archivos de 8 bits y STRIX_O8, Q6_K en el de 6 bits) salvo en el archivo FAST, que lo mantiene en ROCmFP4 por velocidad.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable mediante `enable_thinking: false`.
- Comprension de imagenes: el modelo lee y describe imagenes a traves del codificador de vision incluido como archivo mmproj.
- Tool calling y function calling: soporte integrado para invocar herramientas externas.
- Razonamiento matematico: resuelve problemas aritmeticos de varios pasos, verificado en GSM8K.
- Capacidades de agente y razonamiento multi-paso.
- Contexto largo de hasta 256K tokens para documentos extensos o conversaciones prolongadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 256K tokens de contexto puede mantener conversaciones multi-turno muy largas y recuperar informacion de historiales completos sin truncar.
- Analisis de documentos con imagenes: al combinar vision y contexto largo, puede procesar facturas, articulos escaneados o capturas de pantalla y extraer informacion estructurada.
- Generacion de codigo en produccion: el soporte de tool calling permite integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas, invocando herramientas del entorno.
- Razonamiento matematico asistido: util para tutoria o verificacion de calculos, con un rendimiento medido de 98/100 en las primeras 100 preguntas de GSM8K en BF16.
- Agentes autonomos multi-paso: la combinacion de razonamiento interno, tool calling y contexto largo lo hace adecuado para tareas que requieren planificacion y ejecucion encadenada.
- Despliegue en GPUs AMD: las variantes ROCmFP4 estan pensadas para entornos con GPUs AMD (Vulkan o HIP/ROCm), incluyendo configuraciones tipo Strix Halo, donde el ahorro de memoria es critico.
- Procesamiento de imagenes en local: el codificador de vision en Q8_0 (0,6 GB) permite montar un pipeline multimodal completo en hardware de gama media.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la cuantizacion, no a benchmarks estandar del modelo base. Se midieron perplejidad y divergencia KL frente a BF16 sobre wikitext-2 (40 fragmentos de 512 tokens, en CPU), y una prueba de GSM8K con las primeras 100 preguntas en modo sin pensamiento.

| Archivo | Tamano | KL a BF16 | Mismo token top | PPL | GSM8K (de 100) |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | — | — | — | 11,60 | 98 |
| Q8_0_ROCMFPX | 19,6 GB | 0,0100 | 95,0% | 11,64 | 96 |
| Q6_K_ROCMFPX | 15,7 GB | 0,0127 | 94,4% | 11,64 | 36/37 (parcial) |
| Q4_0_ROCMFP4_STRIX_O8 | 10,4 GB | 0,0623 | 86,6% | 12,05 | 98 |
| Q4_0_ROCMFP4_FAST | 10,1 GB | 0,0663 | 86,1% | 12,10 | 99 |
| Q4_K_M estandar (GrootTeam) | 11,7 GB | 0,0319 | 90,8% | 11,76 | 97 |

En 200 preguntas de GSM8K, BF16 obtuvo 192 aciertos, el Q4_K_M estandar 191 y el archivo de 8 bits 190. El archivo de 6 bits es mas cercano a BF16 que un Q6_K estandar del mismo tamano, mientras que en 4 bits el Q4_K_M estandar supera en fidelidad a los archivos ROCmFP4, que priorizan velocidad y tamano.

Velocidad medida en CPU ARM (DGX Spark, 20 nucleos, llama-bench con prompt de 512 tokens y 128 generados):

| Archivo | Prompt (tok/s) | Generacion (tok/s) |
|---|---:|---:|
| Q4_K_M estandar | 108,9 | 24,7 |
| Q8_0_ROCMFPX | 99,1 | 19,3 |
| Q6_K_ROCMFPX | 2,9 | 0,8 |
| Q4_0_ROCMFP4_STRIX_O8 | 22,9 | 2,3 |
| Q4_0_ROCMFP4_FAST | 22,3 | 2,2 |

No hay cifras de velocidad en GPU AMD: el autor indica explicitamente que no se han probado en hardware AMD.

## Requisitos de hardware

- VRAM estimada: 19,6 GB para el archivo de 8 bits, 15,7 GB para el de 6 bits, 10,4 GB para STRIX_O8 y 10,1 GB para FAST, mas 0,6-0,9 GB del codificador de vision.
- GPU recomendadas: el autor no proporciona recomendaciones especificas; los formatos estan disenados para GPUs AMD con soporte Vulkan o HIP/ROCm.
- Cabe en GPU de consumo: los archivos de 4 bits (10,1-10,4 GB) y el de 6 bits (15,7 GB) caben en GPUs con 12-16 GB de VRAM; el de 8 bits requiere al menos 20 GB.
- Opciones de despliegue: exclusivamente el fork HarshaVardhan3002/ROCmFPX de llama.cpp, compilado a partir del 29 de octubre de 2026 (commit `642acd395`) o posterior. llama.cpp estandar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: solo medidos en CPU ARM; el archivo de 6 bits es extremadamente lento en CPU (0,8 tok/s de generacion) y los de 4 bits rondan los 2,2-2,3 tok/s. No hay datos en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---:|---|---|---|
| Groot-19B-A3B-261023 (BF16) | 19B | 3B | 256K | Apache 2.0 | safetensors | Modelo base de referencia |
| Groot-19B-A3B-261023-GGUF (GrootTeam) | 19B | 3B | 256K | Apache 2.0 | GGUF Q4_K_M estandar | Mayor fidelidad a BF16 en 4 bits, compatible con llama.cpp estandar |
| Este repositorio (ROCmFPX) | 19B | 3B | 256K | Apache 2.0 | GGUF ROCmFPX | Optimizado para GPUs AMD, requiere fork, no probado en AMD |
| Qwen3.6-35B-A3B | 35B | 3B | No disponible | No disponible | No disponible | Modelo de partida del que deriva Groot |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval) para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos requieren un fork especifico de llama.cpp; no cargan en llama.cpp estandar, LM Studio, Ollama ni otras builds de ROCmFPX.
- El autor declara explicitamente que los archivos no han sido probados en hardware AMD, por lo que el rendimiento real en GPU es desconocido.
- Los formatos de 6 y 4 bits son extremadamente lentos en CPU (0,8-2,3 tok/s de generacion); en CPU conviene usar el archivo de 8 bits o un GGUF estandar.
- En 4 bits, el Q4_K_M estandar de GrootTeam es mas fiel a BF16 que los archivos ROCmFP4, que sacrifican calidad por tamano y velocidad.
- La capa MTP se conserva pero no se utiliza: el fork la omite al cargar, por lo que no se aprovecha la decodificacion especulativa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el modelo base parte de Qwen3.6, pero no se detalla la cobertura linguistica.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y no es un lanzamiento oficial de GrootTeam.
- El repo ocupa 57,5 GB en total, lo que requiere espacio de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Groot-19B-A3B-261023-ROCmFPX
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- GGUF oficial de GrootTeam: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023-GGUF
- Fork ROCmFPX (GitHub): https://github.com/charlie12345/ROCmFPX
- Fork ROCmFPX requerido (HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
