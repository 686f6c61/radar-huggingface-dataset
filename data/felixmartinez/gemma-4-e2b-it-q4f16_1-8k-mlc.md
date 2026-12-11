# FelixMartinez/gemma-4-E2B-it-q4f16_1-8k-MLC

## Resumen

`gemma-4-E2B-it-q4f16_1-8k-MLC` es una compilación del modelo `google/gemma-4-E2B-it` realizada por FelixMartinez para el runtime MLC-LLM con backend WebGPU, pensada para ejecutarse directamente en el navegador mediante `@mlc-ai/web-llm`. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos y compilación de kernel que permite desplegar la variante instruida de Gemma 4 (tamaño E2B) con cuantización de 4 bits y ventana de contexto de 8.192 tokens.

El artefacto está orientado a un caso de uso muy concreto: servir como modelo ligero del editor web Hipparchia Coach, ejecutándose en el cliente sin infraestructura de servidor. El repositorio ocupa 2,8 GB e incluye la librería compilada a WebAssembly (`gemma-4-E2B-it-q4f16_1_cs512-webgpu.wasm`) junto con los pesos en formato MLC.

La relevancia de esta ficha es doble: por un lado documenta una ruta de despliegue de Gemma 4 en navegador con WebGPU; por otro, advierte de que la información disponible es escasa (cero descargas, cero likes, sin benchmarks ni idiomas declarados), por lo que muchos parámetros deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint base `google/gemma-4-E2B-it`; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible (la nomenclatura "E2B" sugiere una variante de eficiencia, pero no se confirma el recuento exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (`sliding_window_size: -1`, `prefill_chunk_size: 512`, `max_batch_size: 1`) |
| Tipos de cuantizacion | `q4f16_1` (pesos de 4 bits con activaciones en float16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC-LLM (librería WebGPU `.wasm` + pesos compilados para `@mlc-ai/web-llm`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del checkpoint `google/gemma-4-E2B-it`, del que esta compilación hereda pesos y comportamiento. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se ha incluido en esta búsqueda.

La innovación técnica de esta ficha no está en el entrenamiento sino en el empaquetado: se ha compilado con una cadena de herramientas fijada (Apache TVM `e345029cedf0be76a087fcad9c89a97bed4f7204`, MLC LLM `44fd06d04f22c87820e205b0f2b2e5e6a1f6ca85`, Emscripten `4.0.23`) para generar un binario WebAssembly que aprovecha la extensión de shader `shader-f16` de WebGPU. La configuración fija `max_batch_size: 1` y `prefill_chunk_size: 512`, lo que indica un diseño para inferencia interactiva de un solo usuario en el navegador, no para servir cargas concurrentes.

## Capacidades

- Generación de texto conversacional en modo instrucción, usando la plantilla `gemma4_instruction`.
- Razonamiento y respuesta multi-turno dentro de una ventana de 8.192 tokens.
- Ejecución íntegra en el cliente mediante WebGPU, sin llamadas a un servidor de inferencia.
- Integración con `@mlc-ai/web-llm` 0.2.89 para carga y gestión del modelo en aplicaciones web.
- Capacidades de código, matemáticas o tool calling: no disponibles en la información proporcionada (dependen del modelo base, no documentado aquí).
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente integrado en un editor web: el modelo se carga en el navegador del usuario y ofrece sugerencias de escritura o corrección dentro del editor Hipparchia Coach, sin enviar el texto a un servidor y con 8.192 tokens de contexto para mantener el hilo de la sesión de edición.
- Prototipado de aplicaciones LLM sin backend: desarrolladores que quieran validar una idea de producto con Gemma 4 pueden desplegar esta compilación con `web-llm` y evitar costes de GPU en la nube durante la fase de prueba.
- Demos públicas y documentación interactiva: al ejecutarse en WebGPU, permite publicar una demo funcional en una página estática (GitHub Pages, por ejemplo) sin infraestructura de inferencia.
- Procesamiento de texto sensible en el cliente: casos en los que el usuario no quiere que sus datos salgan del dispositivo, como borradores personales o notas internas, se benefician de la inferencia local en el navegador.
- Educación y experimentación: útil para enseñar cómo funciona un pipeline de cuantización y compilación MLC-LLM, ya que el repositorio documenta versiones exactas de las herramientas empleadas.
- Filtrado o resumen ligero en aplicaciones web: con 8.192 tokens de contexto se pueden resumir documentos cortos o extraer información de conversaciones dentro de una SPA, siempre que el hardware del cliente soporte WebGPU con `shader-f16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 2,8 GB en cuantización `q4f16_1`; el consumo en el navegador dependerá de la implementación WebGPU y del tamaño de los buffers, pero se sitúa en el orden de varios GB de memoria de GPU.
- GPU recomendadas: cualquier GPU con soporte de WebGPU y de la extensión `shader-f16`; se recomiendan GPU de escritorio de gama media-alta (por ejemplo, tarjetas con soporte WebGPU estable en Chrome/Edge) y se desaconsejan integradas antiguas sin `shader-f16`.
- Cabe en GPU de consumo: sí, en principio, siempre que el navegador exponga WebGPU con `shader-f16`; no se especifican modelos concretos en la información proporcionada.
- Opciones de despliegue: `@mlc-ai/web-llm` 0.2.89 con `@mlc-ai/web-runtime` 0.28.0-dev2 y WebGPU; no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es específico de MLC-LLM/WebGPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| `FelixMartinez/gemma-4-E2B-it-q4f16_1-8k-MLC` | no disponible | 8.192 | Apache-2.0 | Navegador (WebGPU, MLC-LLM) |
| `google/gemma-4-E2B-it` | no disponible | no disponible | Apache-2.0 (según esta ficha) | Servidor/GPU (formato original) |
| Otras compilaciones MLC de Gemma 4 | no disponible | variable | Apache-2.0 | Navegador (WebGPU, MLC-LLM) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a licencia, contexto y vía de despliegue.

## Limitaciones y advertencias

- El repositorio no tiene descargas ni likes y fue creado y actualizado en diciembre de 2026, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- La cuantización `q4f16_1` introduce pérdida de precisión frente al checkpoint original; no se han publicado evaluaciones de esa degradación.
- `max_batch_size: 1` limita el uso a un único usuario por instancia de navegador; no es adecuado para servir múltiples peticiones concurrentes.
- La dependencia de WebGPU y `shader-f16` excluye navegadores y dispositivos sin soporte, lo que reduce la base de usuarios potenciales.
- No se declaran idiomas soportados ni sesgos conocidos; deben consultarse en la model card del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta compilación.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base `google/gemma-4-E2B-it` antes de redistribuir.
- El binario está compilado con versiones fijadas de TVM, MLC LLM y Emscripten; actualizar el runtime puede romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FelixMartinez/gemma-4-E2B-it-q4f16_1-8k-MLC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Runtime web-llm: https://github.com/mlc-ai/web-llm
- MLC LLM: https://github.com/mlc-ai/mlc-llm
- Apache TVM: https://github.com/apache/tvm
- Emscripten: https://emscripten.org
