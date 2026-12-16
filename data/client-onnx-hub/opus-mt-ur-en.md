# client-onnx-hub/opus-mt-ur-en

## Resumen

`client-onnx-hub/opus-mt-ur-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-ur-en`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`). El modelo original es un MarianMT entrenado para traducir de urdu (ur) a inglés (en), y esta versión redistribuye únicamente los artefactos de ejecución ONNX y el tokenizador, sin los pesos PyTorch originales.

El interés de este repositorio radica en que permite ejecutar traducción urdu-inglés en el navegador o en entornos cliente con WebAssembly o WebGPU, sin necesidad de un servidor de inferencia. Incluye dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño del repositorio es de 0,4 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (`q8`) y FP16 (`fp16`) |
| Idiomas soportados | urdu (ur) a inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es MarianMT, una arquitectura transformer encoder-decoder desarrollada en el marco del proyecto OPUS de Helsinki-NLP. Está especializado en traducción automática neuronal y se distribuye como un modelo de traducción unidireccional urdu-inglés. Esta versión concreta no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; esos detalles corresponden al repositorio upstream `Helsinki-NLP/opus-mt-ur-en`.

La modificación introducida por `client-onnx-hub` consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decodificador cuando procede, y la cuantización para inferencia en cliente. No se han publicado innovaciones técnicas adicionales en la model card.

## Capacidades

- Traducción automática de texto de urdu a inglés.
- Ejecución en navegador mediante Transformers.js con backend WASM (variante `q8`) o WebGPU (variante `fp16`).
- Inferencia en cliente sin servidor, adecuada para aplicaciones web y entornos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- El soporte multilingüe se limita al par urdu-inglés.

## Casos de uso

- Traducción en navegador para aplicaciones web: el modelo puede integrarse con Transformers.js para traducir texto urdu a inglés directamente en el cliente, sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Procesamiento de contenido multilingüe en el edge: útil en dispositivos con recursos limitados donde no es viable desplegar un servidor de inferencia, gracias a la variante `q8` para CPU/WASM.
- Traducción de formularios y documentos en línea: permite ofrecer traducción instantánea de campos de texto en aplicaciones de atención al ciudadano o servicios públicos con población urduparlante.
- Moderación y análisis de contenido: traducción previa de comentarios o mensajes en urdu a inglés para su posterior clasificación con modelos de análisis de texto.
- Herramientas educativas: asistencia a estudiantes o investigadores que necesitan consultar material en urdu y obtener una versión en inglés dentro de una interfaz web.
- Pipelines de preprocesamiento en cliente: integración en flujos de datos que requieren normalizar texto urdu a inglés antes de otras tareas de NLP, ejecutándose íntegramente en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,4 GB, por lo que la variante `q8` debería requerir del orden de cientos de MB de memoria en CPU/WASM y la `fp16` un uso algo mayor en WebGPU.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU en navegadores compatibles.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con backend WASM o WebGPU; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-ur-en | MarianMT | ur → en | Apache 2.0 | ONNX (q8, fp16) | Hugging Face |
| Helsinki-NLP/opus-mt-ur-en | MarianMT | ur → en | Apache 2.0 | PyTorch | Hugging Face |
| Helsinki-NLP/opus-mt-en-ur | MarianMT | en → ur | Apache 2.0 | PyTorch | Hugging Face |

La diferencia principal frente al modelo upstream es el formato (ONNX frente a PyTorch) y la orientación a inferencia en cliente. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo cubre la dirección urdu a inglés; no traduce en sentido inverso.
- No se documentan sesgos específicos, pero al ser un modelo de traducción neuronal puede heredar sesgos del corpus OPUS.
- Riesgo de alucinación en traducciones de textos ambiguos o fuera de dominio; no se han publicado evaluaciones al respecto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del repositorio upstream para la atribución completa.
- No se especifica la longitud máxima de contexto, lo que limita la traducción de documentos largos sin segmentación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-ur-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ur-en
- Transformers.js: https://github.com/huggingface/transformers.js
