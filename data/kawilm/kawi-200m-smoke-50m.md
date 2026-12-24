# KawiLM/kawi-200m-smoke-50m

## Resumen

Kawi-200M Smoke Test 50M es un checkpoint intermedio de un experimento de modelo decoder-only de aproximadamente 200 millones de parámetros, desarrollado por KawiLM y entrenado desde cero para conversación en indonesio. Este archivo concreto corresponde a una prueba de humo (smoke test) tras procesar 50.003.968 tokens en 763 pasos de entrenamiento, lo que equivale al 2,5 % del objetivo de 2B tokens y al 2,3 % del corpus de 2.202B tokens previsto en la hoja de ruta del proyecto.

El modelo emplea una arquitectura transformer con 19 capas, dimensión oculta de 768, 12 cabezas de atención y tamaño intermedio de 3072, con un vocabulario de 24.576 tokens BPE a nivel de byte y una longitud de contexto de 2.048 tokens. Se entrenó sobre 2× NVIDIA Tesla T4.

Su relevancia es metodológica más que funcional: sirve para validar la tubería de entrenamiento, el formato de checkpoint y la evaluación inicial antes de escalar a 2B y 5B tokens. El propio autor advierte de que no es un modelo final, no está ajustado a instrucciones y no se recomienda su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 217.085.184 elementos tensor en safetensors (198.210.816 parámetros entrenables únicos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en F32) |
| Idiomas soportados | Indonesio (id) |
| Licencia | other |
| Formato de pesos | safetensors (868.353.992 B), tokenizer.json (1.718.718 B) |

Detalles adicionales de configuración: 19 capas, hidden size 768, 12 cabezas de atención, intermediate size 3072, vocabulario de 24.576 tokens BPE a nivel de byte. El repositorio ocupa 0,9 GB y contiene siete archivos.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT, con 19 capas, dimensión oculta de 768, 12 cabezas de atención y tamaño intermedio de 3072 en el bloque feed-forward. El tokenizador es un BPE a nivel de byte con 24.576 tokens. La implementación de referencia se denomina `KawiGPT` y se ha verificado la carga de `model.safetensors` y `tokenizer.json`, obteniendo una forma de logits `(1, 3, 24576)` y valores finitos.

El entrenamiento de este checkpoint abarca 50.003.968 tokens en 763 pasos sobre 2× NVIDIA Tesla T4, lo que representa aproximadamente el 2,5 % del objetivo de 2B tokens y el 2,3 % del corpus de 2.202B tokens planificado. No se documenta en la información disponible el uso de RLHF, DPO ni SFT en este checkpoint. Tampoco se detalla la composición del dataset de entrenamiento ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La hoja de ruta prevé un checkpoint de 2B con un trial de SFT sobre `sft-data v2.1.0` (550 registros aprobados) y, posteriormente, versiones finales de 5B (`KawiLM/kawi-200m-base` y `KawiLM/kawi-200m-instruct`).

## Capacidades

- Generación de texto en indonesio (pipeline `text-generation`).
- Modelo base sin ajuste a instrucciones: no soporta seguimiento fiable de instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al indonesio según el campo `language`.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Validación de tuberías de entrenamiento: el checkpoint permite comprobar la integridad de la carga del modelo (`KawiGPT`), el formato safetensors y la coherencia numérica de los logits antes de lanzar entrenamientos de mayor escala.
- Pruebas de integración de tokenizadores: el `tokenizer.json` con hash SHA-256 verificado sirve para validar flujos de preprocesado BPE a nivel de byte en indonesio dentro de pipelines propios.
- Reproducción y verificación de métricas: los archivos `evaluation/50m/bpb.json` y `evaluation/50m/generation_metrics.json` permiten reproducir curvas de BPB y métricas de repetición como referencia basal para comparar checkpoints posteriores.
- Investigación sobre escalado de modelos pequeños: al ser un modelo de ~198M parámetros entrenable en dos T4, sirve como banco de pruebas de hiperparámetros, tasas de aprendizaje y esquemas de tokenización para idiomas con menor representación.
- Benchmarking de infraestructura: el registro de 0,7965 GB de VRAM pico en inferencia y 9,2694 segundos de evaluación de generación permite calibrar rendimiento en GPUs de gama baja.
- Estudio de métricas de repetición: los valores distinct-3 de 0,9892 y rep-4 de 0,0 facilitan analizar la relación entre métricas automáticas de repetición y coherencia real en modelos de pequeño tamaño.

## Benchmarks y rendimiento

| Metrica | Val formal | Val web |
|---|---:|---:|
| Bits per byte (BPB) | 1,5875 | 1,5428 |

Métricas agregadas de generación:

| Metrica | Valor |
|---|---:|
| distinct-3 | 0,9892 |
| rep-4 | 0,0 |
| VRAM pico de inferencia | 0,7965 GB |
| Tiempo de evaluación de generación | 9,2694 s |

El autor advierte de que distinct-3 y rep-4 solo miden patrones de repetición y no la coherencia ni la pertinencia de la respuesta. La inspección cualitativa interna encontró generaciones a menudo incoherentes o divagantes. Los prompts de evaluación y las salidas crudas no se incluyen en el archivo.

## Requisitos de hardware

- Inferencia en F32: los pesos publicados suman 217.085.184 elementos en F32 (868.353.992 B), por lo que se requiere aproximadamente 0,87 GB de VRAM solo para pesos; el pico medido por el autor es de 0,7965 GB.
- GPU recomendadas: el entrenamiento de esta prueba se ejecutó en 2× NVIDIA Tesla T4; para inferencia, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: la información disponible solo documenta la implementación `KawiGPT` y la carga vía `transformers`/`pytorch`. No se publican conversiones a GGUF ni instrucciones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible (solo se informa de un tiempo agregado de evaluación de generación de 9,2694 segundos, sin detalle de batch ni longitud).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawi-200M Smoke Test 50M | ~198M entrenables | 2.048 | id | other | Hugging Face (`KawiLM/kawi-200m-smoke-50m`) |
| Kawi-200M (2B checkpoints) | ~198M (planificado) | No disponible | id | other (prevista) | No publicado aún |
| Kawi-200M Base/Instruct (5B) | ~198M (planificado) | No disponible | id | other (prevista) | No publicado aún |

No se han localizado en la información disponible modelos comparables de la misma categoría y tamaño entrenados específicamente para indonesio con los que contrastar métricas; los únicos puntos de referencia documentados son los checkpoints futuros del propio proyecto KawiLM, aún no publicados.

## Limitaciones y advertencias

- No es un modelo final: es un archivo de prueba de humo con solo el 2,5 % del objetivo de tokens (50M de 2B).
- No está ajustado a instrucciones: no es adecuado para conversación directa ni para prompts de tipo asistente.
- Generaciones incoherentes: el propio autor señala que la salida cualitativa aún suele ser incoherente o divagante.
- Sesgos desconocidos: no se documenta el corpus de entrenamiento ni su distribución, por lo que los sesgos no son evaluables.
- Riesgo de alucinación: no se ha medido; no hay fecha de corte ni canon de hechos documentado.
- Idioma y contexto limitados: solo indonesio y 2.048 tokens de ventana, insuficiente para tareas de contexto largo.
- Licencia `other`: no se especifican términos de uso comercial ni condiciones; la procedencia del corpus de entrenamiento no está aclarada y no se puede asumir que esté libre de derechos de terceros.
- Artefactos ausentes: no se distribuyen corpus crudo, tokens, logs de entrenamiento, checkpoints resumibles ni prompts de evaluación.
- No recomendado para producción: esta advertencia figura explícitamente en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KawiLM/kawi-200m-smoke-50m
- Checkpoints futuros mencionados en la hoja de ruta: `KawiLM/kawi-200m-base` y `KawiLM/kawi-200m-instruct` (no publicados)
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
