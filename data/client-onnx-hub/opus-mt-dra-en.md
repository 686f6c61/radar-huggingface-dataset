# client-onnx-hub/opus-mt-dra-en

## Resumen

`client-onnx-hub/opus-mt-dra-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-dra-en`, desarrollado originalmente por el grupo Helsinki-NLP dentro del proyecto OPUS. El modelo traduce del dravidiano al inglés (la etiqueta `dra` agrupa el conjunto de lenguas drávidas) y emplea una arquitectura Marian, un transformer encoder-decoder orientado a traducción neuronal.

El repositorio no contiene pesos en PyTorch: solo distribuye artefactos de inferencia en formato ONNX junto con el tokenizador, empaquetados para su uso con `@huggingface/transformers` (Transformers.js). Incluye dos variantes de precisión: `q8` (INT8, pensada para WASM/CPU) y `fp16` (pensada para WebGPU), lo que permite ejecutar la traducción íntegramente en el navegador o en entornos cliente sin backend.

Su relevancia radica en que facilita el despliegue de traducción neuronal de bajo coste en aplicaciones web y dispositivos con recursos limitados, aprovechando un modelo base pequeño (repo de 0,4 GB) y una licencia Apache 2.0 permisiva. No se dispone de información sobre número de parámetros, longitud de contexto ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8, WASM/CPU) y `fp16` (WebGPU) |
| Idiomas soportados | no disponible (etiqueta de origen `dra`, destino inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json` |
| Libreria de inferencia | transformers.js (`@huggingface/transformers`) |
| Tamano del repositorio | 0,4 GB |
| Modelo base | `Helsinki-NLP/opus-mt-dra-en` |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, la arquitectura de traducción neuronal de código abierto desarrollada por el grupo de investigación de la Universidad de Helsinki, basada en un transformer encoder-decoder con mecanismos de atención estándar. Esta familia de modelos se entrena sobre corpus paralelos del proyecto OPUS, que agrega datos de múltiples fuentes públicas de traducción.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La modificación realizada en este repositorio consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decodificador cuando procede, y la cuantización para inferencia en cliente. La variante `q8` reduce los pesos a INT8 para ejecución en CPU/WASM, mientras que `fp16` mantiene precisión de media precisión para aceleración por WebGPU.

## Capacidades

- Traducción automática de texto del conjunto de lenguas drávidas al inglés.
- Inferencia en navegador mediante Transformers.js, sin necesidad de servidor.
- Ejecución en CPU/WASM con la variante cuantizada `q8`.
- Ejecución acelerada por WebGPU con la variante `fp16`.
- Integración con el pipeline `translation` de la librería `transformers.js`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción en el navegador: integrar el modelo en una aplicación web que traduzca texto drávida a inglés en el cliente, sin enviar datos a un servidor, usando la variante `q8` sobre WASM o `fp16` sobre WebGPU.
- Aplicaciones de privacidad estricta: procesar contenido sensible (documentos médicos, legales o personales) localmente en el dispositivo del usuario, evitando el envío de texto a servicios en la nube.
- Extensiones de navegador: añadir traducción bajo demanda en páginas web o formularios, aprovechando el tamaño reducido del repositorio (0,4 GB) y la carga de artefactos ONNX.
- Herramientas de accesibilidad: traducir contenido en tiempo real en interfaces de usuario o lectores de pantalla para usuarios que escriben en lenguas drávidas.
- Prototipado y demostraciones: validar flujos de traducción neuronal en entornos sin GPU ni infraestructura de servidor, con despliegue en CDN o estático.
- Aplicaciones móviles híbridas: empaquetar el modelo ONNX en aplicaciones con WebView o runtimes JS para traducción offline de frases cortas.
- Procesamiento por lotes en el cliente: traducir colecciones de textos cortos (etiquetas, mensajes, subtítulos) directamente en el navegador con la variante `q8`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella de memoria de inferencia será del orden de cientos de MB según la variante (`q8` menor que `fp16`).
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, por lo que cualquier GPU compatible con WebGPU en navegador es candidata.
- GPU de consumo: el modelo está diseñado para ejecutarse en CPU/WASM (`q8`) y en WebGPU (`fp16`), por lo que cabe en hardware de consumo sin requisitos de GPU dedicada.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-dra-en` | Marian | no disponible | Apache 2.0 | ONNX (q8, fp16) | Hugging Face |
| `Helsinki-NLP/opus-mt-dra-en` | Marian | no disponible | Apache 2.0 | PyTorch | Hugging Face |
| Otros modelos `opus-mt-*` de Helsinki-NLP | Marian | no disponible | Apache 2.0 | PyTorch | Hugging Face |

La diferencia principal frente al modelo base es el formato de pesos (ONNX frente a PyTorch) y la inclusión de variantes cuantizadas para inferencia en cliente. No se dispone de datos de rendimiento comparativo entre variantes.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo; al tratarse de un modelo de traducción entrenado con corpus OPUS, es previsible que herede sesgos presentes en los datos de origen, aunque no están documentados.
- Riesgo de alucinación en traducción: como todo modelo neuronal de traducción, puede generar traducciones plausibles pero incorrectas, especialmente en frases ambiguas o dominios especializados.
- La etiqueta `dra` agrupa varias lenguas drávidas; no se documenta qué lenguas concretas cubre ni su calidad por idioma.
- No se especifica la longitud máxima de contexto admitida por el modelo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream `Helsinki-NLP/opus-mt-dra-en`.
- El repositorio solo contiene artefactos ONNX y tokenizador; los pesos originales en PyTorch se alojan en el repositorio upstream.
- No hay métricas de calidad (BLEU, chrF, etc.) publicadas en la información disponible, lo que dificulta evaluar su idoneidad para producción.
- El modelo está orientado exclusivamente a traducción; no debe emplearse para otras tareas de generación de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-dra-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-dra-en
- Librería Transformers.js: https://github.com/huggingface/transformers.js
- Proyecto OPUS (Helsinki-NLP): https://opus.nlpl.eu/
