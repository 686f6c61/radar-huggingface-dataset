# jabuticaba-ai/jabuticaba-contratos-3b-transformersjs

## Resumen

Jabuticaba Contracts 3B (Transformers.js) es un modelo especializado en clasificación y toma de decisiones sobre texto contractual, desarrollado por jabuticaba-ai como una variante de despliegue del modelo `jabuticaba-contratos-3b`. Se construye sobre SmolLM3-3B de Hugging Face y añade cabezas de decisión entrenadas específicamente para tareas de inferencia de lenguaje natural (NLI) sobre contratos, clasificación de intenciones y clasificación de temas multilingüe. Su propuesta diferencial es un esquema de "sistema dual" (s1s2) que combina decisiones tipadas de una sola pasada con generación de texto de apoyo usando los mismos pesos.

La versión que nos ocupa está empaquetada en el formato de Transformers.js (`config.json` + `onnx/model_q4.onnx`), pensada para aplicaciones web que ya usan esa librería y quieren ejecutar el modelo en el navegador, tanto por WebGPU como por CPU mediante WASM. Los pesos int4 son idénticos byte a byte a los del build de referencia basado en ONNX Runtime GenAI, y la model card reporta paridad exacta en estados ocultos y probabilidades de cabeza sobre 20 prompts de verificación en Node CPU, así como paridad de decisión en 20 de 20 prompts entre WebGPU y CPU.

El modelo es relevante para desarrolladores que necesitan clasificación contractual estructurada con confianza calibrada y margen de decisión, ejecutable localmente en el navegador sin depender de una API externa. Su licencia CC BY-SA 4.0 viene heredada del dataset SIB-200, lo que condiciona el uso comercial y la distribución de obras derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3-3B) con cabezas de decisión adicionales |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (q4 ONNX); pesos int4 idénticos al build GenAI |
| Idiomas soportados | en, pt |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`onnx/model_q4.onnx`), cabezas en `heads/`, manifiestos JSON |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3.000 millones de parámetros, y le añade cabezas de decisión separadas (almacenadas en `heads/`) que se aplican sobre estados ocultos en posiciones de lectura concretas. El esquema s1s2 distingue un "sistema 1" de decisión rápida de una sola pasada, que produce una elección tipada con probabilidad y margen, y un "sistema 2" de generación de texto que reutiliza los mismos pesos para explicar o revisar la decisión cuando el margen es bajo. Las cabezas se entrenaron sobre tareas de ContractNLI (inferencia sobre cláusulas contractuales), CLINC150 (clasificación de intenciones) y SIB-200 (clasificación de temas multilingüe), y el modelo espera los enunciados y opciones exactos definidos en los manifiestos (`lab`, `clinc`, `sib_en`, `sib_pt`).

El empaquetado para Transformers.js introduce cambios en el grafo respecto al build GenAI: la dimensión de cabeza del KV cache queda fijada en el grafo, las filas de tokens se leen de la tabla int4 con operadores ONNX estándar en lugar de `com.microsoft GatherBlockQuantized` (por ausencia de kernel en CPU de navegador), y `lm_head` se divide en cuatro partes a lo largo del vocabulario para que la CPU del navegador quepa en memoria wasm32. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación contractual tipada: decide entre opciones como Entailment, Contradiction y Not mentioned sobre hipótesis acerca de cláusulas, con probabilidad y margen por respuesta.
- Clasificación de intenciones conversacionales (CLINC150) mediante el manifiesto `clinc`.
- Clasificación de temas multilingüe en inglés y portugués (SIB-200) mediante `sib_en` y `sib_pt`.
- Generación de texto de apoyo con los mismos pesos para explicar una decisión en lenguaje natural.
- Decisiones tipadas con confianza y margen, pensadas para enrutar casos dudosos a revisión humana.
- Ejecución en navegador mediante Transformers.js, con backend WebGPU y CPU (WASM).
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible más allá del patrón decisión-generación descrito.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Revisión automatizada de cláusulas de confidencialidad: el modelo evalúa si un contrato implica, contradice o no menciona una hipótesis concreta sobre obligaciones de devolución o destrucción de información, devolviendo una etiqueta con confianza y margen para priorizar la revisión legal.
- Triaje de contratos en aplicaciones web sin backend: al ejecutarse en el navegador con Transformers.js, permite clasificar contratos subidos por el usuario sin enviar el documento a un servidor, lo que reduce riesgos de confidencialidad.
- Enrutado de consultas en asistentes conversacionales: con el manifiesto CLINC150, clasifica la intención del usuario en dominios predefinidos y permite dirigir la conversación al flujo adecuado.
- Clasificación temática de documentos en inglés y portugués: con los manifiestos SIB-200, etiqueta textos por tema en aplicaciones editoriales o de moderación bilingüe.
- Control de calidad con umbral de margen: cuando el margen de decisión cae por debajo de un umbral configurable, el sistema solicita una explicación generada por el mismo modelo y la envía a un revisor humano, combinando automatización y supervisión.
- Demos y prototipos en el navegador: la paridad medida entre WebGPU y CPU (20 de 20 decisiones iguales) permite validar el comportamiento en portátiles con GPU integrada antes de desplegar en producción.
- Extracción de señales estructuradas en pipelines de análisis documental: las decisiones tipadas con probabilidad y margen se integran como features en sistemas de gestión contractual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí reporta mediciones de paridad y latencia, que se recogen a continuación:

| Medición | Entorno | Resultado |
|---|---|---|
| Paridad de estado oculto (20 prompts) | Node CPU, onnxruntime-node 1.30.0, transformers.js 4.3.1 | max abs diff 0 |
| Paridad de probabilidades de cabeza (20 prompts) | Node CPU | max abs diff 0 |
| Paridad de decisiones (20 prompts) | Node CPU | 20/20 iguales al build GenAI |
| Paridad de decisiones (10 prompts) | Chrome 157 WebGPU, Apple M2 Pro | 10/10 iguales al build GenAI |
| Diferencia de probabilidad de cabeza (10 prompts) | Chrome 157 WebGPU | max abs diff 0.0036 |
| Latencia por decisión | Chrome 157 WebGPU, Apple M2 Pro | 0,65 s |
| Latencia por decisión | Chrome 157 CPU (WASM), Apple M2 Pro | 10,2 s |
| Memoria de página | WebGPU | 0,5 GB (sin contar buffers GPU) |
| Memoria de página | CPU (WASM) | 2,8 GB (pico de pestaña 5,4 GB durante la carga) |
| Acuerdo `pipeline("decision")` frente a cabeza entrenada | Node CPU | 17/20 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,8 GB y los pesos son int4.
- Memoria de página medida en navegador: 0,5 GB con WebGPU y 2,8 GB con CPU WASM (pico de 5,4 GB durante la carga).
- GPU recomendadas: no se especifican modelos concretos; la medición de referencia usa una Apple M2 Pro con WebGPU en Chrome 157.
- Cabe en GPU de consumo: sí, según el tamaño int4 y el repo de 1,8 GB; no se detallan modelos concretos de NVIDIA o AMD.
- Opciones de despliegue: Transformers.js en navegador (WebGPU y WASM), onnxruntime-node en Node, y el build de referencia con ONNX Runtime GenAI en el repositorio `jabuticaba-contratos-3b`.
- Latencia y throughput: 0,65 s por decisión en WebGPU y 10,2 s por decisión en CPU WASM sobre Apple M2 Pro, con los 20 prompts de verificación; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jabuticaba-contratos-3b-transformersjs | 3B | no disponible | Clasificación contractual con cabezas de decisión, formato Transformers.js | CC BY-SA 4.0 | Hugging Face |
| jabuticaba-contratos-3b | 3B | no disponible | Mismo especialista en formato ONNX Runtime GenAI | CC BY-SA 4.0 | Hugging Face |
| eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2 | 3B | no disponible | Publicación alternativa del mismo especialista | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las cabezas de decisión son ficheros separados en `heads/` y solo las aplica la librería s1s2; Transformers.js por sí solo no las lee.
- `pipeline("decision")` lee logits de etiquetas de opción, no la cabeza entrenada, y solo coincide con ella en 17 de 20 prompts de verificación; la model card recomienda usar s1s2.
- Las opciones y los enunciados deben coincidir con los del manifiesto (`lab`, `clinc`, `sib_en`, `sib_pt`); el modelo se entrenó con esas palabras exactas.
- El grafo modifica el KV cache, la lectura de la tabla int4 y el `lm_head` respecto al build GenAI; los pesos son idénticos, pero el comportamiento depende de esas adaptaciones.
- La ejecución en CPU WASM es lenta (10,2 s por decisión) y consume hasta 5,4 GB de pico de pestaña durante la carga.
- Riesgo de alucinación en la generación de explicaciones del "sistema 2": el texto generado no está verificado y debe tratarse como apoyo, no como fuente de verdad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: solo inglés y portugués; no se reporta soporte de castellano.
- La licencia CC BY-SA 4.0 impone ShareAlike por herencia de SIB-200, lo que condiciona el uso comercial y la distribución de obras derivadas.
- No se han publicado datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar el modelo con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-3b-transformersjs
- Modelo de referencia (formato GenAI): https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-3b
- Publicación alternativa: https://huggingface.co/eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de la librería s1s2: https://github.com/eduardoworrel/s1s2
- Código de decisión de referencia: https://github.com/eduardoworrel/s1s2/blob/1ecbd80d380a78d43056fa10e0c95745261194a5/src/decide.ts#L85-L139
- PR de Transformers.js para `pipeline("decision")`: https://github.com/huggingface/transformers.js/pull/1943
- Paper citado en los tags: arxiv:2611.15302 (no se dispone de URL directa en la información proporcionada)
