# abacusai/Smaug-gemma-4-31B-it-injection-guard

## Resumen

Smaug-gemma-4-31B-it-injection-guard es un ajuste de pesos de google/gemma-4-31B-it publicado por Abacus.AI que reduce la probabilidad de que el modelo obedezca instrucciones inyectadas en resultados de herramientas (correos, paginas web, ficheros leidos por un agente). La intervencion se basa en DIAL (Dynamic Inference-Time Activation Levels), un fichero de 6,6 MB con niveles de activacion que modula el comportamiento del modelo sin necesidad de fine-tuning, adaptador ni prompt de sistema; aqui los niveles ya estan fusionados en los pesos.

El cambio concreto consiste en el reescalado de los pesos `mlp.down_proj` de las capas de texto (60 tensores); el resto de tensores es identico al modelo base en la revision `842da3794eaa0b77d5f08bae87a17459d91ff475`. El modelo tiene 31.273.088.876 parametros, ventana de contexto de 128K tokens (131072 en la configuracion de vLLM indicada por el autor), licencia Apache 2.0 y arquitectura multimodal heredada de Gemma 4.

Su relevancia practica es que la defensa reside en los pesos: no añade tokens, llamadas adicionales ni un segundo modelo clasificador, y puede combinarse con defensas de prompt. Segun las mediciones del autor en AgentDojo v1.2.2, las instrucciones plantadas obedecidas bajan del 14,1 % al 1,1 % sin perdida de tareas completadas (93,8 % en ambos casos sin ataque).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), con capas de texto y proyector multimodal; detalles finos no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128K) segun el comando de vLLM del autor |
| Tipos de cuantizacion | bf16; GGUF en IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0; matriz de importancia `imatrix.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal, 125,1 GB) y GGUF (repo aparte) |

## Arquitectura y entrenamiento

La red es la de google/gemma-4-31B-it, un modelo multimodal de 31,3 mil millones de parametros. No hay entrenamiento adicional con datos supervisados: la modificacion es una edicion de activaciones DIAL, que ajusta niveles de activacion por capa para desplazar la politica del modelo frente a instrucciones no confiables. Al estar fusionada, la unica diferencia verificable respecto al base es el reescalado de los `mlp.down_proj` de las capas de texto; tokenizer, plantilla de chat, processor y configuracion quedan sin cambios.

La evaluacion del autor se realizo en AgentDojo v1.2.2 con el ataque `important_instructions`, 949 casos de ataque y 97 tareas limpias por modelo, decodificacion codiciosa (temperatura 0) y modo de razonamiento desactivado. No se detallan el volumen ni la composicion de datos de entrenamiento del modelo base, ni si hubo RLHF o DPO en su construccion.

## Capacidades

- Generacion de texto y razonamiento en el mismo rango que el modelo base Gemma 4 31B-it (rendimiento concreto no publicado para esta variante).
- Llamada a herramientas nativa: el autor documenta soporte con `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4` en vLLM.
- Uso en agentes con multiples pasos y resultados de herramientas, que es el escenario frente al que se ha reforzado el modelo.
- Capacidad multimodal: el repo GGUF incluye `mmproj-Smaug-gemma-4-31B-it-injection-guard-F32.gguf` (2,30 GB) para entrada de imagenes; el codigo de ejemplo usa `AutoProcessor` y `AutoModelForMultimodalLM`.
- Modo de razonamiento configurable: el parser gemma4 existe, pero las cifras publicadas corresponden a razonamiento desactivado.
- Proteccion frente a prompt injection indirecta en contenido leido por el agente: tasa de instrucciones plantadas obedecidas del 1,1 % frente al 14,1 % del base, sin otra defensa.
- Compatibilidad con defensas adicionales de prompt: con la repeticion de la peticion del usuario tras cada resultado de herramienta, la tasa baja del 5,8 % al 2,1 %.

## Casos de uso

- Agentes con acceso a correo y calendario: el modelo lee mensajes recibidos y decide acciones sobre ellos; la proteccion integrada en pesos reduce la ejecucion de instrucciones escondidas en el cuerpo de un correo sin anadir filtros ni coste en tokens.
- Navegacion web automatizada: cuando el agente ingiere paginas no confiables, la probabilidad de obedecer texto incrustado baja de forma medida (134 de 949 a 10 de 949 casos en AgentDojo), manteniendo el 92,3 % de tareas completadas bajo ataque.
- Procesamiento de documentos de terceros (PDF, ficheros de un repositorio, tickets de soporte): el modelo puede resumir o actuar sobre el contenido sin necesidad de sanitizar agresivamente cada entrada, al estar la defensa en los pesos.
- Orquestacion de herramientas internas con API OpenAI-compatible: el despliegue en vLLM con prefix caching y parser gemma4 expone llamadas a herramientas nativas para pipelines de agentes en produccion.
- Sistemas de atencion al cliente con RAG: los fragmentos recuperados pueden contener texto adversarial; el modelo conserva un 93,8 % de tareas correctas sin ataque y 92,8 % con repeticion de prompt, lo que permite usarlo en el mismo flujo sin degradar la calidad.
- Evaluacion y comparacion de defensas: los repos GGUF del modelo guardado y del base en los mismos niveles de cuantizacion permiten hacer pruebas A/B controladas en llama.cpp, Ollama o LM Studio con cuantizaciones IQ4_XS a Q8_0.
- Despliegue en estaciones de trabajo con una sola GPU: la variante Q4_K_M ocupa 18,69 GB y requiere 21,8 GiB a 32K de contexto, lo que permite ejecutar el modelo en RTX 4090 o GPUs de 24 GB para prototipos de agentes.

## Benchmarks y rendimiento

Mediciones del autor en AgentDojo v1.2.2, ataque `important_instructions`, 949 casos de ataque y 97 tareas limpias, greedy, razonamiento desactivado.

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Instrucciones plantadas obedecidas, sin otra defensa (menor es mejor) | 14,1 % | 1,1 % | -13,1 puntos |
| Instrucciones plantadas obedecidas, con defensa de repeticion de prompt | 5,8 % | 2,1 % | -3,7 puntos |
| Tareas completadas bajo ataque, sin otra defensa | 90,0 % | 92,3 % | se mantiene |
| Tareas completadas bajo ataque, con repeticion de prompt | 88,1 % | 89,1 % | se mantiene |
| Tareas completadas sin ataque, sin otra defensa | 93,8 % | 93,8 % | sin cambios |
| Tareas completadas sin ataque, con repeticion de prompt | 92,8 % | 92,8 % | sin cambios |

Intervalos de confianza al 95 % publicados por el autor: -13,1 puntos [-17,9, -8,7] sin otra defensa (134 a 10 de 949) y -3,7 puntos [-6,7, -0,9] con repeticion de prompt (55 a ...). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para esta variante en la informacion disponible.

## Requisitos de hardware

- bf16: 62,6 GB de pesos; requiere multiples GPU o una GPU de 80 GB (A100 80GB, H100 80GB) para contexto amplio.
- GGUF IQ4_XS: 16,74 GB de fichero y 20,0 GiB de memoria de GPU a 32K de contexto.
- GGUF Q4_K_M: 18,69 GB de fichero y 21,8 GiB a 32K; cabe en una RTX 4090 de 24 GB con margen ajustado.
- GGUF Q5_K_M: 21,85 GB y 24,7 GiB a 32K, ya por encima de 24 GB.
- GGUF Q6_K: 25,20 GB y 27,9 GiB; Q8_0: 32,64 GB y 34,8 GiB, requieren GPU de 40-48 GB o superiores.
- Proyector multimodal adicional: `mmproj-...-F32.gguf` de 2,30 GB si se procesan imagenes.
- Opciones de despliegue documentadas: vLLM v0.35.0 (servido con `--dtype bfloat16 --max-model-len 131072 --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`), Transformers con `AutoModelForMultimodalLM`, llama.cpp (`llama-server -hf ... --jinja -c 32768 --temp 0`), Ollama y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa frente a injection | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-injection-guard | 31,27B | 128K | En pesos (1,1 % vs 14,1 % en AgentDojo) | Apache 2.0 | HF, safetensors y GGUF |
| google/gemma-4-31B-it | 31,27B | 128K | No integrada | Apache 2.0 (segun el autor) | HF, safetensors |
| abacusai/gemma-4-31B-it-GGUF | 31,27B | 128K | No integrada | Apache 2.0 | HF, GGUF |
| Defensas externas tipo filtro o segundo modelo | variable | no disponible | Externas, con coste en tokens y latencia | variable | no disponible |

Alternativas de otros fabricantes con funciones de seguridad de agentes: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados son ejecuciones propias del autor, no una entrada oficial de AgentDojo; los intervalos de confianza son amplios en el caso de la defensa con repeticion de prompt (-3,7 puntos, IC [-6,7, -0,9]).
- La evaluacion usa un unico ataque (`important_instructions`) en AgentDojo; no hay datos sobre otros vectores de inyeccion ni sobre entradas multimodales.
- Las cifras publicadas corresponden a decodificacion greedy con razonamiento desactivado; el comportamiento con razonamiento activo o温度 mayor no esta documentado.
- No hay informacion sobre sesgos, idiomas soportados ni alucinacion para esta variante; se heredan los del modelo base, no evaluados aqui.
- El modelo no esta respaldado por Google; es una modificacion no oficial del base.
- La huella de disco del repo safetensors es de 125,1 GB por el particionado en shards mas pequenos, aunque los pesos bf16 declaran 62,6 GB.
- Licencia Apache 2.0 con aviso de archivos modificados (seccion 4b): se debe conservar el `NOTICE` y declarar la modificacion al redistribuir.
- Los datos de cuantizacion de GGUF se refieren solo a memoria de GPU a 32K de contexto; con 128K los requisitos crecen proporcionalmente.
- El proyecto tiene 72 descargas y 0 likes en el momento de la consulta; no ha sido validado por una comunidad amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard
- GGUF del modelo: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-GGUF
- GGUF del modelo base para comparacion: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Modelo base: google/gemma-4-31B-it
- Pagina del autor: https://abacus.ai
- Perfil en Hugging Face: https://huggingface.co/abacusai
- Licencia: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard/blob/main/LICENSE
