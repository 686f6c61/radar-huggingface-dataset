# Ashish-Ranjan/s1x-qwen35-9b-v3-fp8

## Resumen

s1x-qwen35-9b-v3-fp8 es un ajuste fino del modelo base Qwen/Qwen3.5-9B orientado a una tarea muy concreta: la extracción estructurada de información ("System One Extraction Challenge"). Dado un contexto (hilo de correo, documento digitalizado por OCR o transcripción de llamada), una pregunta y un JSON Schema, el modelo devuelve un único objeto JSON que cumple con el esquema, sin texto de razonamiento intermedio. Lo desarrolla el usuario de Hugging Face Ashish-Ranjan.

El modelo parte de Qwen3.5-9B en su variante solo texto, con 8,95 mil millones de parámetros y una ventana de contexto de 262.144 tokens. Se ha publicado en un build FP8 con cuantización por bloques de 128x128 y activaciones dinámicas, manteniendo en bf16 el lm_head, los embeddings y ciertas proyecciones de la atención lineal. Se ha eliminado la torre de visión y la cabeza MTP del modelo original.

Su relevancia radica en que está especializado en una tarea de producción muy demandada (extracción de datos de documentos y conversaciones hacia JSON validable) y en que se integra directamente con las salidas estructuradas de vLLM. La licencia Apache 2.0 y el formato safetensors facilitan su despliegue. El repositorio tiene 11 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM) con atención lineal Gated DeltaNet |
| Parametros totales | 8,95 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (el ejemplo de uso de vLLM configura 32.768) |
| Tipos de cuantizacion | FP8 por bloques 128x128 con activaciones dinámicas; lm_head, embeddings y conv1d/in_proj_a/in_proj_b de atención lineal en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un decoder-only de la familia Qwen3.5, en concreto la variante solo texto (sin torre de visión). Incorpora proyecciones de atención lineal del tipo Gated DeltaNet junto con atención estándar, y se ha eliminado la cabeza MTP (multi-token prediction) del modelo original. El checkpoint se distribuye en FP8 con cuantización por bloques de 128x128 y activaciones dinámicas, siguiendo el mismo diseño que las publicaciones oficiales Qwen3.5-*-FP8, dejando en bf16 el lm_head, los embeddings y las proyecciones conv1d, in_proj_a e in_proj_b de la atención lineal.

El ajuste se realizó con LoRA (r=64, alpha=128, dropout 0) sobre todas las capas lineales del decoder (atención, proyecciones Gated DeltaNet y MLP), con los adaptadores fusionados en los pesos finales. Se entrenó con AdamW, tasa de aprendizaje 1e-4 con decaimiento coseno, 3% de warmup, batch efectivo de 16 y 2 épocas, calculando la pérdida únicamente sobre los tokens de respuesta. Los datos de entrenamiento son registros generados programáticamente con etiquetas calculadas exactamente (facturas GST, extractos bancarios y de tarjeta, órdenes de compra, nóminas, notas de crédito, hilos de pedidos por correo y transcripciones de llamadas de pedido y soporte), además del conjunto de práctica público. El autor indica que no se usaron datos de SOB.

## Capacidades

- Extracción estructurada: genera un único objeto JSON que cumple un JSON Schema dado a partir de un contexto y una pregunta.
- Procesamiento de contextos largos: admite hasta 262.144 tokens, útil para hilos de correo extensos o documentos largos.
- Extracción sobre documentos OCR y transcripciones de llamadas.
- Salida sin razonamiento: no emite texto de razonamiento ni etiquetas think; devuelve directamente el JSON.
- Integración con salidas estructuradas de vLLM mediante StructuredOutputsParams.
- Plantilla de chat que por defecto desactiva el modo thinking.
- Cobertura de dominios documentales concretos: facturas, extractos, órdenes de compra, nóminas, notas de crédito y conversaciones de pedidos y soporte.
- Idioma: inglés.

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el texto OCR de una factura (por ejemplo, GST) junto con un esquema de factura y devuelve los campos poblados, lo que permite alimentar un ERP sin postprocesado manual.
- Procesamiento de extractos bancarios y de tarjeta: a partir del texto del extracto y un esquema de transacciones, genera el JSON con las líneas y sus importes, adecuado para conciliación contable automatizada.
- Digitalización de nóminas: extrae salario bruto, deducciones y datos del empleado desde el texto de la nómina hacia un esquema fijo, reduciendo la intervención manual en RR. HH.
- Gestión de pedidos por correo: dado un hilo de correo de pedido y un esquema de pedido, extrae referencias, cantidades y direcciones; el contexto largo del modelo cubre hilos completos.
- Análisis de transcripciones de llamadas de soporte: convierte la transcripción en un JSON con motivo de contacto, resolución y datos del cliente, útil para métricas de atención al cliente.
- Extracción de órdenes de compra y notas de crédito: normaliza documentos comerciales hacia un esquema común para integración en sistemas de compras y facturación.
- Pipelines de ingesta documental con validación por esquema: al integrarse con las salidas estructuradas de vLLM, el JSON generado se valida contra el esquema antes de persistirse, lo que encaja en procesos ETL y de automatización documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 11 GB en FP8; el modelo declara 8,95 mil millones de parámetros. La VRAM de inferencia depende del contexto configurado y de la caché KV; no se dispone de cifras oficiales.
- El ejemplo de uso de vLLM configura max_model_len=32768, lo que reduce los requisitos de memoria frente al máximo de 262.144 tokens.
- GPU recomendadas: no disponibles de forma explícita; por tamaño en FP8, el modelo es apto para GPU con suficiente VRAM para pesos y caché KV, como A100 o H100 en despliegues de producción.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; un checkpoint FP8 de ~11 GB requiere hardware que soporte FP8 para un rendimiento óptimo.
- Opciones de despliegue: vLLM con salidas estructuradas (documentado por el autor). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1x-qwen35-9b-v3-fp8 | 8,95B | 262.144 | Extracción JSON estructurada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (aprox.) | 262.144 | Propósito general | No disponible en la información | Hugging Face |
| Alternativas de extracción estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para extracción a JSON; su uso como modelo conversacional general no está validado.
- Idioma: solo se declara inglés, lo que limita su uso con documentos en castellano u otros idiomas.
- Riesgo de alucinación en campos: aunque la salida se ajuste al esquema, los valores extraídos pueden ser incorrectos si el contexto es ambiguo o el OCR es deficiente; conviene validar contra reglas de negocio.
- Ausencia de razonamiento explícito: al no emitir texto de razonamiento, no hay traza para depurar extracciones erróneas.
- Datos de entrenamiento sintéticos: las etiquetas se calcularon programáticamente, lo que puede no cubrir la variabilidad de documentos reales.
- Sin métricas publicadas: no hay benchmarks que respalden su calidad frente a alternativas.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Qwen3.5-9B.
- El uso de FP8 requiere hardware compatible para obtener el rendimiento previsto; en otro caso puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/Ashish-Ranjan/s1x-qwen35-9b-v3-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
