# jabuticaba-ai/Visual-Jev-4B-ONNX-S1S2-WebGPU

## Resumen

Visual-Jev-4B-ONNX-S1S2-WebGPU es una distribucion en formato ONNX del modelo Visual Jev 4B, un modelo vision-lenguaje de 4 mil millones de parametros construido sobre Qwen3-VL-4B-Instruct y afinado con el adaptador de Guanxu Yu y Yuhang Yao descrito en el articulo "Visual Jev: Accurate and Efficient Decisions from Shared Visual Context" (arXiv:2609.25845). El modelo resuelve una tarea acotada pero concreta: dada una imagen y una pregunta de opcion multiple, emitir una decision tipada (una opcion entre las suministradas) con su probabilidad asociada, en lugar de generar texto libre.

La innovacion principal es el esquema dual "system-1 / system-2" con una cabeza de decision: el modelo separa una ruta rapida de percepcion visual de una ruta de razonamiento mas deliberada, y en lugar de producir una respuesta en lenguaje natural devuelve directamente una estructura de decision (opcion elegida, probabilidades por opcion, margen y margen bruto). Esto lo hace adecuado para pipelines donde se necesita una etiqueta discreta verificable y no una cadena de texto.

Esta variante concreta esta empaquetada para ejecutarse en el navegador mediante la libreria s1s2.js y onnxruntime-web. El grafo de vision esta declarado para WebGPU y se ejecuta alli por defecto, lo que reduce el coste por pregunta a unos 4,7 segundos en Chrome sobre un Mac con Apple Silicon, frente a los 15,6 segundos del paquete principal que ejecuta la vision en WASM. El repositorio ocupa 4,0 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL-4B-Instruct) con adaptador de decision dual system-1/system-2 y cabeza de decision tipada |
| Parametros totales | 4B (heredados de Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decodificador de texto en int4 (RTN, bloque 32) con activaciones float16; torre de vision en float16; embeddings en fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (text.onnx, vision.onnx) mas embedding.fp16 y option_rows.f16; tokenizer.json |
| Tamano del repositorio | 4,0 GB |
| Pipeline | image-text-to-text |
| Libreria | s1s2 (s1s2.js) |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct y guanxuyu/visual-jev-4b-answer-sft |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer vision-lenguaje de 4B parametros, sobre el que se aplica el adaptador de Visual Jev (Guanxu Yu y Yuhang Yao). La arquitectura conserva la torre de vision del modelo base, que en esta distribucion emite ademas tres caracteristicas DeepStack como salidas extra, y el decodificador de texto, que recibe entradas DeepStack y devuelve el estado oculto final en lugar de logits de vocabulario convencionales. Sobre ese estado oculto opera la cabeza de decision tipada, que restringe la salida al conjunto de opciones suministradas por el usuario.

La innovacion central es el esquema dual system-1/system-2: una ruta rapida de percepcion visual compartida y una ruta de decision mas deliberada, con decisiones tipadas en lugar de generacion libre. El adaptador se entrena especificamente para responder preguntas de opcion multiple sobre contexto visual compartido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en la informacion proporcionada. La cuantizacion del decodificador a int4 con activaciones float16 y la fusion del adaptador en los pesos son modificaciones documentadas en el fichero NOTICE del repositorio.

## Capacidades

- Respuesta a preguntas visuales de opcion multiple (visual question answering) con 2 a 8 opciones por pregunta.
- Emision de decisiones tipadas: opcion elegida, probabilidad por opcion, margen y margen bruto, en lugar de texto libre.
- Razonamiento dual system-1/system-2 sobre contexto visual compartido.
- Procesamiento de imagen y texto conjuntamente (image-text-to-text).
- Soporte de multiples preguntas sobre una misma imagen en una sola llamada (`questions` como lista).
- Ejecucion en navegador mediante WebGPU y onnxruntime-web, con fallback a WASM y CPU.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Clasificacion visual en el navegador sin backend: el modelo se carga con s1s2.js y ejecuta la torre de vision en WebGPU, permitiendo responder preguntas de opcion multiple sobre imagenes del usuario sin enviar datos a un servidor, con un coste medido de 4,7 s por pregunta en Chrome sobre Apple Silicon.
- Etiquetado asistido de datasets visuales: dada una imagen y un conjunto de etiquetas candidatas, el modelo devuelve la opcion elegida y su probabilidad, lo que permite pre-anotar y priorizar la revision humana en funcion del margen.
- Verificacion de contenido visual en aplicaciones web: integrado en una pagina, puede comprobar si una imagen cumple una condicion (por ejemplo, presencia de un objeto) devolviendo una decision discreta y una probabilidad, adecuado para formularios y validaciones ligeras.
- Demos educativas y de investigacion sobre razonamiento dual: el esquema system-1/system-2 y las decisiones tipadas permiten estudiar el comportamiento de un modelo que delibera antes de emitir una etiqueta, con probabilidades y margenes observables.
- Filtrado previo en pipelines de moderacion de imagenes: el modelo puede actuar como primer clasificador de opcion multiple sobre categorias predefinidas, dejando las decisiones de bajo margen a un revisor humano o a un modelo mayor.
- Asistentes de accesibilidad en el navegador: responder preguntas concretas sobre el contenido de una imagen (por ejemplo, "¿hay un perro?") con una respuesta si/no y su probabilidad, ejecutandose localmente en el cliente.
- Prototipado rapido de tareas de VQA con opciones cerradas: la API `decide` acepta varias preguntas por imagen, lo que simplifica la construccion de cuestionarios visuales estructurados.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el split de test de ScienceQA, primeras 240 preguntas con imagen y entre 2 y 8 opciones (no son los benchmarks del articulo y quedan fuera de las familias de entrenamiento del adaptador).

| Metrica | n | Resultado |
|---|---|---|
| Precision (esta build float16, WebGPU) | 240 | 0,900 (Wilson 95%: 0,856 a 0,932) |
| Precision (build float32 en CPU) | 240 | 0,917 |
| Diferencia absoluta de probabilidad de la opcion elegida frente a float32 en CPU | 240 | mediana 0,0012; p95 0,301; maximo 0,878; 8 cambios de decision (3,3%) |
| Diferencia frente a oraculo PyTorch bfloat16 | 60 | mediana 0,0009; p95 0,201; 5 cambios de decision (8,3%); precision 0,90 y 0,85 |

Coste medido en Chrome headless sobre Mac con Apple Silicon (16 GB), ambos grafos en WebGPU, una pregunta por imagen, 240 preguntas: mediana de 4,7 s por pregunta (p95 6,5 s; vision 0,73 s, la pregunta 3,9 s). En las seis imagenes de ejemplo de la demo de s1s2: 6 de 6 correctas (probabilidades entre 0,986 y 1,0), 3,1 a 4,6 s por pregunta, 15,8 s de carga desde disco local y pico de memoria residente de los procesos de Chrome de 4,4 GB.

## Requisitos de hardware

- Memoria: el repositorio ocupa 4,05 GB; el pico de memoria residente medido en Chrome fue de 4,4 GB, por lo que se recomienda al menos 8 GB de RAM disponibles en el dispositivo.
- GPU: se beneficia de WebGPU; en la prueba de referencia se uso un Mac con Apple Silicon de 16 GB. No hay datos de rendimiento en GPU discretas (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en equipos de consumo con navegador compatible con WebGPU; el fallback a WASM y CPU funciona pero es mas lento (el paquete principal, con vision en WASM, tarda 15,6 s por pregunta frente a 4,7 s).
- Despliegue: navegador mediante s1s2.js y onnxruntime-web; requiere onnxruntime-web 1.32.0-dev.20261110 o posterior (build de desarrollo) para la ruta WebGPU de vision. Con la version estable 1.31.1 hay que pasar `visionDevice: "wasm"` o usar el paquete principal.
- Latencia: mediana de 4,7 s por pregunta (p95 6,5 s) en el entorno de referencia; carga inicial de 15,8 s desde disco local.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato es ONNX para el runtime web.

## Comparativa con modelos similares

| Modelo | Parametros | Vision | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Visual-Jev-4B-ONNX-S1S2-WebGPU (este) | 4B | Si, WebGPU por defecto | ONNX + s1s2.js, navegador | Apache-2.0 | Decisiones tipadas de opcion multiple; 4,7 s por pregunta |
| Visual-Jev-4B-ONNX-S1S2 (paquete principal) | 4B | Si, WASM | ONNX + s1s2.js, navegador | Apache-2.0 | Misma tarea; float32 en CPU; 15,6 s por pregunta; 3,82 GB |
| Qwen3-VL-4B-Instruct (modelo base) | 4B | Si | safetensors, multiple runtimes | no disponible en la informacion | Generacion libre image-text-to-text; sin cabeza de decision tipada |
| visual-jev-4b-answer-sft (adaptador) | 4B | Si | safetensors | no disponible en la informacion | Modelo afinado del que deriva esta build |

## Limitaciones y advertencias

- Requiere onnxruntime-web 1.32.0-dev.20261110 o posterior para la ruta WebGPU de vision; con 1.31.1 y anteriores el grafo de vision en WebGPU devuelve valores incorrectos (precision 0,75 frente a 0,90 con n = 60). No existe una version estable 1.32 en npm en el momento de la publicacion.
- Las probabilidades son el softmax bruto sobre las opciones suministradas y estan sobreconfiadas; no deben interpretarse como probabilidades calibradas.
- La tolerancia p95 de diferencia de probabilidad frente a float32 no se cumplio (0,301 frente al umbral previsto); se producen cambios de decision en el 3,3% de los casos frente a float32 y en el 8,3% frente al oraculo bfloat16.
- El modelo esta disenado para preguntas de opcion multiple con opciones cerradas; no se documenta generacion libre ni razonamiento multi-paso abierto.
- Idioma declarado unicamente ingles.
- No se documentan datos sobre sesgos, riesgo de alucinacion especifico ni evaluaciones de seguridad en la informacion disponible.
- El uso comercial esta permitido por la licencia Apache-2.0, pero deben conservarse los avisos de licencia y el fichero NOTICE con la lista de modificaciones.
- La precision de 0,900 se midio en las primeras 240 preguntas de ScienceQA, fuera de las familias de entrenamiento del adaptador; no debe extrapolarse a otros dominios sin evaluacion propia.
- El paquete se probo en Chrome sobre Apple Silicon; no hay datos de rendimiento en otras plataformas ni navegadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/Visual-Jev-4B-ONNX-S1S2-WebGPU
- Paquete principal: https://huggingface.co/jabuticaba-ai/Visual-Jev-4B-ONNX-S1S2
- Copia publicada por el autor del empaquetado: https://huggingface.co/eduardoworrel/Visual-Jev-4B-ONNX-S1S2-WebGPU
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Adaptador visual-jev-4b-answer-sft: https://huggingface.co/guanxuyu/visual-jev-4b-answer-sft
- Articulo "Visual Jev: Accurate and Efficient Decisions from Shared Visual Context": https://arxiv.org/abs/2609.25845
- Libreria s1s2.js: https://github.com/eduardoworrel/s1s2.js
- Demo de imagen de s1s2: https://webai.blog.br/demos/s1s2/imagem/
