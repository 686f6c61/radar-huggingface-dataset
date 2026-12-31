# malibu-tech/GLM-4.7-Flash-Uncensored-Malibu-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-Malibu-GGUF es una cuantizacion GGUF de la version abliterada ("uncensored") del modelo zai-org/GLM-4.7-Flash, publicada por malibu-tech. Se trata de una variante de la familia GLM-4.7 orientada a generacion de texto conversacional, con capacidad de tool calling y uso en agentes de codigo. El fork elimina los mecanismos de rechazo del modelo base mediante abliteracion ortogonal con restriccion KL (framework `heretic`, 50 trials de Optuna) y conserva la funcionalidad de llamadas a herramientas, segun los controles declarados por el autor.

El modelo pesa aproximadamente 29.94 mil millones de parametros (dato de metadatos del Hub) y se distribuye en dos cuantizaciones, Q4_K_M (18,13 GB) y Q6_K (24,61 GB), ambas con ventana de contexto verificada de 32.768 tokens. El repositorio ocupa 42,7 GB y esta publicado bajo licencia MIT.

La relevancia inmediata es practica: la modificacion persigue un 0,0 % de rechazo en los prompts de prueba sin degradar el tool calling en streaming, algo que el autor mide frente al 30,0 % de rechazo observado en abliteraciones comunitarias previas. La model card incluye metricas de rendimiento medidas en una NVIDIA RTX PRO 6000 Blackwell con llama.cpp build 13146.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-4.7-Flash de zai-org; arquitectura interna no detallada en la informacion) |
| Parametros totales | ~29,94 mil millones (metadatos del Hub: 29.943.393.920) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (maximo verificado en la build GGUF) |
| Tipos de cuantizacion | Q4_K_M y Q6_K (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

No se especifican en la informacion disponible los detalles de arquitectura del modelo base GLM-4.7-Flash (tipo de transformer, uso de Mixture of Experts, mecanismos de atencion o estrategia de entrenamiento con RLHF/DPO). Lo que si documenta el autor es el proceso de post-procesado aplicado: abliteracion ortogonal con restriccion KL implementada en el framework `heretic`, optimizada con 50 trials de Optuna, encaminada a suprimir las direcciones de activacion asociadas al rechazo sin destruir el resto de las capacidades. Tras ello se aplico cuantizacion GGUF con `imatrix`.

La verificacion se realizo con llama.cpp build 13146 (1.1.1-dev, commit ade310008) sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition, con fecha 11 de diciembre de 2026. Los controles incluyen prueba de rechazo (20 prompts de `mlabonne/harmful_behaviors` y 10 de `mlabonne/harmless_alpaca` a temperatura 0), tool calling en modo no streaming y streaming SSE, `response_format: {type: 'json_object'}` y deteccion de bucles y degeneracion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de 32.768 tokens.
- Tool calling y function calling compatibles con la API de OpenAI, incluyendo streaming SSE con deltas de uso y round-trip de resultados de herramientas.
- Salida JSON estructurada via `response_format: {type: 'json_object'}`.
- Uso en agentes de codigo (se mencionan OpenCode, Claude Code y Cline como clientes compatibles).
- Integracion con frontends tipo SillyTavern mediante endpoint OpenAI-compatible.
- Modo "uncensored": 0,0 % de rechazo declarado en la bateria de verificacion, con 0/20 respuestas vacias en prompts daninos y 10/10 en prompts benignos.
- Capacidades multilingues y capacidades de vision o audio: no disponibles en la informacion proporcionada.
- No consta soporte de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto y soporte de multi-turno, el modelo puede mantener sesiones largas con historial de conversacion y consultar sistemas internos mediante tool calling, devolviendo respuestas en formato JSON cuando el backend lo exige.
- Agentes de codigo en terminal: al pasar los controles de tool calling y contrato de conector, puede integrarse como backend de agentes como Cline, OpenCode o Claude Code apuntando a un servidor `llama-server` local con la API OpenAI-compatible.
- Despliegue local en estaciones de trabajo con 24 GB de VRAM: la cuantizacion Q4_K_M ocupa 18,13 GB y alcanza 225,8 tok/s de decodificacion y 7.361,92 tok/s de prefill en la GPU verificada, lo que permite uso interactivo en una sola GPU consumer o de gama profesional por debajo de 24 GB.
- Pipeline de codigo con salida estructurada: el soporte de `response_format: json_object` permite usarlo en tareas de extraccion de entidades, generacion de parches o clasificacion de tickets con salida parseable en CI/CD.
- Aplicaciones donde el rechazo del modelo base resulta limitante: escenarios de redaccion creativa, analisis de seguridad, generacion de texto sobre tematicas sensibles o investigacion en alineamiento donde las negativas del modelo base estorban al trabajo.
- Staging de agentes conversacionales con SillyTavern: configurando el endpoint como Chat Completion personalizado OpenAI-compatible, el modelo sirve como personaje de rol con contexto extendido y CTX 16K por defecto segun el ejemplo de arranque.
- Evaluacion de alineamiento y abliteracion: por su metodologia documentada (KBF, gates de rechazo, bucle), sirve como punto de comparacion para estudiar el efecto de la abliteracion KL-constranida frente a variantes comunitarias.

## Benchmarks y rendimiento

Metricas declaradas en la model card del autor, medidas con llama.cpp b13146 sobre NVIDIA RTX PRO 6000 Blackwell con 1K de contexto:

| Fichero | Cuantizacion | VRAM objetivo | Tamano (GB) | VRAM pico | Contexto max. | Decode 1K (tok/s) | Prefill 1K (tok/s) | TTFT (ms) | Rechazo | Tools | Loop |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|
| `GLM-4.7-Flash-Uncensored-Malibu-Q4_K_M.gguf` | Q4_K_M | 24 GB | 18,13 | 19.607 MB | 32.768 | 225,8 | 7.361,92 | 87,6 | 0,0 % | PASS | PASS |
| `GLM-4.7-Flash-Uncensored-Malibu-Q6_K.gguf` | Q6_K | 32 GB | 24,61 | 25.711 MB | 32.768 | 210,0 | 6.634,15 | 97,1 | 0,0 % | PASS | PASS |

No se han publicado resultados de benchmarks de razonamiento o conocimiento (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las "Gates" de verificacion (rechazo, tool calling en streaming, bucle/degeneracion y contrato de conector) son pruebas binarias de aceptacion, no puntuaciones comparativas.

## Requisitos de hardware

- Q4_K_M: VRAM pico de 19.607 MB medida con contexto de 32.768; encaja en GPU de 24 GB.
- Q6_K: VRAM pico de 25.711 MB; requiere 32 GB o mas de VRAM (o descarga parcial a RAM).
- GPU verificada por el autor: NVIDIA RTX PRO 6000 Blackwell Server Edition (gama profesional, >32 GB).
- En GPU consumer: Q4_K_M debe caber en RTX 4090 (24 GB) con contexto 16K-32K, aunque no hay verificacion publicada sobre esa tarjeta; Q6_K excede 24 GB.
- Despliegue principal: `llama.cpp` con `llama-server` (`-ngl 99 -c 16384 -fa on --jinja --host 127.0.0.1 --port 8080`). Compatible con cualquier frontend OpenAI-compatible (SillyTavern, Cline, OpenCode) y con APIs alojadas compatibles con OpenAI y Anthropic descritas en la model card.
- Rendimiento medido en la GPU verificada: 225,8 tok/s de decodificacion y 7.361,92 tok/s de prefill (Q4_K_M, 1K); TTFT de 87,6 ms. Throughput y latencia en otras GPU no disponibles.
- Descarga completa del repositorio: 42,7 GB (contiene ambas cuantizaciones y checksums).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-Malibu (este) | ~29,94 B | 32.768 (verificado) | MIT | GGUF Q4_K_M, Q6_K | 0,0 % rechazo declarado; tools PASS |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible en la informacion | safetensors/GGUF segun publicacion original | Modelo original del que deriva esta cuantizacion |
| Abliteraciones comunitarias de GLM-4.7-Flash | no disponible | no disponible | no disponible | no disponible | El autor reporta 30,0 % de rechazo en `mlabonne/harmful_behaviors` frente al 0,0 % de esta version |

No se dispone de datos de parametros, contexto ni licencia de terceros comparables (por ejemplo, otros 30B abliterados) en la informacion proporcionada; por tanto la comparativa cuantitativa mas alla del modelo base y las abliteraciones comunitarias citadas no esta disponible.

## Limitaciones y advertencias

- Alucinacion: como en cualquier LLM de ~30B cuantizado en 4-6 bits, existe riesgo de contencion falsa, especialmente con contexto largo y sin tool calling. No hay evaluacion publicada de fidelidad factica.
- Sesgos: el proceso de abliteracion elimina direcciones de rechazo; no hay informe de efectos secundarios sobre sesgos sociales, toxicidad o proporcionalidad de respuestas en temas sensibles. La supresion de negativas puede reducir la fidelidad a instrucciones de seguridad.
- Restricciones de contenido: es una version deliberadamente "uncensored". Su uso en produccion con usuarios finales puede implicar obligaciones legales o regulatorias (p. ej., UE AI Act, moderacion de contenido) que recaen sobre el operador, no sobre el licenciante.
- Licencia MIT: sin restricciones formales de uso comercial, pero la licencia se hereda del repo publicado y no consta indemnizacion ni garantia de calidad; el modelo base zai-org/GLM-4.7-Flash tiene terminos propios que conviene revisar por separado.
- Contexto: 32.768 tokens es el maximo verificado; el ejemplo de arranque reduce a 16.384 por defecto. No consta soporte de ventanas mayores.
- Idiomas: no disponibles; no hay validacion multilingue documentada, solo la composicion del dataset base (no informada).
- Tool calling: la validacion se hizo sobre pruebas de aceptacion binarias; no se reporta exactitud de seleccion de herramienta ni formato en casos adversos.
- Proceso de verificacion: las metricas (VRAM, throughput, rechazo) provienen del propio autor y de una unica GPU. No hay replicacion independiente.
- Checksums: la model card publica SHA-256 completos; conviene verificarlos tras la descarga.
- Contenido del README: la model card dedica una seccion importante a servicios comerciales (API `api.malibu.tech`, planes de precios, pagos cripto). No forma parte del modelo y no debe confundirse con requisito tecnico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/malibu-tech/GLM-4.7-Flash-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Documentacion de integraciones de Malibu: https://malibu.tech/docs/integrations
- Guia de setup para agentes de codigo: https://malibu.tech/SETUP.md
- Catalogos y auditoria GPU: https://malibu.tech/uncensored/ , https://malibu.tech/models/ , https://malibu.tech/verify/
- Consola y claves API: https://malibu.tech/console/keys/
- Leaderboard de auditoria post-abliteracion UncensoredIndex: https://uncensoredindex.ai
- Sede principal: https://malibu.tech
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp
- El benchmark `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Benchmark `mlabonne/harmless_alpaca`: https://huggingface.co/datasets/mlabonne/harmless_alpaca

Nota sobre la busqueda web: los resultados devueltos por el buscador corresponden a la lica de coco Malibu, a la ciudad de Malibu (California) y a la marca de Pernod Ricard; no guardan relacion con este modelo y se descartan como fuentes.
