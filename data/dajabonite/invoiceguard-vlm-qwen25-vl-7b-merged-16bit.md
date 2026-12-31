# DAJabonite/invoiceguard-vlm-qwen25-vl-7b-merged-16bit

## Resumen
InvoiceGuard VLM es un modelo de visión-lenguaje especializado en auditoría de facturas, obtenido mediante fine-tuning con QLoRA del modelo base Qwen2.5-VL-7B-Instruct y publicado por el autor DAJabonite. El checkpoint descrito aquí es la fusión en 16 bits de los pesos del adaptador ganador (`r16_lr2e4`) dentro del modelo base, empaquetada como archivo autónomo de safetensors para servir directamente con transformers, vLLM o SGLang.

El modelo resuelve un problema concreto de automatización financiera: extraer campos estructurados de facturas (cabeceras, líneas de detalle, subtotales, impuestos y totales) y emitir un veredicto de auditoría en JSON estricto, señalando discrepancias aritméticas, importes ilegibles o inconsistencias de moneda. Su relevancia radica en que está entrenado para evitar el "silent lie": en lugar de inventar números cuando una celda está borrosa, marca el campo como ilegible y solicita revisión humana.

El modelo tiene 8.292.166.656 parámetros según los metadatos del Hub, se distribuye bajo licencia Apache 2.0 y está etiquetado para inglés y tagalo (filipino), con soporte explícito de formatos de factura como BIR Taglish con IVA en PHP y convenciones europeas de coma decimal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basada en Qwen2.5-VL (image-text-to-text) |
| Parametros totales | 8.292.166.656 (~8,29 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | BF16/FP16 (checkpoint mergeado); GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 disponibles en el repo `-gguf` del ecosistema |
| Idiomas soportados | Inglés y tagalo (filipino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits, fusionado) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imágenes y texto conjuntamente mediante un codificador visual y un proyector que los inyecta en el flujo de tokens del modelo de lenguaje. Sobre esta base se aplicó un adaptador LoRA/QLoRA de rango 16 (`r16_lr2e4`) entrenado con el framework Unsloth, cuyo resultado se fusionó posteriormente en pesos en 16 bits con precisión bf16/fp16.

El conjunto de datos de entrenamiento es el dataset sintético de dominio público `DAJabonite/invoiceguard-vlm-dataset`, descrito por el autor como "Zero-PII Synthetic Disjoint Dataset", lo que implica ejemplos generados sin datos personales reales y particionado de entrenamiento y evaluación. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de ajuste por preferencias (RLHF/DPO). La innovación técnica destacable es la formulación del entrenamiento como salida JSON estricta con reglas explícitas de abstención (marcar campos ilegibles en lugar de alucinar), materializada en un *system prompt* y un esquema de salida documentados en la model card.

## Capacidades
- Extracción de texto con OCR de imágenes de facturas, incluidas digitalizaciones inclinadas, impresiones térmicas desvaídas, sellos de goma y notas manuscritas.
- Generación de salida en JSON estricto siguiendo un esquema fijo de campos de cabecera, filas de líneas y totales.
- Verificación aritmética de líneas (cantidad multiplicada por precio unitario igual a total de línea), subtotales, impuestos y gran total.
- Detección de discrepancias con códigos de error y emisión de un veredicto (limpio o revisión humana).
- Detección de campos ilegibles y abstención explícita (`unreadable=true`, `needs_human_review=true`) en lugar de inventar valores.
- Manejo de convenciones locales: coma decimal europea (1.250,50 EUR), formatos de IVA PH BIR Taglish (PHP/P) y créditos contables entre paréntesis (($120.00)).
- Validación de fechas (ambigüedad y validez) y consistencia de moneda.
- Soporte multilingüe limitado a inglés y tagalo.
- Integración conversacional mediante plantillas de chat de transformers y el procesador Qwen-VL.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso
- Auditoría automatizada de cuentas por pagar: el modelo recibe la imagen de cada factura y devuelve un JSON con veredicto y códigos de discrepancia, permitiendo que un flujo posterior de ERP (SAP, Odoo, Dynamics) filtre solo las facturas marcadas para revisión humana y automatice las limpias.
- Detección de fraude documental aritmético: al comprobar que cantidad por precio unitario coincide con el total de línea y que la suma de líneas coincide con el subtotal, detecta alteraciones en importes que un OCR plano no identificaría.
- Procesamiento de facturas europeas con coma decimal: la capacidad de interpretar "1.250,50 EUR" evita errores sistemáticos de conversión numérica comunes en motores OCR genéricos.
- Gestión de facturas filipinas con formato BIR y Taglish: cubre un nicho poco atendido por modelos generalistas al interpretar IVA en PHP y layouts locales.
- Digitalización de archivos históricos dañados: gracias al manejo de impresión térmica desvaída, sellos y notas manuscritas, puede recuperar facturas escaneadas en mal estado marcando campos dudosos como ilegibles.
- Punto de entrada contra alucinación en pipelines de IA financiera: usar el veredicto `NEEDS_HUMAN_REVIEW` como señal de confianza para enrutar documentos a operadores humanos sin exponer al sistema a inventos de importes.
- Despliegue offline en CPU: con la variante GGUF Q4_K_M y el proyector `mmproj-F16` del repositorio `-gguf`, se puede ejecutar en equipos sin GPU para procesos por lotes de bajo volumen.
- Base para cuantizaciones personalizadas: el checkpoint mergeado en 16 bits sirve como fuente limpia para generar cuantizaciones GGUF concretas (Q5_K_M, Q6_K, Q8_0) ajustadas a requisitos de memoria.

## Benchmarks y rendimiento
La model card cita las siguientes métricas para el pipeline completo con el verificador (`src/verifier.py`):

| Metrica | Valor |
|---|---|
| Silent-Lie Precision | 99,2% |
| Exact Verdict | 93,3% |
| Silent-Lie Rate | 0,33% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, DocVQA, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,6 GB de pesos (tamaño del repo), lo que requiere del orden de 18-20 GB de VRAM considerando caché de activaciones y el codificador visual.
- Cuantización Q4_K_M (GGUF): reduce la huella a un rango aproximadamente de 5 a 6 GB, apto para GPUs de consumo.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX A6000 para el checkpoint en 16 bits; RTX 4090 (24 GB) también puede cargar el checkpoint en 16 bits con margen limitado; RTX 3090/4080/4070 Ti en cuantizaciones GGUF Q4/Q5.
- Cabe en GPU de consumo principalmente en cuantización (Q4_K_M, Q5_K_M); en 16 bits solo en tarjetas de 24 GB o superiores.
- Opciones de despliegue: transformers (bf16/fp16), vLLM, SGLang en GPU; llama.cpp con la variante GGUF + `mmproj-F16` para CPU offline; text-generation-inference (el repo está etiquetado como compatible con endpoints).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| InvoiceGuard VLM 7B (este) | 8,29 B | No disponible | Apache 2.0 | Hugging Face (checkpoint mergeado, LoRA y GGUF) |
| Qwen2.5-VL-7B-Instruct (base) | 7 B | No disponible | Apache 2.0 | Hugging Face |
| Otros VLM de propósito general de tamaño similar (7B) | ~7 B | No disponible | Variable | Hugging Face |

El modelo base Qwen2.5-VL-7B-Instruct es comparable en tamaño y licencia, pero carece del ajuste específico de auditoría de facturas y de la disciplina de salida JSON estricta con abstención. No se dispone de datos de benchmarks públicos del modelo base en la información proporcionada.

## Limitaciones y advertencias
- El checkpoint descrito es un "private archival standalone merged 16-bit", con lo que el autor recomienda usar el adaptador `-lora` y la exportación `-gguf` para inferencia pública; el uso de este mergeado puede no estar alineado con la versión mantenida del proyecto.
- Los idiomas soportados son únicamente inglés y tagalo; puede degradarse en facturas en castellano, francés, alemán u otros idiomas.
- Riesgo de alucinación documental reducido pero no nulo (0,33% de tasa de silent lie reportada); cualquier importe crítico debe pasar por un verificador independiente.
- La longitud de contexto no está documentada en esta información; el rendimiento con facturas de muchas líneas o imágenes de alta resolución no está garantizado.
- Los benchmarks disponibles son del pipeline con el verificador (`src/verifier.py`), no del modelo aislado; no extrapolar las métricas al checkpoint sin el verificador.
- Sin evidencia de soporte de tool calling, function calling ni modo de razonamiento con etiquetas think.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia del dataset sintético y las condiciones del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-merged-16bit
- Adaptador LoRA: https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-lora
- Exportación GGUF: https://huggingface.co/DAJabonite/invoiceguard-vlm-qwen25-vl-7b-gguf
- Dataset: https://huggingface.co/datasets/DAJabonite/invoiceguard-vlm-dataset
- Código fuente y verificador: https://github.com/DAJabonite/invoiceguard-vlm
- Demo interactivo en Space de HF: https://huggingface.co/spaces/angelojabonite/invoiceguard-vlm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
