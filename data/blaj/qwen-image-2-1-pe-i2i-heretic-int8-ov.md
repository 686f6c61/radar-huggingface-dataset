# blaj/Qwen-Image-2.1-PE-I2I-Heretic-int8-ov

## Resumen

PE-I2I Heretic OpenVINO INT8 es una conversión al formato OpenVINO con compresión de pesos INT8 del checkpoint `darrellbest/Qwen-Image-2.1-PE-I2I-Heretic`, publicado por el usuario blaj. Se trata de un modelo derivado de la familia Qwen (etiquetado internamente como `qwen3_5`) especializado en la reescritura de instrucciones de edición de imagen (prompt rewriting para tareas image-to-image, I2I): recibe una imagen de referencia y una instrucción de edición, y devuelve un JSON con la instrucción reescrita. No genera ni renderiza imágenes; su función es producir el prompt de edición que consumiría un pipeline de generación posterior.

El interés de esta ficha es doble. Por un lado, ilustra el flujo de conversión de un checkpoint de investigación a OpenVINO con compresión INT8 mediante Optimum Intel, orientado a inferencia en hardware Intel (CPU e iGPU). Por otro, documenta un caso de modelo "heretic" (variante entrenada para reducir rechazos) con licencia de investigación restringida, lo que condiciona seriamente su uso en producción. El repositorio ocupa 9,5 GB y el modelo base es un fine-tune de Qwen-Image 2.1.

La información pública disponible es muy escasa: la model card no detalla arquitectura, número de parámetros, longitud de contexto ni composición del dataset de entrenamiento. Los datos que se ofrecen a continuación provienen exclusivamente del README y de los metadatos de Hugging Face; todo lo no documentado se marca como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), etiqueta interna `qwen3_5`; detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (compresión de pesos con Optimum Intel); KV cache en FP16 en la validación del autor |
| Idiomas soportados | no disponible |
| Licencia | `qwen-research` (licencia de investigación de Qwen; uso restringido a investigación o evaluación) |
| Formato de pesos | OpenVINO IR (comprimido INT8); repo de 9,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | `darrellbest/Qwen-Image-2.1-PE-I2I-Heretic` |
| Librería | openvino (Optimum Intel) |
| Descargas / likes | 8 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5` y del pipeline image-text-to-text, que implica un codificador visual acoplado a un decodificador de lenguaje. El proceso documentado es la conversión: los shards de origen se verificaron por SHA-256, la configuración de staging normalizó a cero un recuento de capas MTP (multi-token prediction) que venía a nulo, y la ruta local de staging se eliminó de la configuración OpenVINO. La compresión INT8 se aplicó sobre los pesos mediante Optimum Intel.

Respecto al entrenamiento del checkpoint original (datos, número de tokens, uso de RLHF o DPO), no hay información en la documentación proporcionada. El sufijo "Heretic" indica una variante afinada para reducir comportamientos de rechazo, pero no se detallan la metodología ni el dataset empleados. Tampoco se especifica el mecanismo de reescritura de prompts ni si el modelo emplea etiquetas think.

## Capacidades

- Reescritura de instrucciones de edición de imagen: dado un par imagen-instrucción, produce un JSON de edición válido con la instrucción reescrita.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Preservación de atributos visuales en la reescritura: en la validación del autor, mantuvo correctamente el cuadrado rojo o azul de la referencia y añadió la petición de un borde negro.
- Salida estructurada en JSON, apta para encadenarse a un pipeline de generación de imagen.
- Requiere un system prompt específico incluido en el repositorio; sin él, el comportamiento no está garantizado.
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio adicionales: no disponibles (la visión forma parte del pipeline, pero no se detallan sus límites).

## Casos de uso

- Reescritura de prompts en editores de imagen: el modelo recibe la imagen original y la instrucción del usuario y devuelve un JSON de edición normalizado que alimenta un modelo de difusión; es su función principal y la única validada por el autor.
- Prototipado de pipelines image-to-image en hardware Intel: al estar en OpenVINO INT8, permite probar el flujo completo en CPU o iGPU Intel sin GPU dedicada.
- Evaluación de variantes "heretic": útil para investigadores que comparan el comportamiento de modelos con rechazos reducidos frente a sus versiones originales en tareas de edición.
- Automatización de preprocesado de instrucciones: integrado como paso previo en un servicio de edición por lotes, convierte peticiones ambiguas en JSON estructurado antes de invocar al generador.
- Investigación sobre fidelidad a la referencia visual: el caso validado (preservar color del cuadrado y añadir borde) sirve como test de regresión para medir si la reescritura conserva atributos de la imagen.
- Despliegue en entornos con requisitos de licencia de investigación: adecuado para laboratorios y evaluaciones internas, no para productos comerciales sin licencia adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evidencia de funcionamiento es cualitativa: OpenVINO GenAI nightly sobre GPU Intel con KV en FP16 produjo JSON de edición válido para dos referencias (cuadrado rojo y azul con borde negro solicitado), lo que valida la ruta de reescritura, no el comportamiento de rechazo.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo pesa 9,5 GB en INT8, por lo que se necesita al menos ese orden de magnitud de memoria (RAM o VRAM) para cargar los pesos.
- GPU recomendadas: el autor validó con OpenVINO GenAI nightly en GPU Intel; también es ejecutable en CPU Intel mediante OpenVINO.
- GPU consumer: no hay datos de compatibilidad con RTX 4090 u otras GPU NVIDIA; el formato OpenVINO está orientado a hardware Intel.
- Opciones de despliegue: OpenVINO GenAI (nightly en la validación), Optimum Intel; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Formato |
|---|---|---|---|---|---|
| blaj/Qwen-Image-2.1-PE-I2I-Heretic-int8-ov | no disponible | no disponible | Reescritura de prompts I2I | qwen-research | OpenVINO INT8 |
| darrellbest/Qwen-Image-2.1-PE-I2I-Heretic | no disponible | no disponible | Reescritura de prompts I2I (original) | no disponible | safetensors (presumible) |
| Qwen-Image 2.1 (base) | no disponible | no disponible | Generación/edición de imagen | qwen-research | no disponible |

La comparativa se limita al linaje directo del modelo; no se dispone de datos de rendimiento ni de especificaciones de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso a investigación o evaluación; el uso comercial requiere licencia adicional.
- El modelo reescribe instrucciones de edición; no renderiza imágenes. Usarlo como generador de imagen produce resultados inválidos.
- Requiere el system prompt incluido; sin él, el comportamiento no está garantizado.
- La validación del autor es de dos casos y mide la ruta de reescritura, no el comportamiento de rechazo del modelo "heretic".
- Riesgo de alucinación en la reescritura: puede introducir atributos no presentes en la imagen o en la instrucción original; no hay benchmarks que lo cuantifiquen.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; no se garantiza funcionamiento fuera del inglés.
- Contexto máximo: no documentado; instrucciones o imágenes muy grandes pueden fallar.
- Formato OpenVINO: dependencia de hardware y runtime Intel; la validación usó una versión nightly, lo que implica posible inestabilidad de la API.
- Repositorio con 8 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-PE-I2I-Heretic-int8-ov
- Modelo base: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic
- Revisión concreta del checkpoint base citada en la model card: https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic/tree/0402e068524500b29633ccc4f85b90779fe73092
- Optimum Intel: https://github.com/huggingface/optimum-intel
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
