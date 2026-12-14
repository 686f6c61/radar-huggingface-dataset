# canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02-c64-onnx-fp32

## Resumen

CanViT-B (Canvas Vision Transformer, variante base) es un modelo fundacional de visión activa desarrollado por Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna, presentado en NeurIPS 2026. A diferencia de los transformers de visión convencionales que procesan una imagen completa en una sola pasada, CanViT observa una escena mediante una secuencia de "vistas" (glimpses) y acumula la información en un lienzo (canvas) de memoria de escena que persiste entre pasos. Este checkpoint concreto es la exportación ONNX en float32 de un único paso (glimpse) sobre un lienzo de 64 × 64 píxeles, pensada para ejecutarse en el navegador mediante ONNX Runtime Web.

El modelo se distribuye con fines de demostración interactiva: alimenta el componente `<canvit-live>` de la página del proyecto, que lee el lienzo con una sonda de segmentación ADE20K publicada por separado. La geometría del checkpoint es de escenas de 512 px con vistas de 128 px, y el grafo incluye los pesos embebidos en un único fichero de 390,89 MB. La arquitectura subyacente es un vision transformer de tipo ViT-B/16 con un mecanismo de atención recurrente sobre el canvas y parámetros de visión activa (posición y escala de cada glimpse).

Su relevancia radica en dos factores: por un lado, explora un paradigma de visión activa con memoria de escena que se aleja del procesamiento estático de imagen completa; por otro, la exportación ONNX permite inferencia en cliente (WebGPU o WebAssembly) sin backend, lo que facilita demos reproducibles y prototipos de bajo coste. La licencia MIT del checkpoint convive con la licencia DINOv3 del modelo profesor del que se destila, un matiz importante para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT-B/16) con atención recurrente sobre canvas y visión activa (glimpses con centro y escala) |
| Parámetros totales | no disponible (pesos ONNX float32 de 390,89 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; escenas de 512 px, glimpses de 128 px, canvas de 64 × 64) |
| Tipos de cuantización | solo float32 en este checkpoint (existe el modelo base sin cuantizar en PyTorch) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (modelo destilado de DINOv3, sujeto a la DINOv3 License) |
| Formato de pesos | ONNX (opset 18, float32, pesos embebidos) más `initial_state.bin` y `manifest.json` |

## Arquitectura y entrenamiento

CanViT es un transformer de visión con un estado recurrente de escena. En cada paso recibe la escena completa, el canvas actual, un token CLS recurrente y las coordenadas y escalas del siguiente glimpse; devuelve el canvas actualizado, el nuevo CLS recurrente y la representación del glimpse. El checkpoint exportado corresponde a un solo paso de esa recurrencia, con geometría fija de escena de 512 px, vistas de 128 px y canvas de 64 × 64, y entradas/salidas explícitas (`scene`, `canvas`, `recurrent_cls`, `centers`, `scales` → `next_canvas`, `next_recurrent_cls`, `glimpse`).

El entrenamiento se basa en destilación desde DINOv3, según indica la model card, sobre un preentrenamiento en ImageNet-21k (el identificador del checkpoint incluye `in21k`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo puramente visual). La exportación se realizó con `canvit_pytorch.viz.live export` usando torch 2.14.0 y onnx 1.23.0, y se validó con onnxruntime 1.30.0. La paridad con PyTorch en CPU float32 sobre 29 glimpses presenta un error L2 relativo máximo de 7,5e-05 en el canvas y 4,2e-05 en los logits, manteniendo la clase de cada celda.

## Capacidades

- Extracción de características de imagen mediante visión activa: procesa una escena a través de una secuencia de glimpses y mantiene una memoria de escena en el canvas.
- Segmentación semántica indirecta: la sonda ADE20K publicada aparte lee el canvas y produce etiquetas por celda (el checkpoint en sí no incluye cabecera de clasificación).
- Razonamiento espacial secuencial: selecciona regiones de la escena mediante coordenadas y escalas, lo que permite políticas de muestreo adaptativo.
- Inferencia en navegador: el grafo ONNX está pensado para ONNX Runtime Web con WebGPU y fallback a WebAssembly.
- Integración web declarativa mediante el elemento `<canvit-live>`.
- No soporta tool calling, function calling, agentes de texto, generación de lenguaje ni capacidades multilingües; es exclusivamente un modelo visual.

## Casos de uso

- Demostración interactiva en navegador: el checkpoint alimenta `<canvit-live>` con ONNX Runtime Web, permitiendo a un visitante explorar una escena con glimpses sucesivos sin instalar nada ni enviar imágenes a un servidor.
- Prototipado de segmentación semántica en cliente: combinado con la sonda ADE20K, permite etiquetar regiones de una imagen directamente en el navegador, útil para herramientas de anotación ligera.
- Evaluación de paradigmas de visión activa: sirve como referencia reproducible para comparar políticas de selección de glimpses (centro y escala) frente a modelos de imagen completa.
- Investigación en memoria visual de escena: el estado recurrente (`recurrent_cls` y canvas) permite estudiar cómo se acumula información a lo largo de una trayectoria de observación.
- Educación y divulgación: demos docentes sobre transformers de visión y despliegue ONNX sin infraestructura, con paridad numérica verificada frente a PyTorch.
- Pruebas de integración de ONNX Runtime Web: el manifiesto y el estado inicial documentado facilitan validar pipelines WebGPU/WASM en aplicaciones web existentes.
- Extracción de características para tareas posteriores: el tensor `glimpse` puede alimentar cabeceras ligeras propias en experimentos de clasificación o recuperación visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de paridad numérica entre ONNX y PyTorch: error L2 relativo máximo de 7,5e-05 en el canvas y 4,2e-05 en los logits sobre 29 glimpses en CPU float32, con coincidencia de clase en todas las celdas.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX ocupa 390,89 MB en float32; en inferencia cabe holgadamente en GPUs de consumo y en memoria unificada de equipos Apple Silicon.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la demo en navegador; para uso en servidor, tarjetas de gama media como RTX 3060 o superiores son suficientes dado el tamaño del grafo.
- Cabe en GPU de consumo: sí, con amplio margen (menos de 1 GB de pesos).
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU) y ONNX Runtime Web (WebGPU con fallback a WebAssembly); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / geometría | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanViT-B (este checkpoint) | no disponible (ONNX 390,89 MB) | Escenas 512 px, glimpses 128 px, canvas 64 × 64 | Visión activa con memoria de escena, destilado de DINOv3 | MIT (base DINOv3) | Hugging Face, ONNX |
| DINOv3 (ViT-B) | no disponible en la información | Imagen completa | Autosupervisado, imagen estática | DINOv3 License | Hugging Face, pesos PyTorch |
| ViT-B/16 clásico (ImageNet) | ~86 M (referencia habitual) | Imagen completa 224 px | Transformer de visión supervisado | Variable según checkpoint | Amplia |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks de CanViT-B en la información proporcionada. La diferencia conceptual frente a DINOv3 y ViT-B/16 es el procesamiento secuencial con estado recurrente en lugar de una única pasada sobre la imagen completa.

## Limitaciones y advertencias

- El checkpoint es un único paso de inferencia con geometría fija (escena 512 px, glimpse 128 px, canvas 64 × 64); no incluye la política de selección de glimpses ni la cabecera de clasificación.
- La salida útil para segmentación requiere la sonda ADE20K publicada aparte; sin ella, el modelo solo produce características.
- Solo float32: no se ofrece cuantización en este repositorio, lo que limita optimizaciones de tamaño y latencia.
- Riesgo de alucinación y sesgos: al ser un modelo visual destilado de DINOv3, hereda los sesgos del dataset de preentrenamiento (ImageNet-21k) y puede fallar en dominios alejados de la distribución; no se documentan evaluaciones de sesgo.
- Restricciones de licencia: aunque el checkpoint es MIT, el modelo profesor DINOv3 está bajo la DINOv3 License, cuyos términos pueden afectar al uso comercial del modelo destilado; conviene revisarlos antes de producción.
- Sin soporte de lenguaje, tool calling ni agentes: no es adecuado para tareas de texto.
- Ausencia de benchmarks públicos: no hay evidencia cuantitativa de calidad en tareas downstream más allá de la paridad numérica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02-c64-onnx-fp32
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k-onnx-fp32
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto y demo: https://m2b3.github.io/CanViT/
- Checkpoints del proyecto: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
