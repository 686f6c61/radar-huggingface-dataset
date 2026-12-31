# DAJabonite/invoiceguard-vlm-qwen25-vl-7b-gguf

## Resumen

InvoiceGuard VLM es un modelo de visión-lenguaje (VLM) especializado en auditoría de facturas, desarrollado por DAJabonite. Se trata de un ajuste fino (fine-tuning) mediante QLoRA con Unsloth Vision sobre el modelo base Qwen/Qwen2.5-VL-7B-Instruct, orientado a la extracción estricta de JSON y a la detección de "mentiras silenciosas" (silent-lie detection) en facturas financieras degradadas y multidivisa.

El modelo se distribuye en formato GGUF cuantizado Q4_K_M (4,68 GB) junto con un proyector de visión mmproj-F16 (1,35 GB), lo que permite ejecutarlo completamente offline con llama.cpp en CPU de portátil (~7,2 GB de RAM pico con contexto de 4096 tokens) o con aceleración por GPU. Su relevancia radica en ofrecer una solución de auditoría documental a coste cero por documento, con capacidad de operar en entornos sin conexión y con soporte para inglés y tagalo (en, tl).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model basado en Qwen2.5-VL-7B-Instruct (transformer multimodal con proyector de visión) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en los ejemplos de llama-server; no se especifica el máximo nativo) |
| Tipos de cuantizacion | Q4_K_M (backbone) + mmproj-F16 (proyector de visión) |
| Idiomas soportados | en, tl |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-7B-Instruct, un VLM multimodal de 7,6B parámetros, y se ajusta mediante QLoRA con Unsloth Vision (adaptador r16_lr2e4). El ajuste se realizó sobre el dataset sintético DAJabonite/invoiceguard-vlm-dataset, descrito como "Zero-PII Synthetic Disjoint Dataset". El modelo resultante se exporta a GGUF Q4_K_M con un proyector de visión mmproj en F16, ambos necesarios para la inferencia multimodal con llama.cpp.

La innovación técnica principal es la detección de "silent-lie": el modelo está entrenado para transcribir números impresos literalmente sin corregir errores aritméticos silenciosos, marcar campos ilegibles como `unreadable=true` en lugar de inventar valores, y emitir un veredicto `NEEDS_HUMAN_REVIEW` cuando detecta celdas borrosas, ocultas o con "N/A"/"---". El prompt de sistema del autor especifica reglas estrictas de verificación aritmética (qty × unit_price == line_total, suma de líneas == subtotal declarado) y manejo de formatos europeos con coma decimal (1.250,50 EUR), diseños de IVA tagalo (PHP / P) y créditos contables entre paréntesis (($120.00)).

## Capacidades

- Generación de texto multimodal: procesa imágenes de facturas junto con texto para producir respuestas estructuradas.
- Extracción estricta de JSON conforme a un esquema definido, sin fences de Markdown ni prosa adicional.
- Detección de "silent-lie": verificación aritmética de líneas, subtotales y totales sin corregir errores de forma silenciosa.
- Manejo de documentos degradados: escaneos inclinados, impresión térmica descolorida, sellos de goma y notas manuscritas.
- Soporte multidivisa y multiformato: decimales con coma europea, layouts de IVA de Filipinas (PHP / P), créditos entre paréntesis.
- Marcado de campos ilegibles con `unreadable=true` y veredicto `NEEDS_HUMAN_REVIEW`.
- Capacidades de OCR y comprensión documental (document-understanding).
- Soporte de conversación multi-turno (tag `conversational`).
- Compatible con endpoints OpenAI mediante llama-server.

## Casos de uso

- Auditoría automática de facturas en back-office financiero: el modelo extrae líneas, subtotales y totales en JSON estricto y verifica la coherencia aritmética, marcando para revisión humana las facturas con celdas ilegibles o discrepancias, lo que reduce el trabajo manual de conciliación.
- Procesamiento offline en entornos sin conexión: al ejecutarse con llama.cpp en CPU (~7,2 GB de RAM pico), es adecuado para despachos contables o administraciones que no pueden enviar documentos financieros a servicios en la nube por requisitos de privacidad.
- Detección de fraude documental: la capacidad de "silent-lie detection" permite identificar facturas donde los números impresos no cuadran aritméticamente, un caso frecuente en documentos manipulados o degradados.
- Digitalización de archivos históricos degradados: maneja escaneos inclinados, impresión térmica descolorida y sellos de goma, escenarios habituales en archivos contables antiguos.
- Procesamiento de facturas multidivisa y multiformato: soporta decimales con coma europea (1.250,50 EUR) y layouts de IVA de Filipinas (PHP / P), útil para empresas con operaciones en múltiples jurisdicciones.
- Integración en pipelines de CI/CD o sistemas ERP: al exponer una API compatible con OpenAI mediante llama-server, puede integrarse en flujos automatizados de validación documental con temperatura 0.0 para salidas deterministas.
- Asistencia en revisión contable con veredicto humano: el modelo no sustituye al auditor, sino que clasifica documentos como `NEEDS_HUMAN_REVIEW` cuando detecta ambigüedad, priorizando la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona datos de rendimiento operativo: latencia media de 10,4 s en NVIDIA L4 con llama.cpp frente a 25,5 s en PyTorch de 16 bits (2,45x más rápido), y ~7,2 GB de RAM pico en CPU con `-c 4096` y `-ngl 0` (probado en Ryzen 5 7535HS con 6 hilos físicos). No se proporcionan métricas de precisión (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~7,2 GB de RAM pico en CPU con contexto de 4096 tokens y `-ngl 0` (4,68 GB GGUF + 1,35 GB mmproj + ~1,2 GB KV cache y runtime).
- GPU recomendadas: NVIDIA L4 (probada por el autor, 10,4 s de latencia media); no se especifican otras GPU.
- Cabe en consumer GPU: no se indica explícitamente; el autor recomienda `-ngl 0` en portátiles con GPU no-CUDA pequeñas para evitar problemas.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), compatible con endpoints OpenAI; también existe adaptador QLoRA (`peft`) y pesos fusionados 16-bit privados para `transformers`.
- Latencia y throughput: 10,4 s de latencia media en NVIDIA L4 con llama.cpp; 25,5 s en PyTorch 16-bit. No se proporciona throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| InvoiceGuard VLM (Qwen2.5-VL-7B GGUF) | ~7,6B | 4096 (configurado) | Apache-2.0 | GGUF Q4_K_M + mmproj-F16 | Fine-tune especializado en auditoría de facturas |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | ~7,6B | no disponible en esta ficha | Apache-2.0 | safetensors / GGUF | Modelo base generalista, sin ajuste para facturas |
| No disponible | - | - | - | - | No se han identificado otros modelos comparables en la información proporcionada |

El modelo base Qwen2.5-VL-7B-Instruct es la alternativa directa, pero carece del ajuste específico para extracción JSON estricta y detección de "silent-lie". No se dispone de datos de benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un fine-tune sobre Qwen2.5-VL, hereda los sesgos del modelo base.
- Riesgo de alucinación: el modelo está entrenado para evitar inventar números en celdas ilegibles, pero no se han publicado métricas de tasa de alucinación; en producción conviene validar las salidas JSON con un verificador independiente (el autor menciona un "Strict Decimal Verifier").
- Limitaciones de contexto o idioma: contexto configurado en 4096 tokens en los ejemplos; idiomas soportados limitados a inglés y tagalo (en, tl), sin soporte declarado para español.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe verificar el cumplimiento de la licencia del modelo base Qwen2.5-VL-7B-Instruct.
- Caveats para producción: el modelo requiere ambos archivos (GGUF + mmproj) para inferencia multimodal; el autor recomienda temperatura 0.0 para salidas deterministas; los pesos fusionados 16-bit son privados y no públicos; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente sin validación comunitaria extensa.
- El dataset de entrenamiento es sintético ("Zero-PII Synthetic Disjoint Dataset"), por lo que el rendimiento en facturas reales con distribuciones distintas no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Código fuente, verificador y harness de evaluación: https://github.com/DAJabonite/invoiceguard-vlm
- Demo interactiva (HF ZeroGPU Space): https://huggingface.co/spaces/angelojabonite/invoiceguard-vlm
- Dataset sintético: https://huggingface.co/datasets/DAJabonite/invoiceguard-vlm-dataset
- Adaptador QLoRA (peft): https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-lora
- Descarga directa GGUF: https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-gguf/resolve/main/invoiceguard-qwen25-vl-7b-Q4_K_M.gguf
- Descarga directa mmproj: https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-gguf/resolve/main/mmproj-invoiceguard-qwen25-vl-7b-f16.gguf
