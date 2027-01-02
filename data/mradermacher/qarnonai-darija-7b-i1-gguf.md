# mradermacher/Qarnonai-Darija-7B-i1-GGUF

## Resumen

Qarnonai-Darija-7B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Qarnonai-Darija-7B, un modelo conversacional de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) afinado para dariya, el arabe marroqui, junto con arabe estandar e ingles. El modelo original lo desarrolla mohammedqarnuon y las cuantizaciones las publica mradermacher, conocedor habitual de este tipo de artefactos en el Hub.

El modelo parte de una base de la familia Qwen (segun las etiquetas de la model card) y se ha entrenado o afinado con el dataset GemMaroc/TULU-3-50k-darija-english, orientado a conversaciones bilingues dariya-ingles. Su relevancia radica en cubrir un nicho linguistico poco atendido: el dariya escrito en alfabeto arabe, con 50.000 ejemplos de conversacion y una ventana de contexto no documentada en la informacion disponible.

Esta ficha describe la variante i1-GGUF, que ofrece cuantizaciones ponderadas con matriz de importancia (imatrix) para ejecucion local en llama.cpp y derivados. El repositorio ocupa 29,9 GB en total y recoge un rango amplio de cuantizaciones, desde IQ1_S hasta Q6_K, ademas del fichero imatrix para generar cuantizaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun etiquetas; detalles no disponibles) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1/imatrix: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_S, IQ3_XS, IQ4_NL |
| Idiomas soportados | ar, ary, en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Qarnonai-Darija-7B emplea una arquitectura transformer de aproximadamente 7,6 mil millones de parametros, coherente con la familia Qwen que aparece en las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, tipo de normalizacion ni si se emplea GQA o atencion completa.

El entrenamiento del modelo base se asocia al dataset GemMaroc/TULU-3-50k-darija-english, con 50.000 ejemplos conversacionales en dariya e ingles. No hay informacion publicada en los materiales disponibles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o Instruction Tuning adicional. Las cuantizaciones i1-GGUF de mradermacher se generan mediante cuantizacion ponderada con imatrix, una tecnica que ajusta la precision de cada tensor segun su importancia estadistica medida sobre un corpus de calibracion, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en dariya (arabe marroqui) y arabe estandar.
- Comprension y generacion en ingles, segun los idiomas declarados (ar, ary, en).
- Dialogo multi-turno, dado el caracter conversacional del dataset de ajuste.
- Traduccion implicita entre dariya e ingles, por el formato bilingue del dataset de entrenamiento.
- Capacidades heredadas de la base Qwen: generacion de codigo, razonamiento basico y matematicas (no verificadas en la informacion disponible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido (thinking) ni etiquetas think.
- No se documenta soporte multimodal (vision, audio).

## Casos de uso

- Atencion al cliente en Marruecos: el modelo puede gestionar conversaciones en dariya con usuarios locales, un caso de uso apenas cubierto por modelos generalistas, reduciendo la necesidad de intermediarios humanos para consultas frecuentes.
- Chatbots de comercio electronico: integracion en tiendas online orientadas al mercado marroqui para responder en la lengua vernacula a preguntas sobre pedidos, envios y devoluciones.
- Aplicaciones de mensajeria en dialecto: el modelo puede alimentar asistentes integrados en aplicaciones de mensajeria que atiendan en dariya escrita en alfabeto arabe, con la ventaja de ejecutarse localmente en GGUF.
- Traduccion asistida dariya-ingles: el formato bilingue del dataset permite usarlo para traduccion informal en flujos de traduccion asistida, revisando posteriormente el resultado con hablantes nativos.
- Generacion de contenido en medios locales: redaccion de borradores de posts o respuestas en dariya para medios y creadores de contenido marroquies.
- Procesamiento de datos anotados en dariya: como generador de ejemplos sinteticos o parafraseos para aumentar datasets de entrenamiento en dariya, aprovechando su ajuste especifico al dominio.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (3,1 GB) y Q4_K_S (4,6 GB) permiten ejecutar el modelo en portatiles o equipos de sobremesa sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de cada cuantizacion en el repo):
  - i1-Q2_K: 3,1 GB (requiere ~4 GB de VRAM o RAM).
  - i1-IQ3_M: 3,7 GB (requiere ~4-5 GB).
  - i1-Q4_K_S: 4,6 GB (requiere ~5-6 GB).
  - Cuantizaciones mayores (Q5_K_M, Q6_K) y el modelo base en fp16: no se proporciona tamano exacto, pero el repo completo ocupa 29,9 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM puede ejecutar Q4_K_S con holgura; RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores ejecutan cuantizaciones de mayor calidad. GPU de datacenter (A100, H100) no son necesarias para un modelo de ~7,6 B.
- Compatibilidad con GPU consumer: si, el modelo cabe en GPU consumer con cuantizaciones Q2_K a Q4_K_S; incluso puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui con backend llama.cpp, y servidores compatibles con la API de Ollama/llama-server. El repositorio incluye endpoints_compatible, lo que sugiere compatibilidad con APIs de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qarnonai-Darija-7B-i1-GGUF | ~7,6 B | no disponible | ar, ary, en | no disponible | GGUF imatrix en HF |
| Qarnonai-Darija-7B (base) | ~7,6 B | no disponible | ar, ary, en | no disponible | safetensors/transformers en HF |
| Qarnonai-Darija-7B-GGUF (estaticas) | ~7,6 B | no disponible | ar, ary, en | no disponible | GGUF estatico en HF |
| Otros modelos arabe/dariya de ~7 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion en los materiales proporcionados para identificar modelos comparables de otros autores especializados en dariya. Las alternativas mas directas dentro del propio ecosistema son la version base y las cuantizaciones estaticas del mismo modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la pagina del modelo base antes de desplegarlo en produccion.
- Sesgos conocidos: no documentados; al entrenarse con un dataset conversacional de 50.000 ejemplos, los sesgos de ese dataset pueden reflejarse en las respuestas.
- Riesgo de alucinacion: presente, como en cualquier modelo de ~7 B sin datos de evaluacion publicados; la ausencia de benchmarks impide cuantificarlo.
- Cobertura linguistica limitada a ar, ary y en; el rendimiento en arabe estandar probablemente sea inferior al de modelos entrenados especificamente para fusha.
- El dariya tiene variantes dialectales y una ortografia no estandarizada; la calidad puede variar segun la region y la forma de escribir del usuario.
- Longitud de contexto no documentada: no se recomienda asumir ventanas largas en produccion sin verificarlo con el modelo base.
- Capacidades no verificadas: el soporte de tool calling, codigo o razonamiento complejo se desconoce; las etiquetas de la familia Qwen no garantizan que esas capacidades se conserven tras el ajuste.
- Cuantizaciones muy agresivas (IQ1_S, IQ2_S) degradan notablemente la calidad; para produccion se recomienda Q4_K_S o superior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Qarnonai-Darija-7B-i1-GGUF
- Modelo base: https://huggingface.co/mohammedqarnuon/Qarnonai-Darija-7B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qarnonai-Darija-7B-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Qarnonai-Darija-7B-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset de ajuste (referenciado en la model card): no disponible como enlace directo en los materiales proporcionados
