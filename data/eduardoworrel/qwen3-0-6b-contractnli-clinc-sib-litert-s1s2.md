# eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-LiteRT-S1S2

## Resumen

Qwen3-0.6B-ContractNLI-CLINC-SIB-LiteRT-S1S2 es una compilación especializada del modelo base Qwen3-0.6B de Alibaba Cloud, publicada por el usuario eduardoworrel. El modelo parte de Qwen3-0.6B y añade cabezas de clasificación entrenadas mediante LoRA sobre tres tareas concretas: inferencia de cláusulas contractuales (ContractNLI), clasificación de intenciones con detección de fuera de alcance (CLINC150) y clasificación de temas multilingüe (SIB-200). El resultado se exporta a formato LiteRT (TFLite) con cuantización int4 para ejecutarse en el navegador mediante LiteRT.js y WebGPU.

La relevancia del modelo reside en su enfoque de despliegue: es una build orientada a inferencia local en el navegador, sin servidor, con un grafo de 0,7 GB y una ventana de contexto de 2.048 tokens (prompts de hasta 2.040 tokens). Implementa un esquema de decisión dual "system-1 / system-2" con decisiones tipadas y una compuerta de margen, pensado para aplicaciones de clasificación y verificación de contratos en el cliente.

Es importante señalar que esta build no es la referencia del autor: la versión de referencia es la build GenAI ONNX int4, y esta variante LiteRT solo debe usarse si la aplicación ya integra LiteRT.js 2.6.0. Además, la model card advierte de que esta build no expone estados ocultos, por lo que las cabezas entrenadas no pueden leerse y el modelo responde mediante los logits de etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con cabezas de clasificación LoRA fusionadas, exportado a LiteRT/TFLite |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de KV cache; prompts de hasta 2.040 tokens |
| Tipos de cuantizacion | int4 (capas fully connected en bloques de 32); embeddings en f16 externos |
| Idiomas soportados | no disponible (la tarea SIB-200 cubre inglés y portugués en la evaluación) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | LiteRT/TFLite (model.graph.tflite + model.weights.bin + embed.f16.bin) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. Sobre él se entrenaron cabezas de clasificación mediante LoRA para tres tareas: ContractNLI (entailment, contradicción o no mención sobre cláusulas de contratos), CLINC150 (clasificación de intenciones con clase fuera de alcance) y SIB-200 (clasificación de temas en múltiples idiomas). Los pesos resultantes son la fusión del modelo base con el LoRA publicado en bf16, seguida de una exportación con litert-torch: capas fully connected en int4 con bloques de 32, embedder externo, prefill en fragmentos de 16 tokens y caché de 2.048 tokens. Posteriormente se reempaqueta para mover los pesos fuera del grafo.

La innovación técnica principal es el esquema dual "system-1 / system-2" con decisiones tipadas y una compuerta de margen, inspirado en el sistema inmune de navegador descrito en el paper arXiv 2611.15302 y en la idea de CT0 de Alias Robotics. La build lee el logit del token de la opción tras la señal de respuesta (" A", " B", " Yes", " No"), manteniendo el orden de opciones fijo mediante el manifiesto de tarea. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de las tres fuentes citadas (ContractNLI, CLINC150 y SIB-200).

## Capacidades

- Clasificación de cláusulas contractuales: determina si un contrato implica, contradice o no menciona una hipótesis dada (tarea ContractNLI).
- Clasificación de intenciones con detección de fuera de alcance (tarea CLINC150), aunque la model card desaconseja esta tarea en este formato.
- Clasificación de temas multilingüe (tarea SIB-200), con evaluación en inglés y portugués.
- Decisiones tipadas con lectura de logits de etiqueta y cálculo de confianza y margen.
- Esquema de decisión dual system-1 / system-2 con compuerta de margen.
- Ejecución en navegador mediante LiteRT.js 2.6.0 y WebGPU, sin servidor.
- No se documenta soporte de tool calling, function calling, agentes ni generación de texto libre en esta build.

## Casos de uso

- Verificación de cláusulas en contratos NDA: el modelo recibe el texto del contrato y una hipótesis, y devuelve si el contrato la implica, la contradice o no la menciona, con confianza y margen para filtrar casos dudosos.
- Clasificación de intenciones en asistentes de navegador: integrado en una aplicación web que ya use LiteRT.js, permite etiquetar consultas de usuario en el cliente sin enviar datos a un servidor, aunque la model card advierte del sesgo hacia "fuera de alcance" en esta build.
- Detección de temas en contenido multilingüe: la tarea SIB-200 permite clasificar textos en inglés y portugués directamente en el navegador, útil para enrutado de contenido o moderación ligera.
- Procesamiento de documentos sensibles en local: al ejecutarse en WebGPU sin backend, el texto contractual no sale del dispositivo, lo que encaja con requisitos de privacidad.
- Filtrado previo en pipelines de revisión legal: el modelo puede actuar como primera pasada que marca cláusulas candidatas para revisión humana, usando el margen como señal de incertidumbre.
- Prototipado de sistemas de decisión dual: sirve como referencia para implementar el esquema system-1 / system-2 con decisiones tipadas en aplicaciones web.

## Benchmarks y rendimiento

Los datos de la model card corresponden a paridad entre esta build y el modelo sin cuantizar (fp32 en PyTorch), sobre elementos de desarrollo, en Chrome con WebGPU sobre Apple M2 Pro.

| Tarea | Items | Esta build = sin cuantizar | GenAI int4 = sin cuantizar | Esta build = GenAI (logits) | Esta build = GenAI (cabeza) | Mediana ms por decisión |
|---|---|---|---|---|---|---|
| CLINC150 fuera de alcance | 30 | 14/30 | 23/30 | 9/30 | 17/30 | 12.495 |
| ContractNLI | 20 | 20/20 | 9/20 | 9/20 | 5/20 | 37.613 |
| SIB-200 inglés | 20 | 18/20 | 19/20 | 19/20 | 18/20 | 3.633 |
| SIB-200 portugués | 20 | 19/20 | 19/20 | 18/20 | 17/20 | 4.219 |

En ContractNLI y SIB-200 esta build coincide con el modelo sin cuantizar en 57 de 60 items. La model card indica que la lectura de logits de etiqueta y la cabeza entrenada discrepan con frecuencia (CLINC150 14/30, ContractNLI 14/20 entre GenAI logits y GenAI cabeza). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,7 GB y los pesos se transmiten a WebGPU, por lo que se requiere memoria de GPU compartida suficiente para el grafo y la caché KV.
- GPU recomendadas: cualquier GPU compatible con WebGPU en el navegador; la evaluación se realizó en Apple M2 Pro.
- Cabe en GPU de consumo: sí, al ejecutarse en el navegador vía WebGPU; no se documentan requisitos para GPU dedicadas.
- Opciones de despliegue: LiteRT.js 2.6.0 con `@litertjs/core` y WebGPU; el paquete `@s1s2/web` carga el manifiesto de tarea. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 12 s por decisión en CLINC150 y 38 s por decisión en ContractNLI en Apple M2 Pro, con prefill en fragmentos de 16 tokens y copia del estado KV entre pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Esta build (LiteRT int4) | 0,6 B | 2.048 | LiteRT/TFLite | CC BY-SA 4.0 | Clasificación especializada en navegador |
| eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2 | 0,6 B | no disponible | ONNX GenAI int4 | no disponible | Build de referencia del mismo autor |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible | safetensors | Apache-2.0 | Modelo generativo generalista |
| mlc-ai/Qwen3-0.6B-q4f16_1-MLC | 0,6 B | no disponible | MLC | no disponible | Build cuantizada para WebLLM |

La build de referencia del autor (ONNX GenAI int4) obtiene mejores resultados en CLINC150 (23/30 frente a 14/30) pero peores en ContractNLI (9/20 frente a 20/20). El modelo base Qwen3-0.6B es generativo generalista y no está especializado en estas tareas de clasificación.

## Limitaciones y advertencias

- Esta build no es la referencia: la model card indica que la build GenAI ONNX int4 es la de referencia y que esta variante solo debe usarse si la aplicación ya integra LiteRT.js 2.6.0.
- CLINC150 no está recomendada en este formato: con pesos int4, la diferencia de logits entre "Yes" y "No" se desplaza hacia "Yes" unos 3 logits en casi todos los items, por lo que el modelo responde "fuera de alcance" casi siempre.
- Las cabezas entrenadas no pueden leerse en esta build porque el grafo no expone estados ocultos; se responde mediante logits de etiqueta, lo que produce discrepancias con la cabeza entrenada.
- Latencia elevada: 12 s por decisión en CLINC150 y 38 s en ContractNLI en Apple M2 Pro, lo que limita su uso interactivo.
- Las preguntas de elección libre leen la letra sin el espacio inicial; debe usarse la tarea del manifiesto para mantener el orden de opciones.
- Licencia CC BY-SA 4.0 con cláusula ShareAlike por el uso de SIB-200: las obras derivadas deben distribuirse bajo la misma licencia.
- No se documentan idiomas soportados oficialmente ni evaluación de sesgos o alucinación.
- No se documenta soporte de tool calling ni de generación de texto libre, por lo que no debe emplearse como modelo generativo general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-LiteRT-S1S2
- Build de referencia ONNX GenAI int4: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del runtime S1S2: https://github.com/eduardoworrel/s1s2
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Cabeza pointer y receta de entrenamiento (Kev): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
