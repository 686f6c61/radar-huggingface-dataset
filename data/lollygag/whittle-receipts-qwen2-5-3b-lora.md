# lollygag/whittle-receipts-qwen2.5-3b-lora

## Resumen

Whittle receipt intake es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario lollygag dentro del proyecto Whittle (etiquetado como "sovereign-ai"). Su proposito es muy concreto: convertir el texto OCR de un ticket de compra en un objeto JSON estructurado con cuatro campos (`total`, `subtotal`, `tax`, `n_items`). No es un modelo de proposito general, sino un ajuste fino especializado para una tarea de extraccion de informacion sobre el dataset publico CORD v2.

El adaptador se entrena con LoRA de rango 16 y alpha 32 sobre 400 tickets de entrenamiento de CORD v2, con perdida calculada unicamente sobre la completion (el JSON objetivo), en precision bf16 y durante 2 epocas (100 pasos, unos 2,5 minutos en una A10G). El resultado reportado por el autor es un exact match por campo de 0,955 sobre 50 tickets de test, ligeramente por encima de Claude Haiku (0,94) segun su propia evaluacion, aunque con un conjunto de test muy pequeno que el propio autor califica de indicativo.

La relevancia de esta ficha es acotada: se trata de un adaptador de 0,1 GB, sin descargas ni likes en el momento de la consulta, pensado para servir como modulo de ingesta de tickets en un pipeline mayor. Su interes tecnico esta en el coste de entrenamiento (aproximadamente 0,05 USD) y en la comparacion con modelos mucho mayores en una tarea de extraccion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen2.5-3B-Instruct tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (los tickets de CORD v2 estan mayoritariamente en ingles) |
| Licencia | other (el modelo base Qwen2.5-3B-Instruct usa Qwen Research licence; revisar sus terminos antes de uso comercial) |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El ajuste es un LoRA con rango 16 y alpha 32, tasa de aprendizaje 2e-4, 2 epocas y 100 pasos de entrenamiento en bf16 sobre una unica GPU A10G. La perdida se calcula solo sobre la completion, es decir, sobre el JSON objetivo, lo que concentra el aprendizaje en el formato de salida y evita que el modelo dedique capacidad a reproducir el texto OCR de entrada. La perdida final reportada es 0,009.

Los datos de entrenamiento son 400 tickets de train del dataset CORD v2 (licencia CC BY 4.0), usando las palabras OCR ya presentes en el dataset, de modo que el paso de OCR queda fuera del alcance del adaptador. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El repositorio incluye codigo de evaluacion, el split de datos y los logs en el repositorio de GitHub del proyecto.

## Capacidades

- Extraccion de campos estructurados de tickets: genera un JSON con `total`, `subtotal`, `tax` y `n_items` a partir del texto OCR de un ticket.
- Salida en formato JSON controlado, entrenada con perdida solo en la completion.
- Especializacion en un unico dominio (tickets de compra de CORD v2); no se documentan capacidades generales adicionales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dataset de entrenamiento es en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el adaptador no procesa imagenes, solo texto OCR.

## Casos de uso

- Digitalizacion de tickets en aplicaciones de finanzas personales: el adaptador recibe el texto OCR de un ticket y devuelve los cuatro campos clave en JSON, listo para insertar en una base de datos de gastos. Es adecuado por su precision reportada (0,955 de exact match por campo) y su bajo coste de inferencia al apoyarse en un modelo de 3B.
- Automatizacion de la contabilidad de gastos en pymes: integrado en un pipeline que hace OCR de los tickets y llama al adaptador para poblar un libro de gastos con total, subtotal, impuestos y numero de lineas.
- Servicio de extraccion de recibos como API interna: desplegable con vLLM (`--enable-lora`) sobre el modelo base, sirviendo multiples adaptadores LoRA en una misma instancia de GPU.
- Validacion y reconciliacion de tickets en procesos de reembolso: el JSON estructurado permite comparar el total del ticket con el importe declarado por el empleado y marcar discrepancias de forma automatica.
- Prototipado rapido de tareas de extraccion de informacion: el coste de entrenamiento (unos 0,05 USD en una A10G) y el tiempo (2,5 minutos) permiten reentrenar el adaptador con nuevos formatos de ticket o nuevos campos con muy poca inversion.
- Benchmark interno de modelos de extraccion: sirve como referencia barata frente a modelos propietarios como Claude Haiku o modelos mayores como Qwen2.5-7B en tareas de structured output sobre documentos.
- Ingesta de tickets en sistemas de gestion de flotas o gastos de viaje: al ser un adaptador pequeno (0,1 GB) se puede versionar y desplegar junto al modelo base en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 50 tickets de test de CORD v2, con exact match a nivel de campo:

| Modelo | Exact match por campo |
|---|---|
| Whittle receipts Qwen2.5-3B LoRA | 0,955 |
| Claude Haiku | 0,94 |
| Qwen2.5-7B 3-shot | 0,89 |
| Qwen2.5-7B con prompt de reglas | 0,915 |

El propio autor advierte que el conjunto de test es pequeno y que los resultados deben tratarse como indicativos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al apoyarse en Qwen2.5-3B-Instruct, el modelo base en bf16 requiere del orden de 6-7 GB de VRAM, y en cuantizacion de 4 bits puede caber en GPUs de consumo con 8 GB o mas (estimacion basada en el tamano del modelo base, no confirmada en la informacion proporcionada).
- GPU recomendadas: el autor entreno en una A10G; para inferencia es razonable cualquier GPU con al menos 8-16 GB de VRAM, aunque no se documentan recomendaciones oficiales.
- Cabe en GPU de consumo: probablemente si, en funcion de la cuantizacion del modelo base; no confirmado en la informacion disponible.
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules whittle=...`; tambien es posible cargarlo con `peft` y `transformers` como muestra el ejemplo de la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (exact match por campo en CORD v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whittle receipts Qwen2.5-3B LoRA | 3B (base) + adaptador LoRA | no disponible | 0,955 | other (base con Qwen Research licence) | Hugging Face, 0 descargas |
| Claude Haiku | no disponible | no disponible | 0,94 | propietaria | API de Anthropic |
| Qwen2.5-7B-Instruct (3-shot) | 7B | no disponible | 0,89 | Qwen Research licence (variante 7B) | Hugging Face |
| Qwen2.5-7B-Instruct (prompt de reglas) | 7B | no disponible | 0,915 | Qwen Research licence (variante 7B) | Hugging Face |

La comparacion se limita a la tarea de extraccion de tickets; no se dispone de datos para comparar en benchmarks generales.

## Limitaciones y advertencias

- Dominio muy restringido: solo extrae cuatro campos (`total`, `subtotal`, `tax`, `n_items`) de tickets similares a los de CORD v2; no esta pensado para otros documentos ni para otros campos.
- No incluye OCR: requiere que el texto de entrada ya este extraido; errores del OCR previo degradaran la extraccion.
- Conjunto de test de solo 50 tickets: la cifra de 0,955 es indicativa y puede no generalizar a tickets reales con formatos, idiomas o calidades de OCR distintas.
- Idiomas: el dataset de entrenamiento es en ingles; no se documenta soporte para tickets en castellano u otros idiomas.
- Licencia: el adaptador se publica como "other" y el modelo base usa la Qwen Research licence, cuyos terminos deben revisarse antes de cualquier uso comercial.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar importes o campos si el texto OCR es ambiguo; conviene validar la salida (por ejemplo, comprobar que `subtotal` + `tax` coincide con `total`).
- Sin descargas ni validacion externa: el repositorio no tiene descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a entradas adversariales.

## Enlaces

- Hugging Face: https://huggingface.co/lollygag/whittle-receipts-qwen2.5-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Repositorio del proyecto (codigo de evaluacion y logs): https://github.com/XAE-A-Xii/whittle
- Dashboard del proyecto: https://whittle-five.vercel.app
