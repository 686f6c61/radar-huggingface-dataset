# heartandkarma/amber-fin-extract-1.5b

## Resumen

amber-fin-extract-1.5b es un modelo de extracción de datos estructurados desarrollado por heartandkarma, un ajuste fino (fine-tune) del modelo base Qwen2.5-1.5B-Instruct. Su función es convertir fragmentos ruidosos de extractos bancarios, confirmaciones de tarifas de transporte, facturas de transportistas y recibos comerciales en un único objeto JSON con importes expresados en céntimos enteros, sin prosa adicional, sin decimales como cadenas y sin partidas omitidas. Está pensado para pipelines de cuentas por pagar y auditoría de fletes que deben cuadrar al céntimo.

El modelo tiene 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) y se distribuye bajo licencia Apache-2.0. Se entrenó mediante LoRA sobre las proyecciones lineales del modelo base, con datos 100% sintéticos y de sala limpia (clean-room), y está especializado en cuatro familias de documentos con esquemas fijos. Es relevante porque demuestra que un modelo pequeño puede alcanzar una consistencia aritmética perfecta en una tarea de extracción acotada, algo que el modelo base no logra de forma fiable.

La propuesta de valor es la determinación: el modelo no genera explicaciones ni texto libre, sino que copia los valores correctos en las claves correctas bajo esquemas predefinidos y garantiza la coherencia interna de los totales. Está disponible en formato transformers (safetensors) y en cuantizaciones GGUF para su uso con Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max len 1024) |
| Tipos de cuantización | bf16 (original), GGUF Q4_K_M (~1,0 GB), GGUF Q8_0 (~1,6 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2. Sobre él se aplicó un ajuste fino con LoRA de rango 16 y alpha 32 sobre todas las proyecciones lineales, en precisión bf16, durante 2,0 épocas, con tasa de aprendizaje 0,0002 y longitud máxima de 1024 tokens, utilizando una única GPU NVIDIA L4. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO; el método declarado es exclusivamente ajuste supervisado con LoRA.

Los datos de entrenamiento provienen del dataset heartandkarma/amber-fin-extract-2k, 100% sintético y de sala limpia, con licencia Apache-2.0. El modelo fue entrenado sobre exactamente cuatro familias de documentos con esquemas fijos: bank_statement, freight_rate_confirmation, carrier_invoice y commercial_receipt. La cadena del esquema forma parte del prompt y debe mantenerse literal para que el conjunto de claves coincida. La innovación destacable no es arquitectónica sino de formato de salida: todos los importes se emiten como enteros en céntimos y el modelo aprende a garantizar la coherencia aritmética interna (por ejemplo, apertura + suma de transacciones == cierre).

## Capacidades

- Extracción de documentos a JSON estricto: convierte texto OCR ruidoso en un único objeto JSON válido.
- Importes en céntimos enteros: evita decimales en coma flotante y cadenas numéricas.
- Cuadre aritmético: mantiene consistencia interna de totales (opening + Σtx == closing, linehaul + fuel + Σaccessorials == total, Σlines == subtotal, subtotal + tax + tip == total).
- Cuatro esquemas de documento: bank_statement, freight_rate_confirmation, carrier_invoice y commercial_receipt.
- Salida determinista: recomendado decodificar con do_sample=False.
- Sin prosa: responde únicamente con JSON, sin texto adicional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Conciliación de cuentas por pagar: el modelo extrae transacciones de extractos bancarios con importes en céntimos y tipos (débito/crédito), permitiendo cuadrar apertura y cierre automáticamente en pipelines contables.
- Auditoría de fletes: convierte confirmaciones de tarifas de transporte en JSON con linehaul, recargo de combustible y accesorios, facilitando la verificación de que la suma coincide con el total facturado.
- Procesamiento de facturas de transportistas: extrae número de factura, referencia de carga, fechas y partidas con importes enteros para su integración en sistemas de gestión de facturas.
- Digitalización de recibos comerciales: transforma tickets y recibos en objetos JSON con partidas, cantidades, precios unitarios y totales, listos para contabilidad de gastos.
- Validación previa a la contabilización: el modelo sirve como paso de normalización que garantiza coherencia aritmética antes de publicar asientos, reduciendo errores de redondeo.
- Automatización en local con Ollama: gracias a las cuantizaciones GGUF (Q4_K_M ~1,0 GB), puede desplegarse en una estación de trabajo o servidor modesto para extracción de documentos en lote sin depender de la nube.
- Integración en pipelines de CI/CD de datos: al devolver siempre JSON válido y determinista, puede encadenarse en procesos automatizados de validación de esquemas y pruebas de regresión de extracción.

## Benchmarks y rendimiento

Resultados en un conjunto de evaluación retenido de 250 documentos con diseños no vistos en entrenamiento (layout-disjoint):

| Modelo | JSON válido | Coincidencia exacta de documento | Cuadre al céntimo | F1 de campos |
|---|---|---|---|---|
| Qwen/Qwen2.5-1.5B-Instruct (base) | 99,6% | 36,0% | 42,0% | 0,8298 |
| amber-fin-extract-1.5b | 100,0% | 100,0% | 100,0% | 1,0000 |
| amber-fin-extract-1.5b Q4_K_M GGUF (muestra de 24 docs) | 100,0% | 100,0% | 100,0% | 1,0000 |

Por familia de documento, el modelo ajustado obtiene una tasa de coincidencia exacta de 1,0 en bank_statement, carrier_invoice, commercial_receipt y freight_rate_confirmation. El autor advierte que los valores de referencia aparecen literalmente en cada documento y que los cuatro esquemas son estrechos y fijos, por lo que la puntuación perfecta refleja la capacidad de copiar los números correctos en las claves correctas bajo diseños no vistos, no un rendimiento del 100% en documentos reales con dígitos dañados, escritura manual, sellos o tablas de varias páginas.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,1 GB de pesos, por lo que cabe en GPUs de consumo con 6-8 GB o más.
- VRAM estimada con GGUF Q4_K_M (~1,0 GB): apta para GPUs de consumo modestas e incluso CPU.
- VRAM estimada con GGUF Q8_0 (~1,6 GB): también apta para GPUs de consumo.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para despliegues de alto rendimiento; RTX 4090 y GPUs de consumo para inferencia individual.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-6 GB de VRAM en cuantizaciones GGUF, y en torno a 4 GB en bf16.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/heartandkarma/amber-fin-extract-1.5b-GGUF:Q4_K_M`), transformers con safetensors, llama.cpp mediante GGUF, y text-generation-inference (el modelo declara compatibilidad con endpoints).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Coincidencia exacta (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amber-fin-extract-1.5b | 1,54 B | no disponible (entrenado a 1024) | 100,0% | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32 768 (modelo base estándar) | 36,0% | Apache-2.0 | Hugging Face |
| amber-fin-extract-1.5b Q4_K_M GGUF | 1,54 B | no disponible | 100,0% (muestra de 24 docs) | Apache-2.0 | Hugging Face, Ollama |

No se dispone de datos de otros modelos especializados en extracción de documentos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrenó con datos 100% sintéticos, lo que puede no reflejar la distribución de documentos reales.
- Riesgo de alucinación: el autor advierte de una caída significativa del rendimiento en documentos reales con dígitos dañados, escritura manual, sellos o tablas de varias páginas; el benchmark perfecto no garantiza ese escenario.
- Limitación de contexto: entrenado con longitud máxima de 1024 tokens; documentos más largos pueden truncarse o degradar la extracción.
- Limitación de idioma: solo inglés.
- Esquemas fijos: el modelo solo cubre cuatro familias de documentos; la cadena del esquema debe mantenerse literal para que las claves coincidan.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor recomienda volver a ejecutar la validación aritmética antes de publicar resultados.
- Caveat para producción: la puntuación perfecta del benchmark se obtuvo con valores de referencia renderizados literalmente en los documentos y esquemas estrechos; conviene validar con documentos reales antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b
- Cuantizaciones GGUF: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Métricas de evaluación: eval_metrics.json (en el repositorio del modelo)
