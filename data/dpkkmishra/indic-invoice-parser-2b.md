# dpkkmishra/indic-invoice-parser-2b

## Resumen

Indic Invoice Parser 2B es un modelo vision-lenguaje compacto derivado de Qwen/Qwen3.5-2B, desarrollado por el usuario dpkkmishra, especializado en extraer los campos visibles de facturas y albaranes (invoices y delivery challans) y devolverlos como un registro JSON en borrador. Está pensado para ejecutarse localmente en CPU mediante llama.cpp, sin necesidad de GPU ni de endpoint remoto, e incluye soporte para inglés, hindi y bengalí, además de documentos con escritura mixta o manuscrita.

El modelo se distribuye en dos ficheros GGUF: el lector cuantizado en Q4_K_M (`model.gguf`) y el proyector de visión en F16 (`mmproj.gguf`), que suman aproximadamente 1,95 GB. Los pesos completos del checkpoint base tienen 1.881.825.088 parámetros (unos 1,88 B). La ventana de contexto configurada en el ejemplo de despliegue es de 8192 tokens.

Su relevancia actual radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) para digitalización de documentos administrativos indios en entornos con recursos limitados, aunque el propio autor advierte que la precisión varía ampliamente y que los resultados deben revisarse siempre contra el documento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje derivada de Qwen3.5-2B (transformer multimodal con proyector de visión) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuración de ejemplo en llama-server) |
| Tipos de cuantizacion | Q4_K_M para el lector de lenguaje; F16 para el proyector de visión |
| Idiomas soportados | en, hi, bn (inglés, hindi, bengalí); también escritura mixta |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: `model.gguf` y `mmproj.gguf`) |

## Arquitectura y entrenamiento

El modelo es un derivado modificado de Qwen3.5-2B. Según la model card, el proyecto entrenó adaptadores de extracción de documentos y transcripción, fusionó los parámetros seleccionados de la "Phase 14" en el checkpoint sobre CPU, convirtió el resultado a GGUF y cuantizó los pesos de lenguaje. El proyector de visión pertenece al mismo checkpoint. Se trata, por tanto, de un modelo multimodal (visión + lenguaje) con arquitectura transformer y un proyector de visión acoplado, distribuido en formato GGUF para inferencia con llama.cpp.

Las fuentes de entrenamiento incluyen facturas y albaranes generados sintéticamente, el dataset Indian GST Invoices de Divya52, recortes de palabras manuscritas e impresas de IIIT Hyderabad y Mozhi, dígitos devanagari de Shailesh Acharya y Prashnna Gyawali, y Sapta Lipi HCR de Venkata Siva Narasimha G y Nagendra Panini Challa. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de campos de facturas y albaranes a JSON: número de factura o albarán, fecha, partes implicadas, líneas de artículos con columnas impresas y total a pagar.
- Comprensión de documentos en inglés, hindi y bengalí, incluyendo escritura mixta y documentos manuscritos.
- Procesamiento de imágenes de facturas, recibos térmicos, albaranes de transporte y libros de facturas con trazos de pluma simulados.
- Modo de razonamiento desactivable mediante `enable_thinking: False` en el chat template (etiquetas think).
- Instrucciones específicas por prompt: el autor documenta un prompt dedicado solo a cantidades que recuperó las seis cantidades de un albarán sin precios, y un modo "Retail bill" con imágenes redimensionadas a 672 píxeles de lado máximo.
- Capacidad conversacional (tag `conversational`) y compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso para agentes.

## Casos de uso

- Digitalización de facturas GST indias en entornos sin GPU: el modelo se ejecuta en CPU con llama-server y Q4_K_M, permitiendo procesar facturas en inglés, hindi y bengalí en equipos de oficina convencionales.
- Extracción de líneas de artículos de albaranes de entrega: el prompt dedicado a cantidades recuperó las seis cantidades de un albarán sin precios, útil para verificar recepciones de mercancía.
- Borrador de registros contables para revisión humana: el modelo genera JSON en bruto que un revisor contrasta con la imagen original antes de introducirlo en un sistema de gestión, gracias a que el autor recomienda revisar siempre la fuente.
- Procesamiento de recibos térmicos y libros de facturas: el modo "Retail bill" con imágenes a 672 píxeles recuperó las 16 líneas de importe y los tres totales en ejemplos en inglés e hindi.
- Prototipado de pipelines de document understanding en local: al distribuirse en GGUF con llama.cpp y no requerir endpoint remoto, sirve para experimentar con extracción de documentos en dispositivos aislados.
- Investigación sobre OCR y extracción estructurada en lenguas índicas: el modelo y sus fuentes de entrenamiento (IIIT Hyderabad, Sapta Lipi HCR, dígitos devanagari) ofrecen una base para estudiar el rendimiento en escritura devanagari y bengalí.
- Filtrado previo en flujos de contabilidad: como primer paso para detectar campos clave (número de factura, fecha, total) antes de un proceso de validación más estricto, siempre con revisión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta comprobaciones de desarrollo en un worker CPU en caliente, una ejecución por entrada, que no estiman la precisión en producción:

| Prueba | Resultado |
|---|---|
| Factura GST ficticia de 8 filas | 8/8 líneas recuperadas y total a pagar correcto; algunos campos de cabecera omitidos |
| Foto densa de factura de comestibles india | 45,88 s de extracción completa; 29/33 filas por recuento; solo 2 filas coincidieron en descripción, cantidad e importe neto; total incorrecto |
| 12 fotos reales de comestibles indias | 0/4 totales impresos correctos; 1/4 totales manuscritos correctos; 4 páginas sin total visible recibieron un importe no soportado |
| 4 albaranes de transporte bengalíes (Bangladés) | Ninguna página coincidió en todos los campos verificados |
| 8 imágenes de dashboard ficticias | Mediana de 9,63 s en CPU en caliente; 4 en menos de 10 s; 7 totales a pagar correctos pese a errores en nombres en hindi y un importe bilingüe |
| Modo "Retail bill" (672 px) | 16/16 importes de línea y 3/3 totales en ejemplos en inglés e hindi y recibo térmico; nombre manuscrito en hindi incorrecto |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el ejemplo oficial usa `--device none -ngl 0 --no-mmproj-offload --no-op-offload`, es decir, ejecución íntegra en CPU.
- Tamaño en disco: aproximadamente 1,95 GB para los dos ficheros GGUF (Q4_K_M + proyector F16).
- GPU recomendadas: no se documentan; el modelo está diseñado para CPU. Cabe en cualquier GPU consumer con suficiente VRAM para 2 GB de pesos si se opta por offload, aunque no es el modo probado.
- Configuración de referencia: llama.cpp build 1.2.0, 6 hilos de CPU (`-t 6 -tb 6`), BLAS en CPU activado, un solo worker en loopback (`-np 1`), contexto de 8192.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte multimodal de Qwen3.5; descarga mediante `hf download`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 9,63 s en CPU en caliente para imágenes de dashboard; 45,88 s para una factura densa de comestibles. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El único punto de referencia explícito es el modelo base Qwen/Qwen3.5-2B, del que este es un derivado ajustado para extracción de documentos:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indic Invoice Parser 2B | 1,88 B | 8192 (config. ejemplo) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo puede inventar campos o precios, intercambiar partes, repetir u omitir filas, leer mal la escritura manuscrita y producir JSON inválido.
- En 4 páginas sin total a pagar visible, el modelo generó importes no soportados por el documento.
- En 12 fotos reales de comestibles indias, solo 1 de 4 totales manuscritos y 0 de 4 impresos coincidieron; en 4 albaranes bengalíes ninguna página coincidió en todos los campos.
- Los ejemplos de libros de facturas usan trazos de pluma simulados; no se ha establecido precisión en facturas manuscritas indias reales ni en albaranes de entrega indios.
- Los resultados varían según el prompt, el redimensionado de imagen y los controles de salida de la aplicación de revisión; el ejemplo en bruto puede dar resultados distintos.
- Las etiquetas de referencia son provisionales y algunas páginas se usaron durante el desarrollo, por lo que las cifras no son una estimación de precisión en producción.
- Tratar toda entrada y salida como no confiable; no automatizar pagos, declaraciones fiscales ni asientos contables a partir de la salida.
- El ejemplo de servidor debe mantenerse en loopback y fuera de internet público; el autor recomienda ejecutarlo en un dispositivo de confianza con un solo worker.
- No se documentan sesgos específicos más allá de los errores de extracción descritos.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor sobre la exactitud de los datos extraídos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dpkkmishra/indic-invoice-parser-2b
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Indian GST Invoices (Divya52): https://huggingface.co/datasets/Divya52/indian-gst-invoices
- Dataset IIIT Hyderabad (manuscrito y Mozhi impreso): https://ilocr.iiit.ac.in/dataset/
- Dataset de dígitos devanagari (Shailesh Acharya y Prashnna Gyawali): https://doi.org/10.24432/C5XS53
- Dataset Sapta Lipi HCR (Venkata Siva Narasimha G y Nagendra Panini Challa): https://data.mendeley.com/datasets/r5vjyykm3x/1
