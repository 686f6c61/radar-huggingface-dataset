# jabuticaba-ai/jabuticaba-contratos-0.6b-transformersjs

## Resumen

Jabuticaba Contracts 0.6B (Transformers.js layout) es una adaptacion del modelo Qwen3-0.6B de Qwen, publicada por jabuticaba-ai, orientada a la toma de decisiones tipadas sobre texto contractual y conversacional. No es un modelo de proposito general: incorpora cabezas de decision (decision heads) entrenadas especificamente para tareas de clasificacion como ContractNLI (inferencia en lenguaje natural sobre contratos), CLINC150 (intenciones conversacionales) y SIB-200 (clasificacion tematica multilingue). El modelo se distribuye en formato ONNX cuantizado a int4 para ejecutarse en el navegador mediante transformers.js y WebGPU, con un peso de repositorio de 0,4 GB.

La relevancia de esta publicacion radica en su enfoque de "sistema dual" (system-1 / system-2): un paso rapido de decision con margen de confianza y, cuando ese margen es bajo, una generacion explicativa con los mismos pesos. Este diseno permite despliegues en el cliente (navegador) sin servidor, algo poco habitual en modelos de este tipo. La arquitectura base es un transformer denso de 0,6 mil millones de parametros, heredado de Qwen3-0.6B, con contexto nativo de la familia Qwen3.

Esta version concreta es una copia alternativa del especialista `jabuticaba-ai/jabuticaba-contratos-0.6b` en el layout de transformers.js (`config.json` + `onnx/model_q4.onnx`). Los pesos int4 son identicos byte a byte al build de referencia en ONNX Runtime GenAI; solo cambian detalles del grafo para compatibilidad con transformers.js. La licencia es CC BY-SA 4.0, lo que impone obligaciones de atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) con cabezas de decision adicionales |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | int4 (ONNX, `onnx/model_q4.onnx`) |
| Idiomas soportados | en, pt |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (int4), `config.json`, `manifest.json`, `chat_template.jinja`, cabezas en `heads/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros. Sobre esa base se anaden cabezas de decision independientes almacenadas en archivos separados (`heads/`) que se aplican sobre los estados ocultos en posiciones de lectura concretas. Las cabezas se entrenaron sobre tres conjuntos: ContractNLI (inferencia de hipotesis sobre clausulas contractuales), CLINC150 (intenciones de dialogo) y SIB-200 (clasificacion tematica multilingue en ingles y portugues). El pipeline de decision combina prompt, posiciones de lectura, cabeza sobre `hidden_states` y softmax para producir una eleccion, una confianza y un margen.

La innovacion tecnica principal es el esquema de decision tipada con dos modos: una pasada rapida (system-1) que devuelve `choice`, `confidence` y `margin`, y una generacion explicativa (system-2) con los mismos pesos cuando el margen es bajo. El grafo ONNX presenta adaptaciones respecto al build de GenAI: la dimension de cabeza del KV cache esta fijada en el grafo, las filas de tokens se leen de la tabla int4 con operaciones ONNX estandar en lugar de `com.microsoft GatherBlockQuantized`, y `lm_head` se divide en tres partes a lo largo del vocabulario para que el CPU del navegador quepa en memoria wasm32. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decision tipada con opciones cerradas: clasificacion de entailed / contradicted / not mentioned en contratos, intenciones conversacionales y temas.
- Salida estructurada con eleccion, confianza y margen, apta para umbrales y revision humana.
- Generacion de texto explicativo con los mismos pesos para justificar decisiones de bajo margen.
- Ejecucion en navegador via transformers.js y WebGPU, y en CPU del navegador via WASM.
- Soporte multilingue limitado a ingles y portugues.
- Compatibilidad con el pipeline `decision` de transformers.js (PR #1943, en borrador) o con la libreria `s1s2`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Revision de clausulas contractuales en el navegador: el modelo clasifica si un contrato implica, contradice o no menciona una hipotesis dada, util para herramientas de revision legal sin enviar el documento a un servidor.
- Clasificacion de intenciones en asistentes conversacionales: con CLINC150, identifica la intencion del usuario en ingles o portugues y devuelve confianza para enrutar a un humano cuando el margen es bajo.
- Moderacion o triaje de tickets de soporte: clasificacion tematica con SIB-200 para etiquetar y priorizar incidencias en el cliente.
- Precribado de contratos en flujos de cumplimiento: deteccion de clausulas de confidencialidad, devolucion o destruccion de informacion, con umbral de margen para escalar a revision.
- Asistente de escritorio o extension de navegador sin backend: al pesar 0,4 GB y ejecutarse en WebGPU (0,14 s por decision medida), permite inferencia local en equipos de usuario.
- Generacion de explicaciones auditables: cuando la decision tiene margen bajo, el modo generativo produce una justificacion en dos frases que puede registrarse para auditoria.
- Prototipado rapido en entornos web: integracion con transformers.js sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente pruebas de paridad: 20 prompts de comprobacion (no un conjunto de test) con identidad de estados ocultos y probabilidades de cabeza (diferencia maxima 0) entre este build y el de GenAI en CPU de Node, y decisiones 20/20 iguales en WebGPU de Chrome 157 sobre Apple M2 Pro (diferencia maxima de probabilidad de cabeza 0,0055). Tambien se mide latencia: 0,14 s por decision en WebGPU y 1,3 s en CPU WASM, con memoria de pagina de 0,4 GB y 1,1 GB respectivamente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 0,4 GB en int4, por lo que la huella de pesos es reducida.
- GPU recomendadas: cualquier GPU compatible con WebGPU en navegador (probado en Apple M2 Pro); no se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, al ejecutarse en navegador con WebGPU; el modo CPU WASM funciona sin GPU.
- Opciones de despliegue: transformers.js (WebGPU y WASM), libreria `s1s2`, ONNX Runtime GenAI (build de referencia), Node con onnxruntime-node.
- Latencia y throughput: 0,14 s por decision en WebGPU y 1,3 s por decision en CPU WASM (Chrome 157, Apple M2 Pro, 20 prompts); memoria de pagina 0,4 GB en WebGPU y 1,1 GB en CPU (pico de pestana 2,1 GB durante la carga).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| jabuticaba-contratos-0.6b-transformersjs | 0,6B | no disponible | ONNX int4 | CC BY-SA 4.0 | Decision tipada en navegador |
| jabuticaba-contratos-0.6b (GenAI) | 0,6B | no disponible | ONNX Runtime GenAI | CC BY-SA 4.0 | Mismo especialista, build de referencia |
| Qwen3-0.6B | 0,6B | no disponible | safetensors y otros | no disponible en la informacion | Modelo base de proposito general |
| Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2 | 0,6B | no disponible | ONNX int4 | no disponible en la informacion | Publicacion equivalente del mismo autor |

## Limitaciones y advertencias

- Las cabezas de decision son archivos separados en `heads/` y transformers.js por si solo no las lee; es necesaria la libreria `s1s2` o el PR #1943 de transformers.js (en borrador).
- El pipeline `decision` de transformers.js lee logits de etiquetas de opcion, no la cabeza entrenada: coincide con la cabeza en solo 13 de 20 prompts de comprobacion, por lo que se desaconseja su uso sin `s1s2`.
- Los margenes bajos no deben tratarse como decisiones fiables; la model card sugiere umbral (0,2 como ejemplo) y revision o generacion explicativa.
- Diferencias numericas entre WebGPU y CPU (fp16) invierten 3 de 20 decisiones de margen bajo; conviene comparar por dispositivo.
- Idiomas limitados a ingles y portugues; no se documenta soporte de castellano.
- Riesgo de alucinacion en el modo generativo explicativo, ya que reutiliza los mismos pesos de un modelo de 0,6B.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir igual las obras derivadas; revisar implicaciones para uso comercial.
- No se documentan sesgos conocidos ni datos de entrenamiento detallados en la informacion proporcionada.
- Modelo con 19 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-0.6b-transformersjs
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Especialista de referencia (GenAI): https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-0.6b
- Publicacion equivalente: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2
- Repositorio s1s2: https://github.com/eduardoworrel/s1s2
- Codigo de decision en s1s2: https://github.com/eduardoworrel/s1s2/blob/1ecbd80d380a78d43056fa10e0c95745261194a5/src/decide.ts#L85-L139
- PR de transformers.js: https://github.com/huggingface/transformers.js/pull/1943
- Paper referenciado: arxiv:2611.15302 (segun tags del repositorio)
