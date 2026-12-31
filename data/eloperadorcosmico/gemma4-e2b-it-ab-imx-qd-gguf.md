# eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-QD.gguf

## Resumen

Gemma4-E2B-IT-AB-IMX-QD.gguf es una redistribución cuantizada en formato GGUF del modelo multimodal google/gemma-4-E2B-it, publicada por el usuario eloperadorcosmico. No se trata de un modelo entrenado desde cero, sino de una variante "abliterated" (direcciones de rechazo neutralizadas) y optimizada para inferencia CUDA en llama.cpp, con calibración mediante matriz de importancia (imatrix) bilingüe español/inglés y proyector visual incluido para tareas image-text-to-text.

El repositorio ofrece tres variantes de cuantización de distinto compromiso entre tamaño y calidad: `QD` (2,64 GB, cuantización dinámica híbrida con atención en Q8_0), `QE` (2,40 GB, cuantización extrema mixta con Q2 en FFN y anclas Q4_K) y `QE-PR` (1,62 GB, vocabulario podado a español+inglés de 262.144 a 114.688 tokens y LoRA r=16 fusionada). Esta última es relevante para escenarios con restricciones severas de VRAM o de vocabulario multilingüe innecesario.

Su relevancia práctica radica en que permite ejecutar un modelo instructivo multimodal con visión en GPUs de consumo (el autor indica un rango objetivo de 4–6 GB de VRAM con el proyector visual) y con soporte de plantilla de chat vía `--jinja`. Es, por tanto, una pieza orientada a despliegue local y auditoría, no a investigación de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Gemma 4 E2B (modelo base google/gemma-4-E2B-it); no se detalla en la información proporcionada si usa MoE, SSM o atención híbrida |
| Parametros totales | No disponible (Hugging Face advierte de que el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de la model card usan `-c 8192` |
| Tipos de cuantizacion | GGUF con cuantización dinámica híbrida: `Q8_0` en atención (attn_q, attn_k, attn_v, attn_output); `K-quants`/`Q4` guiados por imatrix en FFN y embeddings (variante QD); `Q2_P4`/`Q2_K` + anclas `Q4_K` y atención `Q8_0` (variante QE); `Q8_K_P` en la variante QE-PR |
| Idiomas soportados | Español e inglés (la matriz de importancia se calibra en ES/EN; el tag de idiomas de metadatos aparece como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos `.gguf`), más proyector multimodal `mmproj`.gguf e imatrix.gguf |
| Tamano del repo | 7,2 GB totales |
| Archivos incluidos | `Gemma4-e2b-IT-AB-IMX-QD.gguf` (2,64 GB), `Gemma4-e2b-IT-AB-IMX-QE.gguf` (2,40 GB / 2,238 GiB), `Gemma4-e2b-IT-AB-IMX-QE-PR.gguf` (1,62 GB / 1,511 GiB), `mmproj-Gemma4-e2b-IT-AB-IMX-QD.gguf` (557 MB), `imatrix-e2b.gguf` (5,64 MB) |
| Pipeline | image-text-to-text (multimodal, texto e imagen) |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible describe la receta de cuantización y ajuste, no la arquitectura de entrenamiento del modelo base. Se parte de `google/gemma-4-E2B-it`, un modelo instructivo multimodal con plantilla de chat nativa, y se le aplican tres intervenciones: ablación de las direcciones ortogonales asociadas a rechazo mediante proyección de activaciones, cuantización guiada por imatrix bilingüe español/inglés y, en la variante QE-PR, poda del vocabulario con cierre transitivo BPE sincronizado entre `token_embd` y `per_layer_token_embd` (PLE).

Las variantes QE y QE-PR incorporan además destilación padre-hijo (teacher-student distillation) de logits y estados ocultos desde el modelo padre para contrarrestar la pérdida de coherencia provocada por la compresión a 2 bits. En QE-PR se fusiona una LoRA de rango 16 en primera generación sobre `Q8_K_P`, con el objetivo declarado de eliminar preámbulos de estilo thinking (etiquetas think implícitas de la plantilla) y de reducir la repetición de trigramas (Rep3) a un 2,28 %. El autor indica que la atención se preserva en Q8_0 para evitar deriva semántica en ventanas de contexto largas, y que la distribución de tensores es estándar para permitir descarga completa a GPU (`-ngl 99`) y Flash Attention.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y seguimiento de instrucciones: conserva la plantilla de chat nativa de Gemma 4 E2B, ejecutable con `--jinja` en llama.cpp.
- Multimodalidad de entrada: acepta imagen y texto (pipeline image-text-to-text) mediante el proyector visual `mmproj-Gemma4-e2b-IT-AB-IMX-QD.gguf`, con soporte declarado de OCR y lectura de diagramas.
- Bilingüismo español/inglés: el proyector y la imatrix están calibrados para ambos idiomas; la variante QE-PR elimina el resto del vocabulario.
- Modo instructivo sin rechazos excesivos: la ablación reduce falsos positivos y negativas innecesarias del filtro de seguridad del modelo base.
- Decodificación temprana sin preámbulos de razonamiento (solo en QE-PR, donde se eliminan los preámbulos de estilo thinking).
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local con visión en GPU de consumo: ejecutar el par `QD` + `mmproj` (2,64 GB + 557 MB) con `llama-mtmd-cli -ngl 99 -fa` para describir imágenes, leer diagramas técnicos o extraer texto por OCR sin depender de servicios en la nube, dentro del rango de 4–6 GB de VRAM que indica el autor.
- Atención al cliente en español: el modelo base es instructivo y la calibración imatrix protege los pesos críticos en ES/EN, lo que permite usarlo para clasificación de consultas, respuestas en conversaciones cortas y generación de plantillas de correo con contexto de 8.000 tokens.
- Procesamiento documental con OCR: combinar la entrada de imagen con el proyector de alta precisión para extraer tablas, capturas de consola o diagramas de arquitectura y devolver resúmenes estructurados en español.
- Distribución en equipos con VRAM mínima: la variante QE-PR (1,62 GB) es apta para tarjetas integradas o portátiles con menos de 4 GB libres, siempre que la aplicación sea estrictamente español/inglés, gracias a la poda de vocabulario y a la LoRA fusionada que reduce la repetición.
- Entornos con restricción de seguridad estricta en filtros: la versión abliterated permite procesar contenido legítimo que el modelo base rechazaría por exceso de cautela (por ejemplo, análisis de ciberseguridad, contenido médico o educativo), siempre con supervisión humana.
- Auditoría y re-cuantización: el repo incluye `imatrix-e2b.gguf` (5,64 MB), lo que permite reproducir o derivar nuevas cuantizaciones con criterios de importancia bilingües y verificar la receta.
- Prototipado de pipelines en llama.cpp: las variantes GGUF permiten pruebas rápidas de plantillas `--jinja`, integración con `llama-server` y comparación de calidad entre cuantizaciones antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de entrenamiento/compresión: la reducción de Rep3 al 2,28 % en la variante QE-PR y los tamaños de los ficheros. Hugging Face marca las descargas en 3.193 y los likes en 0 en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para la variante QD + proyector visual: el autor indica un rango objetivo de 4 a 6 GB de VRAM con el proyector visual cargado y `-ngl 99`.
- Variante QE (2,40 GB / 2,238 GiB): pensada para maximizar margen de VRAM; previsiblemente cabe en GPUs de 4 GB o incluso 3 GB dependiendo del contexto.
- Variante QE-PR (1,62 GB / 1,511 GiB): la más ligera; apta para GPUs de 2–3 GB o incluso descarga parcial con offload a CPU.
- GPUs recomendadas: el autor cita compatibilidad con arquitecturas NVIDIA Pascal, Turing, Ampere, Ada Lovelace y Blackwell, lo que cubre desde GTX 10xx hasta RTX 40/50 y A100/H100 en modo CUDA.
- Cumple con tarjetas de consumo: sí, en cualquier NVIDIA con ≥4 GB para QD y ≥3 GB para QE-PR. No se especifican pruebas en Apple Silicon ni AMD ROCm.
- Opciones de despliegue: `llama-cli` y `llama-mtmd-cli` (CUDA, con `-ngl 99` y `-fa`). No se menciona compatibilidad explícita con vLLM, Ollama, TGI o SGLang.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-E2B-IT-AB-IMX-QD (este repo) | GGUF multimodal abliterated, calibrado ES/EN | 2,64 GB (QD) / 2,40 GB (QE) / 1,62 GB (QE-PR) | 8.192 tokens según ejemplo de la card | Apache 2.0 | Incluye proyector visual y matriz de importancia |
| google/gemma-4-E2B-it (modelo base) | Pesos originales instructivos multimodales | No disponible | No disponible | Apache 2.0 | Sin ablación ni cuantización; calidad original sin recorte |
| Otras cuantizaciones comunitarias de Gemma 4 E2B | GGUF estándar | No disponible | No disponible | Depende del autor | Cuantización Q4_K_M/Q5_K_M típica sin poda de vocabulario ni LoRA |
| Modelos multimodales pequeños tipo PaliGemma / Qwen2-VL-2B | Vision-language encoder-decoder | ~2–3 B parámetros | Variable según variante | Licencias dispares | Alternativas si se requiere visión de referencia sin recorte de idiomas |

Los datos de comparación no están disponibles en la información proporcionada; las filas distintas de la primera son orientativas y no provienen de una evaluación comparativa del autor.

## Limitaciones y advertencias

- Sesgos: al eliminar las direcciones de rechazo, el modelo puede producir respuestas en dominios sensibles sin las advertencias habituales del modelo original; requiere filtros de contenido externos en producción.
- Riesgo de alucinación: la compresión a 2 bits en FFN (variante QE) y la poda de vocabulario (QE-PR) pueden degradar el razonamiento y la fidelidad factual; el propio autor documenta mejoras parciales con destilación y LoRA, pero no hay benchmarks públicos que cuantifiquen el impacto.
- Limitaciones de idioma: las variantes calibradas con imatrix ES/EN y la podada (114.688 tokens) están optimizadas para español e inglés; cualquier otro idioma queda fuera del vocabulario en QE-PR y degradado en QD/QE.
- Contexto: la longitud de contexto oficial del modelo base no se documenta en la información disponible; los ejemplos usan `-c 8192`, y no hay garantías sobre la calidad de atención en ventanas mayores.
- Licencia: el repositorio declara Apache 2.0 sobre la redistribución, pero las variantes abliterated pueden quedar fuera de los términos de uso aceptable del modelo base; conviene revisar los términos de Gemma 4 antes de uso comercial.
- Distribución de responsabilidad: se trata de una cuantización de terceros, no auditada por Google; el pipeline declarado es `image-text-to-text` y el recuento de parámetros no está verificado por Hugging Face.
- El contenido de la model card es autorreportado y no incluye evidencias de evaluación ni reproducibilidad de la poda del vocabulario más allá de la descripción del proceso.

## Enlaces

- Hugging Face: https://huggingface.co/eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de llama.cpp (referenciado en la model card como motor de ejecución): https://github.com/ggerganov/llama.cpp
- No se han encontrado en la búsqueda web papers, blogs, demos ni repositorios adicionales asociados a este modelo.
