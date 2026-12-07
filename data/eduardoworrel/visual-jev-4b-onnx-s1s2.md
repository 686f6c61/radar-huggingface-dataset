# eduardoworrel/Visual-Jev-4B-ONNX-S1S2

## Resumen

Visual-Jev-4B-ONNX-S1S2 es una compilación en ONNX del adaptador Visual-Jev, un LoRA entrenado sobre Qwen3-VL-4B-Instruct que responde preguntas de opción cerrada sobre una imagen. El modelo original lo desarrollan Guanxu Yu y Yuhang Yao (paper "Visual Jev: Accurate and Efficient Decisions from Shared Visual Context", arXiv:2609.25845), y esta conversión a ONNX la publica el usuario eduardoworrel para su uso en navegador y Node mediante la librería s1s2.js.

La propuesta es un sistema dual "system-1 / system-2": una única codificación de la imagen sirve para responder cualquier número de preguntas posteriores, y cada pregunta se formula como una lista corta de opciones (entre 2 y 16). La respuesta no es texto libre, sino una distribución de probabilidad por opción leída directamente del logit de la letra de la opción en la cabeza LM, lo que elimina la generación autoregresiva y reduce el coste por pregunta.

El paquete pesa 3,82 GB de descarga y está cuantizado a int4 (RTN, bloque 32) con activaciones en float32. Incluye la torre de visión, el decodificador de texto con el adaptador fusionado, los embeddings en fp16 y un manifiesto con hashes y métricas medidas. Es relevante ahora porque permite ejecutar un modelo visión-lenguaje de 4B parámetros íntegramente en WebGPU dentro de un navegador de escritorio, con latencias del orden de segundos por pregunta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (Qwen3-VL) con adaptador LoRA fusionado y cabeza de decisión tipada |
| Parámetros totales | 4B (heredados de Qwen3-VL-4B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | int4 (RTN, bloque 32) en decodificador de texto y torre de visión; embeddings en float16; activaciones en float32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (text.onnx, vision.onnx), embedding.fp16, option_rows.f16 |

## Arquitectura y entrenamiento

El modelo combina dos piezas. La primera es Qwen3-VL-4B-Instruct, un transformer visión-lenguaje de 4B parámetros que aporta la torre de visión (con tres salidas DeepStack) y el decodificador de texto. La segunda es el adaptador Visual-Jev, un LoRA que se fusiona en el decodificador y convierte la tarea en una clasificación sobre letras de opción: cada opción se tokeniza como una letra (` A` a ` P`) y la probabilidad de cada opción se obtiene del logit correspondiente en la cabeza LM, que está atada a los embeddings.

La innovación principal es el esquema de decisión tipada: una sola codificación de imagen se reutiliza para múltiples preguntas, cada una con su lista de opciones, y la salida incluye `decision`, `probability`, `probabilities` por opción, `margin` (p1 - p2) y `rawMargin` (diferencia de logits). No hay generación autoregresiva ni decodificación especulativa: la respuesta es un softmax directo sobre las opciones suministradas. El adaptador se entrenó sobre el modelo base según el paper de Yu y Yao; la información disponible no detalla el número de tokens de entrenamiento ni la composición del dataset más allá de que el modelo base es Qwen3-VL-4B-Instruct y el adaptador proviene de `guanxuyu/visual-jev-4b-answer-sft`.

## Capacidades

- Respuesta a preguntas visuales de opción cerrada: cada pregunta admite entre 2 y 16 opciones y devuelve una probabilidad por opción.
- Reutilización de contexto visual: una sola codificación de imagen sirve para cualquier número de preguntas posteriores.
- Contexto compartido opcional: se puede pasar un texto de contexto común a todas las preguntas de una misma imagen.
- Decisión tipada con métricas: salida estructurada con `decision`, `probability`, `probabilities`, `margin` y `rawMargin`.
- Procesamiento de imágenes en bruto: acepta RGBA desde canvas, imagen o fotograma de vídeo.
- Ejecución en navegador vía WebGPU (experimental, fp16) y en Node vía onnxruntime-node (CPU).
- Sin soporte de tool calling ni de agentes multi-paso en la información disponible.
- Sin capacidades de audio ni de generación de texto libre.
- Multilingüe limitado: solo inglés.

## Casos de uso

- Inventario visual automatizado: dado un contexto como "esta imagen es un ítem de un inventario visual", se pueden lanzar preguntas encadenadas (¿hay un perro?, ¿de qué color es la botella?) reutilizando una sola codificación de imagen, lo que abarata el coste por pregunta.
- Verificación de atributos en catálogos de producto: comprobar presencia de objetos, colores o categorías con opciones cerradas y obtener una probabilidad calibrada (aunque sobreconfiada) para priorizar revisiones humanas.
- Evaluación educativa tipo ScienceQA: el propio autor reporta 90,0% de acierto en 240 preguntas de ScienceQA en Chrome con WebGPU, lo que lo hace utilizable para corregir preguntas de opción múltiple sobre figuras científicas.
- Asistencia visual en el navegador sin backend: demos y aplicaciones web que necesitan clasificar imágenes localmente sin enviar datos a un servidor, gracias al paquete ONNX de 3,82 GB y a la ejecución en WebGPU.
- Triaje de imágenes en pipelines de Node: usar `onnxruntime-node` en CPU para preclasificar imágenes con preguntas de sí/no antes de pasarlas a un modelo mayor.
- Control de calidad en captura de documentos o fotogramas de vídeo: preguntas binarias del tipo "¿es legible?" o "¿aparece el objeto?" con umbral sobre `margin` para descartar casos dudosos.
- Anotación asistida: generar etiquetas de opción cerrada para datasets de imagen con un coste computacional bajo y revisión posterior por `probability` y `margin`.

## Benchmarks y rendimiento

| Configuración | Conjunto | Métrica | Resultado |
|---|---|---|---|
| WebGPU fp16 (Chrome) | ScienceQA, 240 preguntas | Precisión | 90,0% |
| WebGPU fp16 (Chrome) | ScienceQA, 240 preguntas | Latencia mediana | 4,7 s por pregunta |
| CPU fp32 (referencia) | ScienceQA, 240 preguntas | Precisión | 91,7% |
| WebGPU fp16 vs CPU fp32 | ScienceQA, 240 preguntas | Discrepancia | 8 de 240 respuestas (3,3%) |
| WebGPU fp16 vs CPU fp32 | ScienceQA, 240 preguntas | Diferencia absoluta de probabilidad, p95 | 0,301 |

El autor indica que la ejecución en WebGPU no alcanzó las tolerancias de paridad frente a la referencia en CPU. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Descarga: 3,82 GB (3,56 GiB); el paquete experimental fp16 completo ocupa 4,05 GB (3,77 GiB).
- Memoria residente: aproximadamente 3 GB en Chrome al cargar los pesos.
- GPU: WebGPU en Chrome o Edge de escritorio para el grafo de texto; la torre de visión se ejecuta por defecto en WASM (la variante experimental permite visión en WebGPU).
- No se especifican GPU discretas concretas (A100, H100, RTX 4090); el diseño apunta a ejecución en navegador sobre GPU integrada o discreta compatible con WebGPU.
- Despliegue: `@s1s2/web` 0.3.0 o superior, con ONNX Runtime Web (versión fijada `1.32.0-dev.20261110-53934832d` para la variante experimental) y `@huggingface/transformers`; en Node, `onnxruntime-node` en CPU.
- Latencia observada: 4,7 s por pregunta en mediana con WebGPU fp16 en Chrome sobre ScienceQA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visual-Jev-4B-ONNX-S1S2 | 4B | no disponible | VQA de opción cerrada, ONNX/WebGPU | apache-2.0 | Hugging Face, demo web |
| Qwen3-VL-4B-Instruct | 4B | no disponible | VLM generativo general | no disponible en la información | Hugging Face |
| visual-jev-4b-answer-sft | 4B (LoRA) | no disponible | VQA de opción cerrada | no disponible en la información | Hugging Face |

La información disponible no incluye datos comparativos de rendimiento frente a otras alternativas; la única comparación publicada es la del propio autor entre la variante WebGPU fp16 y la referencia CPU fp32 sobre ScienceQA.

## Limitaciones y advertencias

- Las probabilidades son el softmax crudo sobre las opciones suministradas y están sobreconfiadas; no hay abstención fuera de las opciones. Si se necesita un rechazo, hay que añadir una opción explícita como "not enough evidence".
- El orden de las opciones forma parte de la pregunta y nunca se permuta; cambiar el orden puede alterar el resultado.
- La variante WebGPU fp16 no alcanzó las tolerancias de paridad con la referencia CPU: 3,3% de respuestas distintas y p95 de diferencia de probabilidad de 0,301.
- Solo soporta inglés.
- No genera texto libre ni admite tool calling ni razonamiento multi-paso.
- La torre de visión se ejecuta por defecto en WASM, lo que limita el rendimiento; la variante con visión en WebGPU es experimental y requiere versiones fijadas del runtime.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct y el adaptador de origen deben verificarse por separado; la información disponible no detalla sus condiciones.
- Riesgo de alucinación en la selección de opción cuando la imagen no contiene evidencia suficiente; el autor recomienda leer la sección de límites antes de confiar en cualquier respuesta.
- El paquete requiere unos 3 GB de memoria residente en Chrome, lo que puede ser problemático en dispositivos con poca RAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Visual-Jev-4B-ONNX-S1S2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Adaptador de origen: https://huggingface.co/guanxuyu/visual-jev-4b-answer-sft
- Paper: https://arxiv.org/abs/2609.25845
- Librería s1s2.js: https://github.com/eduardoworrel/s1s2.js
- Demo: https://webai.blog.br/demos/s1s2/imagem/
