# client-onnx-hub/opus-mt-it-en

## Resumen

`client-onnx-hub/opus-mt-it-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-it-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de italiano a inglés y está empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en navegador o en entornos Node.js sin backend de Python.

La arquitectura subyacente es Marian NMT, un transformer encoder-decoder entrenado para traducción neuronal. El repositorio incluye únicamente los artefactos de runtime ONNX y el tokenizador, con dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de aproximadamente 0,5 GB.

Su relevancia radica en que facilita la traducción italiano-inglés en el cliente, con despliegue trivial en aplicaciones web y sin dependencias de servidor, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | italiano (origen), ingles (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base es Marian NMT, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal. El modelo original `Helsinki-NLP/opus-mt-it-en` fue entrenado por la Universidad de Helsinki sobre corpus del proyecto OPUS, un agregado de datos paralelos multilingües de dominio público y fuentes abiertas.

Esta versión concreta no ha sido reentrenada: es una exportación a ONNX del modelo original, con los grafos del decoder fusionados y deduplicados cuando ha sido aplicable, y posteriormente cuantizada para inferencia en cliente. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Traducción de texto de italiano a inglés, tarea principal del modelo.
- Inferencia en navegador y en Node.js mediante Transformers.js.
- Ejecución en CPU vía WASM con la variante cuantizada `q8` (INT8).
- Ejecución acelerada en WebGPU con la variante `fp16`.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al par italiano-inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Traducción en el navegador de contenido italiano a inglés: el modelo puede cargarse con Transformers.js y ejecutarse íntegramente en el cliente, sin enviar el texto a un servidor, lo que resulta adecuado para aplicaciones de privacidad sensible.
- Extensión de navegador para traducción de páginas o selecciones de texto en italiano: la variante `q8` funciona sobre WASM en CPU y no requiere permisos de GPU.
- Traducción de formularios y mensajes de usuario en aplicaciones web con backend mínimo: al ejecutarse en cliente se reduce la carga del servidor y la latencia de red.
- Procesamiento por lotes de documentos italianos en pipelines Node.js: Transformers.js permite integrar el modelo en scripts de servidor sin dependencias de Python.
- Traducción de reseñas, comentarios o soporte técnico en italiano hacia inglés para su posterior análisis: el modelo ofrece una alternativa ligera frente a APIs de traducción de pago.
- Prototipado rápido de funcionalidades de traducción en entornos sin GPU: la variante `q8` es suficiente para pruebas y demos en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,5 GB en disco, por lo que la huella en memoria es del orden de cientos de MB según la variante (`q8` menor que `fp16`).
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, lo que incluye GPUs integradas y dedicadas compatibles con WebGPU en el navegador.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte WebGPU para `fp16`; la variante `q8` está pensada para CPU vía WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), en navegador o Node.js. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-it-en | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-it-en | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-en-it | no disponible | no disponible | apache-2.0 | PyTorch (dirección inversa) |

La comparativa se limita al modelo upstream y a su dirección inversa, ya que no se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de traducción entrenado con corpus OPUS, puede heredar sesgos presentes en los datos paralelos originales.
- Riesgo de alucinación: en traducción automática el riesgo se manifiesta como omisiones, adiciones o traducciones incorrectas, especialmente en frases ambiguas o dominios especializados.
- Limitaciones de contexto o idioma: el modelo solo cubre italiano a inglés; no se especifica la longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución del modelo upstream.
- Caveats para producción: al ser una exportación cuantizada, la variante `q8` puede degradar ligeramente la calidad frente al modelo original en PyTorch; conviene validar la calidad en el dominio de uso antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-it-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-it-en
- Librería Transformers.js: https://github.com/huggingface/transformers.js
