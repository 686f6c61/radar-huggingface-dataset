# inclusionAI/ZwZ2-27B-Qwen3.8-GGUF

## Resumen

ZwZ2-27B-Qwen3.8-GGUF es la distribucion en formato GGUF del modelo multimodal ZwZ2-27B-Qwen3.8, desarrollado por inclusionAI dentro del proyecto "Zooming without Zooming v2". Se trata de un modelo vision-lenguaje (image-text-to-text) construido sobre Qwen3.8-27B y entrenado con los mismos datos y metodo que la variante original basada en Qwen3.6-27B. El objetivo del proyecto es mejorar la percepcion multimodal generalizable, pasando de "ver detalles" a "conectar evidencia" entre regiones de una imagen y texto.

El modelo resuelve tareas de comprension conjunta de imagen y texto: descripcion de imagenes, respuesta a preguntas visuales (VQA) y razonamiento multimodal. Su publicacion en GGUF es relevante porque permite ejecutar un modelo de ~27.000 millones de parametros en hardware de consumo mediante llama.cpp, con cuantizaciones que van de FP16 a Q4_K_M, y con el codificador visual empaquetado por separado en el fichero `mmproj`.

La arquitectura es de tipo transformer multimodal con un codificador visual y un proyector que alimentan al modelo de lenguaje. Cuenta con 26.895.998.464 parametros totales y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. El repositorio GGUF ocupa 101 GB e incluye tres niveles de precision tanto para el LLM como para el componente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con codificador visual y proyector `mmproj` |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (LLM y `mmproj` por separado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LLM + `mmproj` en ficheros independientes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B como base de lenguaje y le incorpora capacidad visual mediante un codificador de imagenes y un proyector (`mmproj`) que traduce las representaciones visuales al espacio del LLM. La distribucion GGUF separa ambos componentes en ficheros distintos, de modo que se puede combinar un LLM en Q8_0 con un `mmproj` en Q4_K_M, por ejemplo. El pipeline declarado es image-text-to-text y la libreria de referencia es gguf, pensada para llama.cpp.

El entrenamiento sigue el metodo y los datos de "Zooming without Zooming v2", descrito en el paper arXiv:2610.37037, con el dataset inclusionAI/ZwZ2-RL-VQA. Segun la model card, esta variante Qwen3.8 utiliza los mismos datos y metodo que la ZwZ2-27B original basada en Qwen3.6-27B. El nombre del dataset sugiere una fase de aprendizaje por refuerzo sobre VQA, aunque la model card no detalla el numero de tokens, la composicion exacta del corpus ni si hubo RLHF o DPO adicionales. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Comprension de imagenes y respuesta a preguntas visuales (VQA), con pipeline image-text-to-text.
- Descripcion y analisis de contenido visual combinado con instrucciones textuales.
- Razonamiento multimodal orientado a "conectar evidencia" entre distintas regiones de una imagen y el texto, segun el enfoque del proyecto.
- Conversacion multi-turno (tag `conversational`).
- Despliegue via API compatible con OpenAI mediante `llama-server` (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio o modo thinking explicito: no disponible.

## Casos de uso

- Descripcion automatica de imagenes: el modelo recibe una imagen y una instruccion en ingles y genera una descripcion detallada; util para catalogacion de contenido o accesibilidad, ejecutable en local con llama.cpp.
- Respuesta a preguntas visuales (VQA): integrable en asistentes que responden sobre capturas, diagramas o fotografias, aprovechando el entrenamiento especifico sobre el dataset ZwZ2-RL-VQA.
- Analisis de documentos con elementos visuales: extraccion de informacion de graficos, tablas o esquemas en flujos de revision, combinando texto e imagen en una sola consulta.
- Asistencia en entornos con requisitos de privacidad: al poder ejecutarse en local mediante GGUF, permite procesar imagenes sensibles sin enviarlas a servicios en la nube.
- Prototipado rapido de aplicaciones multimodales: el servidor `llama-server` expone una API compatible con OpenAI, lo que facilita integrar el modelo en aplicaciones existentes sin reescribir el cliente.
- Moderacion y revision de contenido visual: clasificacion y descripcion de imagenes en pipelines internos, con la ventaja de combinar precisiones (por ejemplo Q4_K_M para el LLM y Q8_0 para el `mmproj`) segun el equilibrio coste/calidad.
- Investigacion en percepcion multimodal: reproduccion de los experimentos del paper "Zooming without Zooming v2" en hardware asequible gracias a las cuantizaciones de 8 y 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del modelo original (inclusionAI/ZwZ2-27B-Qwen3.8) para los resultados de evaluacion publicados, y advierte de que la cuantizacion puede afectar a la precision.

## Requisitos de hardware

- VRAM estimada para inferencia (valores orientativos a partir del tamano de pesos):
  - FP16: en torno a 54 GB solo para el LLM, mas el `mmproj` en FP16; requiere GPU de 80 GB o reparto entre varias.
  - Q8_0: aproximadamente 27-30 GB para el LLM, mas el `mmproj`; encaja en A100 40 GB, H100 o configuraciones multi-GPU.
  - Q4_K_M: aproximadamente 15-17 GB para el LLM, mas el `mmproj`; viable en GPU de 24 GB (RTX 4090, A10G) y en algunas de 16 GB con margen ajustado.
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB o H100 para Q8_0; RTX 4090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en Q4_K_M sobre RTX 4090 o similares de 24 GB; en 16 GB el margen es limitado y puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` para CLI y `llama-server` para API compatible con OpenAI). Se requiere una build reciente de llama.cpp con soporte multimodal Qwen3.5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ZwZ2-27B-Qwen3.8-GGUF | ~26,9 B | no disponible | GGUF (LLM + mmproj) | Apache 2.0 | Vision-lenguaje, ejecutable en llama.cpp |
| ZwZ2-27B (base Qwen3.6) | no disponible | no disponible | safetensors | Apache 2.0 | Variante original del mismo metodo sobre Qwen3.6-27B |
| ZwZ2-27B-Qwen3.8 (original) | ~26,9 B | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar de esta ficha |

No se dispone de datos de rendimiento comparado con otras familias (por ejemplo, otros modelos vision-lenguaje de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado principalmente en ingles, puede presentar sesgos linguisticos y culturales propios de ese corpus.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo multimodal, puede describir elementos inexistentes en la imagen o inventar detalles en respuestas VQA.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribucion; verificar las condiciones de los datos de entrenamiento si se redistribuye.
- Cuantizacion: la propia model card advierte de que la cuantizacion puede degradar la precision; los resultados publicados corresponden al modelo original sin cuantizar.
- Componente visual separado: es obligatorio descargar y pasar el `mmproj` correspondiente para entrada de imagen; sin el, el modelo no procesa imagenes.
- Dependencia de herramienta: requiere una build reciente de llama.cpp con soporte multimodal Qwen3.5; versiones antiguas pueden no cargar el modelo correctamente.
- Idiomas y dominio: sin datos sobre rendimiento fuera de VQA y descripcion de imagenes; no se recomienda asumir capacidades de codigo o matematicas no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8-GGUF
- Modelo base (original): https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8
- Proyecto en GitHub: https://github.com/inclusionAI/Zooming-without-Zooming-v2
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/zooming-without-zooming-v2
- Paper: https://arxiv.org/abs/2610.37037
- Dataset: https://huggingface.co/datasets/inclusionAI/ZwZ2-RL-VQA
- llama.cpp: https://github.com/ggml-org/llama.cpp
