# aimeri/spoomplesmaxx-catbird-26B-A4B-GGUF

## Resumen

spoomplesmaxx-catbird-26B-A4B-GGUF es la distribucion en formato GGUF estatico del modelo spoomplesmaxx-catbird-26B-A4B, publicado por el usuario aimeri en Hugging Face. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) construido sobre la arquitectura Gemma 4, con 128 expertos y aproximadamente 4.000 millones de parametros activos por token, sobre un total de 25.233.142.046 parametros. Esta especializado en roleplay y escritura creativa, y utiliza una plantilla ChatML embebida en los ficheros.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware modesto mediante cuantizaciones GGUF estaticas (Q4_K_M, Q5_K_M, Q6_K y Q8_0), pensadas para llama.cpp. Incluye metadatos de muestreo recomendado en los propios ficheros y ofrece una variante con cuantizacion imatrix (i1-GGUF) para regimenes de 3 y 4 bits, donde la divergencia KL es notablemente menor. Es relevante ahora porque permite ejecutar un MoE de 26B con solo ~4B activos en GPUs de consumo, con perdida de calidad medida y documentada.

La ficha se centra en la version GGUF, que es solo texto: la torre de vision permanece en el repositorio principal. El modelo esta etiquetado unicamente para ingles y su uso previsto es contenido para adultos, con la moderacion a cargo del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts sobre Gemma 4 (128 expertos) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (estaticas); variante i1 con imatrix en repo aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer con capas MoE de 128 expertos y enrutamiento disperso, con unos 4.000 millones de parametros activos por token sobre 25.233 millones totales. Deriva de Gemma 4 26B-A4B y fue entrenado con la denominada "thrasher recipe" segun la model card, que no detalla la composicion del dataset, el numero de tokens ni si hubo etapas de RLHF o DPO. La model card menciona "token surgery" y un proceso de seleccion del checkpoint, pero sin especificar los detalles tecnicos.

La innovacion practica de esta distribucion esta en la cuantizacion: los ficheros incluyen metadatos de muestreo (`general.sampling.*`) con temperatura 1.0, top_k 64, top_p 0.95 y min_p 0, de modo que llama-server y llama-cli arrancan con esa configuracion. Las proyecciones down (704 y 2.112 columnas, no multiplos de 256) no admiten k-quants y se almacenan como q5_0, q8_0 o iq4_nl, lo que hace que los ficheros sean mayores de lo que sugiere el nombre del tipo. Los ficheros se construyeron con llama.cpp `309dc34` y requieren una build con soporte de Gemma 4.

## Capacidades

- Generacion de texto orientada a roleplay y escritura creativa, con mantenimiento de personaje por diseno.
- Conversacion multi-turno mediante plantilla ChatML embebida (llama.cpp anade el token `<bos>`).
- Generacion de respuestas tecnicas largas (se observaron respuestas que agotan el limite de 700 tokens sin entrar en bucles).
- Solo texto: la torre de vision no esta incluida en esta distribucion GGUF.
- Idioma: unicamente ingles.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.
- No se documenta modo thinking ni etiquetas think.
- Muestreo recomendado fijo: temperatura 1.0, top_k 64, top_p 0.95, min_p 0, sin penalizacion de repeticion.

## Casos de uso

- Roleplay conversacional: el modelo esta entrenado para mantenerse en personaje y sostener dialogos multi-turno con plantilla ChatML, adecuado para aplicaciones de ficcion interactiva donde se controla la moderacion por parte del operador.
- Escritura creativa asistida: generacion de narrativa y dialogos con el sampler recomendado, aprovechando el ajuste fino sobre la receta thrasher para estilo literario.
- Despliegue en GPU de consumo: con cuantizacion Q4_K_M (16,80 GB) o i1-IQ4_XS (13,92 GB) cabe en GPUs de 16-24 GB, lo que permite servir un MoE de 26B en estaciones de trabajo.
- Servicio local con llama-server: el comando `llama-server -m ... --jinja -c 16384` arranca directamente con los parametros de muestreo embebidos, util para prototipos y demos.
- Offload parcial de expertos: con `--n-cpu-moe N` se mantienen los expertos de las primeras N capas en RAM del sistema, lo que permite ejecutar el modelo en equipos con VRAM limitada a costa de latencia.
- Evaluacion de cuantizaciones: la tabla de KLD y "same top token" permite comparar ficheros y elegir el punto de equilibrio calidad/tamano antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de fidelidad de cuantizacion (KLD y porcentaje de mismo token top) frente al GGUF en bf16:

| Fichero | Tamano (GB) | KLD | Mismo token top |
|---|---|---|---|
| Q4_K_M | 16,80 | 0,0531 | 92,5% |
| Q5_K_M | 19,13 | 0,0165 | 95,8% |
| Q6_K | 22,64 | 0,0065 | 97,2% |
| Q8_0 | 26,86 | 0,0030 | 98,3% |

Para la variante imatrix se indica que i1-Q4_K_M alcanza KLD 0,0189 con el mismo tamano de 16,80 GB, e i1-IQ4_XS mejora a Q4_K_M con 13,92 GB. El Q3_K_M estatico obtuvo KLD 0,134 frente a 0,081 del imatrix Q3_K_M con 13,29 GB, y fue el unico fichero que emitio tokens `<unusedN>` sueltos (en 2 de 64 respuestas de prueba).

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~16,80 GB; Q5_K_M ~19,13 GB; Q6_K ~22,64 GB; Q8_0 ~26,86 GB. La variante i1-IQ4_XS ocupa 13,92 GB.
- GPU recomendadas: A100 o H100 para Q8_0 y servicio de alta concurrencia; RTX 4090 (24 GB) para Q5_K_M y Q6_K; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M o i1-IQ4_XS.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas para Q4_K_M y en 24 GB para Q5_K_M/Q6_K.
- Opcion de VRAM insuficiente: `--n-cpu-moe N` mantiene los expertos de las primeras N capas en RAM del sistema; con ~4B activos el coste es menor que hacer offload de un modelo denso.
- Despliegue: llama.cpp (llama-server, llama-cli) con build que soporte Gemma 4 (probado con `309dc34`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto, rendimiento y licencia que permitan una comparacion rigurosa. Como referencia interna, la propia model card compara esta distribucion estatica con su variante imatrix (i1-GGUF), que a igual tamano presenta menor KLD.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para roleplay y la moderacion corre a cargo del usuario; no incorpora filtros propios.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; al ser un modelo de ficcion creativa, no es adecuado como fuente factual.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no se especifica; el ejemplo de despliegue usa 16.384 tokens.
- Muestreo: con min_p distinto de 0 el modelo entra en bucles, incluido el 0,05 por defecto de llama.cpp y muchas aplicaciones; hay que fijar min_p a 0 manualmente en otros frontends.
- Fin de turno: aproximadamente 1 de cada 20 respuestas termina en `<turn|>` en lugar de `<|im_end|>`; son respuestas completas y llama.cpp las trata como fin de generacion, pero otros motores podrian no hacerlo.
- Cuantizacion: no existe Q3_K_M estatico de calidad aceptable; en 3-4 bits debe usarse la variante imatrix.
- Vision: la torre de vision no esta en este repositorio, solo en el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado y su moderacion son responsabilidad del desplegador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Cuantizaciones imatrix: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
