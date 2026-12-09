# massaindustries/custode-mixed-ministral3-8b-lora-cal3

## Resumen

Il Custode es un adaptador LoRA entrenado sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por massaindustries para la competición White Circle Halo (pista `ft-mistral`). El modelo aborda un problema muy concreto en entornos empresariales: la lectura de registros sucios (facturas escaneadas u ocluidas, líneas de log en bruto, filas de CSV malformadas, resolución de nombres de proveedor y triaje entre campos) y la emisión de un valor canónico por campo acompañado de una confianza calibrada, o `null` para abstenerse.

El objetivo declarado es atacar el modo de fallo `false-success`: un valor incorrecto pero emitido con alta confianza que acaba llegando al ERP. Para ello se entrena con Halo (SFT-VLM estándar sin modificar) sobre el dataset `massaindustries/custode-mixed-sft`, una única época y 479 pasos, con una pérdida de entrenamiento final de 0,09311 sobre una GPU H200.

La relevancia del artefacto está en su métrica de calibración: en el conjunto `massaindustries/custode-mixed-eval`, con tres semillas, alcanza una cobertura de 0,669470 bajo un presupuesto de error silencioso del 1 %, frente a 0,000164 del modelo base. Es, según el autor, un artefacto de investigación y no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Ministral-3-8B-Instruct) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el adaptador no incluye cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only de 8.000 millones de parámetros. El entrenamiento se realizó con Halo, descrito por el autor como SFT-VLM estándar sin modificaciones, sobre el dataset `massaindustries/custode-mixed-sft` (revisión `37d14699`), durante una época y 479 de 479 pasos, con una pérdida de entrenamiento de 0,09311. El cómputo empleado fue una única GPU H200 (job `6b1871516c85904311529695`).

La innovación técnica no reside en la arquitectura, sino en la política enseñada: el modelo aprende a emitir, por cada campo, un valor canónico con una confianza calibrada o una abstención explícita (`null`). Según el autor, esa política proviene de un motor de corrupción determinista y no de muestras reales de un ERP en producción, lo que condiciona su validez fuera del entorno de la competición.

## Capacidades

- Extracción de campos estructurados a partir de registros empresariales sucios: facturas escaneadas u ocluidas, líneas de log en bruto y filas de CSV malformadas.
- Resolución de nombres de proveedor y normalización a un valor canónico.
- Triaje entre campos (*cross-field triage*) para detectar incoherencias entre distintas fuentes del mismo registro.
- Calibración de confianza por campo, con abstención explícita (`null`) cuando la evidencia no es suficiente.
- Procesamiento de imágenes (VLM) para documentos escaneados, heredado del modelo base.
- Razonamiento multi-paso orientado a validación de registros, no a generación libre.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Validación de facturas en el ciclo de cuentas a pagar: el modelo lee la imagen escaneada, extrae número de factura, CIF del proveedor, base imponible y total, y devuelve `null` en los campos donde la confianza calibrada no alcanza el umbral, evitando que un valor erróneo llegue al ERP.
- Resolución de proveedores duplicados: ante variantes de nombre en registros de compras, el modelo propone una forma canónica y señala ambigüedad cuando dos candidatos compiten, lo que permite consolidar el maestro de proveedores con revisión humana solo en los casos dudosos.
- Limpieza de exportaciones CSV de sistemas legacy: normalización de filas con separadores inconsistentes, campos desplazados o codificaciones mixtas, con abstención en las filas que no puede interpretar con seguridad.
- Triaje de logs de aplicación: extracción de campos estructurados (timestamp, severidad, código de error, identificador de servicio) a partir de líneas no parseadas, marcando como `null` los campos ausentes en lugar de inferirlos.
- Enrutamiento a revisión humana: uso de la confianza calibrada como señal para decidir qué registros pasan automáticamente y cuáles se derivan a un operador, ajustando el umbral al presupuesto de error silencioso que tolere la organización.
- Auditoría de calidad de datos: ejecución del adaptador sobre un lote histórico para estimar la tasa de campos no conformes y detectar patrones de corrupción recurrentes en las fuentes de origen.
- Prototipado de pipelines de ingesta documental: al ser un adaptador LoRA de 0,2 GB sobre un base de 8B, permite experimentar con la política de abstención sin reentrenar el modelo completo.

## Benchmarks y rendimiento

| Metrica | Il Custode (LoRA cal3) | Modelo base |
|---|---|---|
| Cobertura con presupuesto de error silencioso del 1 % (media de 3 semillas) | 0,669470 | 0,000164 |
| Pérdida de entrenamiento final | 0,09311 | no aplica |

Evaluación realizada sobre `massaindustries/custode-mixed-eval` con el protocolo de un solo comando de la competición, semillas 0, 1 y 2 (job `6b1875086c85904311529da1`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base de 8B; en BF16 son aproximadamente 16 GB de pesos, más overhead de activaciones y caché KV. En cuantización de 4 bits del base, el conjunto cabría en torno a 5-6 GB, aunque el adaptador se publica en safetensors sin cuantizar.
- GPU recomendadas: H200 (la empleada en el entrenamiento), A100 80 GB o H100 para inferencia en BF16 sin compromisos. Una RTX 4090 de 24 GB es suficiente para el base en BF16 si se limita la longitud de contexto.
- Cabe en GPU de consumo: sí, con el base cuantizado a 4 u 8 bits en tarjetas de 16 GB o más (RTX 4080, 4090, A6000).
- Opciones de despliegue: vLLM o TGI para servir el base con el adaptador LoRA cargado en caliente; llama.cpp u Ollama si se fusiona y cuantiza el adaptador sobre el base. El autor proporciona un script de evaluación (`custode/eval_command.py`) que sirve como referencia de carga.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Il Custode (este) | 8B (LoRA) | no disponible | Extracción con abstención calibrada | no disponible | Hugging Face, 0 descargas |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | Instrucción general | no disponible | Hugging Face (Mistral) |
| Alternativas de extracción documental de 7-8B | no disponible | no disponible | VLM/OCR + LLM | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La política enseñada proviene de un motor de corrupción determinista, no de muestras reales de un ERP; el autor advierte explícitamente que un despliegue debe validarla contra sus propios validadores.
- Es un artefacto de investigación para una competición, no un sistema listo para producción.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y a la licencia del modelo base.
- Idiomas soportados no disponibles; el rendimiento fuera del dominio de entrenamiento (registros empresariales en el formato del dataset) es incierto.
- Longitud de contexto no disponible; no debe asumirse la del modelo base sin verificarla.
- Riesgo de alucinación residual: aunque el modelo está entrenado para abstenerse, la calibración se midió sobre un conjunto sintético y puede degradarse con distribuciones de datos distintas.
- Sesgos: no documentados en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, sin validación independiente por parte de la comunidad.
- El adaptador no incluye cuantizaciones publicadas; cualquier despliegue en GPU de consumo exige fusionar y cuantizar manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massaindustries/custode-mixed-ministral3-8b-lora-cal3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/massaindustries/custode-mixed-sft
- Dataset de evaluación: https://huggingface.co/datasets/massaindustries/custode-mixed-eval
