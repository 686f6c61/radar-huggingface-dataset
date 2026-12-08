# ken-jo/QEV-0.5B

## Resumen

QEV-0.5B es un modelo de decisión multimodal compacto desarrollado por ken-jo, publicado originalmente como QEV-0.8B-compact. No es un modelo generativo al uso: recibe evidencia (texto y hasta cuatro imágenes) junto con un conjunto de opciones candidatas y devuelve, en un único forward pass y sin generar tokens, una probabilidad calibrada para cada opción, una respuesta tipada y un flag de abstención independiente. Está pensado para tareas de clasificación zero-shot y toma de decisiones estructurada.

Técnicamente es una versión podada de QEV-0.8B v3: conserva solo los bloques 1 a 16 de los 24 del modelo de lenguaje original, mantiene el encoder de visión congelado (Qwen3.5) y reduce el vocabulario de entrada de 248.320 a 32.768 filas. El resultado son 466.223.232 parámetros (55% del modelo padre) con un rendimiento prácticamente idéntico en el índice de decisión propio del autor.

Su relevancia radica en la eficiencia: cabe en una GPU de consumo de 8 GB con un pico de memoria de 1,15 GiB y latencias medianas de 54 ms, lo que lo hace viable para pipelines de decisión de alta frecuencia donde un modelo generativo sería demasiado costoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal podado (encoder de visión Qwen3.5 congelado + bloques 1-16 de 24 del LM + cabeza de decisión) |
| Parametros totales | 466.223.232 (466M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada; hasta 4 imágenes de 1.638.400 píxeles cada una |
| Tipos de cuantizacion | No disponible (pesos en bf16 según las pruebas publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de backbone empaquetado, `format_version` 3, layout root con `manifest.json` y `head.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura combina tres piezas. El encoder de visión y el proyector son idénticos a los de QEV-0.8B v3 y permanecen congelados. El modelo de lenguaje conserva los bloques 1 a 16 de 24, más la normalización final, tomados de los pesos fusionados de QEV-0.8B v3; los bloques 17 a 24 se eliminan porque una sonda de profundidad determinó que la decisión queda completa tras el bloque 16. El vocabulario de entrada se recorta a 32.768 de las 248.320 filas originales, manteniendo todos los tokens producidos en los prompts de entrenamiento y desarrollo, los tokens especiales y de byte, y las fusiones necesarias para construirlos, con un tokenizador de byte-fallback reescrito y un `vocab-map.json`.

La cabeza de lectura opera en el bloque 16: cuatro slots de razonamiento, una vista de decisión y una cabeza de binding condicionada de rango 64, destilada desde la cabeza de profundidad completa sobre las preguntas de entrenamiento y seleccionada únicamente con datos de desarrollo. Las temperaturas y umbrales de abstención se reajustaron para este paquete sobre las 3.000 filas del Calibration DEV de release, con un procedimiento de mitades disjuntas por grupo: la temperatura minimiza la NLL en una mitad y el umbral de abstención en la otra toma la mayor cobertura con un error empírico máximo del 15% y al menos 20 ejemplos aceptados. No se usaron filas del conjunto público ni del holdout.

## Capacidades

- Clasificación zero-shot: asigna probabilidad calibrada a cada opción candidata sin generar texto.
- Decisiones tipadas: devuelve respuestas con tipo (choice, score, noul) junto a la probabilidad.
- Abstención calibrada: flag separado que indica cuándo el modelo no debería decidir, con umbrales ajustados por tipo de respuesta.
- Procesamiento multimodal: acepta texto y hasta cuatro imágenes de alta resolución (1,6 MP por imagen) como evidencia.
- Razonamiento visual: responde sobre gráficos, infografías, capturas de pantalla, documentos escaneados y pares imagen-texto.
- Extracción de información de documentos: alto rendimiento en tareas KIE (CORD y FUNSD).
- Evaluación de interfaces y acciones: puntuación de elementos en tareas tipo Mind2Web.
- Moderación de contenido: clasificación de memes dañinos y contenido sensible.
- Sin tool calling ni function calling: el modelo no genera tokens ni ejecuta agentes multi-paso.
- Solo inglés; sin capacidades de audio ni thinking mode.

## Casos de uso

- Moderación de contenido visual a escala: el modelo clasifica memes e imágenes con texto como dañinos o no dañinos en un solo forward pass, con 1,15 GiB de VRAM, lo que permite procesar lotes grandes en una sola GPU de consumo.
- Extracción de campos en documentos: con 92,1 puntos en KIE (CORD+FUNSD), es adecuado para pipelines de digitalización donde hay que decidir entre valores candidatos extraídos por OCR de facturas y formularios.
- Enrutamiento de tickets de soporte: dado un mensaje de texto y una lista de categorías, devuelve la probabilidad de cada una y se abstiene cuando la confianza es baja, lo que permite derivar casos ambiguos a revisión humana.
- Evaluación de elementos de interfaz: en tareas tipo Mind2Web (76,7 puntos), puede puntuar qué elemento de una captura de pantalla corresponde a una acción solicitada, útil para agentes de navegación que necesitan seleccionar objetivos.
- Verificación de gráficos e infografías: con 68,9 en InfographicVQA y 55,1 en CharXiv, sirve para responder preguntas de opción múltiple sobre visualizaciones de datos en informes automatizados.
- Control de calidad en generación de imágenes: con 50,8 en Winoground, puede evaluar si una imagen generada corresponde a una descripción textual entre varias candidatas, como filtro previo a publicación.
- Clasificación de pares imagen-texto en catálogos: decidir qué imagen de un conjunto corresponde a un producto descrito, aprovechando la calibración de probabilidades para umbralizar automáticamente.

## Benchmarks y rendimiento

Resultados de la mitad pública del JEV Decision Index vision suite (12.210 filas, 11 benchmarks), ejecutados por el propio autor con el kit público y el motor oficial. La mitad privada del board la ejecutan los mantenedores, por lo que la puntuación completa del board no se conoce aún.

| Benchmark (peso) | QEV-0.5B | QEV-0.8B v3 |
|---|---:|---:|
| Índice público de visión | 52,52 (IC 95%: 51,0-54,2) | 52,70 |
| CV-Bench (1) | 59,9 | 58,7 |
| BLINK (1) | 30,6 | 31,4 |
| RealWorldQA (1) | 40,9 | 40,1 |
| CharXiv (1) | 55,1 | 55,6 |
| InfographicVQA (1) | 68,9 | 70,0 |
| Mind2Web (1) | 76,7 | 77,5 |
| Winoground (1) | 50,8 | 51,3 |
| KIE, CORD+FUNSD (1) | 92,1 | 91,7 |
| Moderation, Hateful Memes (1) | 28,4 | 28,0 |
| R-Bench-M (0,5) | 13,9 | 15,7 |
| MMMU-Pro vision (0,25) | 7,6 | 8,6 |

La diferencia frente al modelo padre es de −0,18 puntos en las mismas filas (bootstrap pareado por ítem, IC 95%: −0,81 a +0,45), es decir, estadísticamente indistinguible.

Calibración y abstención (sobre la mitad de política del Calibration DEV):

| Tipo | Temperatura | Abstención por debajo de | Precisión | ECE | Cobertura |
|---|---:|---:|---:|---:|---:|
| choice | 1,059 | 0,312 | 86,3% | 0,032 | 100% |
| score | 0,891 | 0,471 | 89,9% | 0,087 | 100% |
| noul | 0,866 | 0,747 | 76,3% | 0,109 | 68,8% |

Rendimiento medido en una RTX 4060 Ti de 8 GB, batch 1, bf16, 47 perfiles de petición de hasta 16 opciones a resolución completa, 3 ejecuciones de calentamiento y 30 cronometradas por perfil:

| Modelo | p95 peor caso | p50 mediana | Memoria GPU pico |
|---|---:|---:|---:|
| QEV-0.5B | 273,6 ms | 54,4 ms | 1,15 GiB |
| QEV-0.8B v3 (modo accurate) | 331,3 ms | 62,9 ms | 1,86 GiB |

## Requisitos de hardware

- VRAM estimada: 1,15 GiB de pico en bf16 para el peor caso con imágenes a resolución completa; el tamaño del repositorio es de 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; las pruebas oficiales usan una RTX 4060 Ti de 8 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, 4060, 4070, 4090 y equivalentes.
- Opciones de despliegue: el runtime propio `qev` (instalable desde el repositorio de GitHub en el commit `9f3379cbcca6a63d43bd9cb9092f93d9e8e6371c`), mediante `QEVEngine` o `qev_runtime.option_model.OptionModel.load`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato de backbone empaquetado y la cabeza de decisión son específicos de este runtime.
- Latencia: mediana de 54,4 ms y p95 de 273,6 ms en RTX 4060 Ti con batch 1; el throughput no se publica.
- Solo se ofrece el modo `accurate`; el modo `fast` no está disponible en esta versión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público de visión | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| QEV-0.5B | 466M | 8.192 tokens, 4 imágenes | 52,52 | Apache 2.0 | Hugging Face, runtime `qev` |
| QEV-0.8B v3 | 853M | No disponible | 52,70 | Apache 2.0 | Hugging Face, runtime `qev` |
| Modelos generativos multimodales de propósito general (p. ej. familias tipo Qwen-VL) | No disponible | No disponible | No evaluado en este índice | Variable | No disponible |

La comparación directa solo es posible con el modelo padre, ya que el índice de decisión es propio del autor y no se han publicado resultados de modelos generativos de terceros en él. Frente a un modelo generativo multimodal, QEV-0.5B no produce texto libre: su ventaja es la latencia (decenas de milisegundos), el consumo de memoria (1,15 GiB) y la calibración explícita con abstención, a costa de no poder generar explicaciones ni cadenas de razonamiento.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas.
- No es un modelo generativo: no produce texto libre, explicaciones ni cadenas de razonamiento; solo probabilidades sobre opciones predefinidas.
- Rendimiento bajo en razonamiento visual complejo: 7,6 en MMMU-Pro vision y 13,9 en R-Bench-M, muy por debajo de modelos multimodales grandes.
- Moderación limitada: 28,4 en Hateful Memes indica una capacidad débil para detectar contenido dañino sutil.
- El objetivo de error del 15% en abstención es una tasa observada en datos de desarrollo, no una garantía, y no se traslada a otros datos sin reajustar los umbrales.
- El vocabulario recortado a 32.768 filas hace que texto fuera de los dominios de entrenamiento consuma más tokens; las peticiones que exceden el presupuesto se rechazan, nunca se truncan.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración deficiente fuera de la distribución de entrenamiento; el ECE de 0,109 en respuestas tipo noul es el más alto de los tres tipos.
- El formato de backbone empaquetado exige el runtime `qev`; versiones anteriores a `9f3379cbcca6a63d43bd9cb9092f93d9e8e6371c` solo leen el layout antiguo con subcarpeta `backbone/`, por lo que hay que pasar `revision="a30a0b126c921336b8ceb6acba0e44055ef55bd0"` con versiones antiguas.
- La puntuación completa del board (mitad privada) no se conoce; los resultados publicados son ejecuciones propias del autor.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ken-jo/QEV-0.5B
- Modelo base: https://huggingface.co/ken-jo/QEV-0.8B
- Repositorio del runtime qev: https://github.com/ken-jo/qev
- Registros de ejecución del índice: https://huggingface.co/datasets/ken-jo/decision-index-results
