# cairnmind/cairnmind-nli-deberta-v3-base-v3

## Resumen

Cairnmind NLI DeBERTa-v3-base v3 es un modelo de inferencia de lenguaje natural (NLI) especializado en la deteccion de contradicciones, desarrollado por cairnmind como componente del proyecto Cairnmind, un servidor MCP local-first de codigo abierto para agentes de programacion como Claude Code, Cursor o Copilot. Se trata de un ajuste fino de `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` orientado a verificar si una cita extraida de un repositorio contradice una afirmacion generada por un LLM.

El modelo resuelve un problema concreto: filtrar rapidamente, en CPU y sin dependencia de red, las citas que contradicen de forma evidente el codigo o la documentacion citada, antes de escalar el resto a un juez LLM de mayor coste. Su relevancia radica en que ofrece una capa determinista y de baja latencia (25-31 ms en CPU Apple M3 Pro) dentro de pipelines de verificacion de respuestas de agentes de codigo.

Arquitectura DeBERTa-v3-base (transformer encoder con disentangled attention), 184 millones de parametros aproximados, exportado a ONNX en FP32 con un unico archivo `model.onnx` de 704,43 MB. Se distribuye bajo licencia MIT y soporta ingles y polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder, disentangled attention) |
| Parametros totales | ~184 M (base DeBERTa-v3, no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 ONNX (INT8 dinamico evaluado y descartado por degradacion de la disentangled attention) |
| Idiomas soportados | en, pl |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 704,43 MB) + `config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, un DeBERTa-v3-base preentrenado y ajustado originalmente en NLI sobre MNLI, FEVER y ANLI. Sobre esa base, cairnmind realizo un ajuste fino especifico para deteccion de contradicciones en citas de codigo, utilizando 3.839 ejemplos disjuntos por dominio (sin solapamiento con el conjunto de evaluacion de Cairnmind ni con los benchmarks de holdout).

El entrenamiento emplea Layer-Wise Learning Rate Decay con factor 0,90, Exponential Moving Average (EMA) con decaimiento 0,995 y calibracion de temperatura con T = 1,0. El resultado se exporta a ONNX en FP32 con optimizacion de grafo, lo que reduce la latencia en CPU aproximadamente 2,3 veces respecto a la exportacion ONNX base y mantiene diferencias de probabilidad nulas frente a PyTorch FP32 en ejemplos sin desbordamiento.

Se evaluo cuantizacion dinamica INT8 y se descarto explicitamente porque degradaba la disentangled attention de DeBERTa-v3, con una diferencia maxima de probabilidad frente a FP32 de 0,8336.

## Capacidades

- Clasificacion de pares texto-hipotesis en NLI (contradiccion, implicacion, neutralidad).
- Deteccion de contradicciones en citas de codigo y documentacion tecnica.
- Ejecucion en CPU con latencia baja (25-31 ms en Apple M3 Pro).
- Modo "refuse-only" en Cairnmind: rechaza contradicciones de alta confianza con umbral 0,75 y delega el resto al juez LLM de Tier-2.
- Integracion via servidor MCP (Model Context Protocol) con clientes como Claude Code, Codex CLI, Cursor, Copilot, Cline y Zed.
- Soporte de idiomas ingles y polaco.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision.

## Casos de uso

- Verificacion de citas en agentes de programacion: el modelo actua como pantalla previa que rechaza citas que contradicen el codigo fuente antes de invocar un LLM juez, reduciendo el coste y la latencia del pipeline.
- Referee local-first en MCP: integrado en el servidor Cairnmind, permite que un agente como Claude Code consulte memoria de proyecto verificada sin salir de la maquina del desarrollador.
- Filtrado de alucinaciones en respuestas sobre repositorios: detecta contradicciones entre afirmaciones del LLM y fragmentos de codigo o comentarios citados, por ejemplo comentarios del tipo `# far below ...`.
- Auditoria de documentacion tecnica: comprobar si afirmaciones en README o guias contradicen el codigo o los comentarios del repositorio.
- Pre-filtro en pipelines de evaluacion de LLM: descartar respuestas claramente contradictorias antes de pasar por un juez de mayor coste en suites de evaluacion de agentes de codigo.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime, es adecuado para portatiles, contenedores ligeros o entornos de desarrollo sin acelerador.
- Verificacion de memoria de proyecto en asistentes de codigo: mantener un registro verificado de hechos sobre el proyecto que los agentes pueden consultar sin riesgo de propagar contradicciones.

## Benchmarks y rendimiento

Resultados medidos por el autor con umbral 0,75 en CPU Apple M3 Pro, comparando con el modelo base `MoritzLaurer/DeBERTa-v3-base`:

| Benchmark (no visto en entrenamiento) | Baseline | Fine-tuned v3 |
|---|---|---|
| Contrastive Stress Holdout v3 (450 pares: 150 contra, 300 entail/neutral) | 63/150 detectadas (42,0%) · 7/300 FP (2,33%) · p50 65,08 ms | 149/150 detectadas (99,33%) · 0/300 FP (0,00%) · p50 30,51 ms |
| Holdout Stress Suite v2 (420 pares, 3 repos no vistos) | 45/140 detectadas (32,14%) · 8/280 FP (2,86%) · p50 65,46 ms | 134/140 detectadas (95,71%) · 2/280 FP (0,71%) · p50 31,16 ms |
| Track 1 Repository & Holdout Traps (108 llamadas) | 3/9 detectadas · 0/99 FP @0,75 · p50 58,06 ms | 3/9 detectadas · 0/99 FP @0,65-0,85 · p50 25,00 ms |
| Errores reales de LoRA 4B (journal-events comment trap) | 0/3 detectadas (0,035 contra) · 0/51 FP · p50 59,26 ms | 1/3 detectadas (0,9918 contra) · 0/51 FP · p50 25,25 ms |
| Corpus completo Track 2 (8 LLM locales, 240 respuestas) | 0/3 detectadas · 0/237 FP · p50 62,85 ms | 1/3 detectadas (0,9918) · 1/237 FP (0,42%) · p50 27,99 ms |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta pensado para ejecucion en CPU via ONNX Runtime.
- Tamano en disco: 704,43 MB para `model.onnx` FP32, mas `tokenizer.json` (8,26 MB) y `config.json` (1.150 B).
- GPU recomendadas: no aplica; no se documenta uso en GPU.
- Cabe en consumer GPU: si, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (libreria declarada); integracion con Cairnmind via `CAIRNMIND_MODEL_DIR` o copiando los archivos a `<data_dir>/models/nli/`.
- Latencia estimada: p50 entre 25 y 31 ms en CPU Apple M3 Pro segun el benchmark del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cairnmind/cairnmind-nli-deberta-v3-base-v3 | ~184 M | no disponible | 99,33% deteccion en Contrastive Stress Holdout v3, 0% FP | MIT | Hugging Face (ONNX) |
| MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli | ~184 M | no disponible | Base de partida; 42,0% deteccion en el mismo holdout | MIT (heredada del base) | Hugging Face |
| MoritzLaurer/DeBERTa-v3-base | ~184 M | no disponible | Baseline usado en la comparativa del autor | MIT | Hugging Face |

La ventaja del modelo v3 frente al base de MoritzLaurer es la especializacion en deteccion de contradicciones en citas de codigo, con una mejora de 42,0% a 99,33% en el holdout especifico del autor y reduccion de latencia de ~65 ms a ~30 ms por la optimizacion ONNX.

## Limitaciones y advertencias

- El modelo esta especializado en deteccion de contradicciones en citas de codigo; su comportamiento fuera de ese dominio no esta documentado.
- No detecta por si solo intercambios de alcance entre archivos (scope swaps) cuando el numero citado coincide literalmente; esos casos dependen del juez LLM de Tier-2 y de `names_check`.
- Se observo un falso rechazo (0,42%) sobre JSON compacto acompanado de un ID hexadecimal con prefijo de digito (`eval_memory:fact`).
- La cuantizacion INT8 degrada gravemente la disentangled attention de DeBERTa-v3; no se recomienda su uso.
- Solo soporta ingles y polaco; no hay evaluacion en castellano.
- La licencia MIT del modelo es compatible con uso comercial, pero la model card menciona tambien Apache-2.0 para el proyecto Cairnmind; conviene verificar la licencia aplicable al conjunto.
- No se han publicado resultados en benchmarks estandar de NLI (MNLI, FEVER, ANLI) para esta version ajustada.
- El numero de descargas (28) y likes (0) indica adopcion temprana; el ecosistema de terceros es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/cairnmind/cairnmind-nli-deberta-v3-base-v3
- Modelo base: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli
- Proyecto Cairnmind: https://cairnmind.dev
- GitHub: https://github.com/piotrwozn/cairnmind
- PyPI: https://pypi.org/project/cairnmind/
- Glama MCP: https://glama.ai/mcp/servers/piotrwozn/cairnmind
- Benchmarks: https://cairnmind.dev/benchmarks/
