# decido-ai/decido-text-4b

## Resumen

Decido-Text-4B es un modelo de lenguaje especializado en extracción de información estructurada, clasificación y selección de llamadas a herramientas (tool calling), desarrollado por decido-ai. Parte del modelo base Qwen/Qwen3-4B-Instruct-2507 mediante fine-tuning y su objetivo es resolver un problema muy concreto: convertir texto libre en JSON con un formato predefinido, ya sea mediante plantillas, JSON Schema o modelos de Pydantic, garantizando que la salida siempre cumpla el esquema solicitado gracias a decodificación restringida.

El modelo tiene 4.022.468.096 parámetros y una ventana de contexto configurable de hasta 128k tokens (32k por defecto en portátil). Su propuesta diferencial frente a modelos generalistas es que cada campo extraído incluye una confianza calibrada, las cadenas copiadas del texto original incluyen posiciones de inicio y fin, y las etiquetas de clasificación devuelven una distribución completa de probabilidades en lugar de un muestreo.

Es relevante ahora porque demuestra que un modelo de 4B, ejecutable en un portátil con 4 GB en cuantización de 8 bits, puede acercarse a modelos frontera en tareas de clasificación y extracción de entidades, manteniendo los datos en local. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k por defecto; hasta 128k configurable (n_ctx=131072) |
| Tipos de cuantizacion | GGUF de 8 bits (4 GB); pesos bf16 para GPU NVIDIA; safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del transformer decoder-only Qwen3-4B-Instruct-2507. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica principal no reside en la arquitectura sino en el sistema de inferencia: decodificación restringida (constrained decoding) que fuerza que la salida cumpla siempre el esquema JSON solicitado, con una tasa de JSON válido del 100 % según el autor.

Además, el modelo produce probabilidades calibradas por etiqueta, con un error de calibración esperado (ECE) de 0,01 a 0,03 en los cuatro conjuntos de clasificación evaluados, frente al 0,07–0,32 del modelo base. También devuelve posiciones de inicio y fin para los valores de texto copiados literalmente del input, lo que permite trazabilidad de la extracción.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Extracción de información estructurada: rellena plantillas JSON, JSON Schema o modelos Pydantic a partir de texto libre (facturas, correos, contratos, transcripciones).
- Clasificación de texto con etiquetas personalizadas y distribución de probabilidades calibrada por etiqueta.
- Tool calling / function calling con verificación AST oficial (BFCL).
- Extracción de entidades con posiciones de inicio y fin en el texto original y marca de copiado literal.
- Manejo de contexto largo: localización de un dato concreto en ventanas de 8k, 32k, 64k y 100k tokens.
- Soporte de campos anidados, listas de objetos y enumeraciones en los esquemas de salida.
- Capacidad multilingüe limitada: el modelo declara únicamente inglés.

## Casos de uso

- Procesamiento de facturas y recibos: extraer número de factura, cliente, importes, moneda y líneas de detalle a partir de documentos escaneados o texto OCR, con confianza por campo para enrutar casos dudosos a revisión humana.
- Clasificación de tickets de soporte: asignar categorías como reembolso, sustitución o información con probabilidades calibradas, lo que permite umbrales de derivación automática.
- Extracción de cláusulas contractuales: identificar obligaciones, fechas y partes en contratos (evaluado sobre CUAD) para alimentar sistemas de gestión documental.
- Enrutamiento de llamadas a herramientas en asistentes: seleccionar la función correcta y rellenar sus argumentos a partir de la conversación, integrándose en agentes con múltiples APIs.
- Procesamiento de correos electrónicos: extraer remitente, intención, entidades y datos de contacto para clasificación y automatización de bandejas de entrada.
- Análisis de transcripciones de atención al cliente: extraer motivos de contacto, productos mencionados y resoluciones para informes de calidad.
- Extracción de entidades en dominios especializados (CrossNER) para pipelines de enriquecimiento de datos.
- Procesamiento local y privado: al ejecutarse en portátil con 4 GB, permite tratar datos sensibles sin enviarlos a la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de test no vistos en entrenamiento, en bf16 sobre GPU con vLLM:

| Conjunto de test (items) | Decido-Text-4B | Qwen3-4B-Instruct (base) |
|---|---:|---:|
| Banking77 intents (2.000) | 0.845 | 0.660 |
| CLINC150 intents, incl. out-of-scope (2.000) | 0.900 | 0.725 |
| MASSIVE intents (2.000) | 0.867 | 0.708 |
| Bitext support categories (1.000) | 0.915 | 0.926 |
| CORD receipts (100) | 0.892 | 0.533 |
| SROIE receipts (347) | 0.923 | 0.860 |
| CrossNER entities (2.000) | 0.729 | 0.540 |
| CUAD contract clauses (416) | 0.409 | 0.255 |
| Documentos de negocio held-out (500) | 0.960 | 0.959 |
| BFCL tool calls (1.000) | 0.916 | 0.937 |
| Localizar un dato en 8k / 32k / 64k / 100k tokens (100 cada uno) | 0.998 / 0.963 / 0.937 / 0.913 | 0.998 / 0.888 / 0.837 / 0.748 |

Comparación con modelos frontera sobre 100 items aleatorios por conjunto (ruido de muestreo de ±5–10 puntos):

| Conjunto (100 items) | Decido-Text-4B | Claude Opus 5.5 | GPT-6.2-sol | Gemini-4-argon |
|---|---:|---:|---:|---:|
| Banking77 | 0.850 | 0.860 | 0.900 | 0.910 |
| Bitext | 0.930 | 1.000 | 0.960 | 1.000 |
| CLINC150 | 0.880 | 0.930 | 0.930 | 0.980 |
| MASSIVE | 0.940 | 0.930 | 0.930 | 0.950 |
| CORD receipts | 0.888 | 0.939 | 0.952 | 0.964 |
| SROIE receipts | 0.917 | 0.932 | 0.910 | 0.955 |
| CrossNER entities | 0.749 | 0.808 | 0.783 | 0.823 |
| CUAD contract clauses | 0.514 | 0.562 | 0.475 | 0.559 |
| BFCL tool calls | 0.970 | 0.980 | 0.900 | 0.990 |
| Media classify | 0.900 | 0.930 | 0.930 | 0.960 |
| Media extract (4 conjuntos) | 0.767 | 0.810 | 0.780 | 0.825 |

## Requisitos de hardware

- VRAM estimada: 4 GB en GGUF de 8 bits; pesos bf16 para GPU NVIDIA (aproximadamente 8 GB para los 4.022 millones de parámetros).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB para bf16; A100 o H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) usando bf16; en 8 bits, en equipos con 4 GB.
- Ejecución en Mac: usa la GPU de Apple por defecto o CPU con `device="cpu"`.
- Windows: requiere WSL2.
- Contexto extendido: `n_ctx=131072` necesita unos 20 GB adicionales de RAM.
- Opciones de despliegue: vLLM (configuración publicada de los benchmarks), llama.cpp y GGUF para ejecución local, librería `decido-ai` (pip) para la interfaz de extracción, clasificación y tool calling.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Decido-Text-4B | 4.022 M | 32k por defecto, 128k configurable | Apache 2.0 | Salida estructurada, clasificación, tool calling |
| Qwen3-4B-Instruct-2507 | 4.000 M aprox. | no disponible en la informacion | Apache 2.0 | Modelo generalista base |
| Modelos frontera (Claude Opus 5.5, GPT-6.2-sol, Gemini-4-argon) | no disponible | no disponible | propietaria | Uso general, referencia en los benchmarks del autor |

Frente a su modelo base, Decido-Text-4B mejora de forma clara en clasificación (por ejemplo, Banking77 pasa de 0.660 a 0.845) y en extracción (CORD de 0.533 a 0.892), aunque ligeramente por debajo en BFCL (0.916 frente a 0.937). Frente a los modelos frontera, queda a 3–6 puntos de media en clasificación y extracción, con resultados equivalentes en MASSIVE, CUAD y BFCL.

## Limitaciones y advertencias

- El modelo declara únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- El contexto por defecto es de 32k tokens; ampliarlo a 128k requiere unos 20 GB adicionales de RAM.
- En CUAD (cláusulas contractuales) el rendimiento absoluto es bajo (0.409 en el test de 416 items), por lo que no es fiable para extracción contractual compleja sin revisión humana.
- En BFCL queda ligeramente por debajo del modelo base (0.916 frente a 0.937), por lo que el fine-tuning no mejora el tool calling respecto al original.
- No se detalla la composición del dataset de entrenamiento ni los posibles sesgos heredados de Qwen3-4B-Instruct-2507.
- Riesgo de alucinación inherente a los modelos de lenguaje: aunque la decodificación restringida garantiza JSON válido, no garantiza que los valores extraídos sean correctos; las confianzas por campo deben usarse para filtrar.
- La model card indica `inference: false` en los metadatos, aunque el autor publica instrucciones de uso mediante la librería `decido-ai`.
- Requiere la librería `decido-ai>=1.6.0` para la interfaz de extracción, clasificación y tool calling; el uso con transformers puro no está documentado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-text-4b
- Documentación: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
