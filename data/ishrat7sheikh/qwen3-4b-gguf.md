# Ishrat7sheikh/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es la version cuantizada en formato GGUF de Qwen3-4B, un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin contar los embeddings) desarrollado por el equipo Qwen de Alibaba Cloud. Este repositorio concreto, publicado por el usuario Ishrat7sheikh, redistribuye el modelo base Qwen/Qwen3-4B en cuantizaciones GGUF (q4_K_M, q5_0, q5_K_M, q6_K y q8_0) pensadas para inferencia local con llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo resuelve el problema de ejecutar un LLM de calidad razonable en hardware de consumo: con 4.000 millones de parametros y una ventana nativa de 32.768 tokens (ampliable a 131.072 mediante YaRN), ofrece un equilibrio entre huella de memoria y capacidades de razonamiento, generacion de codigo y soporte de agentes. Su rasgo diferencial es el cambio dinamico entre modo de pensamiento y modo directo dentro de un mismo modelo, controlable por turno con las etiquetas think, junto con soporte declarado de mas de 100 idiomas y dialectos.

Es relevante ahora porque Qwen3 es la generacion mas reciente de la familia Qwen (publicada en 2025) y su version 4B cuantizada en GGUF permite desplegar localmente un modelo con capacidades de razonamiento y tool calling sin depender de APIs en la nube, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Causal Language Model) con GQA |
| Parametros totales | 4.022.468.096 (~4.0B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card); campo de idiomas del Hub no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); modelo base Qwen/Qwen3-4B en safetensors |

## Arquitectura y entrenamiento

Qwen3-4B es un transformer causal denso de 36 capas con atencion de consultas agrupadas (GQA), con 32 cabezas para las consultas y 8 para las claves/valores, lo que reduce el coste de memoria de la cache KV frente a la atencion multi-cabeza completa. El modelo tiene 4.000 millones de parametros totales, de los cuales 3.600 millones no corresponden a embeddings. El proceso de entrenamiento incluye pretraining y post-training segun la model card, pero el numero exacto de tokens de entrenamiento, la composicion del dataset y si se emplearon tecnicas concretas de RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion principal de la familia Qwen3 es el soporte de conmutacion sin friccion entre modo de pensamiento (razonamiento explicito con etiquetas think, orientado a logica compleja, matematicas y codigo) y modo directo (dialogo general eficiente) dentro del mismo modelo, seleccionable por turno mediante las directivas `/think` y `/no_think`. Ademas, la model card documenta capacidades de integracion con herramientas externas en ambos modos y una mejora significativa en razonamiento respecto a QwQ y a los modelos instruct de Qwen2.5. Para contextos superiores a 32.768 tokens se recomienda escalado RoPE estatico con YaRN (factor 4 para alcanzar 131.072), con la advertencia de que puede degradar el rendimiento en textos cortos si se activa innecesariamente.

## Capacidades

- Generacion de texto en modo conversacional multi-turno, con alineacion orientada a preferencias humanas (escritura creativa, role-play, seguimiento de instrucciones).
- Razonamiento explicito en modo pensamiento: logica, matematicas y resolucion de problemas complejos mediante cadena de pensamiento.
- Generacion y razonamiento sobre codigo en ambos modos.
- Tool calling y function calling: integracion precisa con herramientas externas, tanto en modo pensamiento como en modo directo.
- Capacidades de agente y razonamiento multi-paso: la model card destaca rendimiento lider entre modelos abiertos en tareas complejas basadas en agentes.
- Multilingue: soporte declarado de mas de 100 idiomas y dialectos, con seguimiento de instrucciones y traduccion.
- Modo de pensamiento conmutable por turno mediante las etiquetas think o las directivas `/think` y `/no_think`.
- Capacidades de vision y audio: no disponibles en la informacion proporcionada.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).

## Casos de uso

- Asistentes conversacionales locales en hardware de consumo: el modelo cabe en GPU de gama media con cuantizacion q4_K_M o q5_K_M y ofrece dialogo multi-turno con 32.768 tokens de contexto nativo, suficiente para conversaciones largas con historial extenso.
- Generacion de codigo en entornos de desarrollo local: los 4B parametros cuantizados en q8_0 corren en tarjetas consumer y el modo pensamiento mejora tareas de programacion; puede integrarse como autocompletado o asistente en editores via servidor compatible con llama.cpp.
- Agentes con tool calling: la model card documenta integracion con herramientas externas; con etiquetas think moderadas y definiciones de funciones se pueden construir agentes que consulten APIs, busquen en bases de datos o ejecuten tareas encadenadas.
- Analisis de documentos largos: con YaRN configurado a factor 4 se alcanzan 131.072 tokens, util para resumir contratos extensos, procesar articulos de investigacion o auditar codigo de repositorios de tamano medio.
- Traduccion y procesamiento multilingue: con mas de 100 idiomas declarados, sirve para clasificacion de texto, traduccion asistida o normalizacion de contenido en varias lenguas sin modelos por idioma.
- Resolucion de problemas matematicos y logicos educativos: el modo pensamiento emite razonamiento paso a paso; util en tutores automaticos donde se necesita explicar el proceso y no solo la respuesta.
- Backend de aplicaciones con requisitos de privacidad: al ejecutarse 100% en local con Apache 2.0, encaja en despliegues con datos sensibles donde no se permite enviar prompts a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card remite al blog de Qwen3, al repositorio de GitHub y a la documentacion oficial para consultar evaluaciones detalladas y requisitos de hardware, pero no incluye numeros concretos de MMLU, HumanEval, GSM8K ni otros benchmarks en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos GGUF, sin contar cache KV): q4_K_M aproximadamente 2,5-3 GB; q5_0 y q5_K_M aproximadamente 3-3,5 GB; q6_K aproximadamente 3,5-4 GB; q8_0 aproximadamente 4,5-5 GB. El repositorio completo ocupa 15,8 GB porque contiene todas las cuantizaciones.
- Cache KV: con GQA (8 cabezas KV) el coste es reducido; para 32.768 tokens en fp16 se estiman alrededor de 2-4 GB adicionales segun configuracion, suma que hay que tener en cuenta para contexto largo.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) puede ejecutar las cuantizaciones q4-q8 con contexto nativo completo. En A100, H100 o L40S se ejecuta con holgura, util para mayor concurrencia o contexto de 131.072 tokens.
- Cabe en CPU: si, con llama.cpp o Ollama las cuantizaciones q4_K_M y q5_K_M funcionan razonablemente en CPU con 8-16 GB de RAM, aunque con latencia alta.
- Opciones de despliegue: llama.cpp (recomendado por la model card, con `--jinja`, `-ngl 99`, `-fa`), Ollama (`ollama run hf.co/Qwen/Qwen3-4B-GGUF:Q8_0`), y cualquier motor compatible con GGUF. Para el modelo base en safetensors se podria usar vLLM o TGI, aunque la model card no lo documenta para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card remite a la documentacion de Qwen para datos de rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF (este) | 4.0B | 32.768 (131.072 con YaRN) | Apache 2.0 | GGUF en este repo; base en Hugging Face | Modo pensamiento conmutable, 100+ idiomas, tool calling |
| Qwen/Qwen3-4B-GGUF (oficial) | 4.0B | 32.768 (131.072 con YaRN) | Apache 2.0 | GGUF oficial de Qwen | Mismo modelo base, repo oficial con mas traccion |
| Qwen3-8B-GGUF | 8.2B | 32.768 nativos | Apache 2.0 | GGUF | Misma familia, mas calidad al doble de huella |
| Qwen2.5-3B-Instruct | 3.1B | 32.768 | Apache 2.0 | safetensors y GGUF | Generacion anterior sin modo pensamiento separado |

La comparativa con modelos de otras familias (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) no esta disponible en la informacion proporcionada, por lo que no se incluyen datos de rendimiento cruzado.

## Limitaciones y advertencias

- La decodificacion voraz (greedy) esta explicitamente desaconsejada por la model card: provoca degradacion de rendimiento y repeticiones infinitas. En modo pensamiento usar Temperature=0.6, TopP=0.95, TopK=20, PresencePenalty=1.5; en modo directo Temperature=0.7, TopP=0.8.
- En modelos cuantizados se recomienda fijar presence_penalty=1.5 para suprimir repeticiones; valores altos pueden causar mezcla de idiomas y ligera perdida de rendimiento.
- El escalado YaRN estatico implementado en los frameworks abiertos puede degradar el rendimiento en textos cortos si se activa sin necesidad; solo debe configurarse si la aplicacion requiere contextos largos.
- Riesgo de alucinacion: no se han publicado tasas especificas en la informacion disponible, pero es un riesgo general de los LLM de 4B parametros, especialmente en tareas de conocimiento factual.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; se debe cumplir con los terminos de la licencia del modelo base Qwen/Qwen3-4B.
- El repositorio es una redistribucion de terceros (Ishrat7sheikh) con 0 descargas y 0 likes en el momento de la consulta; para produccion se recomienda verificar la integridad de los ficheros GGUF o usar el repositorio oficial Qwen/Qwen3-4B-GGUF.
- Los campos de idiomas del Hub no estan cumplimentados en este repositorio; el dato de "100+ idiomas" procede de la model card del modelo base.
- El contenido del campo README de esta ficha proviene del autor del repo y describe principalmente el modelo base Qwen3; la model card de este repositorio concreto no documenta pruebas propias de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ishrat7sheikh/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio oficial GGUF de Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Guia llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Guia Ollama: https://qwen.readthedocs.io/en/latest/run_locally/ollama.html
- Chat de Qwen: https://chat.qwen.ai/
- Paper de YaRN (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- llama.cpp: https://github.com/ggerganov/llama.cpp
