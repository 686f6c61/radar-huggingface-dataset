# mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rb

## Resumen

Qwen3-VL-2B-Instruct-Batch16-aries-rb es una compilación del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba Qwen, publicada por Mobilint y optimizada para su stack de aceleración NPU. El modelo original combina un codificador visual con un transformer de lenguaje para tareas de image-text-to-text, es decir, razonamiento sobre imágenes y texto en una sola conversación. Esta variante concreta no es un reentrenamiento ni un ajuste fino: es el mismo modelo base empaquetado y compilado para ejecutarse sobre hardware Mobilint, con un perfil de ejecución denominado aries-rb y un tamaño de lote fijo de 16.

La relevancia de esta ficha es acotada y muy específica. No se trata de un modelo de propósito general que puedas descargar y ejecutar en cualquier GPU, sino de un artefacto de despliegue para la pila de aceleración de Mobilint. El repositorio ocupa 3,9 GB y contiene pesos en safetensors, pero el código de arquitectura es personalizado (custom_code) y depende de la librería mobilint-qwen3_vl, por lo que la inferencia estándar con transformers no está garantizada sin ese entorno.

El modelo base, Qwen3-VL-2B-Instruct, pertenece a la familia Qwen3-VL, orientada a comprensión visual, OCR, grounding y razonamiento multimodal. Esta compilación hereda esas capacidades en teoría, pero su uso práctico queda condicionado al hardware y al runtime de Mobilint. La licencia Apache 2.0 permite uso comercial, aunque la viabilidad real depende de disponer de la NPU correspondiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + LLM), compilado para NPU Mobilint; código personalizado mobilint-qwen3_vl |
| Parámetros totales | 313.524.224 (según safetensors del repo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo indica relación "quantized" respecto al base, sin detallar el esquema) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, con custom_code; empaquetado para stack Mobilint |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct es un transformer multimodal que proyecta representaciones de un codificador visual al espacio del modelo de lenguaje, permitiendo entradas conjuntas de imagen y texto y salidas de texto. Esta publicación no aporta detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card se limita a indicar que el modelo ha sido compilado y optimizado para hardware NPU de Mobilint y que debe usarse dentro de ese entorno.

La innovación técnica de esta variante no está en el entrenamiento, sino en el despliegue: un artefacto compilado con lote fijo de 16 (batch16) y un perfil de ejecución aries-rb. Ese lote fijo implica que el runtime espera procesar 16 muestras simultáneas, lo que condiciona el diseño de los pipelines de inferencia. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento explícitos en esta compilación.

## Capacidades

- Generación de texto condicionada por imagen: descripción de imágenes, respuesta a preguntas visuales y conversación image-text-to-text.
- Comprensión de documentos y escenas, heredada del modelo base Qwen3-VL-2B-Instruct (OCR, lectura de gráficos y diagramas), sujeta a verificación en el runtime de Mobilint.
- Conversación multi-turno en inglés, único idioma declarado en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta compilación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según los metadatos.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Despliegue en appliances con NPU Mobilint: el caso de uso principal y prácticamente exclusivo. Se usaría dentro del stack de aceleración de Mobilint para servir un modelo visual-lenguaje en un dispositivo con esa NPU, con lotes de 16 peticiones.
- Procesamiento por lotes de imágenes en servidor: el perfil batch16 encaja en pipelines que clasifican o describen imágenes en bloques de 16, por ejemplo indexación de catálogos o moderación de contenido visual.
- Extracción de texto de documentos escaneados: al heredar las capacidades del base, podría emplearse para OCR y estructuración de facturas o formularios, siempre que el runtime compile correctamente las operaciones visuales.
- Asistencia visual en inglés para usuarios: respuestas sobre capturas de pantalla o fotografías en aplicaciones de soporte, limitado al idioma inglés.
- Prototipado de investigación en eficiencia energética: comparar el consumo de la NPU Mobilint frente a GPU para cargas image-text-to-text de 2B parámetros.
- Evaluación de portabilidad de modelos Qwen3-VL: usar este artefacto como referencia para medir la fidelidad de la compilación frente al modelo original en tareas de VQA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable directamente; el modelo está compilado para NPU Mobilint, no para GPU convencional.
- GPU recomendadas: no disponible. El artefacto no está pensado para A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No se puede confirmar; el repo pesa 3,9 GB y los pesos son safetensors, pero el custom_code y la dependencia de mobilint-qwen3_vl impiden asumir ejecución estándar.
- Opciones de despliegue: stack de aceleración de Mobilint con el runtime asociado al perfil aries-rb. vLLM, llama.cpp, Ollama y TGI no están documentados para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rb | 313,5 M (según safetensors) | no disponible | Apache 2.0 | Solo stack Mobilint |
| Qwen/Qwen3-VL-2B-Instruct | 2B (nominal) | no disponible | Apache 2.0 | Hugging Face, transformers |
| Qwen2.5-VL-3B-Instruct | 3B (nominal) | no disponible | Apache 2.0 | Hugging Face, transformers |

La comparación directa es engañosa: el recuento de 313,5 M parámetros del artefacto compilado no equivale al tamaño nominal del modelo base, probablemente porque el empaquetado excluye o transforma partes del codificador visual y del LM. Frente al Qwen3-VL-2B-Instruct original, esta variante pierde portabilidad y gana optimización para una NPU concreta. Frente a Qwen2.5-VL-3B-Instruct, la diferencia principal es la generación de la familia y el soporte de hardware.

## Limitaciones y advertencias

- Dependencia total del hardware y runtime de Mobilint: fuera de ese entorno el modelo puede no cargar o no producir resultados correctos.
- Código personalizado (custom_code) y librería mobilint-qwen3_vl: no es un checkpoint estándar de transformers y requiere confiar en el código del autor.
- Lote fijo de 16: el perfil batch16 puede imponer restricciones de memoria y de latencia en cargas con peticiones individuales.
- Idioma limitado al inglés según los metadatos, aunque el modelo base Qwen3-VL es multilingüe; no se garantiza el comportamiento en castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, agravado por la falta de benchmarks publicados para esta compilación.
- Sin datos sobre sesgos, filtrado de seguridad ni evaluación de robustez en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica está condicionada por la disponibilidad de la NPU y del stack de Mobilint.
- El recuento de parámetros del safetensors (313,5 M) no coincide con el tamaño nominal del base (2B), lo que sugiere un empaquetado parcial; conviene verificar la integridad antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Web de Mobilint: https://mobilint.com
- Organización Mobilint en GitHub: https://github.com/mobilint
