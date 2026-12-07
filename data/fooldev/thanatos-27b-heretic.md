# FoolDev/Thanatos-27B-HERETIC

## Resumen

Thanatos-27B-HERETIC es un reempaquetado en formato GGUF del modelo denso Qwen 3.8 27B, en su variante "abliterated" (sin censura) denominada Heretic ARA, publicada por heretic-org. El autor, FoolDev, no entrena nada: redistribuye la cuantizacion Q4_K_M de mradermacher con los tensores byte a byte identicos, anade una plantilla de chat ChatML fijada, un proyector de vision y los metadatos necesarios para que Ollama lo cargue en un solo paso. El objetivo es ofrecer una experiencia "listo para ejecutar" de un modelo de razonamiento denso de 27B con entrada de imagen.

Arquitectura Qwen 3.8 densa con 64 capas y una pila de atencion hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention (softmax con GQA). El contexto nativo es de 262.144 tokens, extensible hasta aproximadamente 1,01 millones con YaRN (no habilitado en el bundle). Todos los 27B parametros estan activos en cada token, sin mezcla de expertos.

Es relevante porque demuestra el ecosistema que se ha formado alrededor de los modelos abliterated: la comunidad redistribuye, cuantiza y empaqueta variantes sin censura con tooling de un solo comando, y este repositorio incluye detalles poco habituales como el bloque de prediccion multi-token (MTP) conservado para decodificacion especulativa, lo que acelera la generacion en CPU entre un 10 y un 50 por ciento segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido (Gated DeltaNet + Gated Attention), Qwen 3.8 |
| Parametros totales | 27.320.697.856 (27B, todos activos) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativo; extensible a ~1.01M con YaRN (no habilitado) |
| Tipos de cuantizacion | Q4_K_M (~16,8 GB), Q3_K_M (~13 GB), Q5_K_M (~20 GB) |
| Idiomas soportados | en, zh, ru, es, fr, it, ja, ko, de, ar, tr, pl, sv, nl, he, id, uk, fa, pt, ms, fi, el (22 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arch stamp `qwen35`), proyector de vision `mmproj-f16.gguf` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros con 64 capas y una pila de atencion hibrida: 16 repeticiones del patron `[3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)]`. Gated DeltaNet es atencion lineal con 48 cabezas V, 16 cabezas QK y dimension de cabeza 128; Gated Attention es softmax con GQA, 24 cabezas Q, 4 cabezas KV, dimension de cabeza 256 y RoPE parcial. El tamano oculto es 5120, el intermedio de la FFN 17408 y el vocabulario 248.320 tokens. El sello de arquitectura GGUF es `qwen35`, la etiqueta canonica de la familia hibrida SSM + atencion de Qwen 3.5/3.6/3.8.

No hay entrenamiento en este repositorio: la model card es explicita en que se trata de una cuantizacion redistribuida (`base_model_relation: quantized`) del modelo base heretic-org/Qwen3.8-27B-heretic-ara, a su vez una ablacion "abliterated" del Qwen 3.8 27B original. La abliteration (reduccion del comportamiento de rechazo en las capas base) es trabajo del autor upstream, no de FoolDev. Los datasets listados en el frontmatter y el credito "Teacher: Claude Fable 5" se arrastran de revisiones anteriores de la tarjeta y el propio autor los marca como no verificados. Se conserva el bloque de prediccion multi-token (MTP) NextN (`block_count` 65) para decodificacion especulativa, con `draft_num_predict 4` configurado en las etiquetas de Ollama.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de 262.144 tokens.
- Razonamiento explicito (el modelo emite etiquetas think en su modo de razonamiento).
- Entrada de imagen a texto (pipeline `image-text-to-text`) mediante el proyector de vision incluido.
- Generacion de codigo, con datasets de codigo en el linaje de entrenamiento (microsoft/rStar-Coder).
- Matematicas, con datos de openbmb/UltraData-Math en el linaje.
- Soporte de tool calling y function calling segun las capacidades del Qwen 3.8 base.
- Capacidades de agente y razonamiento multi-paso (etiqueta `agent`).
- Multilingue en 22 idiomas, con espanol entre ellos.
- Variante sin censura (abliterated): reduce el comportamiento de rechazo del modelo original.

## Casos de uso

- Asistencia conversacional local sin conexion: el modelo corre en Ollama con un solo comando y mantiene conversaciones multi-turno con contexto largo, util para entornos con requisitos de privacidad donde no se puede enviar datos a la nube.
- Analisis de documentos extensos: con 262.144 tokens de contexto se pueden procesar contratos, informes o bases de codigo completas en una sola pasada sin trocear.
- Generacion de codigo en pipelines locales: soporta tool calling y puede integrarse en flujos de CI/CD o asistentes de IDE que requieran ejecucion on-premise.
- Razonamiento matematico asistido: el modelo emite cadenas de razonamiento explicitas, adecuado para tutoria o verificacion de calculos paso a paso.
- Procesamiento de imagenes con descripcion textual: capturas de pantalla, diagramas o documentos escaneados convertidos a texto estructurado mediante el proyector de vision.
- Investigacion sobre alineacion y censura: al ser una variante abliterated, sirve para estudiar como varia el comportamiento del modelo al eliminar las capas de rechazo, comparandolo con el Qwen 3.8 original.
- Atencion al cliente automatizada en varios idiomas: los 22 idiomas soportados permiten desplegar un unico modelo para mercados diversos sin cambiar de checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una mejora estimada de velocidad de generacion de 1,1 a 1,5 veces en CPU gracias a la decodificacion especulativa con el bloque MTP, sin cifras absolutas de throughput ni resultados en MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada: ~13 GB para Q3_K_M, ~16,8 GB para Q4_K_M, ~20 GB para Q5_K_M (mas overhead de contexto KV cache; el contexto completo de 262K requiere mucha mas memoria).
- GPU recomendadas: A100 40GB o H100 para contexto completo; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q3_K_M y contexto reducido.
- Despliegue: Ollama (recomendado, version 0.32.15 o superior), llama.cpp (`llama-server` con `--jinja`), LM Studio, Jan, llama-cpp-python, Open WebUI, KoboldCpp.
- Latencia y throughput: no disponibles como cifras absolutas; el autor indica mejora de 1,1 a 1,5 veces en CPU por la decodificacion especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Thanatos-27B-HERETIC | 27B denso | 262.144 | Apache 2.0 | GGUF en HF, Ollama | Variante abliterated con vision y MTP |
| Qwen3.8-27B (original) | 27B denso | 262.144 | Apache 2.0 | HF, multiples formatos | Modelo base con alineacion estandar |
| heretic-org/Qwen3.8-27B-heretic-ara | 27B denso | 262.144 | Apache 2.0 | HF | Abliteration upstream, sin empaquetado Ollama |
| FoolDev/Janus-35B-HERETIC | 35B MoE | no disponible | no disponible | GGUF en HF | Hermano MoE del mismo autor |

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo puede generar contenido que el Qwen 3.8 original rechazaria; esto implica riesgos de seguridad y de cumplimiento en despliegues publicos.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado en tareas de razonamiento largo o con contexto muy extenso.
- La procedencia de los datasets y del "Teacher: Claude Fable 5" no esta verificada por el autor; no deben citarse como registro de entrenamiento.
- El contexto completo de 262.144 tokens exige memoria considerable; en GPUs de consumo hay que reducirlo.
- La extension YaRN a ~1.01M no esta habilitada en el bundle y requeriria configuracion manual.
- El bloque MTP puede no ser aceptado por algunos loaders; el autor proporciona un script para eliminarlo.
- Requiere Ollama 0.32.15 o superior para cargar correctamente el sello `qwen35`.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de censura traslada al desplegador toda la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Modelo base: https://huggingface.co/heretic-org/Qwen3.8-27B-heretic-ara
- Cuantizacion upstream de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-27B-heretic-ara-GGUF
- Modelo hermano MoE: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
