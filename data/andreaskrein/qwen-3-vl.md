# andreaskrein/qwen-3-vl

## Resumen

`andreaskrein/qwen-3-vl` es un artefacto derivado de Qwen/Qwen3-VL-4B-Instruct publicado en Hugging Face. No se trata de un modelo entrenado desde cero ni de un ajuste fino con nuevos pesos, sino de un *trace* en TorchScript del modelo base, empaquetado específicamente para su uso dentro de Nuke, la aplicación de composición y postproducción de Foundry. El repositorio lo mantiene el usuario `andreaskrein` y su propósito es permitir la ejecución del modelo multimodal dentro del nodo Inference de Nuke sin depender del stack de Python de Hugging Face.

El modelo subyacente, Qwen3-VL-4B-Instruct, pertenece a la familia Qwen3-VL de Alibaba, con arquitectura transformer multimodal (visión-lenguaje) y aproximadamente 4.000 millones de parámetros. La model card del artefacto es extremadamente escueta: solo indica que es un trace TorchScript de Qwen 3 VL 4B Instruct para Nuke Inference, con licencia Apache 2.0 y relación `adapter` respecto al modelo base.

Su relevancia es acotada pero concreta: cubre el nicho de artistas y pipelines de VFX que necesitan inferencia local de un VLM dentro de Nuke, sin salir del entorno de composición. No debe confundirse con un modelo nuevo ni con una mejora de Qwen3-VL; es un contenedor de despliegue. La información pública disponible es mínima y muchos parámetros técnicos no están documentados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (heredada de Qwen3-VL-4B-Instruct); empaquetada como trace TorchScript |
| Parametros totales | ~4.000 millones (heredados del modelo base, no verificados en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el artefacto es un trace TorchScript, no se documentan variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TorchScript (trace); tamano del repo 7,2 GB |
| Pipeline declarado | feature-extraction |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct (relacion: adapter) |
| Descargas / likes | 45 / 0 |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio. Es un *trace* TorchScript del modelo Qwen3-VL-4B-Instruct, es decir, una captura del grafo de ejecución con entradas de ejemplo que congela el flujo de cómputo para poder ejecutarlo en el runtime de Nuke. Por tanto, la arquitectura efectiva es la del modelo base: un transformer multimodal con torre de visión y decoder de lenguaje, de unos 4.000 millones de parámetros, orientado a instrucciones.

No se documentan en el repositorio los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden a la model card oficial de Qwen3-VL-4B-Instruct, no a este artefacto. La innovación técnica relevante aquí no es de modelado sino de empaquetado: la conversión a TorchScript permite invocar el modelo desde el nodo Inference de Nuke, lo que elimina la dependencia de un servidor Python externo y facilita el despliegue en estaciones de trabajo de VFX. El precio de este enfoque es la pérdida de flexibilidad del grafo dinámico y la necesidad de rehacer el trace si cambian las formas de entrada.

## Capacidades

- Generación de texto y respuestas a instrucciones, heredadas del modelo base Qwen3-VL-4B-Instruct.
- Comprensión de imágenes y razonamiento visión-lenguaje (el pipeline declarado es feature-extraction, pero el modelo base es un VLM instruct).
- Extracción de características y embeddings, coherente con el pipeline_tag del repositorio.
- Ejecución dentro de Nuke mediante el nodo Inference, sin stack Python externo.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada para este artefacto.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repo).
- Capacidades de audio: no disponible.

## Casos de uso

- Composición asistida en Nuke: usar el nodo Inference para generar o describir contenido visual directamente en el grafo de composición, sin exportar fotogramas a un servicio externo.
- Etiquetado y descripción automática de placas: el VLM puede generar descripciones de fotogramas o clips para metadatos, organización de assets y búsqueda en la librería del proyecto.
- Previsualización de prompts visuales: iterar sobre variaciones de una toma pidiendo al modelo descripciones o análisis de la imagen dentro de la propia sesión de Nuke.
- Extracción de features para pipelines de matchmove o segmentación asistida: el pipeline feature-extraction permite obtener representaciones vectoriales de fotogramas para tareas posteriores de clasificación o similitud.
- Control de calidad automatizado: analizar fotogramas renderizados y detectar artefactos, encuadres incorrectos o elementos fuera de guion mediante consultas en lenguaje natural.
- Prototipado de herramientas internas de estudio: servir como bloque de inferencia local en pruebas de concepto de asistentes para artistas, sin montar infraestructura de servidores.
- Docencia y formación: demostrar flujos de IA generativa dentro de Nuke con un artefacto autocontenido y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y el trace TorchScript no aporta datos de rendimiento medidos.

## Requisitos de hardware

- VRAM estimada: el repo pesa 7,2 GB, lo que sugiere pesos en precisión de 16 bits para ~4B parámetros; se necesitan al menos 8-10 GB de VRAM para cargar el trace, más memoria para activaciones y para la torre de visión.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX A6000 (48 GB), A100 (40/80 GB) o H100 para mayor throughput; el modelo cabe holgadamente en cualquiera de ellas.
- GPU de consumo: sí, cabe en RTX 3090, RTX 4080/4090 y GPUs con 12 GB o más, siempre que el runtime de Nuke lo permita.
- Opciones de despliegue: el artefacto está pensado para el nodo Inference de Nuke (runtime TorchScript). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que esperan formatos de pesos distintos (safetensors, GGUF).
- Latencia y throughput: no disponibles; dependen del hardware y de la implementación del nodo Inference.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| andreaskrein/qwen-3-vl (este) | ~4B (heredados) | no disponible | TorchScript trace | Apache 2.0 | Inferencia en Nuke |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | no disponible en esta ficha | safetensors (formato habitual del repo oficial) | Apache 2.0 | Uso general via Transformers |
| Otros VLMs de ~4B (p. ej. variantes ligeras de la familia Qwen-VL) | ~4B | no disponible | safetensors / GGUF | variable | Uso general |

La comparación directa con el modelo base es la más informativa: este artefacto no añade capacidades, solo cambia el formato de despliegue. Frente al repo oficial de Qwen3-VL-4B-Instruct, pierde flexibilidad (grafo congelado) y gana integración con Nuke. No se dispone de datos de benchmarks para comparar rendimiento numérico.

## Limitaciones y advertencias

- No es un modelo nuevo: es un trace TorchScript del modelo base; cualquier limitación de Qwen3-VL-4B-Instruct se hereda íntegramente.
- El grafo TorchScript está congelado con formas de entrada de ejemplo; entradas con resoluciones o longitudes distintas pueden fallar o requerir re-trace.
- La model card no documenta idiomas, contexto, cuantizaciones ni datos de entrenamiento; no hay garantías documentadas más allá de la licencia.
- Riesgo de alucinación inherente al modelo base, especialmente en descripciones visuales detalladas o texto pequeño en imagen.
- Sesgos: no documentados en el repositorio; se remiten a los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de Qwen3-VL-4B-Instruct y de Nuke/Foundry para el despliegue en producción.
- El repositorio tiene muy poca tracción (45 descargas, 0 likes) y un único mantenedor; no hay garantía de soporte ni de actualizaciones.
- El pipeline declarado (feature-extraction) no refleja necesariamente el uso real como VLM instruct; verificar el comportamiento del nodo Inference antes de integrarlo en pipelines críticos.
- No se documenta compatibilidad con runtimes de inferencia estándar (vLLM, TGI, llama.cpp), lo que limita su uso fuera de Nuke.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andreaskrein/qwen-3-vl
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Documentación de Nuke Inference: https://learn.foundry.com/nuke/content/reference_guide/air_nodes/inference.html
- Guía de creación de catfiles de Nuke (referencia del trace): https://learn.foundry.com/nuke/developers/14.0/catfilecreationreferenceguide/introduction.html
