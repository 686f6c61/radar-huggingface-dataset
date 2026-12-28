# lwa111/Agent-Venus-35B-A3B-loom

## Resumen

Agent-Venus-35B-A3B-Loom es un paquete de inferencia para el modelo Agent-Venus-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, portado al runtime Loom y servido a traves de Lemonade. El autor del repositorio es lwa111 y los pesos subyacentes proceden de la cuantizacion Q4_K_M de bartowski publicada en Hugging Face.

El repositorio no contiene los pesos: solo incluye los artefactos Loom (programas `.loom`, politicas de pesos, tokenizador y ficheros de configuracion). En tiempo de carga, Lemonade descarga el GGUF original de `bartowski/Agent-Venus-35BA3B-GGUF` (revision `c851f85043b1b617f42638578c31ad9e7c210896`) y el runtime Loom compila los programas contra el.

Su relevancia radica en que expone una ventana de contexto servida de 262.144 tokens (frente a los 1.048.576 nativos del checkpoint), un bloque MTP (NextN) integrado para decodificacion especulativa y controles de razonamiento (interruptor de pensamiento y niveles de esfuerzo) accesibles desde una API compatible con OpenAI, lo que facilita su integracion en agentes y pipelines existentes. La arquitectura es `qwen4exp`, con 40 capas de tronco (30 Gated-Delta-Net recurrentes y 10 de atencion), hidden size 2048, 256 expertos (8 activos) y vocabulario de 248.320 tokens. Solo procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (familia Qwen4-expert), MoE con 40 capas de tronco: 30 Gated-Delta-Net recurrentes + 10 de atencion |
| Parametros totales | 35B |
| Parametros activos | 3B (256 expertos, 8 activos, FFN compartida de 512) |
| Longitud de contexto | 262.144 tokens servidos (1.048.576 nativos) |
| Tipos de cuantizacion | Q4_K_M (GGUF, upstream); cabeza de propuesta MTP en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no incluido en el repo; se descarga en carga); artefactos Loom `.loom` |

Specs adicionales: hidden size 2048, atencion con 16 cabezas y 2 cabezas KV (GQA) con head_dim 256, vocabulario 248.320, bloque MTP en `blk.40`, `draft_depth` 2 por defecto, entrada solo texto (sin vision en esta build).

## Arquitectura y entrenamiento

El modelo combina dos mecanismos: un tronco hibrido con 30 capas Gated-Delta-Net (recurrentes, de estado lineal) y 10 capas de atencion completa, y una capa MoE con 256 expertos de los que se activan 8 por token mas una FFN compartida de dimension 512. La atencion usa 16 cabezas de consulta y 2 cabezas KV (GQA) con head_dim 256. El checkpoint incorpora un bloque NextN/MTP (`blk.40`) en el mismo GGUF, que actua como drafter para decodificacion especulativa con profundidad 2.

La cuantizacion Q4_K_M la produce bartowski a partir del checkpoint Agent-Venus-35B-A3B; este repositorio solo aporta la politica de carga de pesos (`weights.loom`, `head_weights.loom`) y los programas de computo, control, almacenamiento KV y servicio (`program/*.loom`). No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto en modo solo texto (sin vision, audio ni otras modalidades).
- Razonamiento controlable: interruptor de pensamiento (`enable_thinking`, activado por defecto) y niveles de esfuerzo `low`, `high` y `xhigh` (por defecto `xhigh`).
- Decodificacion especulativa mediante bloque MTP (`--draft mtp --draft-depth 2`).
- Contexto largo verificado: un prompt de 150.024 tokens se preproceso y genero correctamente con `capacity_tokens: 262144`.
- Exposicion via API compatible con OpenAI a traves de Lemonade (`lemond`), con capacidades anunciadas en `info.json` para que las herramientas MCP de Lemonade las descubran.
- Uso en agentes: la combinacion de niveles de razonamiento y anuncio de capacidades esta pensada para orquestadores de agentes.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades multilingues: no disponible (idiomas no listados).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un historial muy largo gracias a la ventana de 262.144 tokens, lo que permite incluir manuales, politicas y tickets previos sin truncar.
- Analisis de documentos extensos: con contexto de 256k tokens se pueden cargar informes, contratos o bases de codigo completas y hacer preguntas sobre ellos en una sola peticion.
- Agentes de investigacion multi-paso: los niveles de esfuerzo de razonamiento (`low`/`high`/`xhigh`) permiten ajustar el coste de cada subtarea; las tareas triviales se resuelven con pensamiento desactivado y las complejas con `xhigh`.
- Asistente de codigo integrado en IDE: el modelo se sirve como API compatible con OpenAI desde Lemonade en `http://localhost:13305/v1/chat/completions`, de modo que extensiones que hablen el protocolo OpenAI pueden conectarse sin cambios.
- Despliegue en entornos locales con recursos moderados: al ser MoE de solo 3B activos, el coste de computo por token es bajo comparado con un denso de 35B, lo que lo hace viable en GPU de consumo con la cuantizacion Q4_K_M.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye el bloque MTP y la politica `head_weights.loom`, util para experimentar con `draft_depth` y medir ganancias de rendimiento.
- Generacion de resumenes y sintesis largas: con 262k de contexto servido, se puede condensar corpus de libros o logs de eventos completos sin fragmentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unica medida de rendimiento reportada por el autor (generacion de 500 tokens en estado estacionario):

| Modo | Throughput |
|---|---|
| `draft_depth: 0` (MTP desactivado) | ~68,4 tok/s |
| `draft_depth: 2` (MTP activado) | ~68,6 tok/s |

La ganancia neta de la decodificacion especulativa en este checkpoint es minima segun el propio autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion Q4_K_M supone aproximadamente 17-19 GB para los pesos (estimacion basada en 35B a ~4 bits, no confirmada en la fuente).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano de los pesos a Q4_K_M podria encajar en GPUs con 24 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: Lemonade (`lemonade load Agent-Venus-35B-A3B-Loom`), runtime Loom (`loom-serve v0.3.0`, SDK `hrx_loom 0.3.0` desde PyPI) y API compatible con OpenAI en el puerto 13305. Soporte de llama.cpp, vLLM, Ollama o TGI: no disponible (el formato GGUF es compatible teoricamente con llama.cpp, pero no se documenta en esta ficha).
- Latencia y throughput: ~68,4-68,6 tok/s en generacion de 500 tokens segun la fuente, en hardware no especificado.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables (mismo tamano o misma tarea) ni resultados de benchmarks que permitan una tabla comparativa.

## Limitaciones y advertencias

- Solo texto: esta build no incluye vision ni audio.
- El repo no contiene pesos; la carga depende de la disponibilidad de `bartowski/Agent-Venus-35BA3B-GGUF` en la revision fijada `c851f85043b1b617f42638578c31ad9e7c210896`. Si se elimina o cambia esa revision upstream, el paquete deja de funcionar.
- La decodificacion especulativa MTP apenas aporta mejora (~0,2 tok/s en las mediciones del autor); no debe asumirse una aceleracion relevante.
- El contexto servido (262.144) es mucho menor que el nativo (1.048.576); los casos que necesiten mas de 256k no estan soportados en esta configuracion.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue.
- No se menciona soporte de tool calling ni function calling; la integracion en agentes con herramientas puede requerir capas adicionales.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la fuente; como todo LLM generativo, debe tratarse con precauciones estandar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero verificar que la licencia aplique igualmente a los pesos upstream de Agent-Venus-35B-A3B y a la cuantizacion de bartowski.
- Fecha de creacion muy reciente (2026-12-27) y cero descargas/likes: el paquete es nuevo y poco validado por la comunidad.
- El modelo se apoya en el SDK `hrx_loom 0.3.0` y `loom-serve v0.3.0`, dependencias jovenes en version 0.x, con riesgo de cambios incompatibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lwa111/Agent-Venus-35B-A3B-loom
- Checkpoint cuantizado upstream: https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF
- Revision fijada: c851f85043b1b617f42638578c31ad9e7c210896
- Lemonade (front-end compatible con OpenAI): https://github.com/lemonade-sdk/lemonade
