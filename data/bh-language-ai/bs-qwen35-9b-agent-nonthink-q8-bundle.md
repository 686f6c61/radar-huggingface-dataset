# BH-Language-AI/bs-qwen35-9b-agent-nonthink-q8-bundle

## Resumen

BH-AgentMujo-1-9B-9Q-Bundle es un archivo de cuantizaciones GGUF Q8_0 derivado de Qwen/Qwen3.5-9B, publicado por el colectivo BH-Language-AI (GAMA) y orientado a function calling y flujos de agentes en bosnio. No es un modelo nuevo entrenado desde cero: es un fine-tuning por SFT (y una iteracion DPO) sobre el modelo base Qwen3.5-9B, con 8.953.803.264 parametros totales y un vocabulario ampliado de 248.320 tokens, empaquetado en 15 ficheros GGUF de aproximadamente 9,5 GB cada uno (unos 143 GB de historico completo).

El repositorio funciona como archivo de la traza de entrenamiento del equipo: recoge las versiones gold01 a gold08, v0.1 a v0.6 y dpo01. La version que el autor marca como produccion es model-q8-gold06.gguf, correspondiente a la release v1.0 del 10 de noviembre de 2026, con resultados en su benchmark interno AgentMujo-Bench v0.5 (48 casos) de 0,70 en gate de herramienta y 0,846 en argumentos. El perfil de razonamiento (think) no forma parte de esta release: es un modelo non-think.

Su relevancia es acotada pero concreta: demuestra que un fine-tuning dialectal denso sobre un modelo de 9B puede estabilizar formatos de tool calling sin especificacion de formato en el prompt, y sirve como referencia reproducible para quien necesite un agente en bosnio sobre infraestructura local con llama.cpp u Ollama. La licencia Apache-2.0 y el formato GGUF facilitan su despliegue, aunque el autor recomienda usar el repositorio de produccion bh-agentmujo-1-9b en lugar de este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B; hidden 4096, 32 capas) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF, generado con convert_hf_to_gguf.py --no-mtp) |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (15 ficheros de ~9,5 GB); repo de 85,7 GB |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen3.5-9B (commit c20223623) |
| Perfil de razonamiento | non-think (el perfil think no forma parte de la release) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B: un transformer decoder-only con 32 capas, dimension oculta de 4096 y un vocabulario de 248.320 tokens. Sobre esa base, el equipo aplico una cadena de SFT en dos fases: primero adaptadores de rango 16 (jt01 a jt05, con mezcla v0.35) y despues adaptadores de rango 64 (r6401 a r6406), seguidos de las iteraciones gold01 a gold06 y una variante DPO (dpo01). El entrenamiento se realizo con el framework agentmujo-training del propio colectivo.

La innovacion principal no esta en la arquitectura sino en el procedimiento: SFT denso en dialecto bosnio con formato de tool calling, hasta el punto de que el modelo emite el formato correcto incluso bajo el prompt de produccion por defecto, sin especificacion explicita de formato. La cuantizacion se hizo con llama.cpp en Q8_0 y con la bandera --no-mtp, lo que implica que la variante multi-token prediction del base no se conserva en estos GGUF. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en bosnio, con soporte de plantilla de chat (apply_chat_template).
- Function calling y tool calling: el benchmark interno mide gate de herramienta (seleccion correcta) y argumentos (validez de parametros).
- Flujos de agente de un solo paso con verificacion previa: el autor indica que el modelo tiende a comprobar antes de actuar (check-then-ask) en lugar de ejecutar a ciegas, un comportamiento intencional.
- Razonamiento multi-paso limitado: la release es non-think, sin perfil de razonamiento explicito.
- Capacidades multilingues restringidas al bosnio segun la model card; no se declaran otros idiomas.
- Sin vision, audio ni modo thinking en esta release.
- Integracion con endpoints compatibles (tag endpoints_compatible) y despliegue via llama.cpp/Ollama.

## Casos de uso

- Agente de consulta de inventario y precios: el ejemplo de la propia model card ("Provjeri zalihu artikla XHD211 i reci cijenu") muestra el patron tipico; el modelo selecciona la herramienta de stock y extrae el identificador de articulo con argumentos validos (0,846 en el benchmark interno).
- Automatizacion de back-office en bosnio: atencion de tickets internos donde el modelo decide entre herramientas de consulta (ERP, CRM) y responde en el idioma del usuario, con verificacion previa antes de ejecutar acciones sensibles.
- Asistente de soporte en comercio electronico local: conversaciones multi-turno con llamadas a APIs de pedidos y devoluciones; el modo non-think reduce latencia frente a variantes con razonamiento explicito.
- Orquestacion de tareas administrativas con aprobacion humana: el comportamiento check-then-ask encaja en pipelines donde el agente propone la accion y un humano confirma, reduciendo el riesgo de ejecuciones erroneas.
- Despliegue en infraestructura local o soberana: al ser GGUF Q8_0 de ~9,5 GB, puede ejecutarse en estaciones de trabajo sin GPU de datacenter, util para organizaciones con requisitos de residencia de datos.
- Evaluacion y reproduccion de fine-tunings dialectales: el repositorio conserva las 15 iteraciones con sus metricas, lo que permite estudiar la evolucion del SFT y comparar regresiones (por ejemplo, la regresion de sesgo de listado en gold03).
- Base para prototipos de agentes en lenguas minoritarias: sirve como punto de partida documentado para equipos que quieran replicar el procedimiento en otro idioma de bajos recursos.

## Benchmarks y rendimiento

Los unicos datos publicados son los del benchmark interno AgentMujo-Bench v0.5 (48 casos, prompt por defecto), no comparables con benchmarks academicos estandar:

| Fichero | Gate herramienta | Argumentos | Notas |
|---|---|---|---|
| model-q8-gold06.gguf | 0,70 | 0,846 | Produccion (release v1.0, 2026-11-10); loop tool 0,833, strict 0,75, task 0,979 |
| model-q8-gold05.gguf | 0,667 | 0,808 | Archivo |
| model-q8-gold02.gguf | 0,633 | 0,731 | Archivo |
| model-q8-gold01.gguf | 0,60 | 0,654 | Archivo, primer formato por defecto |
| model-q8-gold03.gguf | 0,50 | 0,50 | Archivo, regresion de sesgo de listado |

Ademas, el equipo publica un benchmark de GUI grounding (linea computer-use) con ScreenSpot-Pro 1.355/1.581 = 85,71 %, con DOI 10.5281/zenodo.24732632 y repositorio github.com/gamai-io/cua; no se especifica que este resultado corresponda a este checkpoint de 9B. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 9,5 GB de pesos en Q8_0 mas overhead de contexto y cache KV; en la practica, 12-16 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090, A10G, L40S; A100/H100 solo si se necesita concurrencia alta o contextos muy largos.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Despliegue: llama.cpp (llama serve), Ollama (ollama run hf.co/BH-Language-AI/bh-agentmujo-1-9b), y en teoria vLLM/TGI solo si se convierte el GGUF a pesos HF; el autor solo documenta llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modo non-think elimina los tokens de razonamiento y reduce la latencia frente a variantes think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B-9Q-Bundle (este) | 8,95B | no disponible | Agentes y tool calling en bosnio, GGUF Q8 | Apache-2.0 | HF, 24.181 descargas |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Modelo generalista multilingue | Apache-2.0 | HF |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | ~9B | no disponible | Cuantizacion bosnia del base, non-think | no disponible | HF |
| BH-Language-AI/bh-agentmujo-1-9b (produccion) | ~9B | no disponible | Version recomendada para despliegue (gold06) | Apache-2.0 | HF |
| BH-Language-AI/bh-agentmujo-1-4b-8q | ~4B | no disponible | Variante ligera del mismo linaje | Apache-2.0 | HF |

La comparacion con modelos generalistas de 7-9B (Llama 3.1 8B, Mistral 7B, Gemma 2 9B) no es posible con datos verificables: no hay benchmarks academicos publicados para este checkpoint y los del benchmark interno no son transferibles.

## Limitaciones y advertencias

- Rendimiento sin herramienta (no-tool) bajo: 0,25-0,50 en el benchmark interno; el autor lo compensa con una capa de politica externa, no con el modelo solo.
- El perfil de razonamiento (think) no forma parte de la release; no debe esperarse cadena de pensamiento explicita.
- Sesgos conocidos: la iteracion gold03 sufrio una regresion de sesgo de listado (0,50/0,50) que se corrigio en versiones posteriores; el historico se conserva en el repo, por lo que es facil desplegar por error un checkpoint debil.
- Riesgo de alucinacion en argumentos de herramientas no visto en el benchmark de 48 casos; la muestra es pequena y de dominio propio.
- Cobertura limitada al bosnio; no se declaran capacidades en castellano ni en otros idiomas.
- Este repositorio es un archivo, no la version recomendada: el propio autor remite a bh-agentmujo-1-9b para produccion. Los mirrors (GitCode, CSDN) pueden no estar actualizados, incluida la correccion del tokenizer del 2026-12-05.
- La cuantizacion se hizo con --no-mtp, por lo que se pierde la prediccion multi-token del base; implica menor throughput que una conversion que la conserve.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propias condiciones; conviene revisar la licencia del base antes de desplegar.
- No hay datos publicados de contexto maximo, por lo que no debe asumirse una ventana larga sin verificacion empirica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-q8-bundle
- Repositorio de produccion recomendado: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Organizacion: https://huggingface.co/BH-Language-AI
- Codigo fuente y entrenamiento: https://github.com/gamai-io/bh-language-ai
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Evidencia y notas de verificacion: https://gamai.io
- Benchmark GUI grounding (repositorio): https://github.com/gamai-io/cua
- DOI ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas (gama-mandate 1.0.58): https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Punto de partida bosnio: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Variante 4B sin cuantizar: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Variante 9B 8Q: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
