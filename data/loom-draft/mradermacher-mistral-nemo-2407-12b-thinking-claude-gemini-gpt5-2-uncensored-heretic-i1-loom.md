# loom-draft/mradermacher-Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-i1-loom

## Resumen

`loom-draft/mradermacher-Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-i1-loom` es un paquete de ejecucion en formato Loom (`.loom` y `model.json`) generado con la herramienta `loom-port` a partir de un checkpoint GGUF ya existente: la cuantizacion Q4_K_M del modelo Mistral-Nemo-2407-12B reconvertido por mradermacher y afinado por DavidAU con etiquetas think y sin censura. No es un modelo nuevo ni un entrenamiento adicional: el checkpoint GGUF se publica sin modificar y lo que aporta este repositorio son los programas Loom compilados para ejecutarlo sobre GPU AMD (en concreto, el objetivo declarado es Strix Halo, gfx1151).

El problema que aborda es la portabilidad del ecosistema GGUF fuera de llama.cpp: Loom es la pila de ejecucion de ROCm/hrx-system que compila los grafos del modelo a programas nativos para el backend AMD. La ficha se publica como borrador experimental, con fecha de creacion y actualizacion del 31 de diciembre de 2026, cero descargas y cero likes, y un tamano de repositorio de 0,0 GB.

Su relevancia ahora es acotada y de nicho: sirve para probar la ruta Loom sobre un modelo de 12B cuantizado en hardware AMD de memoria unificada, pero la propia model card advierte de que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir para este paquete, por lo que no hay evidencia publicada de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint de origen; se asume familia Mistral-Nemo, sin detalle en la card) |
| Parametros totales | 12B segun el nombre del checkpoint de origen; no confirmado en la card |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom`, `weights.loom`, `program/*.loom`) derivado de GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json` y `info.json` |

Otros parametros operativos declarados en la card: maximo de 4.096 tokens de salida (preset `max_tokens`), 1 peticion concurrente, API compatible con OpenAI en `/v1/chat/completions`, soporte de tool calling no aplicable, razonamiento/thinking no aplicable, esfuerzo de razonamiento no aplicable, decodificacion especulativa no aplicable, entrada de imagen y audio no aplicables, y muestreo sin determinar.

## Arquitectura y entrenamiento

La card no documenta arquitectura ni entrenamiento del modelo subyacente. Lo que describe es el proceso de compilacion: el GGUF `Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC.i1-Q4_K_M.gguf` se convierte en programas `.loom` mediante `loom-port` (commit `85a695125d`), generado "solo con el generador, sin LLM en el bucle", compilado contra ROCm/hrx-system (`cffb8e5e85`) con backports del propio runtime. El paquete incluye ademas `model.json.lock` con los ficheros fuente fijados y verificados por sha256 en `loom-fetch`.

En cuanto a innovaciones tecnicas del runtime, la card documenta dos opciones de ejecucion relevantes: `completion_spin_ns=4294967295`, que habilita espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo y es el ajuste con el que se miden los rendimientos de la card), y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni sobre el afinado de DavidAU aplicado al modelo de origen.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, apta para documentos largos en un unico turno.
- Limite de 4.096 tokens de salida por respuesta segun el preset.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: marcado como no aplicable en la card.
- Razonamiento o modo thinking: marcado como no aplicable, pese a que el nombre del checkpoint de origen incluye "Thinking". No se documenta el uso de etiquetas think ni ningun modo de razonamiento gestionado por el runtime.
- Esfuerzo de razonamiento y decodificacion especulativa: no aplicables.
- Entrada de imagen y de audio: no aplicables.
- Capacidades multilingues: no disponibles.
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): estado "no determinado"; la puerta `sampling` figura sin medir.

## Casos de uso

- Validacion del runtime Loom sobre AMD: el paquete permite comprobar que la cadena `loom-fetch` + `loom-serve` sirve un modelo de 12B cuantizado en Q4_K_M sobre una GPU AMD y que responde correctamente en `/v1/chat/completions`, antes de adoptar Loom para checkpoints propios.
- Prototipado de asistentes conversacionales locales en hardware AMD de memoria unificada: con 40.960 tokens de contexto y una sola peticion concurrente, encaja en escenarios de un solo usuario que mantienen conversaciones largas o cargan documentos extensos en el prompt.
- Resumen y analisis de documentos largos en local: la ventana de 40k tokens permite procesar informes, contratos o expedientes de decenas de miles de tokens sin troceado agresivo, siempre que la salida quepa en 4.096 tokens.
- Evaluacion de modelos afinados sin censura: el checkpoint de origen es una variante "Uncensored" ajustada con etiquetas think; este paquete sirve para estudiar su comportamiento en entornos controlados de investigacion sobre moderacion y estilos de razonamiento.
- Banco de pruebas de cuantizacion: al fijar Q4_K_M y exponer `info.json` con las mediciones y versiones, el repositorio funciona como referencia reproducible para comparar la cuantizacion de 12B frente a otras variantes del mismo modelo base.
- Integracion en un pipeline de CI de infraestructura de inferencia: las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) estan disenadas para ejecutarse de forma automatizada contra una referencia de llama.cpp y detectar regresiones en el compilador o en el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card indica explicitamente que, en Strix Halo (gfx1151, AMD Ryzen AI Max+ 395), los resultados de este paquete "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no constituye evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra medida. Para un modelo de 12B en Q4_K_M cabe esperar del orden de 7-8 GB de pesos mas la cache KV correspondiente a 40.960 tokens, pero este dato no aparece en la card y debe tratarse como estimacion no verificada.
- GPU objetivo declarada: Strix Halo, AMD Ryzen AI Max+ 395 (gfx1151), con memoria unificada.
- Backend: AMD ROCm a traves de hrx-system; no se menciona soporte de CUDA ni de GPU NVIDIA en la card.
- Cabe en GPU de consumo: no confirmado; el unico objetivo documentado es un SoC AMD con memoria compartida, y las pruebas en esa plataforma no estan hechas.
- Opciones de despliegue: `lemonade pull loom-draft/...` con Lemonade, o bien `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. Se advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas y que, hasta que una release de hrx-loom incluya la revision necesaria, hay que compilar `loom-serve` desde el commit `85a695125d5336f3c8181ad08d9732ee4263f94f` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (loom-draft, Q4_K_M para Loom) | 12B (segun origen) | 40.960 tokens | Loom (`.loom`) | MIT | Borrador, sin mediciones |
| mradermacher/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-i1-GGUF | 12B (segun origen) | no disponible en esta ficha | GGUF | no disponible en esta ficha | Modelo base del que se genera este paquete |
| Mistral-Nemo-2407-12B (original) | 12,2B | 128.000 tokens (segun documentacion habitual de Mistral; no verificado en esta busqueda) | safetensors / GGUF | Apache 2.0 (no verificado en esta busqueda) | no disponible |

No se dispone de resultados de benchmarks propios ni de datos verificados en la informacion proporcionada para establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Paquete en estado de borrador: la card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas y que hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: ninguna de las puertas de correccion tiene ejecucion registrada; no hay comparacion token a token frente a llama.cpp ni verificacion de la cercania a la distribucion exacta de probabilidades del modelo.
- Sin mediciones de rendimiento: los resultados en Strix Halo no se han vuelto a medir, por lo que cualquier expectativa de velocidad es especulativa.
- Repositorio vacio a efectos practicos: 0,0 GB de tamano de repo, 0 descargas y 0 likes en el momento de la consulta; puede tratarse de un paquete de demostracion o de un artefacto incompleto.
- Funcionalidades ausentes en el runtime: tool calling, modo thinking, esfuerzo de razonamiento, decodificacion especulativa, entrada de imagen y de audio figuran como no aplicables; el muestreo esta sin determinar.
- Concurrencia de 1 peticion: no es adecuado para servir a varios usuarios simultaneos sin escalado externo.
- Limite de salida de 4.096 tokens: puede truncar respuestas largas aunque el contexto de entrada sea de 40.960 tokens.
- Idiomas soportados no declarados: aunque el modelo de origen esta orientado a uso multilingue, esta ficha no aporta lista verificada de idiomas.
- Contenido sin censura: el checkpoint de origen es una variante "Uncensored" y "HERETIC"; en un despliegue de produccion sera necesario aplicar filtrado y politicas de moderacion externas, con especial cuidado en atencion al cliente y contenido generado para usuarios.
- Riesgo de alucinacion: no hay evaluacion publicada de fidelidad ni de tasas de alucinacion para esta cuantizacion.
- Licencia MIT declarada en este paquete, pero la licencia y las condiciones del checkpoint de origen y del modelo punto de partida no se detallan; conviene verificarlas antes de un uso comercial.
- Ensombrecimiento de nombre: la busqueda web sobre "Loom" devuelve la herramienta de grabacion de pantalla de Atlassian y la marca de ropa Loom, sin relacion con la pila de ejecucion ROCm/hrx-system; no confundir ambos.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion e instalacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
