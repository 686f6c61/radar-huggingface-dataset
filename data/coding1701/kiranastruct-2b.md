# coding1701/KiranaStruct-2B

## Resumen
KiranaStruct-2B es un adaptador LoRA de 2B de parámetros construido sobre el modelo base Qwen/Qwen3.5-2B y desarrollado por el usuario coding1701 (con la plataforma Adaption Labs AutoScientist) para el Adaptive Intelligence Challenge (Adaption × HackCulture). Su propósito es convertir transcripciones de voz de comerciantes indios —en Hinglish, Tenglish e inglés indio— en JSON contable estricto y verificado matemáticamente, gestionando fracciones vernáculas indias (paav, aadha/ara, pauna/muppavu, sava, dedh/okati nara, dhai/rendu nara), pagos parciales con UPI y crédito (udhaar/appu), devoluciones, reposiciones mayoristas y detección de ambigüedad cuando falta el precio.

El modelo resuelve un problema muy concreto: los sistemas de contabilidad para pequeñas tiendas (kirana) indias reciben entradas de voz desordenadas y mezcladas entre idiomas, y necesitan salidas estructuradas fiables sin alucinar cifras. La relevancia radica en que un adaptador de solo ~44 MB sobre un modelo de 2B logra un salto de 6,5× en coincidencia exacta extremo a extremo frente al base zero-shot (9,0% → 58,5%) y supera a un Qwen3.5-9B de 4,5× más parámetros en esquema JSON estricto (99,5% vs 98,5%) y fracciones indias (68,3% vs 65,9%).

El repositorio ocupa 0,1 GB y se publica bajo licencia Apache 2.0, con soporte declarado para inglés, hindi y telugu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForConditionalGeneration) con adaptador LoRA (r=16, lora_alpha=32, 192 tensores de proyección del language model) |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B); adaptador ~44 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantización estándar de Qwen, aunque no se detalla) |
| Idiomas soportados | Inglés (en), hindi (hi), telugu (te); entrenado además en Hinglish, Tenglish e Indian English |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA en safetensors (requiere cargar el base Qwen/Qwen3.5-2B con AutoModelForImageTextToText) |

## Arquitectura y entrenamiento
KiranaStruct-2B no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 16 y alpha 32 sobre Qwen/Qwen3.5-2B, que emplea la arquitectura Qwen3_5ForConditionalGeneration (cargable con AutoModelForImageTextToText). El adaptador consta de 192 tensores de proyección ubicados en model.language_model.layers.* y pesa aproximadamente 44 MB. La carga requiere PEFT (PeftModel.from_pretrained) sobre el modelo base en bfloat16 con trust_remote_code=True, y el tokenizador debe obtenerse del repositorio del adaptador.

El entrenamiento se realizó en la plataforma Adaption Labs con AutoScientist (training_method="instruction") sobre 1.500 ejemplos sintéticos de libros contables de comerciantes, verificados matemáticamente, que cubren Hinglish, Tenglish e Indian English. Este conjunto es disjunto del benchmark OOD de 200 ejemplos usado para evaluación. La pérdida final de evaluación fue 0,0202 y la ganancia interna reportada por AutoScientist fue +87,4%. No se especifican detalles sobre datos de preentrenamiento del base, número de tokens vistos ni uso de RLHF/DPO.

## Capacidades
- Generación de texto con salida estructurada en JSON estricto conforme a un esquema fijo (transaction_type, customer, items, grand_total, paid_amount, payment_mode, balance_due, needs_clarification, clarification_reason).
- Clasificación de tipo de transacción entre cinco categorías: sale_cash, sale_credit, credit_repayment, return_refund y supplier_purchase.
- Interpretación de fracciones vernáculas indias (paav, aadha/ara, pauna/muppavu, sava, dedh/okati nara, dhai/rendu nara) y su conversión a cantidades numéricas.
- Manejo de pagos parciales con UPI más crédito (udhaar/appu), devoluciones, reposiciones mayoristas y repagos.
- Detección de ambigüedad o precios ausentes con rechazo a inventar cifras (campo needs_clarification y clarification_reason).
- Soporte multilingüe y code-mixing en Hinglish, Tenglish e Indian English.
- Capacidad de conversación de un solo turno orientada a parsing; no se documenta tool calling ni razonamiento multi-paso.
- El modelo base Qwen3.5-2B es multimodal (la carga usa AutoModelForImageTextToText), pero la model card no describe capacidades de visión o audio entrenadas en el adaptador.

## Casos de uso
- Contabilidad automática de tiendas kirana: a partir de una transcripción de voz del tendero en Hinglish o Tenglish, el modelo emite un JSON con tipo de transacción, ítems, cantidades, precio unitario, total y saldo pendiente, listo para insertarse en un libro mayor. Es adecuado porque el adaptador está entrenado específicamente sobre ese dominio y formato.
- Integración con asistentes de voz para comercio minorista: el transcriptor de voz (ASR) envía el texto al modelo, que devuelve el JSON estructurado; si falta un precio, marca needs_clarification=true para que el asistente repregunte al usuario en lugar de inventar una cifra.
- Gestión de crédito y cobros (udhaar/appu): el modelo distingue ventas a crédito, repagos parciales y saldos pendientes, permitiendo construir un módulo de cuentas por cobrar para pequeños comercios.
- Devoluciones y reposiciones de proveedor: clasifica return_refund y supplier_purchase con ítems y totales, útil para conciliación de inventario y compras mayoristas.
- Normalización de fracciones indias en pipelines de datos: convierte expresiones como "sava kilo" o "paav kg" a valores numéricos (1,25 kg; 0,25 kg) para sistemas de facturación que no entienden esas unidades.
- Validación de calidad en sistemas contables: el campo needs_clarification y la verificación aritmética permiten descartar o marcar entradas dudosas antes de contabilizarlas, reduciendo errores de libros.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador de ~44 MB sobre un base de 2B, puede desplegarse en GPUs de consumo o incluso CPU con cuantización, adecuado para pilotos en comercios con hardware modesto.

## Benchmarks y rendimiento
Evaluación sobre un benchmark OOD estrictamente held-out de N=200 transcripciones con nombres de cliente, catálogos y plantillas 100% disjuntos del entrenamiento. Métricas deterministas en Python.

Métricas globales:

| Modelo | Params | Esquema JSON estricto | Precisión tipo transacción | Ítems y fracciones | Aritmética del libro | Coincidencia exacta extremo a extremo |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-2B (base, zero-shot) | 2B | 28,5% | 57,0% | 25,5% | 27,0% | 9,0% |
| Qwen/Qwen3.5-9B (4-bit, zero-shot) | 9B | 98,5% | 87,0% | 83,5% | 84,5% | 62,5% |
| KiranaStruct-2B (LoRA) | 2B | 99,5% | 79,5% | 83,0% | 83,0% | 58,5% |
| Delta vs base 2B | — | +71,0% | +22,5% | +57,5% | +56,0% | +49,5% (6,5×) |

Coincidencia exacta por idioma:

| Modelo | Hinglish | Indian English | Tenglish |
|---|---:|---:|---:|
| Qwen/Qwen3.5-2B (base) | 4,5% | 21,2% | 1,5% |
| Qwen/Qwen3.5-9B | 65,7% | 83,3% | 38,8% |
| KiranaStruct-2B | 65,7% | 74,2% | 35,8% |

Coincidencia exacta por nivel de dificultad:

| Modelo | Ambiguo/sin precio | Fracciones indias | Pago parcial | Repago/devolución/reposición | Efectivo simple |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-2B (base) | 0,0% | 0,0% | 7,7% | 15,4% | 21,4% |
| Qwen/Qwen3.5-9B | 84,6% | 65,9% | 51,3% | 48,7% | 61,9% |
| KiranaStruct-2B | 79,5% | 68,3% | 46,2% | 38,5% | 59,5% |

Ganancia interna reportada por Adaption AutoScientist: +87,4%.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base Qwen3.5-2B en bfloat16 requiere aproximadamente 4-5 GB de VRAM solo para pesos, más memoria para el contexto y el adaptador LoRA (~44 MB). En cuantización de 4 bits podría reducirse a ~2 GB, aunque la model card no detalla cuantizaciones soportadas.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A100/H100 para despliegues en producción.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM en bfloat16 (no confirmado por el autor).
- Opciones de despliegue: el autor documenta carga con transformers + PEFT (AutoModelForImageTextToText + PeftModel) y generación con model.generate. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, requiere fusionarlo o servirlo con soporte PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Coincidencia exacta E2E | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| KiranaStruct-2B | 2B (LoRA) | No disponible | 58,5% | Apache 2.0 | Hugging Face (coding1701/KiranaStruct-2B) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 9,0% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible | 62,5% | No disponible en la información | Hugging Face |

KiranaStruct-2B supera al base Qwen3.5-2B en todas las métricas y se acerca al Qwen3.5-9B (4,5× más parámetros) en coincidencia exacta global, superándolo en esquema JSON estricto y fracciones indias, e igualándolo en Hinglish.

## Limitaciones y advertencias
- Diseñado específicamente para transcripciones de voz de comercio minorista indio en un solo turno; fuera de ese dominio su rendimiento no está garantizado.
- Riesgo de alucinación reducido en precios ausentes gracias al campo needs_clarification, pero el modelo puede seguir produciendo ítems o cifras incorrectas en transcripciones muy ruidosas.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con datos sintéticos puede no reflejar toda la variabilidad dialectal real.
- Limitaciones de idioma: cubre en, hi, te y sus mezclas (Hinglish, Tenglish), pero no otros idiomas indios ni variantes regionales no representadas en el dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse al desplegar.
- Caveat de producción: el adaptador requiere cargar el base con AutoModelForImageTextToText y PEFT; la carga incorrecta (por ejemplo, con AutoModelForCausalLM) puede impedir que los 192 tensores LoRA se adhieran correctamente.
- La información sobre longitud de contexto, cuantizaciones y requisitos de hardware no está publicada por el autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/coding1701/KiranaStruct-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma de entrenamiento: Adaption Labs (AutoScientist), sin URL directa en la información proporcionada
- Challenge: Adaptive Intelligence Challenge (Adaption × HackCulture), sin URL directa en la información proporcionada
