# Eureka-COM/GlimmerMosaic-GGUF

## Resumen

GlimmerMosaic-GGUF es la conversion a formato GGUF, publicada por Eureka-COM, del modelo base Muse-Glimmer-1.5-30B de Meta, orientada a su uso en llama.cpp. Se distribuye en cinco variantes cuantizadas (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) junto con una conversion BF16 de referencia en 15 partes. El paquete no incluye reentrenamiento ni ajuste alguno: solo cambia la precision numerica de los pesos originales.

El modelo resuelve la inferencia local de un modelo de 27.854.794.240 parametros en GPUs de consumo o en nodos de un solo acelerador, ya que la variante Q4_K_M ocupa 16,94 GB en disco y consume 15,80 GiB de VRAM de pico con un prompt corto en una NVIDIA A100 80GB PCIe. Ademas, el autor publica un parche de llama.cpp b13731 que anade un "modo documento" a llama-cli y llama-server, con seleccion de pasajes y almacenamiento de estado en disco, pensado para consultas sobre documentos largos.

La relevancia actual radica en el soporte de contexto extenso con memoria reducida: el parche permite retener estado documental de 150,4 MB frente a los 462,1-519,2 MB de la atencion estandar en las pruebas publicadas, con una cache KV calculada de 13,10 GiB para 1.048.576 tokens. Las imagenes y el video no estan soportados en esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en las mediciones publicadas; la cache KV se calcula hasta 1.048.576 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimensiones de los estados ocultos. Si se conocen el total de parametros (27.854.794.240) y la existencia de un mecanismo de cache compacta con ventana deslizante, implicito en los calculos de KV cache del parche para llama.cpp b13731.

Eureka-COM convirtio la publicacion BF16 original de Meta a un GGUF BF16 solo de texto y genero las cinco versiones cuantizadas directamente desde esa conversion. No se realizo entrenamiento adicional. Tampoco hay datos disponibles sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF o DPO ni innovaciones tecnicas del modelo base. El unico componente tecnico propio del paquete es el parche de llama.cpp, que implementa seleccion de pasajes y persistencia del estado del documento.

## Capacidades

- Generacion de texto conversacional, con funcionamiento estandar en llama.cpp mediante llama-cli y llama-server.
- Modo documento opcional mediante el parche b13731: carga un fichero UTF-8 (`notes.txt` por defecto), selecciona pasajes relevantes por frecuencia de palabras y responde preguntas sobre el documento.
- Persistencia de estado documental en ficheros `.ggs` (`--save-state` y `--load-state`), de modo que cada consulta parte del mismo documento sin reprocesarlo.
- Trazabilidad de la seleccion de pasajes con `--show-excerpts`, que muestra los fragmentos empleados para responder.
- Servidor HTTP local en el puerto 8080 con interfaz web de chat.
- Sin soporte de imagenes ni video.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades matematicas o de codigo: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles en la informacion publicada (existe README en japones, pero es documentacion, no soporte de idioma).

## Casos de uso

- Consulta de documentacion tecnica extensa: el modo documento del parche permite cargar un fichero de notas o especificaciones y preguntar por contenido concreto con seleccion de pasajes, manteniendo 150,4 MB de estado documental en lugar de 462,1-519,2 MB con atencion estandar.
- Asistente local de analisis de informes en estaciones de trabajo con una unica GPU: la variante Q4_K_M consume 15,80 GiB de pico en un prompt corto y puede servirse con `llama-server -hf Eureka-COM/GlimmerMosaic-GGUF:Q4_K_M`, lo que evita depender de APIs externas.
- Chat conversacional interno con contexto de 4.096 tokens: el modo estandar de llama.cpp cubre sesiones cortas con una ventana suficiente para instrucciones, plantilla de sistema y turnos recientes.
- Flujos con memoria de sesion en disco: los ficheros `.ggs` permiten recuperar el estado documental entre reinicios del proceso (`--load-state notes.ggs`), util en entornos donde no se puede mantener el servidor encendido de forma permanente.
- Auditoria de respuestas: `--show-excerpts` expone los fragmentos seleccionados por el lector, lo que facilita revisar por que el modelo ha contestado determinado dato en un documento.
- Despliegue en CI o entornos aislados: al ser un unico fichero GGUF por cuantizacion y con suma SHA-256 publicada, la integracion en pipelines que verifican artefactos o en redes sin acceso a Internet es directa.
- Evaluacion comparativa de cuantizaciones: el autor advierte de que no ha medido la perdida de calidad por cuantizacion; las seis variantes (de Q3_K_M a BF16) permiten ejecutar una bateria propia de pruebas sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica resultados de una prueba propia del modo documento.

| Prueba | Modo documento (parche) | Modo estandar |
|---|---|---|
| Estado documental retenido | 150,4 MB por documento | 462,1-519,2 MB |
| Preguntas de frecuencia de palabras, 7 casos seleccionados | 4/7 exactas | 7/7 exactas |
| Tiempo hasta la primera respuesta | Mayor que en modo estandar | No disponible |

Estas cifras proceden de una ejecucion Q4_K_M en un host Linux con GPU; el autor indica que incluyen casos conocidos como dificiles y que no permiten establecer precision general ni calidad a un millon de tokens.

| Variante | Tamano de descarga (GB decimales) | VRAM de pico con un prompt corto (GiB binarios) |
|---|---:|---:|
| Q3_K_M | 13,68 | 12,94 |
| Q4_K_M | 16,94 | 15,80 |
| Q5_K_M | 19,81 | 18,32 |
| Q6_K | 22,87 | 21,00 |
| Q8_0 | 29,61 | 26,98 |
| BF16 (15 partes) | 55,73 | 50,14 |

| Capacidad de contexto | Cache KV calculada (solo cache) |
|---:|---:|
| 32.768 tokens | 0,50 GiB |
| 131.072 tokens | 1,72 GiB |
| 1.048.576 tokens | 13,10 GiB |

Las cifras de cache KV suponen una secuencia, dos bytes por elemento de clave o valor, microbatch de 512 tokens y cache compacta con ventana deslizante en llama.cpp b13731; excluyen pesos, buffers de trabajo y otras asignaciones de runtime. La memoria total para entradas largas no esta medida.

## Requisitos de hardware

- VRAM estimada: 12,94 GiB (Q3_K_M), 15,80 GiB (Q4_K_M), 18,32 GiB (Q5_K_M), 21,00 GiB (Q6_K), 26,98 GiB (Q8_0) y 50,14 GiB (BF16), medidos con un prompt corto y contexto de 4.096 tokens en una NVIDIA A100 80GB PCIe.
- Para entradas largas, anadir a la VRAM de pesos la cache KV calculada: 0,50 GiB a 32.768 tokens, 1,72 GiB a 131.072 y 13,10 GiB a 1.048.576, sin contar buffers ni asignaciones de runtime.
- GPU recomendadas: A100 80GB PCIe es la unica tarjeta con mediciones publicadas. Por tamano, Q4_K_M y Q5_K_M encajan en tarjetas de 24 GB (RTX 4090, RTX 3090) en teoria, pero no hay mediciones del autor en esa clase de GPU.
- GPU de consumo: las variantes Q3_K_M y Q4_K_M quedan por debajo de 16 GiB de pico en prompt corto; no se publican pruebas en GPUs de consumo.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), tanto en modo estandar como con el parche b13731 en modo documento; el kit incluye llama.cpp b13731 y requiere Python y NumPy para la seleccion de pasajes.
- Latencia y throughput: no disponibles. La unica referencia es que el modo documento tarda mas en dar la primera respuesta que el modo estandar en el host con GPU probado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada: el unico punto de comparacion disponible en la model card es el propio modo estandar de llama.cpp frente al modo documento del parche, ya recogido en la tabla de benchmarks.

| Aspecto | GlimmerMosaic-GGUF (modo documento) | Muse Glimmer 1.5-30B en llama.cpp estandar |
|---|---|---|
| Estado documental | 150,4 MB | 462,1-519,2 MB |
| Preguntas de frecuencia, 7 casos | 4/7 | 7/7 |
| Tiempo hasta la primera respuesta | Mayor | No disponible |
| Pesos compartidos | Si (mismo GGUF) | Si (mismo GGUF) |

## Limitaciones y advertencias

- No se ha medido la perdida de calidad por cuantizacion: el autor lo declara explicitamente y solo compara tamano de fichero y memoria de GPU.
- El modo documento obtiene 4/7 exactas frente a 7/7 del modo estandar en la prueba publicada, y tarda mas en la primera respuesta; no debe asumirse paridad de calidad con la atencion estandar.
- Las mediciones de memoria se limitan a un prompt corto con limite de contexto de 4.096 tokens; la memoria total para entradas largas no esta medida y las cifras son calculos de cache KV.
- En modo documento, cada pregunta parte del mismo documento y se ignoran los turnos previos de la conversacion: no hay dialogo multi-turno contextual en ese modo.
- Los ficheros `.ggs` de estado contienen texto sin cifrar; el autor recomienda usar un nombre de fichero nuevo en cada guardado.
- La conversion no admite imagenes ni video, aunque el modelo original sea multimodal.
- No hay datos sobre sesgos, riesgo de alucinacion ni idiomas soportados en la informacion publicada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar tambien las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no se detallan aqui.
- El despliegue en modo documento exige compilar llama.cpp b13731 localmente y disponer de Python y NumPy; ademas, hay que detener el servidor antes de reutilizar el mismo puerto.
- El parche no es una modificacion de los pesos: omitir `--glimmer` recupera el comportamiento estandar de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF
- README en japones: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/README_ja.md
- Modelo base Muse Glimmer 1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision BF16 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Repositorio GitHub del parche: https://github.com/Eureka-COM/GlimmerMosaic-llama.cpp
- Instrucciones del parche: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/patch/README.md
- Resultados de validacion: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/patch/VALIDATION.md
- Directorio del parche: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/tree/main/patch
- Lista de ficheros y comandos: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/blob/main/FILES.md
- Sumas de verificacion SHA-256: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/resolve/main/SHA256SUMS
- Descarga Q4_K_M: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/resolve/main/GlimmerMosaic-1.5-30B-Q4_K_M.gguf
- Kit del parche: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF/resolve/main/GlimmerMosaic-llama-b13731.zip
- Commit de llama.cpp b13731: https://github.com/ggml-org/llama.cpp/blob/3c13a6e30951f860e91391cc898ed1407da3b
