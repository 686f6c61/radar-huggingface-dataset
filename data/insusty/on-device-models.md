# Insusty/on-device-models

## Resumen

Insusty/on-device-models es un repositorio de exportaciones ONNX listas para navegador de dos checkpoints GLiNER2 de Fastino AI: `fastino/gliner2-privacy-filter-PII-multi` (especializado en datos personales identificables) y `fastino/gliner2-multi-v1` (extracción de entidades genérica multilingüe). El autor, Insusty, no entrena ni afina modelos: empaqueta los pesos originales en formato ONNX con cuantización para reducir tamaño y memoria, de modo que puedan ejecutarse localmente en el navegador con onnxruntime-web.

La motivación práctica es la redacción de información sensible en el cliente: la extensión Chrome Insusty Prompt Coach (Privacy Coach) inspecciona cada prompt antes de enviarlo a ChatGPT, Claude o Gemini, detecta las entidades descritas por etiquetas personalizadas del usuario (por defecto, nombres de personas) y ofrece ocultarlas. Como la inferencia ocurre en el dispositivo, el texto no sale del navegador para ser analizado.

Los tres directorios publicados (`gliner2-pii-multi-v1/`, `gliner2-pii-multi-v1-q8/` y `gliner2-multi-v1/`) ocupan entre 267 MB y 446 MB cada uno, con un total de 1,3 GB en el repositorio. El modelo base subyacente es mDeBERTa-v3-base, de unos 307 millones de parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 sobre encoder mDeBERTa-v3-base (transformer tipo encoder, token classification / span scoring) |
| Parametros totales | Aproximadamente 307 M (incluyendo la tabla de embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 en pesos lineales + embeddings int8 (exportaciones estándar); pesos 8 bits por bloques de 32, entradas redondeadas a 8 bits por bloque y embeddings 4 bits por bloques de 32 (`MatMulNBits`) en la variante q8 |
| Idiomas soportados | en, fr, es, de, it, pt, nl (modelo PII) y fr, en, es, de, it, pt (modelo multi); medidos por el autor solo en inglés y francés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `head.onnx`), tokenizer de Transformers.js y JSON de configuración |

A continuación se detallan los tamaños de cada variante:

| Variante | Base | Tamaño descarga |
|---|---|---|
| `gliner2-pii-multi-v1/` | fastino/gliner2-privacy-filter-PII-multi (commit `1cb4166`) | 446 MB |
| `gliner2-pii-multi-v1-q8/` | misma base, cuantización de menor memoria | 267 MB |
| `gliner2-multi-v1/` | fastino/gliner2-multi-v1 (commit `ce747d7`) | 446 MB |

## Arquitectura y entrenamiento

Cada exportación contiene dos grafos ONNX que se ejecutan en secuencia: `encoder.onnx`, con el encoder mDeBERTa-v3, y `head.onnx`, que implementa las cabezas de GLiNER2 para extracción de entidades (compuerta de recuento, consultas de etiquetas con conciencia de recuento y puntuaciones de span). GLiNER2 recibe un conjunto de tipos de entidad, cada uno con nombre y descripción, y puntúa cada span de hasta 8 palabras del texto para cada tipo; la salida son posiciones dentro del texto.

Insusty no realiza entrenamiento adicional. La exportación se genera con el script `scripts/models/gliner2-export.py` del repositorio de la extensión, con dependencias fijadas, y es reproducible byte a byte desde los pesos originales anclados a commits concretos. La verificación frente a la librería `gliner2` de referencia comprueba que se obtienen las mismas entidades con puntuaciones dentro de 0,02.

En cuanto a la cuantización, las exportaciones estándar almacenan los pesos lineales en fp16 y la tabla de embeddings en int8 con una escala fp32 por fila, manteniendo el cálculo en fp32. La variante q8 convierte cada capa lineal en un nodo `MatMulNBits` con pesos de 8 bits por bloques de 32 y redondea la entrada completa a 8 bits por bloque; la tabla de embeddings pasa a 4 bits por bloques de 32. El autor advierte que el redondeo de toda la entrada de una capa con una sola escala (como hace `quantize_dynamic`) degrada gravemente al modelo: sobre una muestra de 689 textos detecta el 48 % de los nombres frente al 87 %.

## Capacidades

- Extracción de entidades nombradas zero-shot: acepta tipos de entidad definidos en tiempo de ejecución mediante nombre y descripción, sin reentrenamiento.
- Detección de datos personales identificables (PII) con el checkpoint `gliner2-privacy-filter-PII-multi`, orientado a redacción.
- Clasificación de tokens por span de hasta 8 palabras, devolviendo posiciones y puntuaciones en el texto de entrada.
- Procesamiento multilingüe: siete idiomas en el modelo PII y seis en el modelo multi según las fuentes originales.
- Ejecución en el navegador mediante onnxruntime-web (1.31 o posterior), con aceleración opcional por WebGPU (`onnxruntime-web/webgpu`).
- No incluye generación de texto, razonamiento, tool calling ni capacidades de agente: es un modelo puramente de token classification.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Redacción de prompts en el navegador: antes de enviar texto a ChatGPT, Claude o Gemini, la extensión ejecuta el modelo localmente para localizar nombres u otras entidades señaladas por el usuario y ofrece ocultarlas, evitando que el texto salga del dispositivo para su análisis.
- Cumplimiento de privacidad en formularios y aplicaciones web: integrado mediante Transformers.js, permite anonimizar nombres, direcciones u otros identificadores en el cliente antes de cualquier envío al servidor.
- Etiquetado de datos clínicos o legales en local: con etiquetas personalizadas (por ejemplo, diagnósticos, referencias de expediente), el modelo marca spans sin trasladar documentos a servicios externos.
- Extracción de entidades en aplicaciones de escritorio o extensiones con recursos limitados: la variante q8 reduce la memoria del proceso de 2,47 GB a 1,15 GB en CPU, a costa de una latencia de 0,37 s frente a 0,24 s para textos cortos.
- Filtrado previo en asistentes corporativos: permite inspeccionar conversaciones multi-turno antes de reenviarlas a un LLM externo, con modelos desplegados en WebGPU cuando hay GPU disponible.
- Redacción multilingüe en entornos europeos: los siete idiomas cubiertos por el modelo PII (incluido el neerlandés) lo hacen adecuado para aplicaciones en mercados de la UE, aunque solo inglés y francés están medidos por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos aportados por el autor son internos:

| Metrica | gliner2-pii-multi-v1 | gliner2-pii-multi-v1-q8 |
|---|---|---|
| Memoria del proceso en CPU | 2,47 GB | 1,15 GB |
| Latencia en CPU (texto corto) | 0,24 s | 0,37 s |
| Detección de nombres (muestra de 689 textos) | 87 % | No disponible |
| Tamaño de descarga | 446 MB | 267 MB |

## Requisitos de hardware

- VRAM y memoria: las exportaciones estándar mantienen unos 2,5 GB de memoria en el proceso; la variante q8 reduce el consumo a 1,15 GB en CPU. No se publican cifras de VRAM dedicada para GPU.
- GPU recomendadas: no se especifican modelos concretos. El autor indica que en tarjeta gráfica las dos variantes del modelo PII tardan aproximadamente lo mismo.
- GPU de consumo: no hay datos sobre compatibilidad con GPUs específicas como RTX 4090, ni sobre requisitos de WebGPU.
- Opciones de despliegue: onnxruntime-web 1.31+ (con build nativa WebGPU para GPU); integración vía Transformers.js para tokenizer y configuración. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,24 s (estándar) y 0,37 s (q8) por texto corto en CPU; sin datos de throughput ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Insusty/on-device-models (PII) | ~307 M | No disponible | Apache-2.0 | ONNX para navegador (267-446 MB) | Exportación cuantizada de GLiNER2-PII, 7 idiomas |
| fastino/gliner2-privacy-filter-PII-multi | ~307 M | No disponible | No disponible | Pesos originales en Hugging Face | Modelo base de la variante PII; requiere conversión a ONNX para navegador |
| fastino/gliner2-multi-v1 | ~307 M | No disponible | No disponible | Pesos originales en Hugging Face | GLiNER2 multilingüe general, 6 idiomas |
| microsoft/mdeberta-v3-base | ~307 M | No disponible | No disponible | Hugging Face | Encoder base sobre el que se construyen los GLiNER2 |

## Limitaciones y advertencias

- El modelo no es nuevo ni reentrenado: es una conversión de formato y cuantización de checkpoints de Fastino AI; cualquier limitación del modelo original se hereda.
- El autor solo ha medido inglés y francés; el rendimiento en español, alemán, italiano, portugués y neerlandés no está verificado pese a estar declarado por las fuentes originales.
- La cuantización q8 reduce la calidad: en la muestra de 689 textos detecta aproximadamente el 87 % de los nombres frente a la exportación estándar, y no se publica la cifra de la variante estándar.
- Un redondeo de entrada con una única escala por capa destruye la calidad del modelo (48 % de detección); quien reexporte debe usar bloques de 32 como en el pipeline original.
- Requiere onnxruntime-web 1.31 o posterior; versiones anteriores no son compatibles.
- El repositorio no contiene pipelines de Transformers estándar: los dos grafos ONNX deben encadenarse manualmente.
- Riesgo de falsos positivos y negativos intrínseco a la detección de PII por spans; no hay métricas publicadas de precisión o recall.
- La extensión fija cada `manifest.json` por SHA-256 y descarga desde un commit concreto, no desde `main`; cualquier cambio posterior en el repositorio no afecta a instalaciones existentes.
- Licencia Apache-2.0 declarada en el repositorio; no se detalla la licencia de los checkpoints originales de Fastino AI en la información disponible.
- El repositorio tiene 0 descargas y 0 likes y se creó el 1 de noviembre de 2026, actualizado el 22 de diciembre de 2026; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Insusty/on-device-models
- Modelo base PII: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Modelo base multilingüe: https://huggingface.co/fastino/gliner2-multi-v1
- Encoder base: https://huggingface.co/microsoft/mdeberta-v3-base
- Organización Fastino AI: https://huggingface.co/fastino
