# client-onnx-hub/opus-mt-bn-en

## Resumen

`client-onnx-hub/opus-mt-bn-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-bn-en` (familia OPUS-MT de Helsinki-NLP), empaquetada específicamente para su uso con `@huggingface/transformers` y Transformers.js. El modelo original es un transformer encoder-decoder de arquitectura Marian, entrenado para traducir de bengalí (bn) a inglés (en).

El repositorio no contiene pesos en PyTorch, sino únicamente artefactos de runtime ONNX (variantes `q8` en INT8 para WASM/CPU y `fp16` para WebGPU) junto con el `tokenizer.json`. Está pensado para inferencia en el lado del cliente (navegador, Node.js, entornos edge) sin necesidad de un servidor de inferencia dedicado.

Su relevancia radica en que permite integrar traducción bengalí-inglés directamente en aplicaciones web mediante Transformers.js, con un tamaño de repositorio de 0,4 GB y licencia Apache 2.0, lo que facilita el despliegue en entornos con recursos limitados y sin backend de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`, para WASM/CPU) y FP16 (`fp16`, para WebGPU) |
| Idiomas soportados | bengalí (bn) como origen, inglés (en) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (variantes `q8` y `fp16`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian: un transformer encoder-decoder con mecanismo de atención estándar, diseñado específicamente para traducción automática neuronal. El repositorio exporta los grafos del encoder y del decoder a formato ONNX, con fusión y deduplicación de grafos del decoder cuando aplica, y cuantización para inferencia en cliente.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo original OPUS-MT se entrenó con corpus paralelos de OPUS, pero este dato no figura explícitamente en la ficha del repositorio exportado.

## Capacidades

- Traducción automática de texto de bengalí a inglés.
- Inferencia en navegador y entornos JavaScript/TypeScript mediante Transformers.js.
- Ejecución en CPU/WASM con la variante `q8` (INT8) y aceleración en WebGPU con la variante `fp16`.
- Procesamiento por lotes de segmentos de texto (pipeline `translation`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par bn-en.

## Casos de uso

- Traducción en el navegador de contenido bengalí a inglés sin enviar datos a un servidor: el modelo se carga vía Transformers.js y procesa el texto localmente con la variante `q8` en WASM o `fp16` en WebGPU, lo que preserva la privacidad del usuario.
- Localización de interfaces web para usuarios bengalíes: integración en una aplicación frontend que traduzca dinámicamente textos de formularios, mensajes de error o contenido generado por usuarios de bengalí a inglés.
- Procesamiento de documentos en un pipeline edge: traducción de correos, tickets o notas escritas en bengalí antes de pasarlas a un sistema de búsqueda o análisis en inglés, ejecutándose en un entorno Node.js sin GPU dedicada.
- Moderación de contenido multilingüe: traducción previa de comentarios en bengalí a inglés para aplicar clasificadores de toxicidad entrenados en inglés.
- Extensiones de navegador para lectura: traducción bajo demanda de páginas o selecciones de texto en bengalí directamente en el cliente.
- Prototipado rápido de aplicaciones de traducción: el repositorio incluye el tokenizer y los grafos ONNX listos para usar con el pipeline `translation` de Transformers.js, lo que reduce la fricción de integración en demos y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo Marian de tamaño moderado (repositorio de 0,4 GB con ambas variantes), la inferencia en `q8` requiere del orden de cientos de MB de memoria; en `fp16`, aproximadamente el doble. No se dispone de cifras exactas de parámetros.
- GPU recomendadas: no requiere GPU dedicada; la variante `q8` está pensada para CPU/WASM y la `fp16` para WebGPU en navegadores compatibles.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte WebGPU o en CPU convencional.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), ONNX Runtime (Web y Node.js). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX y la arquitectura Marian no es un LLM generativo estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-bn-en | Marian (ONNX) | bn → en | Apache 2.0 | ONNX (`q8`, `fp16`) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-bn-en | Marian (PyTorch) | bn → en | Apache 2.0 | PyTorch/safetensors | Hugging Face, transformers |
| Otros modelos OPUS-MT bn-* | Marian | bn → otros destinos | Apache 2.0 | PyTorch/ONNX | Hugging Face |

La diferencia principal frente al modelo upstream es el formato: este repositorio ofrece artefactos ONNX cuantizados listos para inferencia en cliente, mientras que el original está orientado a servidores con PyTorch.

## Limitaciones y advertencias

- El modelo solo traduce de bengalí a inglés; no soporta el sentido inverso ni otros pares de idiomas.
- Al ser una exportación cuantizada, puede haber una ligera pérdida de calidad respecto a los pesos originales en PyTorch, especialmente en `q8`.
- No se documentan sesgos específicos, pero como todo modelo de traducción entrenado con corpus paralelos, puede reflejar sesgos presentes en los datos de OPUS.
- Riesgo de alucinación o traducciones incorrectas en textos ambiguos, dominios muy técnicos o jerga no representada en el corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream.
- No se proporcionan datos sobre longitud máxima de contexto; textos largos deberán segmentarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa del artefacto exportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-bn-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-bn-en
- Transformers.js: https://github.com/huggingface/transformers.js
