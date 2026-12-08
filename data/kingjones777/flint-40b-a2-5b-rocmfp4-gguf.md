# kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 40B-A2.5B-ROCmFP4-GGUF es una cuantizacion en 4 bits (formato ROCmFP4) del modelo RecursiveSI/flint, un Mixture of Experts (MoE) de 39.785.299.488 parametros totales con aproximadamente 2.500 millones de parametros activos por token, orientado a tareas de codigo y agentes. Lo publica el usuario kingjones777 y esta empaquetado especificamente para hardware AMD Ryzen AI Max+ 395 "Strix Halo" (arquitectura gfx1151) bajo ROCm 7.2.4 y memoria unificada de 128 GiB. El repositorio incluye ademas la variante Flint 1.1 (RecursiveSI/flint-v1.1), con la misma arquitectura y base preentrenada pero un post-entrenamiento nuevo, y una conversion GGUF en BF16 sin perdida.

La relevancia del modelo reside en su formato: es una de las pocas distribuciones en ROCmFP4 pensadas para aceleradores integrados AMD, con tipos de tensor propios y un runtime especifico (Super ROC 0.22.7 o superior). El autor documenta mediciones reales de velocidad de prompt y generacion sobre un unico equipo, con y sin decodificacion especulativa mediante el drafter DFlash2, lo que permite evaluar el rendimiento en produccion sobre hardware de consumo profesional.

La licencia es Apache 2.0 y el pipeline es text-generation. El modelo base esta etiquetado como MoE con capacidades de coding, agent y tool-calling. No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks de calidad en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, arquitectura `flint` |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 65.536 tokens (configurado con `--context 65536` en el runtime); 40.960 con la receta por defecto |
| Tipos de cuantizacion | ROCmFP4 4 bits (Q4_0-ROCmFP4-COHERENT-PAS); tambien GGUF BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCmFP4 y BF16) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 39,8B parametros totales y unos 2,5B activos por token, lo que permite un coste de computo por token muy inferior al de un modelo denso del mismo tamano. La arquitectura se identifica como `flint` en el runtime Super ROC, que implementa tipos de tensor ROCmFP4 especificos para GPU AMD gfx1151. El repositorio ofrece dos artefactos: la cuantizacion ROCmFP4 de 4 bits y una conversion GGUF en BF16 descrita como sin perdida.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Flint 1.1 comparte arquitectura y base preentrenada con Flint, diferenciandose unicamente por un post-entrenamiento nuevo. La innovacion tecnica destacable del ecosistema es la decodificacion especulativa con el drafter DFlash2 (Q8_0, 433.467.072 bytes), que verifica cada token propuesto contra el siguiente token del modelo principal: el autor reporta respuestas greedy identicas con y sin drafter en 12 de 12 peticiones por fichero. El runtime incorpora ademas `--prompt-lookup` y `--recipe tuned` para optimizar la velocidad.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Generacion de codigo, segun la etiqueta `coding` de la model card.
- Razonamiento multi-paso orientado a agentes (etiqueta `agent`).
- Tool calling y function calling (etiqueta `tool-calling`).
- Soporte de contexto largo: hasta 65.536 tokens con la configuracion recomendada.
- Decodificacion especulativa mediante drafter externo DFlash2 para acelerar la generacion.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en un IDE o CLI sobre un Ryzen AI Max+ 395 con 128 GiB de memoria unificada, generando codigo a 70 tok/s con prompts cortos y manteniendo contexto de hasta 65K tokens para repositorios medianos.
- Agente de automatizacion con tool calling: su etiqueta `agent` y el soporte de function calling permiten construir pipelines que invocan APIs, ejecutan comandos y encadenan pasos, con la ventaja de que el MoE activa solo ~2,5B parametros por token y reduce el coste de inferencia.
- Servicio de atencion al cliente multi-turno: la ventana de 65.536 tokens permite mantener historiales largos de conversacion sin truncar, y la decodificacion especulativa acelera las respuestas en prompts de hasta 2K tokens (hasta un 36,2 % mas rapido segun el autor).
- Procesamiento de documentos largos: con 65K de contexto el modelo puede resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Desarrollo sobre hardware AMD de escritorio: el formato ROCmFP4 y el runtime Super ROC estan pensados para desplegar el modelo en estaciones de trabajo con GPU integrada AMD, sin necesidad de GPU discretas tipo A100 o H100.
- Evaluacion e investigacion de cuantizacion: investigadores pueden comparar el comportamiento del modelo en ROCmFP4 frente a la conversion BF16 sin perdida incluida en el mismo repositorio, con mediciones de velocidad reproducibles documentadas por el autor.
- Prototipado de agentes autonomos en local: la combinacion de bajo coste por token, tool calling y contexto largo permite iterar sobre flujos de agentes sin depender de APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo documenta mediciones de velocidad de inferencia sobre un Ryzen AI Max+ 395 con ROCm 7.2.4, con prompts de 832 a 32.626 tokens y 256 tokens generados por peticion:

| Tokens de prompt | Flint 1.1: prompt (tok/s) | Flint 1.1: generacion (tok/s) | Flint: prompt (tok/s) | Flint: generacion (tok/s) |
|---:|---:|---:|---:|---:|
| 832 a 857 | 2.549 | 70,5 | 2.470 | 69,8 |
| 1.859 a 1.884 | 2.825 | 69,9 | 2.753 | 69,2 |
| 8.213 a 8.238 | 2.661 | 64,4 | 2.600 | 63,9 |
| 32.601 a 32.626 | 1.570 | 51,5 | 1.540 | 51,0 |

Con el drafter DFlash2 y `--prompt-lookup`, la generacion alcanza 83,3 tok/s en prompts cortos (Flint 1.1) y 60,0 tok/s en prompts de 32K, con respuestas greedy identicas a las de la generacion sin drafter.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 126,5 GB, pero el fichero ROCmFP4 de 4 bits ocupa aproximadamente una cuarta parte de los 39,8B parametros en BF16; el autor lo ejecuta en 128 GiB de memoria unificada. No se detalla el tamano exacto del fichero ROCmFP4 en la informacion disponible.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm 7.2.4; es el unico hardware sobre el que el autor documenta mediciones.
- GPU de consumo: el modelo esta disenado para aceleradores integrados AMD con memoria unificada; no hay datos sobre su funcionamiento en RTX 4090 u otras GPU de consumo NVIDIA.
- Despliegue: runtime Super ROC 0.22.7 o superior, con los comandos `superroc serve llm` documentados por el autor. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 2.470 a 2.825 tok/s en procesamiento de prompt y 51 a 70 tok/s en generacion segun longitud de contexto (release 0.22.7); con drafter, hasta 83,3 tok/s en generacion con prompts cortos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad que permitan una comparacion rigurosa con otros modelos de la misma categoria. A continuacion se comparan caracteristicas estructurales con alternativas MoE de codigo y agentes:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint 40B-A2.5B (esta ficha) | 39,8B | ~2,5B | 65.536 | Apache 2.0 | GGUF ROCmFP4 / BF16 |
| RecursiveSI/flint (base) | 39,8B | ~2,5B | no disponible | Apache 2.0 | safetensors (segun modelo base) |
| RecursiveSI/flint-v1.1 (base) | 39,8B | ~2,5B | no disponible | Apache 2.0 | safetensors (segun modelo base) |

No se dispone de informacion sobre otros modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario del ecosistema: requiere Super ROC 0.22.7 o superior; versiones anteriores a 0.22.6 podian calcular parte del prompt de forma incorrecta con `--recipe tuned` si otro programa usaba la GPU simultaneamente.
- Limitacion de cache: una continuacion desde un prefijo cacheado no es bit-igual a un servicio en frio de la conversacion completa, aunque ambas respuestas son validas y la repeticion del mismo prompt si es identica.
- El drafter DFlash2 solo aporta ventajas con `--recipe tuned`; sin esa receta es mas lento que el servicio sin drafter tras un prompt de 32K.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados en la documentacion disponible.
- El modelo esta optimizado y medido unicamente en hardware AMD gfx1151; el rendimiento en otras plataformas no esta documentado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base RecursiveSI/flint y del drafter DFlash2 antes de un despliegue comercial.
- No se han publicado evaluaciones de calidad (benchmarks academicos) que permitan estimar la fiabilidad en tareas de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Pagina de Flint 1.1: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Modelo base Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Drafter DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
- Releases de Super ROC: https://github.com/kingjones30/superroc/releases
