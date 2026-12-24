# JanSchachtschabel/Qwen4-35B-A3B-UkisAI-Deutsch-Fix3-Strata

## Resumen

Qwen4-35B-A3B-UkisAI-Deutsch-Fix3-Strata es un paquete de adaptadores LoRA de comunidad, publicado por JanSchachtschabel, que se fusionan sobre una copia del tronco del modelo ukisai/Swift-Qwen4-35B-A3B en cuantizacion GSQ-RCO IQ3_S para el motor Strata. No se entrena ningun peso nuevo: el repositorio combina tres adaptadores Apache 2.0 ya publicados (Max77788990 German-Fix-LoRA, LPFchan Multilingual-Fix-LoRA y Baguvics langleak-fix-LoRA) junto con un script de fusion para Windows.

El objetivo es corregir un fallo concreto: el modelo base, al responder en aleman, intercala caracteres chinos, caracteres cirilicos y palabras en ingles. Segun las mediciones del autor con langleak-bench 0.4.2 (estado `ranked`, 180 respuestas y 2 semillas, con thinking desactivado), las respuestas con script incorrecto o corruptas bajan de 81/180 a 3/180, y las que ademas incluyen palabras extranjeras pasan de 114/180 a 5/180, lo que supone un 95,6 % menos de respuestas con fuga.

Es relevante para quienes ya ejecutan Qwen4-35B-A3B en Strata en aleman y necesitan una salida limpia sin cambiar de cuantizacion. El coste medido es de aproximadamente un 5,5 % menos de tokens por segundo en respuestas de 1024 tokens (de 120,8 a 114,2 tok/s). El repositorio ocupa 0,1 GB y no contiene pesos completos, solo adaptadores y scripts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4-35B-A3B (nombre de variante A3B); proyecto de adaptadores LoRA fusionados sobre el tronco |
| Parametros totales | No verificado por el recuento de parametros del autor; el identificador apunta a 35B (sin verificar) |
| Parametros activos | No disponible (el identificador sugiere 3B activos, sin verificar) |
| Longitud de contexto | 1M de tokens verificado con `strata serve --plan` sobre el paquete fusionado |
| Tipos de cuantizacion | GSQ-RCO IQ3_S (unica incluida en este paquete) |
| Idiomas soportados | Aleman (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores en `.gguf`; merge en el tronco GGUF del modelo base) |
| Tamano del repositorio | 0,1 GB |
| Adaptadores incluidos | `Qwen4-35B-A3B-DE-LoRA-f16.gguf`, `qwen4-35b-a3b-multilingual-fix.gguf`, `Qwen4-35B-A3B-langleak-fix-LoRA-v1.0-F16.gguf` (aprox. 102 MB en total) |
| Requisitos de ejecucion | Windows con Strata 0.2.33 o superior (engine 0.1.83+), Python 3.10+ con `numpy`; el merge no requiere GPU |
| Descargas | 116 |
| Likes | 0 |

## Arquitectura y entrenamiento

El paquete no entrena de cero: parte del modelo base ukisai/Swift-Qwen4-35B-A3B (finetuning de Qwen/Qwen4-35B-A3B, Apache 2.0) y de su cuantizacion GGUF GSQ-RCO IQ3_S de ukisai. Sobre una copia del tronco cuantizado se fusionan tres adaptadores ya publicados. German-Fix y langleak-fix modifican los mismos 190 tensores de atencion y GDN (Gated DeltaNet), mientras que Multilingual-Fix incide solo en `output.weight` (`lm_head`) para atenuar escrituras de alfabetos extranjeros.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base ni en los adaptadores. Como innovacion tecnica destacable del proceso, el merge se realiza con `--verify` y un dry-run previo: segun el autor, 830 tensores quedan byte-identicos y 191 cambian, el pack se reconstruye y la configuracion resultante se valida con 1M de contexto. El starter llama a `strata serve --config ... --port 8080` sin fijar version de engine, de modo que Strata repara rutas obsoletas tras actualizaciones.

## Capacidades

- Generacion de texto en aleman con reduccion drastica de caracteres chinos, caracteres cirilicos y palabras en ingles en la respuesta.
- Razonamiento con thinking opcional (los benchmarks del paquete se hicieron con thinking desactivado; una prueba con thinking activado paso de 1/3 con CJK a 0/3).
- Tool calling: las 12 comprobaciones de herramienta del banco pasan tanto en original como con Fix3.
- Generacion de codigo: las 10 comprobaciones de codigo pasan en ambos casos.
- Capacidades de seguimiento de instrucciones y reglas de hilo (thread-rule) reforzadas: de 114/180 a 6/180 respuestas afectadas en el banco.
- Multilingue de partida (el adaptador Multilingual-Fix existe para contener fugas), aunque la model card solo declara aleman como idioma soportado.
- No hay informacion disponible sobre vision, audio u otras modalidades en esta ficha.

## Casos de uso

- Atencion al cliente en aleman: conversaciones multiturno con vocabulario tecnico aleman en las que las fugas de alfabeto CJK rompen la credibilidad; el paquete reduce esos casos del 37,6-52,6 % al 0,4-4,8 %.
- Educacion y material didactico germanoparlante: prompts como "Erstelle eine Unterrichtsplanung fur Bruchrechnung" provocaban mezcla de idiomas; tras la fusion, tres ejecuciones con thinking no produjeron CJK.
- Generacion de codigo con comentarios en aleman: las 10 pruebas de codigo pasan en ambas variantes, y la salida alemán limpia evitar caracteres extranos en ficheros destino.
- Pipelines con tool calling en aleman: las 12 pruebas de herramientas son 12/12 antes y despues, por lo que el paquete es apto para agentes que invocan APIs.
- Sistemas de documentacion corporativa alemana con tramas largas: la validacion con 1M de contexto permite resumir manuales o expedientes largos sin deriva de idioma.
- Despliegue local en Windows con Strata: el instalador automatiza la sustitucion del tronco por una copia fusionada, lo que simplifica distribuir una instancia en un puesto de trabajo sin GPU dedicada al merge.
- Evaluaciones de calidad linguistica: el bench langleak-bench 0.4.2 y los ficheros de resultados (`results/ukisai_original/`, `results/ukisai_langfix3/`) permiten reproducir la comparativa antes y despues.

## Benchmarks y rendimiento

Mecer de langleak-bench 0.4.2, estado `ranked`, 180 respuestas, 2 semillas, peticiones identicas, thinking desactivado, cuantizacion UkisAI GSQ-RCO IQ3_S:

| Metrica | Original | Con Deutsch Fix3 |
|---|---:|---:|
| Script incorrecto o corrupto | 81/180 (37,6-52,6 %) | 3/180 (0,4-4,8 %) |
| Incluye palabras extranjeras | 114/180 (55,8-70,4 %) | 5/180 (0,9-6,4 %) |
| Thread-rule | 114/180 | 6/180 (1,2-7,1 %) |
| Controles de codigo | 10/10 | 10/10 |
| Controles de idioma | 30/30 | 30/30 |
| Controles de nombres | 9/10 | 10/10 |
| Controles de herramientas | 12/12 | 12/12 |

Reduccion de respuestas con fuga: 109 menos, un -95,6 %.

Rendimiento en tokens, mismos prompts, thinking desactivado, temperatura 0:

| Medicion | Original | Con Deutsch Fix3 |
|---|---:|---:|
| 1024 tokens (mediana) | 8,54 s / 120,8 tok/s | 9,04 s / 114,2 tok/s |
| Respuestas cortas (mediana) | 1,57 s / 89,3 tok/s | 2,16 s / 84,3 tok/s |

La caida de velocidad en 1024 tokens es de alrededor del 5,5 %. Las cifras de respuestas cortas tienen longitudes distintas y el autor las presenta como orientativas; el esfuerzo de razonamiento y la longitud del prompt influyen en el resultado.

## Requisitos de hardware

- El merge de adaptadores no necesita GPU: requiere Windows con Strata 0.2.33+ (engine 0.1.83+), Python 3.10+ con `numpy` y aproximadamente 18 GB de espacio libre en disco.
- La VRAM de inferencia no esta indicada en la informacion disponible; como orientacion basada en el repositorio, no se debe inferir tamano de pesos ni VRAM a partir del recuento de parametros del identificador.
- GPU recomendadas: no disponible para este paquete; el autor solo documenta el merge local y `strata serve --config ... --port 8080`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue documentadas: Strata 0.2.33+ en Windows con el tronco base `qwen4-35b-a3b-ukisai-gsq-rco-iq3_s`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos solo en el banco del autor: 8,54-9,04 s para 1024 tokens (120,8 frente a 114,2 tok/s) y 1,57-2,16 s en respuestas cortas, con thinking desactivado.

## Comparativa con modelos similares

No disponible: el repositorio solo describe una variante alternativa del mismo autor y la cuantizacion de partida.

| Variante | Cuantizacion | Medicion de fugas | Licencia |
|---|---|---|---|
| Qwen4-35B-A3B-UkisAI-Deutsch-Fix3-Strata (este) | UkisAI GSQ-RCO IQ3_S | 81/180 -> 3/180; 114/180 -> 5/180 | Apache 2.0 |
| Qwen4-35B-A3B-Deutsch-Fix3-Strata | ISTA-DASLab GSQ-RCO IQ3_S | 98/180 -> 8/180 | Apache 2.0 |
| Swift-Qwen4-35B-A3B (tronco sin adaptadores) | GSQ-RCO IQ3_S | Referencia 81/180 script; 114/180 con palabras extranjeras | Apache 2.0 |
| mantrakp/Ardia-Swift-Qwen4-35B-A3B-Browser (adapter del mismo base_model) | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No contiene pesos nuevos: el resultado depende de que el tronco base y la cuantizacion UkisAI GSQ-RCO IQ3_S esten disponibles. La combinacion de los tres adaptadores es una composicion local, no un arreglo oficial de Qwen ni de Strata.
- German-Fix y langleak-fix modifican los mismos 190 tensores de atencion y GDN, por lo que la fusion suma dos correcciones sobre una misma capa y no se documenta su interaccion teorica.
- Las mediciones corresponden solo a esa cuantizacion; las cifras del repositorio hermano (98/180 -> 8/180) corresponden a la cuantizacion ISTA-DASLab y no se deben trasladar.
- El banco usa thinking desactivado; la unica prueba con thinking activado es un ejemplo de un prompt con tres ejecuciones por variante, con 1/3 con CJK frente a 0/3.
- El banco original incluyo una respuesta con razonamiento activado, segun advierte el autor.
- El coste medido es de un 5,5 % menos de tokens por segundo en 1024 tokens; las cifras de respuestas cortas no son comparables por diferencias de longitud.
- El proceso exige Windows y Strata 0.2.33+; no hay soporte documentado para otros motores de inferencia.
- La model card declara solo `de` como idioma; la capacidad multilingue no esta garantizada y la correccion del adaptador Multilingual-Fix se limita a atenuar alfabetos ajenos, no a mejorar el multilingue.
- Riesgo de alucinacion y sesgos conocidos: no hay evaluacion publicada por el autor en la informacion disponible.

## Enlaces

- Repositorio del paquete: https://huggingface.co/JanSchachtschabel/Qwen4-35B-A3B-UkisAI-Deutsch-Fix3-Strata
- Variante con cuantizacion ISTA-DASLab y medicion de fugas: https://huggingface.co/JanSchachtschabel/Qwen4-35B-A3B-Deutsch-Fix3-Strata
- Articulo del autor en Medium: https://medium.com/@janschachtschabel/when-qwen4-answers-in-german-and-suddenly-writes-chinese-characters-a-strata-update-9aa06be31fb3
- Strata (motor): https://github.com/Niko1221/Strata
- Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base UkisAI Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizacion GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Adaptador German-Fix-LoRA (Max77788990): https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Adaptador Multilingual-Fix-LoRA (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador langleak-fix-LoRA (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Herramienta de medicion: https://github.com/baguvics/langleak-bench
- Listado de adaptadores del modelo base: https://huggingface.co/models?other=base_model%3Aadapter%3Aukisai%2FSwift-Qwen4-35B-A3B
