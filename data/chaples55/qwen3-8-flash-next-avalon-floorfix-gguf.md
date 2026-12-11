# chaples55/Qwen3.8-Flash-Next-Avalon-FloorFix-GGUF

## Resumen

Qwen3.8-Flash-Next-Avalon-FloorFix-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario chaples55. Se trata de un empaquetado de 33 fragmentos (105 GB, 97 GiB) que parte del pack oficial Avalon IQ3_KS de freriadoc y eleva los tensores de expertos de menor precision (IQ2_S y Q2_0) a aproximadamente 4 bits (IQ4_KS e IQ4_NL), manteniendo el resto de tensores byte a byte iguales al original. El objetivo es reducir la degradacion de calidad asociada a las cuantizaciones de 2-3 bits en las capas de expertos sin disparar el tamano del pack.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 116.840.571.776 parametros totales segun los datos de safetensors. La ficha del autor no detalla el numero de parametros activos, la longitud de contexto nativa ni la composicion del dataset de entrenamiento. El pack esta pensado para ejecutarse con el fork de Avalon de chaples55 (rama `main`), que anade el tipo de cuantizacion IQ4_KS (id 48) y soporte ROCm, y no es compatible con llama.cpp upstream ni con el Avalon original de freriadoc.

La relevancia de este pack es practica: permite servir un modelo MoE de gran tamano en dos GPU de consumo (Radeon RX 7900 XT de 20 GB en tensor-parallel) con decodificacion especulativa MTP y una ventana de contexto configurable de hasta 262.144 tokens. La licencia es la Qwen Community License 1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); detalles de capas y atencion no disponibles |
| Parametros totales | 116.840.571.776 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens en la configuracion de ejemplo (`-c 262144`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_KS (expertos up/gate, 20 capas), IQ4_NL (expertos down, 9 capas), resto heredado del pack oficial IQ3_KS; KV cache q8_0/q4_0 en el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | GGUF, 33 fragmentos, 105 GB (97 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio. La model card del pack no aporta informacion sobre el numero de capas, dimension del hidden state, numero de expertos por capa, funcion de activacion, ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Tampoco se documenta si emplea atencion lineal, decodificacion especulativa nativa u otras innovaciones mas alla del soporte MTP (multi-token prediction) que se usa en la inferencia.

El trabajo tecnico de este repositorio es exclusivamente de cuantizacion: se parte del pack oficial Avalon IQ3_KS de freriadoc y se sustituyen filas de tensores de expertos de baja precision por otras de mayor precision (IQ4_KS e IQ4_NL), extraidas de un pack IQ4_KS construido a partir del GGUF Q8_0 de Unsloth y su imatrix publica. El autor indica que no se recuantizo nada durante el injerto: las filas se empalmaron directamente. El resultado es un pack de 97 GiB frente a los 89 GiB del oficial, con un consumo de memoria residente de 99,6 GiB al arrancar (sin cache de prompt).

## Capacidades

- Generacion de texto conversacional: el repositorio incluye la etiqueta `conversational` y el ejemplo de ejecucion usa `--jinja` para plantillas de chat.
- Razonamiento y resolucion de tareas de codigo y matematicas: el autor evalua el pack con 24 tareas de codigo y matematicas, con un modo de razonamiento que genera cadenas largas (hasta cientos de miles de tokens de razonamiento en la suite).
- Soporte de decodificacion especulativa MTP: se ejecuta con un draft MTP externo (`--spec-type draft-mtp`) y una tasa de aceptacion medida de 0,65-0,75.
- Contexto largo: configurable hasta 262.144 tokens en el ejemplo de llama-server.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs compatibles con OpenAI, aunque no se detalla en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat con contexto largo en hardware de consumo: con 262.144 tokens de ventana y 99,6 GiB de memoria residente, el pack permite mantener conversaciones multi-turno con documentos extensos en dos GPU de 20 GB en tensor-parallel, algo inviable con el modelo en precision completa.
- Asistencia a programacion en local: la suite de evaluacion del autor cubre 18 tareas de codigo con 17 superadas, lo que respalda su uso como asistente de codigo en entornos sin acceso a la nube, con razonamiento extendido para problemas complejos.
- Razonamiento matematico paso a paso: el modo de razonamiento del modelo genera cadenas largas (mas de 600.000 tokens de razonamiento en la suite completa), adecuado para problemas que requieren descomposicion y verificacion.
- Despliegue en estaciones ROCm: el pack esta optimizado y probado con ROCm 7.2 y el fork de Avalon, por lo que encaja en flotas con GPU AMD Radeon RX 7900 XT donde CUDA no es opcion.
- Investigacion sobre cuantizacion: al documentar el injerto de tensores IQ4_KS/IQ4_NL sobre un pack IQ3_KS, sirve como referencia reproducible para estudiar el impacto de la precision de expertos en la calidad y la velocidad.
- Evaluacion comparativa de packs: el autor publica mediciones back-to-back de decodificacion, prefill y aceptacion MTP frente al pack oficial, util para decidir que pack desplegar segun el equilibrio calidad/velocidad/memoria.
- Generacion de codigo en pipelines internos: con soporte de plantillas Jinja y un servidor compatible con endpoints, puede integrarse en herramientas de CI/CD o revision de codigo autoalojadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en su fork de Avalon, con dos Radeon RX 7900 XT (20 GB cada una) en tensor-parallel (`LLAMA_TP=1`) y ROCm 7.2.

Suite de 24 tareas de codigo y matematicas, sin limite de razonamiento:

| Metrica | Agnes (referencia) | Floor Fix | Stock IQ3_KS |
|---|---|---|---|
| Tareas superadas | 23/24 | 23/24 | 22/24 |
| Tareas de codigo superadas | 17/18 | 17/18 | 16/18 |
| Tokens de completado | 634.799 | 793.556 | 832.360 |
| De ellos, razonamiento | 618.651 | 777.183 | 818.247 |
| Tiempo total de peticion | 77,4 min * | 124,4 min | 117,5 min |
| Solo tareas de codigo | 65,5 min * | 90,3 min | 82,9 min |
| Decodificacion mediana | 140,6 tok/s * | 106,3 tok/s | 118,1 tok/s |
| Ejecuciones cortadas a 100K tokens | 1 | 1 | 2 |

\* El autor advierte que los tiempos y velocidades de Agnes no son comparables con las otras dos columnas por haberse ejecutado en una build posterior con ajustes distintos de tail-skip de expertos.

Sonda de velocidad (prompt de 2.500 tokens, 512 tokens generados, greedy, dos ejecuciones en caliente):

| Sonda 1 | Floor Fix | Stock IQ3_KS |
|---|---|---|
| Decodificacion (tok/s) | 158 / 148 | 168 / 152 |
| Prefill (tok/s) | 1.433 / 1.436 | 1.778 / 1.789 |
| Aceptacion MTP | 0,75 / 0,67 | 0,75 / 0,65 |

| Sonda 2 | Agnes | Floor Fix |
|---|---|---|
| Decodificacion (tok/s) | 153 / 141 | 162 / 166 |
| Prefill (tok/s) | 1.324 / 1.337 | 1.455 / 1.455 |
| Aceptacion MTP | 0,70 / 0,64 | 0,73 / 0,71 |

Tamano y memoria:

| Metrica | Agnes | Floor Fix | Stock IQ3_KS |
|---|---|---|---|
| Ficheros | 101,8 GiB | 97 GiB | 89 GiB |
| Memoria residente, cache de prompt desactivada | 102-106 GiB | 99,6 GiB al arrancar | 90,6 GiB al arrancar |

El autor senala que una diferencia de una tarea no es significativa y que la suite esta cerca de su techo.

## Requisitos de hardware

- VRAM estimada: 99,6 GiB de memoria residente al arrancar sin cache de prompt; con cache KV q8_0/q4_0 y contexto de 262.144 tokens el consumo adicional depende de la longitud efectiva de las secuencias.
- GPU probadas: dos Radeon RX 7900 XT de 20 GB en tensor-parallel con ROCm 7.2.
- Cabe en GPU de consumo: si, en configuracion multi-GPU de gama alta (dos o mas GPU de 20-24 GB). No cabe en una unica GPU de consumo.
- Opciones de despliegue: exclusivamente el fork de Avalon de chaples55 (rama `main`, commit `6a57324b9` o posterior) con `llama-server`. No es compatible con llama.cpp upstream ni con el Avalon original de freriadoc.
- Ficheros auxiliares necesarios: el draft MTP (`MTP/mtp-Qwen3.8-Flash-Next-shared-IQ3K-IQ4NL-FR65k.gguf`) y el ranking de expertos (`moe-cache-ranking.bin`) deben tomarse del repositorio freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF.
- Throughput medido: decodificacion de 106-166 tok/s y prefill de 1.433-1.455 tok/s en las sondas del autor; en la suite completa, decodificacion mediana de 106,3 tok/s.
- Aceptacion MTP: 0,65-0,75, con `--spec-draft-n-max 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Floor Fix (este pack) | 116,8 B totales | hasta 262.144 tokens en config | qwen-community-1.0 | GGUF, 97 GiB | IQ4_KS/IQ4_NL en expertos; 23/24 tareas |
| Stock IQ3_KS (freriadoc) | 116,8 B totales | idem | qwen-community-1.0 | GGUF, 89 GiB | Expertos a 2-3 bits; 22/24 tareas; mas rapido en prefill |
| Agnes-3.0-Qwen Avalon IQ4_XS | no disponible | no disponible | no disponible | GGUF, 101,8 GiB | Fine-tune, no modelo base; recomendado por el autor; 23/24 tareas |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con el fork de Avalon de chaples55; las builds anteriores al commit `6a57324b9` usan otro id para IQ4_KS y leen mal los ficheros. No funciona con llama.cpp upstream.
- Dependencia de ficheros externos: el draft MTP y el ranking de expertos no estan en este repositorio y deben descargarse del pack de freriadoc.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; el modo de razonamiento genera cadenas muy largas (mas de 600.000 tokens en la suite), lo que puede aumentar coste y latencia.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: Qwen Community License 1.0; es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva tipo Apache 2.0.
- Rendimiento: el pack es mas lento que el oficial IQ3_KS en prefill (1.433 frente a 1.778 tok/s) y ligeramente mas lento en decodificacion en la sonda 1 (158 frente a 168 tok/s), a cambio de mayor precision en expertos y mayor tamano (97 frente a 89 GiB).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor lo publica como recomendacion secundaria frente a su pack Agnes.
- Caveat de medicion: el propio autor advierte que las cifras de Agnes no son comparables con las de Floor Fix por diferencias de build y ajustes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chaples55/Qwen3.8-Flash-Next-Avalon-FloorFix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack oficial Avalon IQ3_KS: https://huggingface.co/freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF
- Pack recomendado por el autor (Agnes-3.0-Qwen Avalon IQ4_XS): https://huggingface.co/chaples55/Agnes-3.0-Qwen-Avalon-IQ4_XS-GGUF
- Fork de Avalon de chaples55: https://github.com/chaples55/Avalon
- Avalon upstream de freriadoc: https://github.com/freriadoc/Avalon
- Licencia: https://huggingface.co/chaples55/Qwen3.8-Flash-Next-Avalon-FloorFix-GGUF/blob/main/LICENSE
