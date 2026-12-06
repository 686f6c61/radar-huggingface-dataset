# mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Uncensored-Abliterated, publicado por el usuario dongfangshuo, y cuantizado por mradermacher, un conocido generador de cuantizaciones GGUF de la comunidad. Se trata de una variante "abliterated" y "uncensored" de un supuesto modelo Qwen4 de arquitectura MoE (mezcla de expertos), disenada para eliminar los mecanismos de rechazo y alineacion del modelo original, orientada a generacion creativa sin filtros, roleplay y tareas donde la moderacion estandar resulta limitante.

El modelo parte de una arquitectura de tipo transformer con mezcla de expertos, con un total de 56.376.690.560 parametros segun los pesos en safetensors (aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos, existe una discrepancia entre ambas cifras que conviene tener en cuenta). Incorpora capacidades multimodales (vision) mediante el fichero mmproj, modo de razonamiento (thinking) y soporte para doce idiomas, incluyendo el castellano.

La relevancia de esta ficha reside en que permite ejecutar un modelo de gran tamano en hardware de consumo gracias a las cuantizaciones GGUF, que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB). No obstante, al tratarse de un modelo derivado, sin benchmarks publicados y con implicaciones eticas y legales derivadas de su naturaleza "uncensored", su uso en produccion requiere una evaluacion cuidadosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (vision) |
| Parametros totales | 56.376.690.560 (segun safetensors); nomenclatura del modelo: 35B |
| Parametros activos | Aproximadamente 3B (segun nomenclatura "A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que indican un transformer con mezcla de expertos (MoE) y capacidades multimodales. La nomenclatura "35B-A3B" sugiere un modelo de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque los pesos en safetensors declaran 56.376 millones de parametros totales, lo que introduce una discrepancia no resuelta en la informacion proporcionada. El modelo incluye un componente de vision (mmproj) que permite el procesamiento de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La naturaleza "abliterated" implica una modificacion de los pesos para eliminar direcciones de rechazo, y "uncensored" indica la ausencia de filtros de seguridad, pero no se documenta la metodologia concreta empleada. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y contenido sin restricciones de moderacion.
- Modo de razonamiento (thinking), segun las etiquetas de la model card.
- Procesamiento multimodal de imagenes mediante el fichero mmproj (Q8_0 o f16).
- Soporte multilingue en doce idiomas: ingles, chino, japones, coreano, arabe, castellano, frances, ruso, italiano, hindi, tailandes y vietnamita.
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmado.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta explicitamente orientado a roleplay y carece de filtros de moderacion, lo que lo hace adecuado para ficcion sin restricciones y personajes con personalidad marcada en conversaciones multi-turno.
- Generacion creativa sin censura: util para escritura de guiones, novelas o contenido adulto donde los modelos alineados rechazan peticiones, gracias a su naturaleza "abliterated".
- Analisis de imagenes en local: mediante el fichero mmproj y una cuantizacion Q4_K_M, permite describir o interpretar imagenes en hardware de consumo sin depender de APIs externas.
- Asistente multilingue: con soporte para doce idiomas, puede emplearse en tareas de traduccion o atencion al cliente en mercados diversos, aunque la calidad por idioma no esta documentada.
- Investigacion sobre alineacion y seguridad: sirve como caso de estudio para analizar el comportamiento de modelos sin filtros y comparar con sus contrapartes alineadas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (25,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 24-48 GB mediante llama.cpp u Ollama.
- Prototipado de agentes conversacionales: para pruebas internas donde la moderacion no es requisito, aunque la ausencia de benchmarks hace recomendable validar el rendimiento antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26 GB para Q2_K, 35-37 GB para Q4_K_S/Q4_K_M, 41-42 GB para Q5_K, 52 GB para Q6_K y 60 GB para Q8_0; anadir 0,7-1,0 GB si se usa el componente de vision (mmproj).
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0); A100 40 GB, RTX A6000 48 GB o dos RTX 4090 para Q4/Q5.
- Cabe en GPU de consumo: Q2_K y Q3_K_S podrian ejecutarse en una RTX 4090 (24 GB) solo con offloading parcial a RAM; las cuantizaciones Q4 en adelante requieren multiples GPU o offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated (este) | ~35B (56,4B en safetensors) | no disponible | Apache 2.0 | GGUF | Variante sin censura, multimodal |
| Modelo base Qwen4-35B-A3B (supuesto) | ~35B | no disponible | no disponible | safetensors | Version alineada original |
| dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated | ~35B (56,4B en safetensors) | no disponible | Apache 2.0 | safetensors | Modelo base de esta cuantizacion |

No se dispone de datos de benchmarks ni de modelos comparables alternativos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "uncensored" y "abliterated", carece de filtros de seguridad: puede generar contenido danino, ofensivo o ilegal sin restricciones, lo que supone un riesgo relevante en produccion.
- Riesgo elevado de alucinacion, agravado por la ausencia de benchmarks que validen su fiabilidad.
- Discrepancia entre los parametros declarados en safetensors (56,4B) y la nomenclatura del modelo (35B-A3B), lo que puede afectar a la planificacion de recursos.
- Longitud de contexto no documentada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- La calidad por idioma no esta verificada; el soporte del castellano se declara pero no se cuantifica.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin moderacion puede acarrear responsabilidades legales y de cumplimiento normativo.
- No hay cuantizaciones ponderadas (imatrix) disponibles segun el autor, lo que puede reducir la calidad frente a alternativas con imatrix.
- Modelo derivado de un autor no verificado (dongfangshuo); la procedencia y el proceso de entrenamiento no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
