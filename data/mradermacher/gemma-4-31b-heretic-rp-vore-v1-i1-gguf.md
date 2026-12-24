# mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF

## Resumen

Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF es la coleccion de cuantizaciones GGUF del modelo Gemma-4-31B-Heretic-RP-Vore-v1, publicado por applesauce33 y convertido a GGUF por mradermacher. El modelo esta afinado para rol y escritura creativa sin restricciones de contenido (etiquetas `roleplay`, `creative-writing`, `uncensored`, `nsfw`, `vore`) y deriva del modelo base Gemma-4-31B, con despliegue esperado en entornos conversacionales de la comunidad como SillyTavern.

Los pesos completos declarados en los metadatos del Hub suman 30.697.345.596 parametros (unos 30,7 B), en formato bfloat16 original, y el repositorio de cuantizaciones ocupa 334,8 GB por incluir 25 variantes GGUF distintas, desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB). Las cuantizaciones i1 se han generado con matriz de importancia (imatrix) sobre el modelo original.

Su relevancia practica reside en que lleva un modelo de ~31 B a hardware de consumo: las variantes Q4_K_M (18,8 GB) o Q4_K_S (17,9 GB) caben en GPUs de 24 GB, y las cuantizaciones de 3 bits (13-15 GB) en GPUs de 16 GB. El repositorio suma 8.686 descargas desde su creacion el 5 de diciembre de 2026, con actualizacion el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Gemma-4 (familia `gemma4`); detalles de capas y atencion no disponibles |
| Parametros totales | 30.697.345.596 (~30,7 B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix). Existen ademas cuantizaciones estaticas en el repo hermano mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF |
| Idiomas soportados | Ingles (segun etiqueta `en` de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en bfloat16 |
| Tipo de modelo | LoRA fusionada (`lora-merged`) sobre Gemma-4-31B |
| Tamano del fichero Q4_K_M | 18,8 GB |

## Arquitectura y entrenamiento

Se trata de un modelo denso de la familia Gemma-4 (`gemma4`) de aproximadamente 30,7 B de parametros, obtenido a partir de `applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1`, que a su vez es una adaptacion LoRA fusionada del modelo base Gemma-4-31B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o eliminacion de alineacion (`heretic` sugiere un proceso de ablacion o desinhibicion de los mecanismos de rechazo, pero no se documenta el metodo).

La aportacion de esta ficha en concreto es tecnica de cuantizacion: mradermacher ha generado las variantes GGUF con logica `output_tensor_quantised`, `quantize_version: 2` y `convert_type: hf`, usando una matriz de importancia (.imatrix) para calibrar las cuantizaciones IQ. El repositorio incluye el fichero imatrix (0,1 GB) para que el usuario pueda fabricar sus propias cuantizaciones. las cuantizaciones estaticas equivalentes estan en un repositorio separado.

## Capacidades

- Generacion de narracion y dialogo de rol en ingles, con enfasis en personajes, registro narrativo y continuidad conversacional (`conversational`).
- Escritura creativa sin filtros de contenido: la model card declara `uncensored`, `nsfw` y `vore`, es decir, el ajuste reduce los rechazos del modelo original en tematicas adultas y de ficcion extrema.
- Composicion de personajes y escenas para herramientas tipo SillyTavern (etiqueta `sillytavern`, formatos de prompt de rol).
- Conversacion multi-turno con contexto de sistema/personaje; la longitud de contexto no esta publicada en la informacion disponible.
- Capacidades generales heredadas del modelo Gemma-4-31B subyacente (razonamiento, codigo, matematicas): no documentadas de forma especifica en la model card.
- Idiomas: ingles unicamente segun la etiqueta `en`.
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema GGUF (llama.cpp y derivados).

## Casos de uso

- Plataformas de rol con personajes consistentes: el modelo puede mantener fichas de personaje y memoria de escena en conversaciones largas; su tamano de ~31 B le permite matices de estilo y voz que modelos de 7-8 B no capturan. Se integraria como backend de SillyTavern mediante su endpoint compatible con la API de OpenAI.
- Escritura de ficcion colaborativa y generacion de guiones narrativos: se usa como escritor de continuaciones o dialogos con instrucciones de genero, tono y personajes, aprovechando el ajuste especifico en `creative-writing`.
- Laboratorios de red teaming y evaluacion de seguridad de modelos: al ser una variante deliberadamente desinhibida, sirve para medir que contenidos produce un modelo sin rechazo y calibrar filtros, clasificadores de contenido y directrices de moderacion aguas abajo.
- Investigacion sobre eliminacion de alineacion: comparar sus salidas con las del Gemma-4-31B original permite estudiar que capacidades y sesgos se alteran al fusionar una LoRA desinhibida.
- Generacion de contenido narrativo para juegos de texto o visual novels: el modelo produce descripciones de escena, respuestas de PNJ y variaciones de rama argumental, con latencia controlable ejecutando la cuantizacion Q4_K_M en una GPU de 24 GB.
- Despliegue local sin conexion en una estacion de trabajo con GPU: con las cuantizaciones i1-Q3 y i1-Q4 (13,9-18,8 GB) se puede correr de forma completamente local y privada en una RTX 4090 o similar, sin depender de APIs de terceros.
- Prototipado de pipelines de chat con llama.cpp en equipos modestos: las variantes IQ2/IQ3 (8,8-14,5 GB) permiten pruebas funcionales de personajes y memoria en GPUs de 12-16 GB o incluso con offload parcial a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los pesos GGUF mas overhead de contexto y cache KV; las cifras de VRAM reales son sensiblemente superiores al tamano del fichero):
  - i1-IQ1_S (7,3 GB): ~8-9 GB en GPU, o parcialmente en CPU.
  - i1-IQ2_M (11,0 GB): ~12-13 GB.
  - i1-IQ3_S (13,9 GB): ~15-16 GB.
  - i1-IQ4_XS (16,8 GB) / i1-Q4_K_S (17,9 GB) / i1-Q4_K_M (18,8 GB): ~19-22 GB.
  - i1-Q5_K_M (21,9 GB): ~23-25 GB.
  - i1-Q6_K (25,3 GB): ~27-30 GB.
- GPUs recomendadas por perfil:
  - RTX 4090 (24 GB) o RTX 3090 (24 GB): Q4_K_S, Q4_K_M, Q4_1 y, con contexto corto, Q5_K_S.
  - RTX 4080 (16 GB) / RTX 4070 Ti Super (16 GB): IQ3_S, IQ3_M y variantes Q3.
  - RTX 3060 (12 GB): IQ2_M, IQ2_XS, Q2_K, IQ3_XS con contexto reducido.
  - A100 40/80 GB, H100 80 GB: Q5_K_M, Q6_K y bfloat16 completo del modelo original.
- Cabe en GPU de consumo si: practicamente todas las GPU de 12 GB o mas con cuantizacion de 2-4 bits; en 8 GB solo con IQ1_S/IQ1_M y contexto muy corto, lo que degrada calidad de forma apreciable.
- Opciones de despliegue: llama.cpp (referencia principal para estos GGUF), Ollama, LM Studio, KoboldCpp y SillyTavern como cliente conectado a un backend llama.cpp; los ficheros estan marcados como `endpoints_compatible`. vLLM y TGI necesitarian los pesos bfloat16 del modelo base original, no los GGUF.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se identifican en la informacion disponible alternativas cuantificadas directamente comparables (variante GGUF de un modelo de rol de ~31 B). A continuacion se aportan referencias genericas de la misma categoria, solo con datos verificables de estos repositorios; el resto de valores se marca como no disponible.

| Modelo | Parametros | Formato | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF (este) | ~30,7 B | GGUF (23 variantes + imatrix) | apache-2.0 | Rol y escritura creativa sin filtros, LoRA fusionada | Hugging Face, 8.686 descargas |
| Gemma-4-31B-Heretic-RP-Vore-v1-GGUF (mradermacher) | ~30,7 B | GGUF estatico | apache-2.0 | Mismo modelo, cuantizaciones sin imatrix | Hugging Face |
| applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1 | ~30,7 B | bfloat16 | apache-2.0 | Modelo base de esta cuantizacion | Hugging Face |
| Gemma-4-31B original | ~31 B | bfloat16 | licencia de Gemma (no disponible en la informacion) | Modelo general con alineacion | Google |
| Modelos GGUF de rol de 7-8 B | ~7-8 B | GGUF | variable | Rol ligero, menor fidelidad de personaje | Hugging Face (datos concretos no disponibles) |

## Limitaciones y advertencias

- Contenido no apto para todo publico: etiquetas `nsfw`, `vore` y `not-for-all-audiences`; no debe desplegarse en productos orientados a usuarios generales ni a menores sin filtros y moderacion adicional.
- Alineacion eliminada de forma deliberada: el ajuste `heretic` reduce los rechazos, por lo que es probable que el modelo responda a peticiones con contenido legalmente sensible o inseguro; en produccion exige clasificadores de entrada/salida y revision de politicas.
- Sesgos: no se documentan analisis de sesgo; los modelos de rol afinados sobre datasets de ficcion suelen reproducir estereotipos de personaje y de genero, por lo que requieren evaluacion propia.
- Riesgo de alucinacion: como todo modelo generativo conversacional, puede inventar tramas, citas y hechos; no es adecuado para consultas factuales sin verificacion.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no esta publicada en la informacion disponible; conviene fijar un limite conservador y monitorizar la degradacion de coherencia en conversaciones largas.
- Cuantizaciones extremas: las variantes IQ1, IQ2 y Q2_K (7,3-12,0 GB) degradan perceptiblemente la calidad; la propia model card califica IQ1_S como "for the desperate" y Q2_K_S como "very low quality". Para uso real conviene Q4_K_M o superior.
- Licencia: el repositorio declara apache-2.0, pero al derivar de Gemma-4 conviene verificar que los terminos del modelo original permitan el uso comercial de este derivado; la ficha no contiene esa verificacion.
- Tamano del repo: 334,8 GB por el conjunto de 25 ficheros; descargar solo la cuantizacion necesaria para no saturar discos.
- Sin benchmark: no hay evidencias cuantitativas de calidad frente al Gemma-4-31B original ni frente a otros modelos de rol; cualquier afirmacion comparativa exigiria evaluacion propia.

## Enlaces

- Repositorio principal: https://huggingface.co/mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF
- Modelo base (applesauce33): https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Vision general y lista de descargas: https://hf.tst.eu/model#Gemma-4-31B-Heretic-RP-Vore-v1-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
