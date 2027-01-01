# kalyan-ks/Robust-PII-Guard-Nano

## Resumen
Robust-PII-Guard-Nano es un modelo de clasificación de tokens (NER) especializado en detección y redacción de información personal identificable (PII), desarrollado por kalyan-ks. Se construye mediante fine-tuning del encoder Ettin de 17 millones de parámetros de JHU CLSP, una arquitectura ModernBERT con ventana de contexto de 8k tokens, sobre el corpus propio Robust-PII-Dataset (48.000 instancias de entrenamiento en inglés, con reparto 50% estadounidense y 50% internacional, 65 dominios y 33 tipos de documento).

El problema que resuelve es doble: detectar PII con alta cobertura (39 categorías unificadas, 79 etiquetas BIO) y, al mismo tiempo, evitar la sobrerredacción de textos benignos que se parecen a PII (números de teléfono de atención al cliente, direcciones de empresa, correos `noreply@`, precios, códigos de pedido, versiones de software). Su tamaño reducido permite ejecución en CPU, en dispositivo y en el borde, sin coste de API.

Es relevante ahora porque los pipelines de LLM y RAG necesitan guardarraíles de privacidad locales y de baja latencia antes de enviar prompts o chunks a APIs externas o a logs. El autor declara una puntuación global PII-Detect de 86,71 en su conjunto de test de 5.000 instancias, con una tasa de falsos positivos del 1,60% sobre señuelos y del 2,40% sobre documentos limpios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (backbone Ettin), clasificación de tokens |
| Parametros totales | 16.883.535 (aproximadamente 17M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (8k) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (formatos estadounidenses e internacionales) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de `jhu-clsp/ettin-encoder-17m`, un encoder de la familia ModernBERT con 17 millones de parámetros y ventana de contexto de 8k tokens, y se ajusta como cabeza de clasificación de tokens para NER de PII con 79 etiquetas BIO que cubren 39 categorías unificadas (datos personales, contacto, financieros, gubernamentales, clínicos y credenciales). El repo ocupa 0,1 GB, lo que confirma un peso muy reducido.

El entrenamiento se realiza sobre `kalyan-ks/Robust-PII-Dataset`, con 48.000 instancias de entrenamiento en inglés y un conjunto de test de 5.000 instancias con el que el autor reporta los resultados. El autor destaca el entrenamiento "decoy-aware": los spans de PII se acompañan de señuelos contextuales (líneas 1-800, direcciones de oficina, correos `noreply@`, precios) y estructurales (números de identificación o tarjeta inválidos, códigos médicos, identificadores de pedido, versiones de software) para reducir el enmascaramiento excesivo. No se detalla en la información disponible si hubo fases de RLHF/DPO ni el número total de tokens procesados.

## Capacidades
- Detección de entidades PII en 39 categorías: dirección, edad, importe, cuenta bancaria, routing bancario/SWIFT, grupo sanguíneo, identificadores de cliente, fechas, fecha de nacimiento, identificador de dispositivo, cartera digital, estado de discapacidad, permiso de conducir, cualificación educativa, correo electrónico, etnia/religión, género, coordenadas geográficas, identificador de plan de salud, identificador institucional, dirección IP, matrícula, dirección MAC, estado civil, información médica, nacionalidad/estado migratorio, identificador nacional y otros hasta completar 39.
- Salida a nivel de token con etiquetado BIO (79 etiquetas), adecuada para enmascarado o redacción por span.
- Robustez multiformato: texto plano, conversaciones multiturno, notas clínicas, formularios, tablas y logs técnicos (JSON, SQL, logs de servidor).
- Resistencia a señuelos: mantiene un 1,60% de falsos positivos sobre entidades señuelo y un 2,40% sobre 500 documentos limpios sin PII.
- Capacidad multilingüe: no disponible; el idioma de entrenamiento es inglés.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni modo de razonamiento explícito; es un modelo exclusivamente extractivo.

## Casos de uso
- Guardarraíl de privacidad en pipelines de LLM y RAG: ejecutar el modelo sobre prompts de usuario, chunks recuperados y salidas del modelo para enmascarar PII antes de enviarlos a APIs externas o registrarlos en logs; su contexto de 8k tokens permite procesar chunks completos sin trocear en exceso.
- Redacción de documentos clínicos y chats de soporte: al detectar identificadores de salud, datos personales y financieros, permite anonimizar notas y transcripciones antes de almacenarlas en sistemas analíticos.
- Anonimización de datasets de entrenamiento: el modelo puede aplicarse localmente sobre corpus masivos con coste de API cero y una tasa baja de falsos positivos sobre texto limpio, reduciendo la pérdida de información útil.
- Saneamiento de logs técnicos (JSON, SQL, logs de servidor): detecta IPs, direcciones MAC, correos y tokens personales sin eliminar identificadores de pedido, códigos de sistema o versiones de software, gracias al entrenamiento con señuelos estructurales.
- Cumplimiento normativo GDPR/HIPAA en tuberías de análisis: ejecución en CPU o dispositivo dentro del perímetro de la organización, sin enviar datos a terceros, integrable como paso de filtrado previo a procesos de BI o almacenamiento.
- Enmascarado en el borde o en dispositivo: con 17M de parámetros y 0,1 GB de pesos, es viable ejecutar la detección en portátiles, contenedores ligeros o entornos con CPU como único recurso, por ejemplo en formularios web del lado servidor.

## Benchmarks y rendimiento
Resultados declarados por el autor en el conjunto "Robust PII Detect Bench Test Set" (split test, 5.000 instancias) del dataset `kalyan-ks/Robust-PII-Dataset`. Todos los valores tienen la marca `verified: false` en la model card.

| Metrica | Valor |
|---|---|
| PII-Detect Score (global) | 86,71 |
| Char-F2 | 91,19 |
| Strict F1 | 73,03 |
| Macro F1 | 65,50 |
| Decoy FPR (entidad) | 1,60% |
| Clean Doc FPR | 2,40% |

El autor compara en la model card con detectores abiertos de PII en la misma herramienta de evaluación, declarando los siguientes PII-Detect Scores: `openai/privacy-filter` 65,91; `cisco-ai/pii-scanner` 57,59; `antoniogr7/pii-identifier-v0.1` 55,32; `Horizon-Labs/pii-redactor-small` 53,61; `perplexity-ai/PII-Tracer` 52,40; `Protegrity/protegrity-pii` 51,79; NVIDIA GLiNER-PII 43,60. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de 16,9M de parámetros, los pesos en fp32 ocupan aproximadamente 68 MB y en fp16 unos 34 MB; la memoria de activaciones es reducida si se limita la longitud de secuencia. No hay datos oficiales de VRAM.
- GPU recomendadas: no se especifican en la información disponible; cualquier GPU de gama básica (por ejemplo, RTX 3060 o superior) es más que suficiente, y el modelo está pensado para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y también en CPU; el autor lo orienta explícitamente a inferencia en CPU, en dispositivo y en el borde.
- Opciones de despliegue: librería `transformers` (tag `endpoints_compatible`); no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
Datos de comparación declarados por el autor en la model card; el resto de campos no está disponible en la información proporcionada.

| Modelo | PII-Detect Score declarado | Contexto | Licencia |
|---|---|---|---|
| Robust-PII-Guard-Nano (17M) | 86,71 | 8k | MIT |
| openai/privacy-filter | 65,91 | no disponible | no disponible |
| cisco-ai/pii-scanner | 57,59 | no disponible | no disponible |
| Horizon-Labs/pii-redactor-small | 53,61 | no disponible | no disponible |
| perplexity-ai/PII-Tracer | 52,40 | no disponible | no disponible |
| Protegrity/protegrity-pii | 51,79 | no disponible | no disponible |
| NVIDIA GLiNER-PII | 43,60 | no disponible | no disponible |

No se dispone de los tamaños ni las licencias de los modelos comparados en la información proporcionada, por lo que la comparación se limita a la métrica declarada por el autor.

## Limitaciones y advertencias
- Los resultados de benchmarks son autodeclarados por el autor y figuran como no verificados (`verified: false`), por lo que conviene reproducirlos antes de tomarlos como referencia.
- Idioma: entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse significativamente.
- Riesgo de alucinación en sentido estricto bajo (es un modelo extractivo, no generativo), pero sí existe riesgo de falsos negativos y falsos positivos en detección; el autor reporta un Macro F1 de 65,50, lo que indica que algunas categorías menos frecuentes se detectan peor que la media.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre un corpus con reparto 50/50 entre formatos estadounidenses e internacionales, pueden persistir sesgos de cobertura hacia esos formatos.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no obstante, la responsabilidad de cumplimiento de GDPR o HIPAA recae en el integrador.
- El rendimiento depende del ajuste de umbrales por etiqueta; las métricas declaradas corresponden a una configuración concreta de evaluación no detallada.
- No se detalla el resto del vocabulario de etiquetas (la lista de 39 aparece truncada en la información disponible) ni el esquema completo de postprocesado para enmascarado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Nano
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Modelo base (Ettin encoder 17M): https://huggingface.co/jhu-clsp/ettin-encoder-17m
