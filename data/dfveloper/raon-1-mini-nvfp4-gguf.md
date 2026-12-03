# DFveloper/Raon-1-mini-nvfp4-gguf

## Resumen

Raon-1 mini es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disenado y entrenado desde cero por KRAFTON AI, presentado como parte de la familia abierta Raon bajo licencia Apache 2.0. Con 28,8 mil millones de parametros totales y solo 4,3 mil millones activos por token, ofrece un equilibrio entre capacidad y eficiencia computacional, con un enfoque declarado en conversacion en coreano y tareas agenticas. La ficha que nos ocupa, `DFveloper/Raon-1-mini-nvfp4-gguf`, es una conversion a formato GGUF para llama.cpp realizada por un tercero (DFveloper) a partir de los pesos BF16 del checkpoint original.

El modelo emplea una arquitectura hibrida que combina 18 capas de Raon Delta Attention (RDA) con 7 capas de Gated MLA, lo que reduce drasticamente el coste de cache KV en contextos largos: solo las capas MLA mantienen cache, aproximadamente 8 KiB por token en BF16. Soporta de forma nativa hasta 262.144 tokens de contexto y dispone de un modo de razonamiento integrado con seis niveles de esfuerzo seleccionables por peticion.

La relevancia de esta publicacion concreta reside en que facilita el despliegue local del modelo en llama.cpp, incluyendo cuantizaciones NVFP4 que, segun el autor, permiten inferencia con contexto completo de 256K en 20 GiB de VRAM. Es importante senalar que el repositorio original esta sujeto a un formulario de acceso (gated), mientras que esta conversion GGUF se distribuye abiertamente bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (18 capas Raon Delta Attention + 7 capas Gated MLA) |
| Parametros totales | 28,8B |
| Parametros activos | 4,3B (6 expertos enrutados + 1 compartido de 128) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | NVFP4, MXFP8 (repo original); GGUF con Q6_K y menores cuantizados con imatrix |
| Idiomas soportados | Coreano, ingles, japones, chino, espanol, frances y tailandes |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); original en safetensors BF16/MXFP8/NVFP4 |

## Arquitectura y entrenamiento

Raon-1 mini es un transformer MoE hibrido de 25 capas con un tamano oculto de 2.560 y 40 cabezas de atencion. La innovacion principal es la Raon Delta Attention (RDA), que desacopla las puertas de borrado y escritura de Kimi Delta Attention para mejorar el rendimiento en contexto largo. Dieciocho de las 25 capas usan RDA con estado de tamano fijo, mientras que las 7 restantes emplean Gated MLA (Multi-head Latent Attention) con cache KV. El modelo prescinde de codificacion posicional (NoPE) y utiliza una capa Raon-mHC que reduce el coste computacional de las hyper-connections con restriccion de variedad de DeepSeek, acelerando el entrenamiento. El enrutamiento MoE activa 6 de 128 expertos mas uno compartido por token, con un tamano intermedio de experto de 1.088.

El modelo fue entrenado desde cero por KRAFTON AI sobre un dataset multilingue que cubre coreano, ingles, japones, chino, espanol, frances y tailandes. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se proporciona un modelo draft DFlash2 para decodificacion especulativa, lo que acelera la inferencia. La cuantizacion GGUF de esta ficha se genero a partir de los pesos BF16, con los expertos enrutados almacenados en MXFP8 en el repo principal y las cuantizaciones Q6_K e inferiores ajustadas con importance matrix (imatrix).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento integrado y seis niveles de esfuerzo (`none`, `low`, `medium`, `high`, `xhigh`, `max`) seleccionables por peticion.
- Razonamiento matematico y cientifico de alto nivel (puntuaciones declaradas de 96,7 en AIME 2026, 87,1 en HMMT Feb 2026 y 86,0 en GPQA Diamond).
- Conversacion multi-turno y busqueda, con resultados destacados en MultiChallenge (64,9) y BrowseComp Plus (55,9) frente a modelos MoE comparables.
- Ejecucion de agentes y tool calling para flujos agenticos, con soporte declarado para Hermes Agent, Pi y OpenCode.
- Capacidades multilingues en siete idiomas, con rendimiento especialmente fuerte en coreano y solido en ingles.
- Soporte de decodificacion especulativa mediante el modelo draft DFlash2.
- Inferencia eficiente en memoria gracias a los formatos MXFP8 y NVFP4 (contexto completo de 256K en 20 GiB de VRAM).

## Casos de uso

- Atencion al cliente automatizada en coreano e ingles: el modelo puede gestionar conversaciones multi-turno largas gracias a su ventana de 262.144 tokens y a su buen rendimiento en MultiChallenge, manteniendo coherencia en dialogos extensos.
- Agentes autonomos con tool calling: integrable en frameworks como Hermes Agent u OpenCode para tareas de varios pasos que requieren invocar funciones externas, busqueda web o APIs, aprovechando su soporte nativo de function calling.
- Asistente de razonamiento matematico y cientifico: con el nivel de esfuerzo `max` puede resolver problemas de competicion (AIME, HMMT) y preguntas de nivel doctorado (GPQA), util para tutoria o verificacion de razonamientos.
- Busqueda aumentada y sintesis de documentos largos: su contexto de 256K permite procesar informes, expedientes o bases de codigo extensas y responder con citas, especialmente en escenarios de BrowseComp.
- Despliegue local en estaciones de trabajo: las cuantizaciones NVFP4 y GGUF permiten ejecutar el modelo en una GPU consumer de gama alta o en un servidor con 20 GiB de VRAM, manteniendo el contexto completo para prototipado y privacidad de datos.
- Generacion de codigo y tareas de ingenieria de software: con SWE-Verified en su repertorio de benchmarks, puede emplearse en pipelines de CI/CD para revision de parches, generacion de tests o asistencia en repositorios.
- Traduccion y localizacion multilingue: cubre espanol, frances, japones, chino y tailandes, adecuado para equipos que necesitan un unico modelo para varios mercados.

## Benchmarks y rendimiento

| Benchmark | Raon-1 mini |
|---|---|
| AIME 2026 | 96,7 |
| HMMT Feb 2026 | 87,1 |
| GPQA Diamond | 86,0 |
| MultiChallenge | 64,9 |
| BrowseComp Plus | 55,9 |

La model card menciona comparaciones frente a Qwen3.6 35B-A3B, Gemma 4 26B-A4B, Flint (40B-A2.5B) e Inkling 2 Mini, pero no se proporcionan los valores numericos de esos modelos en la informacion disponible. Tampoco se detallan resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: segun el autor, el formato NVFP4 permite inferencia con contexto completo de 256K en 20 GiB de VRAM. Las cuantizaciones GGUF Q6_K e inferiores reducen aun mas el footprint, aunque el tamano exacto por archivo no se detalla en la informacion disponible.
- GPU recomendadas: para NVFP4 y contexto completo, GPUs con al menos 20-24 GiB (RTX 4090, RTX 5090, L40S, A100 40GB, H100). Para cuantizaciones GGUF mas agresivas, es plausible su uso en GPUs consumer de 12-16 GiB, aunque no se confirma en la informacion proporcionada.
- Cabe en GPU consumer: si, en tarjetas de gama alta con 20 GiB o mas para NVFP4 a contexto completo; para contextos reducidos o cuantizaciones menores, en GPUs de 12-16 GiB.
- Opciones de despliegue: llama.cpp (formato GGUF de esta ficha), vLLM (safetensors NVFP4/MXFP8 del repo original), y potencialmente Ollama u otros frontends compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con DFlash2 deberia mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Raon-1 mini | 28,8B | 4,3B | 262.144 | Apache 2.0 | MoE hibrida RDA+MLA, foco coreano/agentico |
| Qwen3.6 35B-A3B | 35B | 3B | no disponible | no disponible | Comparado en la model card; sin cifras publicadas aqui |
| Gemma 4 26B-A4B | 26B | 4B | no disponible | no disponible | Comparado en la model card; sin cifras publicadas aqui |
| Flint | 40B | 2,5B | no disponible | no disponible | Comparado en la model card; sin cifras publicadas aqui |

Los datos de rendimiento comparativo no se incluyen numericamente en la informacion disponible; solo se indica que Raon-1 mini lidera en MultiChallenge y BrowseComp Plus frente a estos modelos.

## Limitaciones y advertencias

- El repositorio original (`KRAFTON/Raon-1-mini`) esta sujeto a un formulario de acceso (gated); esta conversion GGUF de terceros se distribuye bajo Apache 2.0, pero conviene verificar la procedencia y los terminos del modelo base antes de uso comercial.
- La model card no detalla sesgos conocidos, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo y toxicidad.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de busqueda y sintesis de documentos largos; se recomienda verificacion humana en produccion.
- Aunque soporta espanol, el foco declarado es coreano e ingles; el rendimiento en espanol no se cuantifica en los benchmarks publicados.
- El rendimiento en contexto muy largo (256K) puede degradarse en la practica pese a la ventana nominal; no se aportan datos de evaluacion especificos de long-context.
- La conversion GGUF la realiza un tercero (DFveloper), no KRAFTON; posibles diferencias de calidad respecto al checkpoint original en BF16/NVFP4.
- No se publican cifras de latencia ni throughput, lo que limita la planificacion de capacidad en produccion.
- El modelo tiene 0 likes y no hay evidencia de validacion comunitaria extensa en el momento de la ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DFveloper/Raon-1-mini-nvfp4-gguf
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Homepage KRAFTON AI: https://krafton.ai/en/
- Perfil Hugging Face KRAFTON: https://huggingface.co/KRAFTON
- Playground Raon-1 mini: https://raon-console.krafton.ai/playground/guest
- X (Twitter) KRAFTON AI: https://x.com/Krafton_AI
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
