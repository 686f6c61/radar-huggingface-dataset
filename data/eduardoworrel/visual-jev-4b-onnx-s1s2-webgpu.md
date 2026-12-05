# eduardoworrel/Visual-Jev-4B-ONNX-S1S2-WebGPU

## Resumen

Visual-Jev-4B-ONNX-S1S2-WebGPU es una compilación ONNX float16 del modelo visual-jev-4b-answer-sft, un adaptador afinado sobre Qwen3-VL-4B-Instruct por Guanxu Yu y Yuhang Yao para el articulo "Visual Jev: Accurate and Efficient Decisions from Shared Visual Context" (arXiv:2609.25845). El modelo resuelve tareas de decisión visual de tipo multiple-choice: dada una imagen y una pregunta con varias opciones de respuesta, devuelve una decisión tipada con probabilidad por opción, margen y margen bruto. Está empaquetado para ejecutarse en el navegador mediante la librería s1s2.js y onnxruntime-web.

La compilación la publica el usuario eduardoworrel como variante WebGPU del paquete principal Visual-Jev-4B-ONNX-S1S2. La diferencia clave es que el grafo de visión está declarado para WebGPU y se ejecuta allí por defecto, lo que reduce el coste por pregunta de 15,6 s a 4,7 s en Chrome sobre un Mac Apple Silicon de 16 GB. El paquete ocupa 4,05 GB y requiere onnxruntime-web 1.32.0-dev.20261110 o posterior, una build de desarrollo sin versión estable publicada en npm.

El modelo base es Qwen3-VL-4B-Instruct, un transformer multimodal de 4 000 millones de parámetros con torre de visión y mecanismo DeepStack. Sobre él se fusiona el adaptador de Visual Jev, que añade una cabeza de decisión tipada (system-1/system-2) orientada a elección entre opciones. La licencia es Apache-2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con torre de visión y DeepStack; cabeza de decisión tipada s1s2 |
| Parametros totales | 4 000 millones (heredados de Qwen3-VL-4B-Instruct; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (RTN, bloque 32) en el decoder de texto; activaciones float16; torre de visión float16; embeddings fp16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (text.onnx, vision.onnx) con ficheros de datos externos; tokenizer.json; manifest.json con sha256 |
| Tamano del repositorio | 4,05 GB |
| Pipeline | image-text-to-text |
| Libreria | s1s2 (s1s2.js) |

## Arquitectura y entrenamiento

El modelo combina dos piezas. Por un lado, Qwen3-VL-4B-Instruct aporta el decoder de texto y la torre de visión; el repositorio incluye el decoder cuantizado a int4 con cuantización RTN por bloques de 32 y activaciones float16, con el adaptador ya fusionado, y una torre de visión en float16 que emite tres características DeepStack adicionales. Por otro, el adaptador de Visual Jev, entrenado por Guanxu Yu y Yuhang Yao, transforma la salida del modelo en decisiones tipadas sobre un conjunto de opciones proporcionadas por el usuario, con probabilidad softmax por opción, margen y margen bruto.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El adaptador se entrenó sobre familias de tareas concretas y, según la model card, los benchmarks medidos quedan fuera de esas familias. La innovación técnica destacable es el esquema de decisión dual system-1/system-2 con cabeza de decisión tipada, empaquetado como grafos ONNX separados (texto y visión) para ejecución en navegador mediante WebGPU, con embeddings y filas de opciones extraídos a ficheros fp16 independientes.

## Capacidades

- Decisión visual multiple-choice: dada una imagen y una pregunta con entre 2 y 8 opciones, devuelve `decision`, `probability`, `probabilities` por opción, `margin` y `rawMargin`.
- Respuesta a preguntas visuales (visual question answering) en formato de elección entre opciones.
- Procesamiento de imagen y texto conjuntamente mediante la torre de visión y el decoder de Qwen3-VL.
- Ejecución en navegador con WebGPU para texto y visión, o con WASM/CPU como alternativa.
- Modo de decisión tipada (system-1/system-2) con salida estructurada, apto para integración programática.
- Capacidades multilingües: solo inglés declarado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión en vídeo, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Clasificación visual en el navegador sin backend: aplicaciones web que necesitan responder preguntas sobre imágenes sin enviar datos a un servidor, usando WebGPU para el grafo de visión y el decoder int4 en el cliente.
- Verificación de presencia de objetos: por ejemplo, comprobar si hay un perro en una imagen con opciones "yes"/"no", como muestra el ejemplo de la model card, con probabilidad asociada a la decisión.
- Etiquetado asistido de imágenes en herramientas de anotación: el modelo propone una opción entre varias para cada pregunta predefinida y el anotador la revisa, aprovechando la salida estructurada con margen.
- Evaluación educativa tipo ScienceQA: preguntas de ciencia con imagen y opciones múltiples, donde el modelo mide 0,900 de precisión en las primeras 240 preguntas del split de test según la model card.
- Filtrado previo en pipelines de moderación o control de calidad de imágenes: decisiones binarias o de pocas opciones con umbral sobre la probabilidad devuelta, ejecutadas localmente en el navegador del operador.
- Demos interactivas y prototipos de investigación en visión-lenguaje: el paquete permite cargar el modelo desde disco local (15,8 s de carga) y responder en 3,1 a 4,6 s por pregunta en el demo de imágenes de s1s2.
- Asistentes de accesibilidad que describen o responden sobre imágenes capturadas en el dispositivo, manteniendo la imagen en el cliente.

## Benchmarks y rendimiento

Datos medidos por el autor en el split de test de ScienceQA, primeras 240 preguntas con imagen y entre 2 y 8 opciones (no son los benchmarks del artículo y quedan fuera de las familias de entrenamiento del adaptador):

| Metrica | n | Resultado |
|---|---|---|
| Precisión (float16, WebGPU) | 240 | 0,900 (Wilson 95%: 0,856 a 0,932) |
| Precisión (float32 en CPU, paquete principal) | 240 | 0,917 |
| Diferencia absoluta de probabilidad de la opción elegida frente a float32 en CPU | 240 | mediana 0,0012; p95 0,301; máximo 0,878; 8 cambios de decisión (3,3%) |
| Frente a oráculo PyTorch bfloat16 | 60 | mediana 0,0009; p95 0,201; 5 cambios de decisión (8,3%); precisión 0,90 frente a 0,85 |

Coste medido en Chrome headless sobre Mac Apple Silicon de 16 GB, ambos grafos en WebGPU, una pregunta por imagen, 240 preguntas: mediana 4,7 s por pregunta (p95 6,5 s; visión 0,73 s, pregunta 3,9 s). En las seis imágenes de ejemplo del demo de s1s2: 6 de 6 correctas (probabilidades de 0,986 a 1,0), 3,1 a 4,6 s por pregunta, 15,8 s de carga desde disco local y 4,4 GB de memoria residente máxima de los procesos de Chrome.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 4,05 GB en disco; en ejecución en navegador se midió un pico de 4,4 GB de memoria residente de los procesos de Chrome en un equipo de 16 GB.
- GPU: requiere WebGPU para el grafo de visión en el modo por defecto; probado en Apple Silicon. No se documentan pruebas en GPU discretas (A100, H100, RTX 4090) en la información disponible.
- Cabe en equipos de consumo: sí, según la medición en un Mac Apple Silicon de 16 GB; no se detallan otros equipos.
- Despliegue: navegador con onnxruntime-web 1.32.0-dev.20261110 o posterior (build de desarrollo) y @s1s2/web 0.3.0 o superior; alternativa estable con onnxruntime-web 1.31.1 usando `visionDevice: "wasm"` o el paquete principal float32.
- Latencia y throughput: mediana de 4,7 s por pregunta (p95 6,5 s) en Chrome headless sobre Apple Silicon; visión 0,73 s y pregunta 3,9 s. Con onnxruntime-web 1.31.1 el grafo de visión en WebGPU devuelve valores incorrectos (precisión 0,75 frente a 0,90 con n = 60).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Visual-Jev-4B-ONNX-S1S2-WebGPU (este) | 4 000 M | no disponible | ONNX int4/float16 | Apache-2.0 | Visión en WebGPU, 4,7 s por pregunta, precisión 0,900 en ScienceQA (n=240) |
| Visual-Jev-4B-ONNX-S1S2 (paquete principal) | 4 000 M | no disponible | ONNX float32 | Apache-2.0 | Visión en WASM, 15,6 s por pregunta, precisión 0,917 en ScienceQA (n=240), 3,82 GB |
| Qwen3-VL-4B-Instruct (modelo base) | 4 000 M | no disponible | safetensors | Apache-2.0 | Modelo generalista multimodal; no incluye la cabeza de decisión tipada de Visual Jev |

No se dispone de datos de benchmarks de Qwen3-VL-4B-Instruct ni de otras alternativas en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Las probabilidades devueltas son el softmax bruto sobre las opciones y están sobreconfiadas; no deben interpretarse como calibración fiable.
- La tolerancia de p95 de diferencia de probabilidad frente a la build float32 no se cumplió (0,301 frente al límite previsto) y los cambios de decisión (3,3%) superaron el límite del 3%; la precisión quedó en 0,900 frente a 0,917, dentro de los intervalos.
- El oráculo de comparación es bfloat16 porque float32 no cabe en 16 GB, por lo que su propio error se mezcla en la medición.
- Requiere una build de desarrollo de onnxruntime-web (1.32.0-dev.20261110 o posterior); con 1.31.1 y anteriores el grafo de visión en WebGPU devuelve valores erróneos (precisión 0,75 frente a 0,90). No hay versión estable 1.32 en npm.
- Los paquetes de texto y audio de s1s2.js no se probaron en la build de desarrollo.
- Solo se declara inglés; no se documentan capacidades multilingües.
- El adaptador se entrenó en familias de tareas concretas y los benchmarks medidos quedan fuera de ellas; el rendimiento en tareas distintas no está caracterizado.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos de licencia y créditos (ficheros LICENSE y NOTICE del repositorio).
- El modelo está pensado para elección entre opciones; no se documenta generación abierta, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/eduardoworrel/Visual-Jev-4B-ONNX-S1S2-WebGPU
- Paquete principal float32: https://huggingface.co/eduardoworrel/Visual-Jev-4B-ONNX-S1S2
- Modelo base del adaptador: https://huggingface.co/guanxuyu/visual-jev-4b-answer-sft
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Articulo Visual Jev: https://arxiv.org/abs/2609.25845
- Repositorio de la librería s1s2.js: https://github.com/eduardoworrel/s1s2.js
- Demo de imágenes s1s2: https://webai.blog.br/demos/s1s2/imagem/
