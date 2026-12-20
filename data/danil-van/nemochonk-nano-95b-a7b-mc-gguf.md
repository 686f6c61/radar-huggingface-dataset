# danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-MC-GGUF es una coleccion de cuantizaciones GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario danil-van. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 95.192.439.007 parametros totales y aproximadamente 6.700 millones de parametros activos por token, lo que lo situa en la categoria de modelos de razonamiento de gran escala con coste de inferencia reducido por token.

La aportacion principal de este repositorio no es el modelo en si, sino el metodo de cuantizacion denominado MC (mixed-precision con seleccion de escala para bloques densos en Q8_0 y retencion de tensores seleccionados en F32). Se ofrecen cuatro builds con distintos compromisos entre tamano en disco y fidelidad respecto a la referencia: Fidelity (51,38 GiB), Compact (45,44 GiB), Light (39,95 GiB) y Mini (35,69 GiB). El repositorio tiene 18.703 descargas y 6 likes en el momento de la consulta.

Es relevante ahora porque permite ejecutar un modelo MoE de 95.000 millones de parametros en hardware de consumo o en servidores modestos mediante cuantizacion agresiva de los expertos enrutados, manteniendo los pesos densos en Q8_0. La contrapartida es que requiere una build especifica de ds4 (PR #1421) y la compatibilidad con llama.cpp no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), arquitectura `mistral5` segun ds4 |
| Parametros totales | 95.192.439.007 |
| Parametros activos | ~6.700 millones por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `--ctx 192`; el vocabulario es de 262.144 tokens) |
| Tipos de cuantizacion | MXFP4 (expertos nativos), Q8_0 (bloques densos), Q2_K (expertos en builds reducidas), F32 (tensores seleccionados) |
| Idiomas soportados | No disponibles oficialmente; las pruebas del autor cubren ingles, ruso, Python y JSON |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | GGUF (cuatro ficheros independientes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 95.192.439.007 parametros totales y unos 6.700 millones activos por token. Los expertos enrutados se almacenan originalmente en MXFP4, mientras que los pesos densos se mantienen en BF16 en la referencia y en Q8_0 en estas builds cuantizadas. Los tensores criticos se conservan en F32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del repositorio es el esquema MC: seleccion de escala para bloques densos Q8_0 y eleccion por capas de que expertos permanecen en MXFP4 y cuales se degradan a Q2_K. En cada build se indica el numero de tensores de proyeccion (cada uno abarca 512 expertos) que permanecen en MXFP4 y cuantos pasan a Q2_K: Fidelity mantiene todos en MXFP4, Compact usa 42 MXFP4 + 14 Q2_K, Light 24 + 32 y Mini 10 + 46. Solo la build Fidelity incluye tensores MTP (multi-token prediction). La decodificacion especulativa y la vision no han sido probadas por el autor.

## Capacidades

- Generacion de texto autoregresiva en modo completado y en modo chat.
- Razonamiento con modo thinking (el autor recomienda `--nothink` para pruebas de completado y dejar tokens suficientes para razonamiento en chat).
- Generacion de codigo, demostrada en las pruebas con prompts de Python.
- Generacion de JSON estructurado, demostrada en las pruebas del autor.
- Capacidad multilingue parcial: las pruebas cubren ingles y ruso con resultados correctos en los cuatro builds.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no verificada; el autor indica explicitamente que no ha sido probada.
- Decodificacion especulativa: no verificada.

## Casos de uso

- Inferencia local en servidores con GPU de 48 GB o superiores: la build Mini (35,69 GiB) o Light (39,95 GiB) permiten cargar el modelo en una unica GPU de 48 GB (A6000, L40S) o en dos GPU de 24 GB, manteniendo el coste por token de un modelo de ~6,7B activos.
- Despliegue en estaciones de trabajo con CPU: el autor proporciona una ruta CPU compilada con `make -j8 cpu` en ds4, adecuada para entornos sin GPU donde se prioriza la fidelidad sobre la latencia.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye ficheros JSON con prompts y puntuaciones por build, lo que permite reproducir la comparativa Top-1 y KLD entre Fidelity, Compact, Light y Mini como referencia para investigacion en compresion de modelos MoE.
- Generacion de codigo en pipelines internos: el modelo muestra 31/31 coincidencias Top-1 en la prueba de Python con la build Fidelity y 31/31 con Compact, lo que lo hace adecuado para autocompletado y generacion de codigo en entornos con requisitos de privacidad donde no se puede usar API externa.
- Extraccion de datos estructurados: la prueba de JSON obtiene 33/34 en Fidelity y 32/34 en Compact, util para tareas de parsing y generacion de salidas JSON en aplicaciones de integracion.
- Atencion multilingue en ingles y ruso: las pruebas del autor muestran 28/29 y 31/31 en Fidelity, adecuado para aplicaciones que requieran ambos idiomas con calidad cercana a la referencia.
- Prototipado de agentes con razonamiento: el modo thinking del modelo permite cadenas de razonamiento multi-paso, aunque el soporte de tool calling no esta documentado y habria que validarlo antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente una comparativa de fidelidad respecto a una referencia GGUF en BF16/MXFP4, medida como coincidencia Top-1 y KLD medio sobre 125 posiciones con el vocabulario completo de 262.144 tokens:

| Build | Tamano | Top-1 | KLD medio | Expertos enrutados |
|---|---:|---:|---:|---|
| MC Fidelity | 51,38 GiB | 98,40% (123/125) | 0,002406 | MXFP4 nativo |
| MC Compact | 45,44 GiB | 96,00% (120/125) | 0,012789 | 42 MXFP4 + 14 Q2_K |
| MC Light | 39,95 GiB | 90,40% (113/125) | 0,040895 | 24 MXFP4 + 32 Q2_K |
| MC Mini | 35,69 GiB | 83,20% (104/125) | 0,109309 | 10 MXFP4 + 46 Q2_K |

Desglose por tipo de prompt (Top-1 / KLD):

| Input | Fidelity | Compact | Light | Mini |
|---|---:|---:|---:|---:|
| Ingles | 28/29 · 0,001314 | 28/29 · 0,013137 | 26/29 · 0,039141 | 24/29 · 0,090252 |
| Ruso | 31/31 · 0,000507 | 29/31 · 0,008185 | 25/31 · 0,031615 | 24/31 · 0,088665 |
| Python | 31/31 · 0,000716 | 31/31 · 0,007240 | 29/31 · 0,028909 | 26/31 · 0,110329 |
| JSON | 33/34 · 0,006609 | 32/34 · 0,021749 | 33/34 · 0,061782 | 30/34 · 0,143456 |

El autor advierte que estas metricas miden el efecto de sustituir pesos dentro de ds4 y que la concordancia con el runtime oficial de vLLM aun no se ha medido. La precision en tareas, la generalizacion y la calidad en contexto largo quedan como cuestiones abiertas.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano del fichero GGUF va de 35,69 GiB (Mini) a 51,38 GiB (Fidelity); hay que sumar la memoria del runtime y la cache KV, que el autor no cuantifica.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, Fidelity (51,38 GiB) requiere al menos 64 GB de VRAM (A100 80GB, H100 80GB, dos L40S de 48 GB); Compact (45,44 GiB) cabe en una GPU de 48 GB (A6000, L40S, RTX A6000 Ada); Light y Mini podrian caber en configuraciones de 40-48 GB.
- GPU de consumo: Mini (35,69 GiB) y Light (39,95 GiB) no caben en una RTX 4090 de 24 GB; requeririan dos RTX 4090 o una RTX 5090 de 32 GB con cuantizacion adicional o descarga parcial a RAM.
- Opciones de despliegue: ds4 (build especifica del PR #1421 de antirez/ds4, revision 0454c459cdbdb96d93840a2940fce86502085d61), con ruta CPU (`make -j8 cpu`) y ruta GPU. La compatibilidad con llama.cpp no esta verificada. vLLM no se ha probado con estas builds. Ollama y TGI no estan mencionados.
- Latencia y throughput: no disponibles. El autor indica que el modelo usa ~6,7B parametros activos por token, lo que reduce el coste computacional frente a un modelo denso de 95B, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MC-GGUF | 95,2B | ~6,7B | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF (danil-van) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | ~6,7B | No disponible | mistral-5-ecosystem-open-weight-license | Pesos originales en HF |
| Alternativas MoE de ~90-100B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como Mixtral 8x7B, Qwen MoE o DeepSeek MoE. La comparativa mas directa es con el modelo base sin cuantizar, del que este repositorio es una derivacion cuantizada.

## Limitaciones y advertencias

- La compatibilidad con llama.cpp no esta verificada; el autor exige una build concreta de ds4 (PR #1421) y una revision especifica del repositorio.
- La vision y la decodificacion especulativa no han sido probadas por el autor.
- Solo la build Fidelity incluye tensores MTP; las demas builds los omiten.
- Las builds Light y Mini son experimentales y pierden entre un 8% y un 17% de coincidencia Top-1 respecto a la referencia, con KLD entre 17x y 45x mayor que Fidelity.
- Las metricas de calidad se han medido solo en cuatro prompts cortos (125 posiciones); la precision en tareas, la generalizacion y la calidad en contexto largo no estan evaluadas.
- La concordancia con el runtime oficial de vLLM no se ha medido.
- Los idiomas soportados no estan documentados oficialmente; las pruebas cubren ingles y ruso, pero no hay garantia para otros idiomas.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones especificas de uso comercial que deben revisarse en el enlace de licencia del modelo base antes de desplegar en produccion.
- El autor advierte de que los ficheros Light y Mini v2 se actualizaron sin cambiar el nombre; si se dispone de una copia anterior hay que verificar el SHA-256 contra el fichero SHA256SUMS.
- El tamano del fichero excluye memoria del runtime y cache KV, por lo que el consumo real de RAM/VRAM sera mayor que el indicado.
- El modelo tiene 95.000 millones de parametros totales; aunque solo ~6,7B esten activos, los pesos completos deben residir en memoria, lo que limita su despliegue a hardware con 40-64 GB o mas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
- Perfil del autor en Hugging Face: https://huggingface.co/danil-van
- GitHub del autor: https://github.com/daanil-ivanov
- Google Scholar del autor: https://scholar.google.com/citations?user=7sAgjtUAAAAJ&hl=en
- PR de ds4 con soporte de arquitectura mistral5: https://github.com/antirez/ds4/pull/1421
- Revision de ds4 usada en las pruebas: https://github.com/devteapot/ds4/tree/0454c459cdbdb96d93840a2940fce86502085d61
- Revision anterior del repositorio: https://huggingface.co/danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF/tree/6899640ae6a3acf99de1b1b4def7f3c988c56ed0
- Ficheros de resultados de fidelidad: holdout-fidelity.json, holdout-compact.json, holdout-light.json, holdout-mini.json (en el repositorio)
- Fichero de sumas SHA-256: ./SHA256SUMS (en el repositorio)
- Articulos referenciados en los tags: arxiv:1905.12253, arxiv:2307.13304
