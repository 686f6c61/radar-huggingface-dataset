# avinist/OvisOCR2-Ko

## Resumen

OvisOCR2-Ko (checkpoint interno `ovis_ko_hf2`) es un ajuste fino especializado en OCR de documentos e impresos coreanos, desarrollado por el usuario `avinist` a partir del modelo base `ATH-MaaS/OvisOCR2`. Se presenta como una variante orientada a resolver un problema concreto del modelo original: la fuga de caracteres chinos en palabras sino-coreanas (por ejemplo, `보유` que se transcribe incorrectamente como `保有`) y el bajo rendimiento en etiquetas densas y escritura a mano.

El modelo emplea el backbone vision-language Qwen3.5-0.8B del modelo base, con aproximadamente 1.107 millones de parámetros en pesos completos, y se distribuye fusionado en BF16 listo para servirse con vLLM o con `transformers`. Está publicado bajo licencia Apache 2.0 y soporta coreano e inglés, con el pipeline `image-text-to-text`.

Su relevancia actual reside en que ofrece una alternativa local y de licencia permisiva a soluciones de OCR mediante API (como Mistral OCR), superando al modelo base en tareas de escritura a mano, estructuras tabulares y formularios, y reduciendo la contaminación de CJK en la salida sin necesidad de modelos maestros externos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language con backbone Qwen3.5-0.8B (descripción "qwen3_5", pipeline image-text-to-text) |
| Parametros totales | 1.107.265.600 (según metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; se recomienda servir con `--max-model-len 16384` en vLLM |
| Tipos de cuantizacion | BF16 (checkpoint fusionado); no se enumeran cuantizaciones GGUF o AWQ en la información disponible |
| Idiomas soportados | ko (coreano), en (inglés) |
| Licencia | Apache 2.0 (heredada de ATH-MaaS/OvisOCR2) |
| Formato de pesos | safetensors (repo de 2.2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `ATH-MaaS/OvisOCR2`, un modelo de visión-lenguaje basado en el backbone Qwen3.5-0.8B, y se ha especializado mediante un ajuste fino supervisado para OCR de documentos en coreano. El proceso de entrenamiento se realizó sobre una única RTX 3090 en BF16, durante 2 épocas y aproximadamente 45 minutos, mediante LoRA con rango 16 y alpha 32 aplicada sobre el modelo de lenguaje y sobre el "merger" y la atención de visión, con `lm_head` sin congelar (y `tie_word_embeddings=false` tras la fusión).

Una innovación destacable es la inclusión de una penalización tipo hinge por fuga de script (`weight=0.6`, `margin=8.0`, `foreign=true`), que empuja hacia abajo los tokens no coreanos (CJK y extranjeros) cuando la referencia es Hangul. El conjunto de entrenamiento suma 1.455 páginas coreanas construidas sin llamadas a modelos maestros externos: 700 páginas densas degradadas con 10 fuentes coreanas OFL (blur, JPEG, inclinación y cambios de iluminación), 250 páginas con tablas HTML estructuradas, 550 páginas de escritura a mano con 6 fuentes coreanas manuscritas de Google sobre papeles en blanco, pautados y crema, y 5 fotografías reales de escritura a mano del dataset `Nexdata-kr/5711-Images-Korean-Handwriting-OCR-Dataset`. El texto limpio proviene de `Jiwon-Kang/OCR-Synthetic-Rendered-Korean-200K`. No se utilizaron datos de benchmark en el entrenamiento: `schift-io/koocr-bench-v2` se mantuvo estrictamente fuera.

## Capacidades

- Reconocimiento de texto impreso en coreano con reducción de fuga de caracteres chinos en palabras sino-coreanas.
- Reconocimiento de escritura a mano en coreano.
- Análisis de documentos con estructuras complejas, incluidas tablas HTML y formularios.
- Parsing de documentos con orden de lectura (métrica de "order" destacada en los benchmarks).
- Generación multimodal image-text-to-text (una imagen por prompt en la configuración recomendada).
- Soporte de conversación multi-turno en el pipeline conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking" desactivado por recomendación (`enable_thinking=False`); las etiquetas think no forman parte del flujo recomendado.
- Multilingüismo limitado a coreano e inglés en la model card.

## Casos de uso

- Digitalización de documentos administrativos coreanos: el modelo está entrenado específicamente sobre páginas densas y degradadas, por lo que puede extraer texto de escaneos con blur, JPEG, inclinación e iluminación variable usando vLLM como servidor local.
- Extracción de tablas en informes estadísticos: los benchmarks muestran TEDS de 0.971 en `accounting_table` y 0.835 en `kostat_wide`, lo que lo hace adecuado para convertir tablas de informes oficiales a HTML estructurado.
- Procesamiento de formularios médicos sintéticos: obtiene CER de 0.040 en `medical_form_synth`, útil para pipelines de digitalización de formularios clínicos con campos densos.
- Reconocimiento de documentos de patentes: CER de 0.093 en `patent_exp` frente a 0.336 de PaddleOCR-VL, indicativo de buen rendimiento en documentos extensos con terminología especializada.
- OCR de etiquetas de medicamentos: CER de 0.098 en `drug_label`, útil para la verificación automática de etiquetado farmacéutico.
- Reconocimiento de escritura a mano en coreano: CER de 0.354 en `handwritten_rw11` frente a 0.511 del modelo base, adecuado para digitalizar notas manuscritas escaneadas o fotografiadas.
- Integración en pipelines de CI/CD o servicios internos: el modelo se sirve con `vllm serve` y la API compatible con OpenAI de vLLM, lo que permite integrarlo como servicio HTTP con `temperature=0.0`, `repetition_penalty=1.05` y `enable_thinking=False`.
- Reducción de ruido CJK en salida para documentos puramente en Hangul o inglés: aplicando un logit bias suave de -5.0 sobre tokens CJK/kana se elimina más del 99% de los caracteres CJK residuales sin afectar al inglés.

## Benchmarks y rendimiento

Evaluación sobre `koocr-bench-v2` (muestra de 88 páginas de `koocr_printed.jsonl`, 8 páginas de cada una de 11 slices), con el scorer oficial `koocr_total_v3.py` y `leaks.py` (80 páginas impresas), servido con `vllm/vllm-openai:nightly`, `temperature=0.0`, `repetition_penalty=1.05` y sin bias de logits CJK:

| Modelo | Total | Tablas | Texto | Manuscrito | Orden | CJK / pagina (80p) | Glued Eng | Corte en 8.192 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mistral OCR 4 (`mistral-ocr-latest`, API) | 0.868 | 0.866 | 0.886 | 0.812 | 0.900 | 0.1 | 22 | 0 / 88 |
| **OvisOCR2-Ko (`ovis_ko_hf2`, vLLM local)** | **0.823** | **0.838** | **0.817** | **0.646** | **0.936** | **1.5** | 37 | 3 / 88 |
| OvisOCR2 Base | 0.798 | 0.836 | 0.785 | 0.489 | 0.937 | 9.5 | 70 | 5 / 88 |
| PaddleOCR-VL 1.6 (0.96B, vLLM local) | 0.760 | 0.764 | 0.796 | 0.545 | 0.877 | 0.1 | 17 | 4 / 88 |

Resultados destacados por slice (OvisOCR2-Ko frente a PaddleOCR-VL 1.6):

| Slice | OvisOCR2-Ko | PaddleOCR-VL 1.6 | Base OvisOCR2 |
|---|---:|---:|---:|
| `accounting_table` (TEDS) | 0.971 | 0.934 | no disponible |
| `kostat_wide` (TEDS) | 0.835 | 0.626 | no disponible |
| `medical_form_synth` (CER) | 0.040 | 0.070 | no disponible |
| `gwanbo_table` (CER) | 0.053 | 0.091 | no disponible |
| `patent_exp` (CER) | 0.093 | 0.336 | no disponible |
| `handwritten_rw11` (CER) | 0.354 | 0.455 | 0.511 |
| `drug_label` (CER) | 0.098 | 0.046 | 0.170 |

## Requisitos de hardware

- El modelo base y el ajuste fino se entrenaron en una única RTX 3090 en BF16, lo que indica que la inferencia en BF16 es viable en GPUs consumer de gama alta con VRAM suficiente.
- Los pesos completos ocupan 2,2 GB en el repositorio del Hub; con aproximación de 4 GB en BF16 (1.107 millones de parámetros), se espera encaje en GPUs con 8-12 GB de VRAM en cuantizaciones bajas, aunque no se han publicado cifras oficiales de VRAM.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para mayor margen de contexto y concurrencia; no se ha publicado throughput ni latencia medidos.
- Despliegue principal recomendado con vLLM (`vllm serve avinist/OvisOCR2-Ko --trust-remote-code --max-model-len 16384 --limit-mm-per-prompt '{"image":1,"video":0}'`).
- Compatible con `transformers` (el autor indica que está listo para ambos).
- Soporte en llama.cpp / Ollama / TGI: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento koocr-bench-v2 | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| OvisOCR2-Ko | ~1.107M | no disponible (servido con 16.384) | 0.823 total, 0.646 manuscrito | Apache 2.0 | Local (Hugging Face), vLLM/transformers |
| OvisOCR2 Base | ~1.107M (mismo backbone) | no disponible | 0.798 total, 0.489 manuscrito | Apache 2.0 | Local |
| PaddleOCR-VL 1.6 | 0.96B | no disponible | 0.760 total, 0.545 manuscrito | no disponible en la información | Local con vLLM |
| Mistral OCR 4 (`mistral-ocr-latest`) | no disponible (API) | no disponible | 0.868 total, 0.812 manuscrito | no disponible (servicio API) | API de pago |

## Limitaciones y advertencias

- Riesgo de alucinación de caracteres CJK en palabras sino-coreanas: aunque el ajuste fino reduce la fuga (de 9,5 a 1,5 caracteres CJK por página en la medición), no la elimina; el autor recomienda un logit bias de -5,0 sobre tokens CJK/kana para cargas que exijan salida puramente en Hangul o inglés.
- Producción de fragmentos de inglés "pegados" (glued English): 37 en las 80 páginas medidas, frente a 17 de PaddleOCR-VL, un síntoma probable de la penalización de script.
- Corte por límite de longitud: 3 de 88 páginas alcanzan el tope de 8.192 tokens; con `--max-model-len 16384` se mitiga, pero documentos extremadamente largos siguen requiriendo troceado.
- Rendimiento inferior en manuscrito respecto a Mistral OCR 4 (0.646 frente a 0.812) y en etiquetas de medicamentos frente a PaddleOCR-VL 1.6 (CER 0.098 frente a 0.046).
- Cobertura meramente coreano-inglés; otros idiomas no están soportados de forma declarada.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permisiva, permite uso comercial, pero conviene revisar la licencia del modelo base y de los datasets de entrenamiento empleados.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento del registro; se trata de un checkpoint recién publicado y sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/avinist/OvisOCR2-Ko
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR2
- Texto sintético coreano: `Jiwon-Kang/OCR-Synthetic-Rendered-Korean-200K` (dataset en Hugging Face)
- Fotografías reales de escritura a mano: `Nexdata-kr/5711-Images-Korean-Handwriting-OCR-Dataset` (dataset en Hugging Face)
- Benchmark: `schift-io/koocr-bench-v2` (dataset en Hugging Face, con scorer `koocr_total_v3.py` y `leaks.py`)
- Repositorio de vLLM: https://github.com/vllm-project/vllm
