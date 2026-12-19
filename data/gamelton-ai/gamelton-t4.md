# Gamelton-ai/Gamelton-T4

## Resumen

Gamelton-T4 es un modelo de lenguaje de 4.300 millones de parámetros desarrollado por Gamelton AI, obtenido mediante ajuste fino del modelo base Qwen/Qwen3.5-4B-Base. Está orientado a conversación en ruso (idioma principal) con soporte de inglés, y se distribuye en formato GGUF para ejecución local. Su propuesta se centra en tres ejes: respuestas concisas de estilo enciclopédico, uso de herramientas y búsqueda web con citación de fuentes, y roleplay o personificación.

El modelo se publica bajo licencia MIT y está pensado para despliegue en equipos de consumo mediante LM Studio, Ollama, llama.cpp o cualquier servidor compatible con la API de OpenAI (`/v1/chat/completions`). El repositorio ocupa 19,6 GB e incluye cuantizaciones Q4 (aproximadamente 5,29 GB) y Q8.

Su relevancia radica en ser una alternativa compacta y de licencia permisiva para asistentes en ruso que necesitan llamadas a herramientas y búsqueda web, un nicho con pocas opciones específicas en ese rango de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B-Base); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4 y Q8 |
| Idiomas soportados | Ruso (principal), inglés |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de 4,3B parámetros, y ha sido ajustado (fine-tuning) por Gamelton AI sobre un dataset propio en ruso. La model card indica que el ajuste prioriza lógica, brevedad y "mantenimiento de límites", así como el uso de herramientas y búsqueda web. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación declarada por el autor es de naturaleza conductual más que arquitectónica: supresión del estilo prolijo enciclopédico en los datos de ajuste, y capacitación para formular consultas de búsqueda, leer fuentes, citarlas y distinguir datos confirmados de suposiciones. No se documentan modificaciones a la arquitectura base ni técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Uso de herramientas (tool use) y function calling.
- Búsqueda web: formulación de consultas, lectura de fuentes y citación.
- Distinción explícita entre información confirmada y suposiciones.
- Roleplay y personificación (persona).
- Razonamiento matemático básico (evaluado en GSM8K).
- Estilo de respuesta conciso y estructurado.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`).

## Casos de uso

- Asistente conversacional en ruso para atención al cliente: el modelo mantiene diálogos multi-turno y su ajuste hacia respuestas breves reduce la verbosidad en respuestas de soporte.
- Búsqueda web asistida con citación: adecuado para tareas de verificación de hechos donde se requiere que el modelo formule consultas, lea fuentes y distinga lo confirmado de lo inferido.
- Integración en pipelines con tool calling: puede conectarse a funciones externas mediante function calling en entornos compatibles con la API de OpenAI.
- Ejecución local en portátiles o equipos de consumo: la cuantización Q4 (~5,29 GB) permite inferencia en GPU consumer y en CPU mediante llama.cpp u Ollama.
- Roleplay y personajes: la capacidad de persona declarada lo hace apto para chatbots con personalidad definida.
- Borradores y análisis en ruso: como asistente de redacción y análisis de documentos en ruso, con la advertencia de verificación humana en dominios sensibles.
- Prototipado de agentes con búsqueda: útil para pruebas de agentes que combinan razonamiento y recuperación de información.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Std |
|---|---|---|---|
| GSM8K (5-shot, exact_match) | flexible-extract | 68,61% | ± 1,28% |
| GSM8K (5-shot, exact_match) | strict-match | 45,41% | ± 1,37% |

No se han publicado resultados de MMLU ni de pruebas multilingües (MMMLU, MERA/ruMMLU, t-tech/ruMMLU-pro) en la información disponible. El autor advierte que en MMLU en inglés el modelo tiende a responder en ruso, lo que penaliza la métrica con un parser estricto, y que los resultados multilingües se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada: ~5,29 GB para la cuantización Q4; ~8-9 GB para Q8 (estimación a partir del tamaño de los ficheros; no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para Q8; A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más para Q4.
- Opciones de despliegue: LM Studio, Ollama, llama.cpp y servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gamelton-T4 | 4,3B | No disponible | MIT | GGUF | Ajuste en ruso, tool use y búsqueda web |
| Qwen/Qwen3.5-4B-Base | 4,3B | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Alternativas de 4B en ruso | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- El autor advierte de posibles errores en hechos, cálculos, idiomas poco frecuentes y tareas multi-paso complejas.
- No debe usarse como sustituto de verificación experta en medicina, derecho, finanzas o seguridad.
- En MMLU en inglés tiende a responder en ruso, lo que puede afectar a evaluaciones automáticas y a integraciones que esperen respuestas en inglés.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B-Base, no detalladas en la información disponible.
- No se han publicado resultados de benchmarks multilingües ni de tareas de código o razonamiento avanzado.
- El modelo tiene pocas descargas (108) y ningún like, por lo que su validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Gamelton-ai/Gamelton-T4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
