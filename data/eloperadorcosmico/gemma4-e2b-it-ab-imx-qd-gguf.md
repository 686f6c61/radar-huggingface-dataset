# eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-QD.gguf

## Resumen

Gemma4-E2B-IT-AB-IMX-QD es una cuantización GGUF personalizada del modelo instruct `google/gemma-4-E2B-it` de Google, publicada por eloperadorcosmico. Se trata de una variante "abliterated" en la que, según el autor, se han neutralizado las direcciones de rechazo mediante proyección de activaciones, con calibración basada en una matriz de importancia bilingüe (español/inglés) y una cuantización dinámica híbrida orientada a la aceleración por CUDA en `llama.cpp`.

El paquete es multimodal: incluye un proyector visual (`mmproj-Gemma4-e2b-IT-AB-IMX-QD.gguf`) que habilita entrada de imágenes y OCR sobre el pipeline `image-text-to-text`. El repositorio ofrece dos variantes de pesos —QD (2,64 GB) y QE (2,40 GB, con cuantización extrema mixta de 2 y 4 bits y destilación padre-hijo según la model card)— pensadas para ejecutarse íntegramente en GPU (`-ngl 99`) con Flash Attention (`-fa`) en tarjetas NVIDIA desde Pascal hasta Blackwell.

Su relevancia ahora radica en que permite desplegar un modelo instruct multimodal de aproximadamente 4.628.575.779 parámetros de pesos en GPUs de consumo con 4-6 GB de VRAM, manteniendo las capas de atención en Q8_0 para limitar la deriva semántica. Es una distribución comunitaria derivada, no un modelo oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base: `google/gemma-4-E2B-it`); arquitectura interna detallada no disponible |
| Parametros totales | 4.628.575.779 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada por el autor; los ejemplos de uso emplean `-c 8192` |
| Tipos de cuantizacion | GGUF con cuantización dinámica híbrida: atención en `Q8_0`, FFN y embeddings en K-quants/Q4 (QD) o mixta `Q2_P4`/`Q2_K` con anclas `Q4_K` (QE); calibración `imatrix` bilingüe |
| Idiomas soportados | Español e inglés (según la model card y los tags del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes QD y QE) + proyector `mmproj` GGUF + fichero `imatrix` |
| Tamano de los ficheros | QD: 2,64 GB; QE: 2,40 GB; mmproj: 557 MB; imatrix: 5,64 MB; repo total: 5,6 GB |
| Pipeline | `image-text-to-text` |
| Libreria / runtime | `gguf` / `llama.cpp` (CUDA, Flash Attention, plantilla Jinja) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de `google/gemma-4-E2B-it` (número de capas, dimensión oculta, mecanismo de atención o datos de entrenamiento). Lo que sí documenta el autor es el proceso de derivación: el modelo no se entrena desde cero, sino que se parte del modelo instruct de Google y se le aplican tres procesos sucesivos.

Primero, una ablación (abliteration) mediante proyección ortogonal de activaciones para atenuar las direcciones de rechazo. Segundo, una calibración de cuantización con una matriz de importancia bilingüe español/inglés generada por el autor (`imatrix-e2b.gguf`), con la que se protegen los pesos más sensibles durante la compresión. Tercero, una cuantización dinámica híbrida: las proyecciones de atención (`attn_q`, `attn_k`, `attn_v`, `attn_output`) se conservan en `Q8_0` y las capas feed-forward y embeddings se comprimen de forma dinámica. En la variante QE se añade, según la model card, una destilación padre-hijo de logits y estados ocultos desde el modelo no cuantizado para recuperar coherencia tras una compresión agresiva.

No consta información sobre RLHF, DPO ni sobre la composición del dataset de entrenamiento original.

## Capacidades

- Generación de texto y seguimiento de instrucciones conversacionales, heredados del formato instruct de Gemma 4 E2B.
- Comprensión de imágenes y generación de texto a partir de ellas mediante el proyector visual incluido (pipeline `image-text-to-text`).
- OCR y lectura de texto, diagramas y elementos técnicos en imágenes, según los ejemplos de la model card.
- Razonamiento y redacción en español e inglés, con calibración específica para ambos idiomas.
- Plantilla de chat compatible con `--jinja` en `llama.cpp`, lo que facilitaría el encaje en pipelines conversacionales con formato estándar.
- Comportamiento "abliterated": menor tasa de rechazos en consultas legítimas, según afirma el autor.
- Soporte de tool calling y function calling: no disponible (no se documenta en la información proporcionada).
- Modo de razonamiento explícito (etiquetas think): no disponible (no se menciona).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en español: el modelo mantiene el formato de chat instruct y la plantilla Jinja, por lo que puede integrarse en aplicaciones de escritorio con `llama.cpp` y una ventana de contexto de 8192 tokens en los despliegues recomendados.
- OCR y extracción de datos de documentos: la combinación de modelo + proyector visual permite transcribir texto de facturas, etiquetas o capturas y devolver el contenido en texto plano o estructurado, útil para digitalizar documentos en entornos sin conexión.
- Descripción de imágenes técnicas: el ejemplo de la model card orienta su uso a describir diagramas y esquemas en inglés o español, aplicable a documentación de ingeniería o manuales escaneados.
- Prototipado en GPUs de consumo: con 2,4-2,64 GB de pesos más 557 MB de proyector, cabe en tarjetas de 4-6 GB (GTX 1650 4 GB, RTX 3050 6 GB, RTX 4060 8 GB) y permite experimentar con multimodalidad sin servidores.
- Evaluación de cuantizaciones extremas: la inclusión de la matriz de importancia y de dos variantes (QD y QE) convierte el repositorio en un caso de estudio reproducible para comparar la degradación de un modelo bajo compresión de 2-4 bits.
- Generación de texto asistida en aplicaciones de borde: las arquitecturas CUDA soportadas (Pascal a Blackwell) permiten desplegar el modelo en estaciones de trabajo con GPU antigua y sin acceso a API externas.
- Redacción y resumen bilingüe es/en: la calibración `imatrix` específica para ambos idiomas apunta a un uso de asistencia de escritura en español donde el ajuste de otros modelos GGUF genéricos puede ser más débil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3,5 GB en modo texto con la variante QE (2,40 GB de pesos más caché KV y buffers de contexto) y 3-4 GB con QD (2,64 GB); en modo multimodal hay que sumar 557 MB del proyector, lo que eleva la cifra a unos 3,5-4,5 GB según la variante y la longitud de contexto.
- GPUs compatibles según el autor: Pascal, Turing, Ampere, Ada Lovelace y Blackwell. Además de las mencionadas explícitamente, son compatibles otras tarjetas NVIDIA con soporte CUDA evaluado por `llama.cpp`.
- GPUs recomendadas en ámbito profesional: A100, H100 o L40S, aunque el modelo no las exige; su tamaño hace que estas GPUs queden sobredimensionadas salvo en despliegues masivos.
- Cabe en GPU de consumo: sí. Las cifras citadas en la model card son de 4-6 GB de VRAM para la variante QD junto con el proyector visual, lo que engloba RTX 3050 6 GB, RTX 4050, RTX 4060 8 GB y superiores.
- Opciones de despliegue: `llama.cpp` con `llama-cli` (texto) y `llama-mtmd-cli` (multimodal), con `-ngl 99` para descargar todas las capas en GPU y `-fa` para Flash Attention. vLLM, Ollama y TGI: no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma4-E2B-IT-AB-IMX-QD (este) | 4.628.575.779 | No especificada (ejemplos con 8192) | Apache-2.0 | GGUF en Hugging Face, 1110 descargas | Derivado comunitario, multimodal, abliterated, cuantización QD/QE |
| `google/gemma-4-E2B-it` (base oficial) | 4.628.575.779 (mismos pesos de origen) | No disponible en la información | Apache-2.0 (según licencia heredada) | Modelo oficial en Hugging Face | Sin cuantizar, sin ablación, sin proyector en GGUF incluido en este repo |
| Otras cuantizaciones GGUF de Gemma 4 E2B | No disponible | No disponible | No disponible | No disponible | No se han consultado en la información proporcionada |
| Modelos comparables de ~4-5B multimodales | No disponible | No disponible | No disponible | No disponible | Sin datos para una comparativa cuantitativa |

La comparativa con alternativas de la misma categoría queda limitada porque la información de la búsqueda solo cubre el modelo base y esta derivada. No se dispone de números de benchmarks ni de fichas de modelos competidores para comparar rendimiento.

## Limitaciones y advertencias

- La ablación de rechazos reduce la tasa de negativas, pero también puede aumentar la generación de contenido sensible o inseguro; el repositorio no documenta evaluaciones de seguridad tras el proceso.
- La cuantización extrema QE (bloques FFN a 2 bits) implica pérdida de calidad frente al modelo original, mitigada con anclas Q4 y destilación, pero no cuantificada en la información disponible.
- Sesgos conocidos: no disponibles; no se han publicado evaluaciones de sesgo ni de alucinación.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo genérico de los modelos de lenguaje de este tamaño y se agrava con cuantizaciones agresivas.
- Idiomas: calendario limitado a español e inglés según la model card; no hay soporte documentado de otras lenguas.
- Longitud de contexto: no declarada por el autor; los 8192 tokens de los ejemplos son una elección de despliegue, no una especificación verificada, y conviene validar el comportamiento en ventanas largas con las capas de atención en Q8_0.
- Licencia: Apache-2.0. Conviene verificar que el modelo base y las políticas de uso de Google sean compatibles con un despliegue que incluya abliteration, algo que el autor no documenta.
- Al ser un repositorio comunitario con 0 "likes" y 1110 descargas, no hay validación independiente de las afirmaciones de la model card.
- El proyector visual se distribuye como fichero separado; en `llama-mtmd-cli` debe pasarse explícitamente con `--mmproj`, y su ausencia desactiva por completo la multimodalidad.
- Los ficheros `imatrix-e2b.gguf` y la variante QE deben considerarse material de auditoría; no están pensados para uso directo en producción sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de `llama.cpp` (runtime implícito, no incluido en la información de búsqueda): no disponible como enlace verificado
- Papers, blogs, demos y repositorios adicionales: no disponibles en la información proporcionada
