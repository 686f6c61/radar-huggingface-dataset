# aialchemist-dev/MiniCPM5-2B-ONNX

## Resumen

MiniCPM5-2B-ONNX es una conversión independiente del checkpoint oficial MiniCPM5-2B de OpenBMB, empaquetada en formato ONNX y cuantizada en int4 para su ejecución en navegador mediante WebGPU a través de transformers.js. El modelo base es un transformer denso de 2.000 millones de parámetros desarrollado por OpenBMB, orientado a generación de texto conversacional y razonamiento. Esta versión concreta ha sido producida por el usuario aialchemist-dev, no por el equipo original.

La relevancia de esta ficha radica en que demuestra un flujo de conversión verificable (hash SHA-256 del checkpoint origen, scripts de conversión publicados, evidencia de validación numérica) y en que habilita inferencia local en el navegador sin servidor, un caso de uso poco frecuente en modelos de esta escala. El paquete incluye cuantización simétrica int4 con tamaño de bloque 32, activaciones y caché KV en FP16, y separación de la matriz de embeddings en cuatro tensores para evitar límites de asignación de memoria en WebGPU.

El repositorio ocupa 1,8 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. No se han publicado datos sobre idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia MiniCPM5, base openbmb/MiniCPM5-2B) |
| Parametros totales | 2.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 simetrico con block size 32; activaciones y KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (formato q4f16, siete shards de datos externos) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia MiniCPM5 de OpenBMB. La conversión emplea ONNX Runtime GenAI 0.15.2 e incorpora operaciones fusionadas de QKV, atención con GQA (grouped-query attention), RoPE y normalización, además de selección de logits en la última posición antes de la proyección de salida. La matriz de embeddings (510 MiB) se divide en cuatro tensores de 127,5 MiB para sortear los límites de asignación de buffers en WebGPU. La serialización del historial de herramientas y la compatibilidad con plantillas Jinja han sido corregidas respecto a exportaciones previas.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La conversión parte del checkpoint BF16 oficial con revisión `abe115e887989b14f05e64a3b260648329324c3f` y hash SHA-256 verificado antes de la conversión.

## Capacidades

- Generación de texto conversacional multi-turno.
- Modo de razonamiento (thinking mode), validado en pruebas locales en Chromium.
- Generación de llamadas a herramientas en formato XML (tool calling); el demo no ejecuta las llamadas, solo las genera.
- Inferencia en navegador mediante WebGPU con transformers.js.
- Decodificación con caché KV y streaming de tokens.
- Manejo de prompts largos: se validó un caso de recuperación con 3.888 tokens de prompt.
- Capacidades multilingües: no disponibles en la información proporcionada (se menciona un prompt aritmético en chino, pero sin confirmar cobertura sistemática).

## Casos de uso

- Asistentes conversacionales en navegador sin backend: el modelo se ejecuta íntegramente en el cliente mediante WebGPU, lo que elimina costes de servidor y mantiene los datos del usuario en local. Adecuado para aplicaciones de privacidad estricta.
- Demos interactivas y prototipos de producto: permite publicar una demo funcional en Hugging Face Spaces o en una página estática sin infraestructura de GPU en servidor.
- Herramientas de edición de texto en aplicaciones web: integrable en editores o wikis para tareas de reescritura, resumen o generación de borradores sin llamadas a API externas.
- Agentes ligeros con tool calling: la generación de llamadas XML permite orquestar funciones definidas por el desarrollador en el propio navegador, útil para flujos de automatización de bajo coste.
- Educación y experimentación: el paquete incluye scripts de conversión y evidencia de validación, lo que lo convierte en material de referencia para estudiar cuantización int4 y despliegue ONNX/WebGPU.
- Procesamiento de documentos largos en cliente: con prompts validados de hasta 3.888 tokens, puede emplearse para resumir o extraer información de documentos cargados localmente en el navegador.
- Pruebas de razonamiento con modo thinking: útil para evaluar cadenas de razonamiento en un entorno controlado y reproducible, con latencias de decodificación de 35-42 tokens/s en hardware de escritorio.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí incluye validación numérica de la conversión:

| Comparacion | Coincidencia top-token | Divergencia KL media |
|---|---:|---:|
| ONNX FP16 vs PyTorch FP16 | 41/41 | 0,00000815 |
| ONNX int4 vs PyTorch BF16 oficial | 36/41 | 0,125916 |
| int4 empaquetado vs export int4 original | 41/41 (logits identicos bit a bit) | 0 |
| WebGPU en navegador vs ONNX nativo empaquetado | 41/41 | 0,002517 |

Rendimiento de inferencia medido localmente (mediana en caliente): 35-42 tokens/s de decodificación. Con 1.890 tokens de prompt, la latencia hasta el primer token mejoró un 9,5 % frente a un control de pesos idénticos con logits en todas las posiciones y embeddings no divididos. Estas cifras corresponden a un AMD Radeon 8060S en Chromium de escritorio y dependen del dispositivo, navegador, prompt y estado térmico.

## Requisitos de hardware

- Tamaño del repositorio: 1,8 GB; el modelo int4 requiere en torno a 1,5-1,8 GB de memoria para pesos, más activaciones y caché KV en FP16.
- GPU integrada probada: AMD Radeon 8060S (APU de escritorio) con resultados correctos.
- Se validó la inferencia con el dispositivo GPU limitado a 128 MiB de binding de almacenamiento y 256 MiB de buffer, lo que indica que el modelo puede funcionar en entornos con restricciones de memoria moderadas.
- GPU dedicadas: no se han publicado pruebas con A100, H100 o RTX 4090; el objetivo del paquete es WebGPU en navegador, no servidores.
- Cabe en GPU de consumo con soporte WebGPU; no se especifican modelos concretos más allá del Radeon 8060S.
- Despliegue: transformers.js con WebGPU en navegador; también ONNX Runtime GenAI nativo (versión 0.15.2) para ejecución fuera del navegador.
- Latencia y throughput: 35-42 tokens/s de decodificación en el hardware de prueba; el rendimiento en móviles no está validado (la propia model card advierte que no se emula la presión de memoria ni las térmicas de un teléfono).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| aialchemist-dev/MiniCPM5-2B-ONNX | ~2B | no disponible | ONNX int4 | Apache 2.0 | Navegador/WebGPU |
| openbmb/MiniCPM5-2B | ~2B | no disponible | BF16 (safetensors) | Apache 2.0 | Servidor/GPU nativa |
| Otros modelos ONNX WebGPU de ~2B | no disponible | no disponible | ONNX | variable | Navegador |

La comparación principal es con el checkpoint original de OpenBMB: misma arquitectura y licencia, pero este paquete añade cuantización int4 y empaquetado para navegador, con una pérdida de calidad medible (36/41 de coincidencia top-token frente a BF16). No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización int4 introduce pérdida de calidad medible: la coincidencia top-token frente al BF16 oficial cae a 36/41 y la divergencia KL media es de 0,125916.
- El modelo base comete errores: la propia model card documenta una respuesta aritmética incorrecta en chino tanto en BF16 como en la conversión.
- Las pruebas de validación son acotadas (seis prompts, 41 posiciones de predicción) y no constituyen una evaluación amplia de calidad.
- El demo no ejecuta las llamadas a herramientas; solo genera XML. No es un agente autónomo.
- No se han validado las térmicas ni la presión de memoria en dispositivos móviles.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Longitud de contexto no documentada; el prompt más largo validado fue de 3.888 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el comportamiento en producción.
- Repositorio sin descargas ni likes en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aialchemist-dev/MiniCPM5-2B-ONNX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revisión del checkpoint origen: https://huggingface.co/openbmb/MiniCPM5-2B/tree/abe115e887989b14f05e64a3b260648329324c3f
- Demo en navegador (WebGPU): https://huggingface.co/spaces/Mike0021/MiniCPM5-2B-WebGPU
- Scripts de conversión y validación: https://huggingface.co/spaces/Mike0021/MiniCPM5-2B-WebGPU/tree/main/validation
- Manifiesto del paquete: https://huggingface.co/aialchemist-dev/MiniCPM5-2B-ONNX/blob/main/manifest.json
