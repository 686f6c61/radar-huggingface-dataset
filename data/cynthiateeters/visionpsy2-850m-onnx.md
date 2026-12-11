# cynthiateeters/VisionPsy2-850M-ONNX

## Resumen

VisionPsy2-850M-ONNX es una conversión a ONNX del modelo multimodal VisionPsy2-850M, desarrollado originalmente por Tether AI Research y el equipo QVAC, preparada para ejecutarse íntegramente en el navegador mediante transformers.js y WebGPU. La conversión es independiente: el autor de este repositorio no participó en el entrenamiento ni en la revisión del modelo original. El resultado es un paquete de unos 810 MB que procesa imagen y texto sin que la imagen abandone el dispositivo del usuario.

El modelo se apoya en la arquitectura Qwen3.5 (tag `qwen3_5`, clase `Qwen3_5ForConditionalGeneration`), con aproximadamente 850 millones de parámetros en su versión original. Esta build reutiliza el layout de ficheros de `onnx-community/Qwen3.5-0.8B-ONNX`, el build de navegador del modelo base de Qwen, y comprime la parte lingüística y la tabla de embeddings a 4 bits (`q4f16`) mientras mantiene el codificador visual en 16 bits (`fp16`).

Su relevancia es práctica: permite inferencia multimodal local en el navegador sin backend, con implicaciones directas para privacidad (la imagen nunca sale del equipo) y para despliegues sin infraestructura GPU dedicada. La contrapartida es un nivel de validación muy limitado y un rendimiento modesto: entre 14 y 18 segundos por imagen en la única máquina probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), con codificador visual y decodificador de lenguaje |
| Parametros totales | Aproximadamente 850M (según el nombre del modelo base `qvac/VisionPsy2-850M`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4f16` para embeddings y decodificador; `fp16` para el codificador visual |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0.8 GB, descarga de aproximadamente 810 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5, un transformer multimodal que combina un codificador de visión con un decodificador de lenguaje. En esta conversión no se ha entrenado ni ajustado ningún peso: los pesos de `qvac/VisionPsy2-850M` (commit `f394118eec4441c9a3f3e282402778f550ca8241`) se han reubicado en la estructura de ficheros de `onnx-community/Qwen3.5-0.8B-ONNX` (commit `8fe9dbe3fb39fe902e18df9be84b6a0ac77ae0f6`). Por tanto, no hay información disponible sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación técnica de esta build es la cuantización mixta orientada a navegador: 4 bits con formato `q4f16` para el decodificador y la tabla de embeddings, y 16 bits para el codificador visual, lo que reduce el peso a unos 810 MB manteniendo la calidad de la rama de visión. Según el autor, en una comparación lado a lado sobre 11 imágenes, esta build cuantizada produjo respuestas coincidentes con una build sin comprimir de 16 bits. El procesamiento de imagen se acelera reduciendo la imagen a 896 píxeles en el lado largo.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`): descripción de imágenes, generación de texto alternativo (alt text) y respuestas a preguntas sobre el contenido visual.
- Conversación multimodal multi-turno mediante plantilla de chat (`apply_chat_template`), con soporte de roles de usuario y contenido mixto imagen/texto.
- Modo de razonamiento configurable: la plantilla de chat acepta el parámetro `enable_thinking`, que en el ejemplo de uso se desactiva.
- Ejecución local en navegador con WebGPU, sin envío de datos a servidores externos.
- Generación determinista disponible (`do_sample: false`) y control de longitud de salida (`max_new_tokens`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Generación de texto alternativo en el navegador: el modelo recibe una imagen subida por el usuario y devuelve una descripción breve, útil para herramientas de accesibilidad que deben funcionar sin backend y sin exponer imágenes personales a un servidor.
- Descripción de imágenes en aplicaciones de privacidad estricta: en entornos sanitarios, jurídicos o de recursos humanos, donde la imagen no puede salir del equipo, la inferencia local en WebGPU elimina el riesgo de transferencia de datos.
- Etiquetado y moderación de contenido en el cliente: clasificación y descripción de imágenes subidas a un formulario o red social antes de que se envíen al servidor, filtrando contenido no deseado en el propio dispositivo.
- Asistentes de documentación técnica: análisis de capturas de pantalla o diagramas pegados en un editor web para generar pies de figura o resúmenes, con latencias de 14 a 18 segundos por imagen aceptables en flujos asíncronos.
- Prototipado rápido de aplicaciones multimodales: gracias a la integración con transformers.js y a la API de ejemplo, un desarrollador puede validar una idea de producto visual en el navegador sin montar infraestructura de inferencia.
- Educación y demostraciones: ejecución de un modelo multimodal en portátiles con GPU integrada o dedicada para talleres y pruebas de concepto, con la ventaja de que no requiere claves de API ni costes por token.
- Procesamiento por lotes de imágenes en el cliente: al reducir las imágenes a 896 píxeles en el lado largo, se puede procesar una cola de imágenes en segundo plano dentro de una aplicación web, mostrando resultados a medida que se completan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta mediciones de inferencia: entre 14 y 18 segundos por imagen en un Mac con Chrome, y coincidencia de respuestas con una build de 16 bits sin comprimir en 11 imágenes comparadas lado a lado. No se especifica el modelo de Mac ni la versión de Chrome.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El peso del modelo es de aproximadamente 810 MB, por lo que se necesita al menos ese espacio de memoria más el overhead de activaciones y del contexto de WebGPU.
- GPU recomendadas: no se especifican. El único entorno probado es un Mac con Chrome y WebGPU.
- Compatibilidad con GPU de consumo: plausible por tamaño (menos de 1 GB de pesos), pero no confirmada en la información disponible. Requiere un navegador con soporte de WebGPU.
- Opciones de despliegue: transformers.js 4.3.2 o superior con dispositivo `webgpu`; el modelo también puede cargarse con el resto del ecosistema ONNX Runtime fuera del navegador, aunque no se documenta.
- Latencia y throughput: 14 a 18 segundos por imagen en el entorno de prueba del autor. No hay datos de throughput en lote ni de latencia en otros dispositivos.
- Recomendación del autor: reducir las imágenes a 896 píxeles en el lado largo para acelerar la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Entorno de ejecucion |
|---|---|---|---|---|---|
| VisionPsy2-850M-ONNX | ~850M | no disponible | ONNX (q4f16/fp16) | Apache 2.0 | Navegador (transformers.js + WebGPU) |
| qvac/VisionPsy2-850M | ~850M | no disponible | no disponible | Apache 2.0 | Servidor / local (formato original) |
| onnx-community/Qwen3.5-0.8B-ONNX | ~0.8B | no disponible | ONNX | Apache 2.0 | Navegador (transformers.js + WebGPU) |

La comparación relevante es con el modelo original del que deriva y con el build de navegador de Qwen3.5 en cuyo layout se basa. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos. Frente al modelo original, esta build gana portabilidad y pierde precisión por la cuantización a 4 bits del decodificador. Frente a Qwen3.5-0.8B-ONNX, comparte infraestructura de ejecución pero incorpora la rama de visión específica de VisionPsy2.

## Limitaciones y advertencias

- Validación muy limitada: el autor solo ha probado el modelo en un Mac con Chrome y unas pocas docenas de imágenes. No hay pruebas en otros sistemas operativos, navegadores ni GPUs.
- Riesgo de errores en detalles: el propio autor advierte que el modelo puede equivocarse en detalles y recomienda revisar la salida antes de usarla en producción.
- Sensibilidad al prompt: según el autor, una instrucción corta de una línea funciona mejor que una lista larga de reglas, lo que limita la ingeniería de prompts compleja.
- Cuantización agresiva: el decodificador y los embeddings están a 4 bits, lo que puede degradar la calidad en tareas que exijan precisión fina, aunque la comparación con 16 bits en 11 imágenes fue favorable.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento aceptable fuera del idioma o idiomas del entrenamiento original.
- Longitud de contexto: no disponible, lo que impide planificar conversaciones largas o documentos extensos con garantías.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión independiente no revisada por los autores originales, la responsabilidad sobre la calidad recae en quien la despliega.
- Dependencia de WebGPU: sin soporte de WebGPU en el navegador del usuario, el modelo no puede ejecutarse en el cliente; no se documenta una ruta de fallback a CPU.
- Latencia alta para uso interactivo: 14 a 18 segundos por imagen en el entorno probado hace inviable la respuesta en tiempo real en muchos flujos de usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cynthiateeters/VisionPsy2-850M-ONNX
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Build de navegador de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX
- transformers.js: https://github.com/huggingface/transformers.js
- Paquete npm de transformers.js: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
