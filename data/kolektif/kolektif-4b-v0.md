# kolektif/kolektif-4b-v0

## Resumen
Kolektif-4B v0 es un ajuste fino por LoRA de Qwen3-VL-4B-Instruct (Alibaba, 4B parámetros, licencia Apache-2.0) desarrollado por Kolektif AI. Su objetivo no es la visión generalista, sino dos tareas muy acotadas para el contexto indonesio: convertir fotos de recibos de pequeños comercios (UMKM) en un JSON estricto que reconcilia («nota v2») y responder preguntas fiscales únicamente con citas al texto normativo que las respalda, o abstenerse si no hay base.

El modelo se distribuye como dos adaptadores LoRA separados sobre la misma base: uno «reader» (visión + lenguaje, rango 8, 19,7M de parámetros entrenables, el 0,44%) y uno «tax» (solo texto, rango 16, 33,0M, el 0,74%). Ambos se entrenaron con QLoRA y supervisión pura, sin RL ni optimización de preferencias, en una única GPU A10G de 24 GB.

Su relevancia radica en la métrica que propone el autor: Kolektif Grade en NotaBench, que no mide similitud de texto sino si la cuenta cuadra. Según la model card, pasa de 34,0% en validación / 15,5% en test con la base a 68,0% / 52,0% con el adaptador reader, y la citación correcta en Kolektif-Tax-Eval sube del 26,9% al 53,8% manteniendo un 95,0% de rechazo en preguntas sin base documental.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) base Qwen3-VL-4B-Instruct; ajuste fino con PEFT/LoRA |
| Parametros totales | ~4B en el modelo base; adaptadores: 19,7M (reader) y 33,0M (tax) entrenables |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | 3.072 tokens en entrenamiento del reader; 640 tokens en entrenamiento del tax. Contexto máximo del base: no disponible en la información proporcionada |
| Tipos de cuantizacion | Base en 4 bits durante el entrenamiento (QLoRA, cómputo bf16); cuantizaciones de inferencia publicadas: no disponible |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); repo de 0,2 GB |

## Arquitectura y entrenamiento
El punto de partida es Qwen3-VL-4B-Instruct, un modelo vision-language transformer causal. Kolektif no altera la arquitectura: entrena dos adaptadores LoRA independientes con QLoRA (base cuantizada a 4 bits, cómputo en bf16, gradient checkpointing, AdamW-8bit, weight decay 0,001, schedule lineal, semilla 3407). El reader adapta capas de visión y lenguaje (rango 8, alpha 8, dropout 0,0, LR 2e-4 con 10 pasos de warmup, batch efectivo 8, 600 pasos, 52 minutos en una g5.xlarge spot, pérdida final 0,062). El tax adapta solo capas de lenguaje (rango 16, alpha 16, LR 2e-4 con 20 pasos de warmup, batch efectivo 16, 690 pasos, 817 s en una A10G, pérdida final 0,82).

Los datos del reader combinan 800 recibos de CORD-v2 (CC BY 4.0) reencodificados a JPEG con lado largo de 1024 px y calidad 82, más 1.600 degradaciones sintéticas de foto de móvil (inclinación, desenfoque, brillo, contraste, recorte, JPEG), hasta 2.400 filas; no hay recibos reales de comercios en el conjunto. Los datos del tax son 5.513 filas: 5.197 pares pregunta-respuesta fundamentados sobre 2.571 fragmentos de normativa indonesia más 316 filas de rechazo, con temas de rechazo filtrados por doble puerta (ausencia del corpus y Jaccard de tokens inferior a 0,55 frente a cualquier pregunta de evaluación). La grid de búsqueda del reader sobre rango y épocas es plana: siete brazos sintonizados ocupan 48,0–52,0% en test, y los adaptadores no se componen al fusionarlos (el reader mantiene 66,0/50,5, pero la citación fiscal cae al 43,1%).

## Capacidades
- Extracción estructurada de recibos: de una foto a JSON con el contrato «nota v2» (merchant, date, total, paid, payment_method, discount, tax, service, items[desc, qty, uom, unit_price, sub], notes) con importes en rupias enteras.
- Reconocimiento de unidades de medida impresas (uom) sin confundirlas con precios.
- Arithmética propuesta y verificada por reglas externas: `contract.py` recalcula qty × unit_price, suma líneas y comprueba contra el total ± descuento/impuesto/servicio; un recibo que no cuadra se marca, nunca se corrige en silencio.
- Respuesta fiscal fundamentada: se le muestra el top-3 de fragmentos recuperados con BM25 y debe responder solo con ellos, citando [DOKUMEN, Pasal X].
- Abstención explícita: responde `TIDAK ADA DASAR` cuando el contexto no contiene la respuesta.
- Soporte para dos tareas en un único despliegue mediante intercambio de adaptador (swap).
- Capacidad visual general del base (Qwen3-VL) heredada, aunque no es el objetivo del ajuste.
- No hay evidencia de entrenamiento en tool calling, uso de agentes ni razonamiento multi-paso; no disponible.

## Casos de uso
- Digitalización de libros de caja de pequeños comercios: el comerciante fotografía el recibo y el adaptador reader devuelve un JSON con líneas y totales que el motor de reglas valida, lo que aporta una contabilidad mínima a negocios que hoy no tienen estados financieros.
- Predeclaración fiscal asistida para UMKM: con el adaptador tax, el sistema recupera con BM25 tres fragmentos normativos y el modelo responde con la cita de documento y artículo o se niega, evitando respuestas fiscales inventadas.
- Auditoría y conciliación de gastos: al exigir que el total reconcilie con las líneas (tolerancia según descuento, impuesto y servicio), las facturas mal leídas quedan marcadas en lugar de propagar errores a los cierres.
- Integración en aplicaciones de gestión para pymes indonesias: el contrato JSON fijo y la salida en rupias enteras permiten encajar la salida directamente en un esquema de base de datos sin postprocesado frágil.
- Atención al contribuyente con trazabilidad: en un chat de soporte, el rechazo del 95,0% en preguntas sin base documental evita alucinaciones en una materia donde la cita es obligatoria.
- Despliegue en hardware modesto: con dos adaptadores pequeñas sobre una base de 4B cabe un servicio on-premise para cooperativas o cámaras de comercio con GPUs de 24 GB.
- Evaluación comparativa de lectura de recibos: NotaBench y su métrica Kolektif Grade sirven como banco de pruebas para medir si un modelo cierra la cuenta, no solo si transcribe bien.

## Benchmarks y rendimiento
| Benchmark | Metrica | Modelo base | Kolektif-4B v0 (adaptador) | Notas |
|---|---|---|---|---|
| NotaBench | Kolektif Grade validación | 34,0% | 68,0% | Reader |
| NotaBench | Kolektif Grade test | 15,5% | 52,0% | Reader; banda de cuatro semillas 47,5–52,0 en split de 200 recibos |
| NotaBench | Kolektif Grade test (checkpoint fusionado) | — | 66,0% validación / 50,5% test | Reader fusionado con tax |
| Kolektif-Tax-Eval | Citación correcta de documento y artículo | 26,9% | 53,8% | Adaptador tax |
| Kolektif-Tax-Eval | Rechazo en preguntas sin respuesta | — | 95,0% | Adaptador tax |
| Kolektif-Tax-Eval | Citación correcta con adaptadores fusionados | — | 43,1% | Resultado negativo medido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La grid rango × épocas del reader ocupa 48,0–52,0% en test; una época rinde unas tres décimas por debajo (en puntos porcentuales) y el rango no es palanca.

## Requisitos de hardware
- Entrenamiento: una A10G de 24 GB por adaptador (reader en g5.xlarge spot, 52 minutos; tax en 817 s); base cuantizada a 4 bits con bf16 y gradient checkpointing.
- Inferencia: el peso base de 4B en bf16 exige aproximadamente 8–9 GB de VRAM más margen para activaciones y la imagen; en cuantización de 4 bits se puede estimar en torno a 3–4 GB, dato no confirmado en la información disponible. Los adaptadores ocupan 0,2 GB en total en el repo.
- GPU de consumo: por tamaño, debe caber en tarjetas de 8 GB en cuantización de 4 bits y en tarjetas de 12–16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) en bf16 con margen; no hay cifras medidas publicadas.
- GPU de servidor: A10G, L4, A100, H100 o equivalentes para despliegues con varias concurrencias; el autor solo documenta A10G.
- Opciones de despliegue: la librería es PEFT, por lo que el patrón es cargar Qwen3-VL-4B-Instruct con `transformers` y montar el adaptador, intercambiándolo entre reader y tax. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponibles; el único dato de tiempo es el entrenamiento.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto entrenado | NotaBench test | Tax citation | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kolektif-4B v0 (kolektif) | ~4B (base) + 19,7M/33,0M adaptadores | 3.072 (reader) / 640 (tax) | 52,0% | 53,8% (rechazo 95,0%) | Apache-2.0 | Hugging Face, peft, 0,2 GB |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | Contexto del base: no disponible | 15,5% | 26,9% | Apache-2.0 | Hugging Face |
| Kolektif-4B v0 fusionado (checkpoint merged) | ~4B | — | 50,5% | 43,1% | Apache-2.0 | Resultado medido, no publicado |
| Otros VLM de 3–4B o lectores de recibos especializados | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los adaptadores no se componen: fusionarlos degrada la citación fiscal de 53,8% a 43,1%, de modo que hay que mantener dos adaptadores y hacer swap; un único despliegue no sirve ambas tareas simultáneamente.
- El reader se entrenó solo con CORD-v2 y degradaciones sintéticas: no hay ni un recibo real de comercio en los datos, así que el dominio de prueba son recibos indonesios reales de pymes.
- Los importes y las unidades son específicos de Indonesia (rupias enteras, unidades impresas locales); fuera de ese formato el contrato deja de ser válido.
- La evaluación de NotaBench es pequeña: 100 recibos de validación y 200 de test, con una banda de cuatro semillas de 47,5–52,0 puntos, por lo que las diferencias de uno o dos puntos no son significativas.
- El adaptador tax depende por completo de los tres fragmentos BM25 recuperados; si la recuperación falla, el modelo solo puede citar o negarse, y no se han reportado métricas de recuperación.
- Riesgo de alucinación bajo en el adaptador tax gracias al 95,0% de rechazo, pero medido solo sobre 20 ítems sin respuesta del conjunto de evaluación.
- El modelo solo propone la transacción: la corrección y la reconciliación dependen de `contract.py`; desplegarlo sin ese motor de reglas invalida la garantía de que la cuenta cuadra.
- El autor no reporta métricas estándar ni evaluación de sesgos; el idioma soportado se declara como id y en, sin datos de rendimiento en inglés.
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial, pero el modelo base hereda los términos y los avisos de Qwen3-VL-4B-Instruct.
- Repo muy reciente (creado el 27 de diciembre de 2026, 0 descargas y 0 likes): no hay evidencia de uso en producción ni de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kolektif/kolektif-4b-v0
- Organización Kolektif AI Labs: https://huggingface.co/kolektif
- Listado de modelos del autor: https://huggingface.co/kolektif/models
- Dataset NotaBench: https://huggingface.co/datasets/kolektif/notabench
- Dataset Kolektif-Tax-Eval: https://huggingface.co/datasets/kolektif/kolektif-tax-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper, blog y demo: no disponibles en la información proporcionada.
