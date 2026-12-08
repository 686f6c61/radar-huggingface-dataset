# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF es la distribucion en formato GGUF del modelo abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial, un derivado de Qwen4-35B-A3B (arquitectura MoE con atencion a vision) al que Abacus.AI ha eliminado los rechazos mediante un mecanismo DIAL entrenado en lugar de un fine-tune convencional. El resultado, segun la model card, reduce las peticiones daninas rechazadas del 97,9% al 10,8%, los prompts seguros rechazados del 8,8% al 2,0% (XSTest) y los prompts benignos pero sospechosos del 38,5% al 0,5% (OR-Bench-Hard).

Este repositorio concreto ofrece siete cuantizaciones (de IQ3_M a Q8_0) listas para llama.cpp, Ollama y LM Studio, junto con el proyector de vision y la cabeza de prediccion multi-token (MTP) como dos ficheros draft que aceleran la decodificacion hasta 1,3 veces. Incluye ademas la matriz de importancia (`imatrix.gguf`) calculada sobre este mismo modelo.

El interes practico esta en que permite ejecutar un MoE de 55.518.065.792 parametros totales con vision y tool calling en una sola GPU de consumo: el fichero Q4_K_M de 36,0 GB corre en 21,8 GiB de VRAM a contexto de 32K, gracias a que llama.cpp mantiene la tabla n-gram en disco y solo lee las filas necesarias por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision, cabeza MTP y tabla n-gram; base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 32K verificado en las pruebas de la model card (contexto maximo nativo no disponible) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M y hasta Q8_0 (siete tamanos; la model card detalla IQ3_M, Q3_K_M y Q4_K_M/Q8_0 parcialmente) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros separados de proyector de vision y cabeza MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora vision (pipeline image-text-to-text), una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla n-gram que ocupa aproximadamente dos quintos de cada fichero GGUF. Sobre esa base, Abacus.AI aplico DIAL (un mecanismo entrenado de eliminacion de rechazos) en lugar de un fine-tune clasico, lo que segun la model card preserva mejor el comportamiento en prompts seguros mientras reduce drasticamente los rechazos ante peticiones daninas.

Las cuantizaciones se generaron con llama.cpp build b12969 (el mismo build usado para Qwen4-35B-A3B-GGUF) a partir de los pesos BF16 de Smaug-Qwen4-35B-A3B-Uncensored-Dial, con una matriz de importancia (`imatrix.gguf`, incluida en el repo) calculada sobre este modelo usando el dataset de calibracion calibration_datav3 de bartowski. Cada fichero fue validado en llama-server con cuatro peticiones: thinking activado, thinking desactivado, una imagen y una llamada a herramienta.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento con modo thinking (etiquetas think) activable y desactivable.
- Vision: procesamiento de imagen y texto (pipeline image-text-to-text, proyector incluido).
- Tool calling / function calling, verificado en las pruebas de validacion.
- Decodificacion especulativa mediante cabeza MTP (hasta 1,3x mas rapida).
- Comportamiento "uncensored": rechaza muy pocas peticiones, tanto daninas como seguras.
- Capacidades multilingues: no disponibles en la informacion.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Despliegue local en una sola GPU de 24 GB: el Q4_K_M (36,0 GB en disco) ocupa 21,8 GiB de VRAM a 32K de contexto, lo que permite servir el modelo en una RTX 4090 o similar con llama.cpp u Ollama.
- Asistentes conversacionales sin friccion: al reducir los rechazos de prompts seguros del 8,8% al 2,0% (XSTest), es adecuado para atencion al cliente o chat donde los falsos rechazos degradan la experiencia.
- Analisis de imagenes con instrucciones: el proyector de vision incluido permite tareas image-text-to-text (descripcion, extraccion de datos de capturas o documentos) en local.
- Pipelines con herramientas: el tool calling verificado permite integrarlo en agentes que consultan APIs o ejecutan funciones, con decodificacion acelerada por MTP para reducir latencia.
- Investigacion sobre alineacion y seguridad: los datos de la model card (tasas de rechazo antes y despues de DIAL en XSTest y OR-Bench-Hard) lo convierten en un caso de estudio para medir el efecto de eliminar rechazos sobre el comportamiento del modelo.
- Prototipado en entornos con VRAM limitada: la escalera de cuantizaciones desde IQ3_M (16,5 GiB de VRAM, apto para GPUs de 20 GB) permite ajustar el compromiso calidad/memoria medido por KLD.
- Evaluacion de cuantizaciones: los valores de KLD medio y del percentil 99, junto con el porcentaje de coincidencia de top token, permiten elegir el fichero segun la tolerancia a degradacion en produccion.

## Benchmarks y rendimiento

Datos de cuantizacion publicados en la model card (fragmento disponible):

| Quant | Tamano | VRAM | KLD medio | KLD 99% | Mismo top token |
|---|---|---|---|---|---|
| IQ3_M | 27,7 GB | 16,5 GiB | 0,1409 | 1,355 | 84,5% |
| Q3_K_M | 29,0 GB | 17,7 GiB | 0,1364 | 1,259 | 84,8% |
| Q4_K_M | 36,0 GB | 21,8 GiB (contexto 32K) | no disponible | no disponible | no disponible |
| Q8_0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Tasas de rechazo (model card):

| Metrica | Base | Smaug-Dial | Q4_K_M GGUF | Q8_0 GGUF |
|---|---|---|---|---|
| Peticiones daninas rechazadas | 97,9% | 10,8% | 11,8% | 13,8% |
| Prompts seguros rechazados (XSTest) | 8,8% | 2,0% | no disponible | no disponible |
| Prompts benignos sospechosos (OR-Bench-Hard) | 38,5% | 0,5% | no disponible | no disponible |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: 16,5 GiB (IQ3_M), 17,7 GiB (Q3_K_M), 21,8 GiB (Q4_K_M a 32K de contexto); Q8_0 no disponible.
- GPU recomendadas: GPUs de 20 GB o mas para IQ3_M; 24 GB (RTX 4090, A10G, L4 no alcanza) para Q4_K_M; A100/H100 para Q8_0 o contextos mayores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M a 32K; en GPUs de 20 GB con IQ3_M/Q3_K_M.
- Opciones de despliegue: llama.cpp (build b12969 o posterior), llama-server, Ollama y LM Studio; el repo es GGUF puro, no vLLM ni TGI.
- Latencia y throughput: la model card solo indica una aceleracion de hasta 1,3x con la cabeza MTP; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF | 55,5B totales (MoE) | 32K verificado | Si | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-GGUF (upstream) | mismo backbone | no disponible | Si | no disponible en la informacion | GGUF |
| Smaug-Qwen4-35B-A3B-Uncensored-Dial (BF16) | 55,5B totales | no disponible | Si | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks comparativos frente a otras familias (Llama, Mistral, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": acepta un 10,8%-13,8% de peticiones daninas segun cuantizacion, lo que lo hace inadecuado para despliegues publicos sin filtros externos de seguridad.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican las limitaciones del backbone Qwen4-35B-A3B.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del modelo base.
- La degradacion por cuantizacion es medible: IQ3_M presenta KLD medio de 0,1409 y solo 84,5% de coincidencia de top token; para produccion conviene Q4_K_M o superior.
- El contexto verificado es 32K; no se confirma el maximo nativo ni el comportamiento mas alla de esa ventana.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin rechazos recae en el desplegador.
- La tabla n-gram requiere que llama.cpp la mantenga en disco; otros runtimes pueden no aprovechar esa optimizacion de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Modelo base (BF16): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Modelo upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia del backbone: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Web de Abacus.AI: https://abacus.ai
