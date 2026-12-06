# jabuticaba-ai/Visual-Jev-4B-ONNX-S1S2

## Resumen
Visual-Jev-4B-ONNX-S1S2 es una compilación en formato ONNX del modelo visual-jev-4b-answer-sft, un adaptador LoRA entrenado sobre Qwen3-VL-4B-Instruct por Guanxu Yu y Yuhang Yao. El modelo resuelve un problema muy concreto: responder preguntas de elección cerrada sobre una imagen, devolviendo una distribución de probabilidad sobre las opciones proporcionadas en lugar de texto libre. Esta compilación, publicada por jabuticaba-ai, está pensada para ejecutarse en navegador y Node mediante la librería s1s2.js, con el decodificador de texto cuantizado a int4 y WebGPU.

La arquitectura parte de Qwen3-VL-4B-Instruct, un transformer multimodal con torre de visión y decodificador de texto, al que se le ha fusionado el adaptador de decisión. El modelo implementa un esquema de doble sistema (system-1 / system-2) con una cabeza de decisión tipada: la respuesta se lee directamente del logit de la letra de la opción en la LM-head, lo que permite obtener probabilidades calibradas por opción sin generación autorregresiva del texto de la respuesta.

Su relevancia actual reside en el despliegue: un paquete de 3,82 GB que cabe en memoria de navegador y ejecuta visión y texto en WebGPU, con una precisión del 90,0% en 240 preguntas de ScienceQA en Chrome. Está orientado a evaluación visual cerrada (VQA de opción múltiple, inventarios visuales, clasificación guiada por pregunta) y no a generación libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL): torre de visión + decodificador de texto, con adaptador de decisión fusionado y cabeza de decisión tipada |
| Parametros totales | 4B (heredados de Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | int4 (RTN, block 32) en decodificador de texto y torre de visión; embeddings en float16; activaciones float32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (text.onnx, vision.onnx), embedding.fp16, option_rows.f16, tokenizer.json |

## Arquitectura y entrenamiento
El modelo es una compilación ONNX de visual-jev-4b-answer-sft, que a su vez es un LoRA sobre Qwen3-VL-4B-Instruct. Qwen3-VL combina una torre de visión con un decodificador de texto transformer; en esta build la torre de visión produce, además de sus features habituales, tres salidas DeepStack (`deepstack_0..2`) que se inyectan en el decodificador. El adaptador de decisión está fusionado dentro del decodificador de texto int4, y la respuesta se obtiene leyendo el logit de la letra de opción (` A` a ` P`) en la LM-head, que está atada a la matriz de embeddings (por eso las puntuaciones usan las mismas filas que `embedding.fp16`).

El entrenamiento original corresponde al trabajo "Visual Jev: Accurate and Efficient Decisions from Shared Visual Context" (arXiv:2609.25845) de Guanxu Yu y Yuhang Yao, que entrena el adaptador para responder preguntas de elección cerrada sobre una imagen compartida. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el esquema de decisión: una única codificación de imagen sirve para cualquier número de preguntas, y cada pregunta se responde con una softmax cruda sobre las opciones suministradas, sin generación de texto y sin permutación del orden de opciones.

## Capacidades
- Respuesta a preguntas visuales de elección cerrada: entre 2 y 16 opciones por pregunta, con `decision`, `probability`, `probabilities` por opción, `margin` (p1 - p2) y `rawMargin` (diferencia de logits).
- Compartición de contexto visual: una sola codificación de imagen atiende múltiples preguntas sobre la misma imagen.
- Contexto textual opcional compartido entre preguntas (por ejemplo, una descripción del escenario).
- Soporte de decisión tipada mediante cabeza de decisión (typed decisions) y esquema dual system-1 / system-2.
- Ejecución en navegador y Node mediante ONNX Runtime Web, con WebGPU para texto y visión (manifest experimental fp16) o visión en WASM.
- Capacidades multilingües: solo inglés.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto libre; la salida es una distribución sobre opciones.

## Casos de uso
- Evaluación visual automática en educación: dado un enunciado con imagen y varias respuestas posibles, el modelo devuelve la probabilidad de cada opción, lo que permite puntuar y detectar preguntas ambiguas por márgenes bajos.
- Inventario visual guiado por preguntas: con una imagen de un producto o estante y un contexto compartido, se lanzan preguntas binarias o de elección cerrada (presencia de objetos, categoría, estado) reutilizando una única codificación de imagen.
- Moderación y triaje de imágenes en el navegador: clasificación cerrada de contenido con opciones predefinidas, ejecutada en el cliente sin enviar la imagen a un servidor.
- Asistencia a accesibilidad: descripción guiada por preguntas cerradas sobre una imagen capturada por cámara, con respuesta probabilística para indicar confianza.
- Control de calidad en pipelines de datos visuales: etiquetado de opción múltiple con probabilidades por clase para filtrar muestras de baja confianza (margin bajo) antes de revisión humana.
- Demos interactivas y prototipos web: integración vía s1s2.js en Chrome o Edge de escritorio con WebGPU, útil para validar flujos de decisión visual antes de invertir en infraestructura de servidor.
- Verificación de documentos o formularios: preguntas cerradas sobre campos presentes en una imagen escaneada, con la opción "not enough evidence" añadida por el usuario para abstenerse.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible corresponden a 240 preguntas de ScienceQA en Chrome:

| Configuracion | Precision | Latencia mediana | Notas |
|---|---|---|---|
| WebGPU completo (fp16, experimental) | 90,0% | 4,7 s por pregunta | Diferencias en 8 de 240 respuestas (3,3%) frente a referencia; p95 de diferencia absoluta de probabilidad 0,301; no alcanza tolerancias de paridad |
| Referencia CPU fp32 (WASM) | 91,7% | no disponible | Referencia de comparación |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este modelo.

## Requisitos de hardware
- Paquete de descarga: 3,82 GB (3,56 GiB); el manifest experimental fp16 completo ocupa 4,05 GB (3,77 GiB).
- Memoria residente en Chrome: aproximadamente 3 GB adicionales al cargar los pesos.
- Ejecución en navegador de escritorio con WebGPU (Chrome o Edge); la visión puede ejecutarse en WASM por defecto en el manifest principal.
- Versiones requeridas: `@s1s2/web` 0.3.0 o superior; para el manifest experimental fp16, ONNX Runtime Web `1.32.0-dev.20261110-53934832d`.
- GPU de servidor (A100, H100, RTX 4090): no se documentan requisitos ni rendimiento en la información proporcionada.
- Despliegue: ONNX Runtime Web (WebGPU/WASM) mediante s1s2.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: 4,7 s por pregunta en mediana con WebGPU completo en Chrome sobre ScienceQA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| Visual-Jev-4B-ONNX-S1S2 | 4B | no disponible | VQA de elección cerrada con probabilidades | apache-2.0 | ONNX Web (navegador/Node) |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible | VQA y generación multimodal libre | no disponible en la información | servidor y frameworks estándar |
| visual-jev-4b-answer-sft (adaptador original) | 4B | no disponible | VQA de elección cerrada | no disponible en la información | pesos PyTorch/safetensors |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- Las probabilidades son la softmax cruda sobre las opciones suministradas y están sobreconfiadas; no deben interpretarse como calibración fiable sin post-proceso.
- No hay abstención fuera de las opciones: si se necesita, hay que añadir una opción explícita como "not enough evidence".
- El orden de las opciones forma parte de la pregunta y nunca se permuta; cambiar el orden puede alterar el resultado.
- Solo admite inglés.
- La ejecución WebGPU completa es experimental: difiere de la referencia fp32 en 8 de 240 respuestas y no alcanza las tolerancias de paridad declaradas.
- La visión en WASM es la ruta por defecto del manifest principal; el rendimiento y la precisión pueden variar según el dispositivo.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso.
- Riesgo de sesgo y alucinación heredado de Qwen3-VL-4B-Instruct y de los datos de entrenamiento del adaptador; no se documentan evaluaciones de sesgo.
- Licencia Apache-2.0, que permite uso comercial, pero deben conservarse los avisos de licencia y atribución incluidos en el repositorio (LICENSE y NOTICE).

## Enlaces
- Hugging Face: https://huggingface.co/jabuticaba-ai/Visual-Jev-4B-ONNX-S1S2
- Réplica publicada: https://huggingface.co/eduardoworrel/Visual-Jev-4B-ONNX-S1S2
- Modelo base del adaptador: https://huggingface.co/guanxuyu/visual-jev-4b-answer-sft
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper: https://arxiv.org/abs/2609.25845
- Librería s1s2.js: https://github.com/eduardoworrel/s1s2.js
- Demo: https://webai.blog.br/demos/s1s2/imagem/
