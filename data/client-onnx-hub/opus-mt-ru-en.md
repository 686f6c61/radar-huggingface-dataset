# client-onnx-hub/opus-mt-ru-en

## Resumen

`client-onnx-hub/opus-mt-ru-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-ru-en`, desarrollado originalmente por el grupo de investigación de Helsinki-NLP dentro del proyecto OPUS. El modelo traduce de ruso a inglés y está empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin depender de Python.

La arquitectura subyacente es Marian, un transformer encoder-decoder estándar para traducción automática neuronal. El repositorio incluye variantes cuantizadas en `q8` (INT8 para WASM/CPU) y `fp16` (para WebGPU), lo que reduce el tamaño del modelo a unos 0,4 GB en disco y facilita su despliegue en dispositivos con recursos limitados.

Su relevancia radica en que ofrece una alternativa ligera y de código abierto (licencia CC-BY-4.0) para traducción ruso-inglés en el cliente, sin necesidad de infraestructura de servidor ni de enviar texto a servicios externos, lo que resulta útil en aplicaciones web con requisitos de privacidad o en entornos sin conectividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8 (INT8), fp16 |
| Idiomas soportados | ruso (origen) e inglés (destino) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base, `Helsinki-NLP/opus-mt-ru-en`, es un modelo Marian de traducción automática neuronal. Marian emplea una arquitectura transformer encoder-decoder con atención estándar, diseñada específicamente para tareas de traducción y entrenada sobre corpus paralelos del proyecto OPUS. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución de este repositorio concreto es la exportación a ONNX y la cuantización del modelo original: se han fusionado y deduplicado los grafos del decoder (cuando ha sido aplicable) y se han generado variantes en `q8` y `fp16` para inferencia en el cliente. El objetivo es ofrecer un artefacto listo para ejecutar con Transformers.js tanto en CPU (WASM) como en GPU (WebGPU), sin requerir el stack de PyTorch.

## Capacidades

- Traducción de texto de ruso a inglés.
- Generación de texto condicionada a la secuencia de entrada (text2text-generation).
- Ejecución en navegador mediante Transformers.js (WASM y WebGPU).
- Inferencia cuantizada en INT8 (q8) para CPU y en fp16 para WebGPU.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada al par ruso-inglés.

## Casos de uso

- Traducción en el navegador de contenido ruso: integración en una aplicación web que traduzca comentarios, formularios o artículos de usuario sin enviar datos a un servidor, aprovechando la variante `q8` para CPU o `fp16` para WebGPU.
- Procesamiento de documentos en el cliente: traducción de textos rusos dentro de una herramienta de edición o visor de documentos que funcione offline, gracias a que el modelo ocupa unos 0,4 GB y no requiere backend.
- Atención al cliente multilingüe en aplicaciones web: traducción en tiempo real de mensajes de usuarios rusohablantes en un chat o formulario de soporte, manteniendo la privacidad al no salir el texto del dispositivo.
- Enriquecimiento de datos en pipelines locales: traducción por lotes de corpus rusos en scripts de Node.js para tareas de investigación o análisis, usando Transformers.js sin dependencias de Python.
- Prototipado rápido de funcionalidades de traducción: validación de ideas de producto en entornos frontend antes de invertir en infraestructura de servidor o modelos de mayor tamaño.
- Aplicaciones educativas o de accesibilidad: traducción de materiales rusos en herramientas didácticas que se ejecutan íntegramente en el dispositivo del usuario, sin coste de API ni conexión permanente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante `q8` debería caber en unos pocos cientos de MB de memoria y la `fp16` en torno a 0,4-0,8 GB.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, por lo que funciona en GPUs integradas o dedicadas compatibles con WebGPU en el navegador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU; la variante `q8` está orientada a CPU/WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), en navegador o Node.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-ru-en | no disponible | no disponible | ru→en | cc-by-4.0 | ONNX (q8, fp16) |
| Helsinki-NLP/opus-mt-ru-en | no disponible | no disponible | ru→en | cc-by-4.0 | PyTorch (safetensors/bin) |
| Otros modelos Marian ru→en de OPUS | no disponible | no disponible | ru→en | variable | variable |

La comparativa más directa es con el modelo original `Helsinki-NLP/opus-mt-ru-en`, del que este repositorio es una exportación ONNX cuantizada. La diferencia principal es el formato y la orientación a inferencia en el cliente (Transformers.js), no la arquitectura ni el rendimiento esperado. No se dispone de datos de benchmarks para comparar numéricamente con alternativas.

## Limitaciones y advertencias

- Solo traduce de ruso a inglés; no soporta el par inverso ni otros idiomas.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en dominios especializados.
- Riesgo de alucinación en traducciones de textos ambiguos o muy técnicos, como en cualquier modelo Marian de tamaño moderado.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución al modelo original y al repositorio de exportación.
- El repositorio no incluye los pesos PyTorch originales; solo los artefactos ONNX y el tokenizer.
- No se especifican límites de longitud de contexto; conviene validar el comportamiento con entradas largas antes de usarlo en producción.
- El modelo está orientado a inferencia en el cliente; para cargas de alto volumen puede ser más adecuado un despliegue en servidor con el modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-ru-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en
- Transformers.js: https://github.com/huggingface/transformers.js
