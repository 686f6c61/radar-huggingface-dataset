# kjkhkj/documind-ai-extractor

## Resumen

DocuMind AI Extractor es un adaptador LoRA publicado por el usuario kjkhkj sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, orientado a la extraccion estructurada de informacion a partir de documentos financieros como facturas, recibos y ordenes de compra. El adaptador recibe texto bruto procedente de OCR (incluido OCR ruidoso y escrituras no latinas) y devuelve un unico objeto JSON con campos de proveedor, cliente, fechas, moneda, lineas de detalle y totales, junto con campos de validacion como `missing_fields`, `is_arithmetically_consistent`, `inconsistency_type` y `confidence`.

El modelo se presenta como una solucion de extraccion "basada en evidencia", con una regla de entrenamiento explicita: usar `null` para campos ausentes en lugar de inventar valores. Esta orientacion resulta relevante para pipelines de automatizacion documental donde la trazabilidad y la deteccion de inconsistencias aritmeticas son criticas. El adaptador ocupa aproximadamente 0,1 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen2.5-1.5B-Instruct: ~1.500 millones; adaptador LoRA r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 7 idiomas en entrenamiento: en, es, fr, de, pt, hi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5, mediante LoRA con rango 16 y alpha 32 aplicado a todas las proyecciones lineales. El entrenamiento se realizo sobre un subconjunto de aproximadamente 500 ejemplos, durante 1 epoca, con learning rate 2e-4, scheduler coseno y precision bf16, en una GPU RTX 5050 Laptop. El pipeline de entrenamiento emplea Adaption Adaptive Data y AutoScientist, segun se indica en el repositorio del autor.

Los datos de entrenamiento consisten en 4.000 documentos sinteticos generados de forma procedural (7 idiomas: ingles, espanol, frances, aleman, portugues, hindi y arabe; 3 tipos de documento), con semilla reproducible 20261219 (`src/data/generate_dataset.py`). La generacion sintetica y el diseno de las reglas de salida (uso de `null`, campos de validacion aritmetica y de confianza) constituyen la innovacion principal del adaptador, mas que cambios arquitectonicos sobre el modelo base.

## Capacidades

- Extraccion estructurada a JSON de facturas, recibos y ordenes de compra a partir de texto bruto.
- Tolerancia a OCR ruidoso y a escrituras no latinas (incluye arabe e hindi en el conjunto de entrenamiento).
- Normalizacion de fechas a formato ISO.
- Deteccion de campos ausentes mediante `missing_fields` y uso de `null` en lugar de valores inventados.
- Validacion aritmetica de totales e identificacion del tipo de inconsistencia (`is_arithmetically_consistent`, `inconsistency_type`).
- Campo de confianza (`confidence`) por extraccion.
- Capacidad multilingue limitada a los 7 idiomas del conjunto de entrenamiento.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de cuentas por pagar: el modelo extrae proveedor, importe total, moneda y lineas de detalle de facturas recibidas por correo, y el campo `is_arithmetically_consistent` permite marcar automaticamente documentos con totales incoherentes antes de enviarlos a aprobacion.
- Procesamiento de recibos de gastos: integrado tras un motor OCR, convierte tickets y recibos en registros JSON normalizados con fechas ISO, facilitando la conciliacion contable y el reembolso de gastos.
- Digitalizacion de ordenes de compra en entornos ERP: el adaptador transforma texto de ordenes de compra en estructuras JSON que pueden mapearse directamente a campos del ERP, usando `missing_fields` para generar alertas de datos incompletos.
- Extraccion multilingue en comercio internacional: al cubrir siete idiomas, permite procesar facturas en espanol, frances, aleman, portugues, arabe o hindi con un unico modelo, reduciendo la necesidad de pipelines especificos por idioma.
- Auditoria y control de calidad documental: el campo `confidence` y la deteccion de inconsistencias aritmeticas permiten priorizar revision humana solo en los documentos con baja confianza o totales inconsistentes.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 1.5B, puede ejecutarse en GPU de consumo (el autor lo entreno en una RTX 5050 Laptop), lo que facilita pruebas de concepto de extraccion documental sin infraestructura dedicada.
- Enriquecimiento de bases de datos documentales: el JSON de salida puede almacenarse en bases de datos o motores de busqueda para habilitar consultas estructuradas sobre un corpus de documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que existe una evaluacion sobre un split de test de 500 documentos con semillas disjuntas, con metricas de P/R/F1 por campo, exact match, validez JSON, precision de consistencia aritmetica, F1 de campos ausentes y tasa de alucinacion, pero los valores concretos no se incluyen en la informacion proporcionada (se remite a `artifacts/eval_*.json` en el repositorio de GitHub y a ficheros de benchmark en Kaggle).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 1.5B, la inferencia en bf16 requiere del orden de 3-4 GB de VRAM, y en cuantizacion de 4 bits podria reducirse por debajo de 2 GB (estimacion orientativa, no confirmada en la documentacion).
- GPU recomendadas: el autor entreno el adaptador en una RTX 5050 Laptop, lo que indica que el modelo cabe en GPU de consumo; para produccion se podria usar cualquier GPU con al menos 4 GB de VRAM en bf16.
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en RTX 5050 Laptop.
- Opciones de despliegue: el uso de referencia es mediante `peft` y `transformers` (cargando el modelo base Qwen2.5-1.5B-Instruct y el adaptador LoRA); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo de la familia Qwen2.5 es plausible su conversion a GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocuMind AI Extractor (este) | Base 1.5B + LoRA | No disponible | Extraccion documental JSON con validacion aritmetica | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct (base) | ~1.5B | No disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| Alternativas especializadas de extraccion documental | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de extraccion documental en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con documentos sinteticos: los escaneos reales pueden requerir preprocesamiento OCR adicional y el rendimiento puede degradarse respecto al conjunto sintetico.
- Las fechas se normalizan a ISO y las fechas ambiguas se resuelven por convencion, lo que puede introducir errores en documentos con formatos de fecha poco habituales.
- El autor advierte explicitamente de que el modelo no sustituye la revision humana en documentos financieros.
- Cobertura linguistica limitada a los 7 idiomas del entrenamiento; otros idiomas no estan soportados de forma fiable.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion ni validacion independiente.
- Riesgo de alucinacion mitigado por diseno (regla de usar `null`), pero no eliminado; la model card menciona una metrica de tasa de alucinacion sin valores publicados en la informacion disponible.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia mas alla de Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/kjkhkj/documind-ai-extractor
- GitHub: https://github.com/Sreevalli20/documind-ai
- Dataset (Kaggle): indicado como "added on release", sin enlace disponible en la informacion proporcionada
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
