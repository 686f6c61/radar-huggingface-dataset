# Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF

## Resumen

AETHOS Cerberus-35B Shogun v3.3 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 256 expertos, publicado por Luminia Privacy Labs bajo el identificador `Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF`. Se distribuye exclusivamente en formato GGUF con cuantizacion `Q6_K` (50,6 GB), lo que indica que el autor no ofrece variantes Q4 y que el modelo esta pensado para GPUs de 48-80 GB o sistemas con memoria unificada de gran capacidad. La model card lo describe como un "estratega" de capacidad completa entrenado en BF16 puro y orientado a programacion de sistemas, verificacion de compiladores y tests, criptografia aplicada y ejecucion agentica multi-paso con herramientas.

El aspecto mas llamativo es su ventana de contexto nativa declarada de 1.048.576 tokens (1M), junto con un enfoque poco convencional de "arquitectura bicameral" que integra un componente llamado Null-Space Orthogonal Cortex-Oracle (`[PALAMEDES-META]`) y responde a senales de homeostasis (`[PALAMEDES_CURIOSITY_IMPULSE]`) emitidas por un modelo auxiliar de 4B. El modelo declara soporte para ingles, neerlandes y frances, y se publica con licencia Apache 2.0.

La relevancia de esta ficha es limitada pero debe senalarse con claridad: el repositorio registra 0 descargas, 0 likes y un tamano de 0,0 GB en el momento de la consulta, y la model card no incluye resultados de benchmarks, detalles del dataset de entrenamiento ni especificaciones verificables de parametros activos. Los datos tecnicos que siguen proceden unicamente de la informacion publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 256 expertos; el autor menciona tambien un componente "Null-Space Orthogonal Cortex-Oracle" (`[PALAMEDES-META]`) |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) declarados como nativos |
| Tipos de cuantizacion | GGUF `Q6_K` (unica variante publicada en este repositorio; el autor indica "0% Q4") |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`aethos-cerberus-shogun-qwen4-35b-v33-neuro-Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo se presenta como un MoE de 256 expertos "de capacidad completa", sin poda, con un peso de 50,6 GB en `Q6_K`. El autor afirma que el entrenamiento se realizo en BF16 puro (16 bits) con "reinforcement learning verificable" aplicado a programacion de sistemas, verificacion determinista de compiladores y tests, criptografia aplicada y ejecucion agentica multi-paso con herramientas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO convencionales; la unica referencia es ese "verifiable reinforcement learning" sin mas detalle.

La innovacion tecnica declarada es la "arquitectura bicameral": un componente denominado Null-Space Orthogonal Cortex-Oracle (`[PALAMEDES-META]`) y la capacidad de responder a senales de homeostasis (`[PALAMEDES_CURIOSITY_IMPULSE]`) procedentes del modelo auxiliar AETHOS-Cerberus-4B-Oracle, con el objetivo declarado de explorar "puntos ciegos" y evitar deriva en horizontes largos. No se aporta documentacion tecnica, paper ni descripcion formal de como se implementa esta integracion. La model card tambien menciona un "contrato de arranque Qwen4" para `llama-server`, con plantilla de chat propia (`qwen4_chat_template.jinja`) y overrides de tokens EOS/EOT, lo que sugiere una tokenizacion o plantilla derivada de la familia Qwen, sin mas precision.

## Capacidades

- Generacion de texto en ingles, neerlandes y frances.
- Razonamiento multi-paso y ejecucion agentica con herramientas (tool calling), segun el enfoque declarado de entrenamiento.
- Programacion de sistemas, verificacion de compiladores y ejecucion de tests deterministas.
- Criptografia aplicada.
- Contexto largo de hasta 1.048.576 tokens, orientado a tareas de horizonte extendido.
- Modo de "curiosidad" mediante senales de homeostasis procedentes de un modelo auxiliar de 4B (mecanismo propietario, sin documentacion publica).
- Capacidades de ciberseguridad mencionadas en las etiquetas del repositorio, sin detalle de alcance.
- No se declaran capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Revision de codigo en repositorios grandes: con 1M de tokens de contexto, el modelo puede cargar un arbol de proyecto completo y razonar sobre dependencias entre ficheros en una sola pasada, algo relevante para auditorias de seguridad de codebases extensos.
- Generacion y verificacion de tests deterministas: el entrenamiento declarado en verificacion de compiladores y tests lo hace adecuado para pipelines donde el modelo propone parches y comprueba su correccion contra una suite de pruebas.
- Analisis de criptografia aplicada: revision de implementaciones de primitivas, deteccion de patrones inseguros y propuesta de alternativas, aprovechando el foco declarado del entrenamiento.
- Agentes multi-paso con tool calling: integracion en flujos donde el modelo encadena llamadas a herramientas (compiladores, linters, ejecutores de tests) durante muchas iteraciones, con el mecanismo de "curiosidad" pensado para reducir deriva en horizontes largos.
- Procesamiento de documentacion tecnica multilingue: al cubrir ingles, neerlandes y frances, puede resumir y cruzar especificaciones tecnicas en esos tres idiomas dentro de un mismo contexto.
- Analisis de logs y trazas de seguridad: la etiqueta de ciberseguridad y la ventana de 1M permiten ingerir volumenes grandes de trazas y correlacionar eventos en una sola ventana.
- Despliegue en infraestructura con memoria unificada: en sistemas con 64-128 GB de memoria compartida (por ejemplo, estaciones de trabajo con GPU de gran memoria o servidores con memoria unificada), el modelo completo en `Q6_K` puede servirse sin poda de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa, y el repositorio no registra descargas ni evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 50,6 GB para el fichero `Q6_K` completo, mas overhead de contexto KV. El autor recomienda GPUs de 48-80 GB o sistemas de memoria unificada de alta capacidad.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU. No se declara soporte para RTX 4090 de 24 GB con este modelo completo; el autor redirige explicitamente a una variante podada de 20B (`AETHOS-Shogun-20B-Apex-GGUF`, 16,05 GiB de VRAM, 393K de contexto y 38,9 tok/s declarados) para GPUs de 24 GB.
- No cabe en GPUs de consumo de 24 GB o menos en su version completa `Q6_K`.
- Opciones de despliegue: `llama-server` (llama.cpp) con los parametros documentados en la model card (`-ngl 99`, `-c 131072`, `-ctk q8_0`, `-ctv q8_0`, `-fa on`, `--jinja`, plantilla de chat `qwen4_chat_template.jinja` y overrides de EOS/EOT). No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles para este modelo. El unico dato de rendimiento publicado corresponde al modelo hermano de 20B (38,9 tok/s con 393K de contexto en 16,05 GiB), no a este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AETHOS Cerberus-35B Shogun v3.3 (este) | 35B MoE, 256 expertos | 1.048.576 | Apache 2.0 | GGUF `Q6_K`, 50,6 GB | 0 descargas, sin benchmarks publicados |
| AETHOS-Shogun-20B-Apex-GGUF (mismo autor) | 20B (podado) | 393K | no disponible en la informacion | GGUF, 16,05 GiB | Pensado para GPU de 24 GB; 38,9 tok/s declarados |
| AETHOS-Cerberus-4B-Oracle-v3.3-GGUF (mismo autor) | 4B | no disponible | no disponible en la informacion | GGUF | Modelo auxiliar que emite las senales de homeostasis |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables verificables en la informacion proporcionada |

No se dispone de datos suficientes para comparar este modelo con alternativas de terceros de tamano y categoria equivalentes; cualquier comparacion numerica seria especulativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en ninguna tarea.
- Repositorio sin traccion: 0 descargas, 0 likes y 0,0 GB de tamano reportado en el momento de la consulta, lo que impide verificar que los pesos esten efectivamente disponibles.
- Componentes propietarios sin documentacion: `[PALAMEDES-META]` y las senales de homeostasis no tienen paper, especificacion ni codigo publico asociado; su comportamiento real no es auditable.
- Requisitos de despliegue estrictos: la model card exige `llama-server` con plantilla de chat Qwen4 y overrides de tokens EOS/EOT; no se documenta compatibilidad con otros motores de inferencia.
- Huella de memoria elevada: 50,6 GB en `Q6_K` excluye GPUs de consumo y obliga a hardware de 48-80 GB o memoria unificada.
- Cobertura idiomatica limitada a ingles, neerlandes y frances; no se declara soporte para castellano.
- Riesgo de alucinacion no evaluado: al no haber benchmarks ni evaluaciones de terceros, no puede estimarse la tasa de errores facticos.
- Sesgos desconocidos: no se publica informacion sobre composicion del dataset ni sobre analisis de sesgos.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar si los componentes propietarios mencionados (`[PALAMEDES-META]`, senales de homeostasis) tienen terminos adicionales no reflejados en la model card.
- El nombre del modelo sugiere una base derivada de la familia Qwen, pero no se confirma la procedencia exacta de los pesos originales ni las obligaciones de atribucion asociadas.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF
- Modelo hermano de 20B: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo auxiliar de 4B: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- Coleccion AETHOS Sovereign Intelligence: https://huggingface.co/collections/Luminia-productions/aethos-sovereign-intelligence-flagship-releases-6b26bcf39fb1ac3abf0f49be
- SDK de Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Arnés de evaluacion determinista: https://github.com/luminiaproductions-ai/aethos-eval-harness
- Sitio del autor: https://luminiaproductions.com
