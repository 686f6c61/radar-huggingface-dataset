# gogamza/kotag-guard-0.8b

## Resumen

`kotag-guard-0.8b` es un modelo de guardrail especializado en la deteccion y enmascarado de informacion personal identificable (PII) en coreano, desarrollado por el usuario de Hugging Face `gogamza` como un fine-tuning de `gogamza/kotag-0.8b`, cuyo backbone es `Qwen/Qwen3.5-0.8B`. A diferencia de los modelos NER clasicos, distingue figuras publicas, personajes historicos y lugares emblematicos de datos personales privados (clientes, empleados, pacientes) segun el contexto de la consulta, evitando enmascarar nombres como "이순신" o "강남역" cuando aparecen en preguntas de conocimiento general.

El modelo realiza etiquetado en una sola pasada forward sin generacion autoregresiva (aproximadamente 17 ms con cache de prefijo en GPU) y soporta dos modos de operacion: `assistant`, que preserva entidades publicas, y `strict`, que enmascara cualquier entidad sensible. Con 752 millones de parametros, licencia Apache-2.0 y un vocabulario de 248.077 tokens, esta disenado para integrarse como capa de proteccion en pipelines de LLM de produccion que procesan texto en coreano.

Su relevancia actual radica en que aborda un problema practico de los guardrails de privacidad: el enmascarado indiscriminado degrada las respuestas de los LLM en consultas factuales, mientras que un enmascarado excesivamente permisivo expone datos personales reales. El modelo resuelve ese compromiso mediante clasificacion contextual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text` / `Qwen3_5TextModel`), con cabeza de lectura lineal `Linear(hidden, 255)` para etiquetado de tokens |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base Qwen3.5-0.8B admite cuantizacion estandar, pero no se documenta en la ficha) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `readout.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto `Qwen3.5-0.8B` (familia Qwen3.5, arquitectura transformer decoder-only) y se especializa mediante fine-tuning supervisado sobre `gogamza/kotag-0.8b`. La cabeza de clasificacion es una capa lineal `Linear(hidden, 255)` que proyecta los estados ocultos a codigos de opcion definidos en `decision_config.json` (formato v1), permitiendo etiquetado de secuencias por token en una unica pasada forward sin decodificacion generativa.

Una innovacion destacable es la eliminacion de los pesos multimodales de vision (`visual.*`, 201,21 MB) en la revision `main`, manteniendo el vocabulario completo de 248.077 tokens y los pesos de lenguaje de forma 100% lossless (`max|Δprob| = 0.000000e+00`, con puntuaciones identicas en `eval_pii_guard`). El modelo incluye ademas una cache de prefijo LRU multi-tarea (`prefix_cache_size=8` en `kotag.py`) que reduce la latencia a unos 17 ms en GPU. La revision `v1.0` conserva el snapshot multimodal original de 1,71 GB para cargadores antiguos.

Los datos de entrenamiento incorporan benchmarks y datasets publicos coreanos: KLUE-NER (CC BY-SA 4.0), KDPII (Zenodo / IEEE Access 2024, CC BY 4.0), Wikipedia en coreano (CC BY-SA 4.0) y datos de AI Hub (`속성기반 감정분석 데이터`). No se documenta el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Etiquetado de secuencias (token classification) para PII en coreano en una sola pasada forward, sin generacion.
- Enmascarado contextual que distingue figuras publicas, personajes historicos y lugares emblematicos de datos personales privados.
- Dos modos de operacion: `assistant` (preserva entidades publicas) y `strict` (enmascara toda entidad sensible).
- Clasificacion contextual `choose` para decidir entre `Public` y `Private`.
- Deteccion de las siguientes categorias: nombres de personas privadas (NAME), telefonos (PHONE), correos electronicos (EMAIL), numeros de registro de residente (RRN), tarjetas (CARD), cuentas bancarias (ACCOUNT) y direcciones detalladas (ADDRESS).
- Capa de regex complementaria (Layer 1) para telefonos y numeros de cuenta en el proxy `kotag-guard`.
- Integracion con el proxy `kotag-guard` (`pip install "kotag-guard[ml]"`) y uso directo mediante la clase `KoTagger` de `kotag.py`.
- No soporta generacion de texto, razonamiento generativo ni tool calling: es un modelo discriminativo de etiquetado.

## Casos de uso

- Proteccion de PII en atencion al cliente: el modelo enmascara nombres de clientes, telefonos y cuentas bancarias en conversaciones multi-turno antes de enviarlas a un LLM externo, preservando el contexto necesario para la respuesta.
- Filtrado de entradas en pipelines RAG: se aplica como paso previo al envio de documentos o consultas a un modelo generativo, evitando la fuga de datos personales a APIs de terceros.
- Cumplimiento normativo de privacidad en coreano: integrado en flujos de procesamiento de textos que deben cumplir requisitos de proteccion de datos (por ejemplo, normativa coreana de informacion personal), con registro de entidades detectadas.
- Enmascarado selectivo en asistentes de conocimiento: en modo `assistant`, permite responder preguntas sobre figuras historicas o lugares sin degradar la respuesta, mientras protege datos privados que aparezcan en la misma consulta.
- Procesamiento de registros de soporte tecnico: extraccion y anonimizacion de nombres de empleados, direcciones y telefonos en tickets antes de almacenarlos o analizarlos.
- Moderacion de contenido en plataformas: deteccion de datos personales en publicaciones o mensajes de usuarios en coreano para su redaccion automatica.
- Preprocesamiento de datasets para entrenamiento: anonimizacion de corpus coreanos antes de su uso en fine-tuning de otros modelos.

## Benchmarks y rendimiento

Evaluacion contextual publico-vs-privado (310 muestras no vistas, entidades disjuntas):

| Subconjunto | Metrica | `kotag-guard-0.8B` (v1.0) | `kotag-0.8B` (v1.6 baseline) |
|---|---|---|---|
| Figuras publicas no vistas (80 filas) | Tasa de paso sin marcas falsas | 100,0% (0/80) | 8,8% (73/80) |
| Lugares publicos no vistos (40 filas) | Tasa de paso sin marcas falsas | 100,0% (0/40) | 75,0% (10/40) |
| PII privada homonima con identificadores (40 filas) | Entity F1 / filas limpias | 0,996 / 97,5% | 0,937 / 85,0% |
| Nombres privados homonimos sin identificadores (50 filas) | Entity F1 / filas limpias | 1,000 / 100,0% | 0,952 / 98,0% |
| Direcciones privadas no vistas (40 filas) | Entity F1 / filas limpias | 1,000 / 100,0% | 0,741 / 75,0% |
| Clasificacion contextual `choose` (60 items) | Precision (Public vs Private) | 100,0% (60/60) | 53,3% |

Evaluacion estandar en modo estricto (`decoded(1.0)`):

| Benchmark | Full-row Mask | Char Recall | Span F1 | Filas con marca falsa (FPR) |
|---|---|---|---|---|
| KDPII dialogos (7 tipos core, 4.873 filas) | 92,6% | 98,4% | 0,754 | 6,0% |
| Formatos sinteticos inusuales (196 filas) | 89,8% | 98,7% | 0,923 | — |
| Frases de persona KLUE-NER (154 filas) | 68,8% | 76,2% | 0,819 | 6,5% (negativo no visto) |

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de texto ocupa 1.504,82 MB en safetensors; en precision completa se situa en torno a 1,5-2 GB, y con cuantizacion de 8 bits o 4 bits puede reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; en produccion, A100, H100 o L4 para mayor throughput; en consumer, RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y algunos iGPU con suficiente memoria compartida.
- Opciones de despliegue: proxy `kotag-guard` (`kotag-guard serve --model gogamza/kotag-guard-0.8b --context-mode assistant`), uso directo mediante `kotag.py` (`KoTagger`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 17 ms por inferencia en GPU con cache de prefijo; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kotag-guard-0.8b` | 752 M | No disponible | Guardrail PII contextual en coreano, etiquetado en una pasada | Apache-2.0 | Hugging Face |
| `gogamza/kotag-0.8b` (v1.6) | No disponible | No disponible | Etiquetado coreano base, sin distincion contextual publico/privado | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` | ~0,8 B | No disponible | LLM generativo multilingue con modo thinking | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos NER o de guardrail PII en coreano en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- El modelo solo soporta coreano; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Al ser un modelo discriminativo de etiquetado, no genera texto ni razona: no debe usarse como LLM general.
- En el benchmark KLUE-NER de frases de persona, la tasa de enmascarado completo de fila es del 68,8% y el recall de caracteres del 76,2%, lo que indica que algunas entidades pueden quedar sin enmascarar.
- Tasa de filas con marcas falsas del 6,0-6,5% en modo estricto: puede enmascarar entidades que no deberian protegerse, especialmente en contextos ambiguos.
- La distincion publico/privado depende del prompt de instrucciones y del modo elegido; un prompt mal construido puede degradar la precision.
- Riesgo de alucinacion no aplica directamente por ser un modelo discriminativo, pero si riesgo de clasificacion erronea en entidades homonimas o poco frecuentes.
- La licencia Apache-2.0 permite uso comercial, pero los datasets subyacentes (KLUE-NER CC BY-SA 4.0, KDPII CC BY 4.0, Wikipedia CC BY-SA 4.0, AI Hub) imponen obligaciones de atribucion que deben respetarse.
- La revision `main` elimina los pesos de vision; si se necesita el snapshot multimodal original debe usarse `--revision v1.0`.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gogamza/kotag-guard-0.8b
- Modelo base: https://huggingface.co/gogamza/kotag-0.8b
- Backbone: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del proxy KoTag Guard: https://github.com/haven-jeon/kotag-guard
- README en coreano: https://huggingface.co/gogamza/kotag-guard-0.8b/blob/main/README_ko.md
