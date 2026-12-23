# Charomi-AI/Charomi-1.5-120B-FP8

## Resumen

Charomi-1.5-120B-FP8 es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Charomi-AI, derivado del modelo base Qwen/Qwen3.5-122B-A10B-FP8 y publicado en formato FP8. Cuenta con aproximadamente 125.000 millones de parametros totales y unos 10.000 millones de parametros activos por token, lo que permite ejecutar un modelo de gran escala con un coste computacional por inferencia equivalente al de un modelo denso de ~10B. La arquitectura declarada en los metadatos es `qwen3_5_moe` y el pipeline es de tipo `image-text-to-text`, por lo que acepta entradas de imagen y texto y produce texto.

El modelo se presenta como una variante afinada o adaptada bajo la marca "Charomi 1.5" con etiquetas propias (`charomi`, `charomi-1.5`, `hakos`) y orientada a razonamiento complejo, arquitectura de software y desarrollo, segun la model card. La licencia es Apache 2.0, lo que facilita su uso comercial siempre que se respeten las condiciones de atribucion. El repositorio ocupa 127,2 GB en safetensors, coherente con pesos en precision de 8 bits.

Su relevancia actual radica en que combina tres elementos demandados en 2025-2026: arquitectura MoE de gran escala con pocos parametros activos, cuantizacion nativa FP8 optimizada para vLLM y capacidad multimodal de entrada. No obstante, la model card advierte explicitamente de que "no es el modelo final" y que los benchmarks y detalles tecnicos se publicaran mas adelante, por lo que la informacion disponible es escasa y debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), multimodal image-text-to-text |
| Parametros totales | 125.086.497.008 (~125B) |
| Parametros activos | ~10B (indicado en la model card como "120B / 10B active") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato nativo del checkpoint); no se indican otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 127,2 GB) |
| Modelo base | Qwen/Qwen3.5-122B-A10B-FP8 |
| Pipeline | image-text-to-text |
| Motor recomendado | vLLM (segun tag) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), heredada del modelo base Qwen3.5-122B-A10B-FP8, tal como indica el tag `qwen3_5_moe`. El checkpoint tiene 125.086.497.008 parametros totales y, segun la model card, ~10B activos por token, lo que situa la relacion de activacion en torno al 8%. Esta configuracion permite escalar la capacidad total del modelo manteniendo un coste de inferencia por token comparable al de un modelo denso de 10B, a cambio de un mayor consumo de memoria para almacenar todos los expertos.

El modelo es multimodal de entrada: el pipeline `image-text-to-text` indica que acepta imagenes junto con texto y genera respuestas textuales, lo que sugiere un codificador visual integrado en el modelo base. La cuantizacion es FP8, formato de 8 bits con escalado que reduce a la mitad la huella de memoria frente a BF16/FP16 y que vLLM soporta de forma nativa en GPU con soporte de FP8 (Hopper y posteriores, y parcialmente Ada).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card indica que los detalles se publicaran mas adelante.

## Capacidades

- Generacion de texto y razonamiento de proposito general, orientado segun la model card a "razonamiento complejo, arquitectura y desarrollo".
- Procesamiento multimodal de entrada (imagen + texto) con salida de texto, segun el pipeline `image-text-to-text`.
- Uso en conversaciones multi-turno (tag `conversational`).
- Capacidad de mezcla de expertos con ~10B parametros activos, que favorece el throughput en despliegues de servidor.
- Compatibilidad con vLLM, lo que habilita despliegue con batching continuo y paralelismo tensor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues concretas: no disponible en la informacion proporcionada.
- Modo thinking, vision avanzada o audio: no disponible en la informacion proporcionada (solo se confirma entrada de imagen).

## Casos de uso

- Asistente de desarrollo de software: el modelo se presenta explicitamente para "arquitectura y desarrollo", por lo que encaja en tareas de diseno de sistemas, revision de codigo y explicacion de arquitecturas. Su ventana de contexto no esta publicada, asi que habria que validar el tamano real antes de usarlo con repositorios grandes.
- Analisis de diagramas y capturas tecnicas: al ser `image-text-to-text`, puede recibir diagramas de arquitectura, capturas de pantalla de errores o esquemas UML y devolver texto explicativo, util en soporte tecnico y documentacion.
- Documentacion tecnica asistida: generacion de README, comentarios de codigo y documentacion de API a partir de descripciones textuales e imagenes de referencia.
- Despliegue en servidor con vLLM: el tag `vllm` y el formato FP8 indican que el checkpoint esta pensado para servirse con vLLM en GPU Hopper o superior, con batching continuo para atender multiples peticiones concurrentes.
- Prototipado de agentes de investigacion: combinando entrada de imagen y texto, puede resumir articulos con figuras o extraer informacion de graficos, aunque las capacidades de agente no estan confirmadas.
- Evaluacion comparativa de modelos MoE: por su relacion 125B totales / 10B activos, es un candidato para estudios de coste-calidad frente a modelos densos de ~10B y MoE mas grandes.
- Uso comercial en productos derivados: la licencia Apache 2.0 permite integrar el modelo en productos propietarios con atribucion, siempre que se cumplan los terminos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "los benchmarks, pruebas y detalles estaran disponibles mas adelante".

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 de ~125B parametros, el checkpoint ocupa aproximadamente 125 GB, por lo que se necesita al menos ~130 GB de VRAM para cargar los pesos completos, mas overhead de KV cache y activaciones.
- GPU recomendadas: configuraciones multi-GPU como 2x H100 80GB, 2x H200 141GB o 1x B200 180GB para FP8 nativo. En A100 (sin FP8 nativo) habria que de-cuantizar o usar kernels emulados, con mayor coste.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de 48 GB; requeriria offloading a CPU/RAM, lo que degrada fuertemente la latencia.
- Opciones de despliegue: vLLM es el motor recomendado por el tag `vllm` y por el formato FP8. llama.cpp, Ollama y TGI no estan confirmados para este checkpoint; TGI podria requerir conversion.
- Latencia y throughput estimados: no disponibles. Con ~10B parametros activos, el throughput por token deberia ser comparable al de un modelo denso de 10B en FP8, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Charomi-1.5-120B-FP8 | ~125B | ~10B | no disponible | Apache 2.0 | Derivado de Qwen3.5-122B-A10B-FP8, multimodal, FP8 |
| Qwen/Qwen3.5-122B-A10B-FP8 | ~122B | ~10B | no disponible | Apache 2.0 | Modelo base declarado; mismas capacidades estructurales |
| Modelos MoE densos de ~10B activos (familia Qwen3.5) | variable | ~10B | no disponible | Apache 2.0 | Alternativas de la misma familia; no se dispone de datos concretos |

La comparativa detallada con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. El unico comparable directo identificable es el modelo base Qwen/Qwen3.5-122B-A10B-FP8, del que Charomi-1.5 hereda arquitectura y pesos cuantizados.

## Limitaciones y advertencias

- Modelo no final: la model card advierte de que "no es el modelo final" y que se actualizara, por lo que el comportamiento puede cambiar entre versiones.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, lo que impide validar afirmaciones de rendimiento.
- Contexto desconocido: no se publica la longitud de contexto, un dato critico para planificar casos de uso con documentos largos.
- Idiomas no declarados: no se especifican los idiomas soportados; la model card esta en ruso e ingles, pero no confirma cobertura multilingue.
- Riesgo de alucinacion: al no haber informacion sobre alineacion (RLHF/DPO) ni evaluaciones de fidelidad, debe asumirse riesgo estandar de alucinacion en tareas factuales.
- Sesgos: no hay informacion sobre composicion del dataset de entrenamiento ni evaluaciones de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, al derivar de Qwen3.5 conviene revisar tambien los terminos del modelo base.
- Huella de memoria elevada: 127,2 GB de checkpoint obligan a infraestructura multi-GPU o GPU de gran memoria; no es desplegable en hardware consumer.
- Soporte de tool calling y agentes no confirmado: no debe asumirse en produccion sin validacion previa.
- Repositorio con pocas descargas (75) y 1 like: senal de proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Charomi-AI/Charomi-1.5-120B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B-FP8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
