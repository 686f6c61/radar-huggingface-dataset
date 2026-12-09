# ken-jo/QEV-1.3B

## Resumen

QEV-1.3B es un modelo de decisión multimodal desarrollado por ken-jo, publicado originalmente como QEV-2B-compact. No es un modelo generativo al uso: recibe evidencia (texto y hasta cuatro imágenes) junto con un conjunto de opciones candidatas y devuelve, en un único forward pass y sin generar tokens, una probabilidad calibrada para cada opción, una respuesta tipada y un flag de abstención independiente. El modelo deriva de QEV-2B v3 mediante poda de capas (se conservan los bloques 1 a 16 de 24 del language model) y recorte de vocabulario (32.768 de 248.320 filas), lo que reduce el tamaño a 1.314.036.608 parámetros, un 59% del modelo padre.

La propuesta es relevante porque separa la tarea de decisión de la generación de texto: en lugar de producir una respuesta token a token, el modelo puntúa opciones con probabilidades calibradas y umbrales de abstención ajustados por tipo de decisión (choice, score, noul). Esto lo hace adecuado para pipelines donde se necesita baja latencia (mediana de 99 ms en una RTX 4060 Ti) y trazabilidad de la confianza. La arquitectura combina un encoder de visión congelado (Qwen3.5) con un language model truncado y una cabeza de lectura de opciones destilada desde la cabeza de profundidad completa del modelo padre.

El modelo está orientado a clasificación zero-shot y decisión tipada sobre evidencia multimodal, con licencia Apache 2.0 y solo idioma inglés declarado. Su ecosistema es propio: requiere la librería `qev` y el motor `QEVEngine` para cargar los pesos en el formato de backbone empaquetado con `manifest.json` y verificación por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder de visión congelado (Qwen3.5) y language model truncado a 16 de 24 bloques; cabeza de lectura de opciones con cuatro slots de razonamiento, una vista de decisión y binding head condicionada de rango 64 |
| Parametros totales | 1.314.036.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada en modo accurate; hasta 4 imágenes y 1.638.400 píxeles por imagen |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors y el runtime documentado usa bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone `model.safetensors` más `head.safetensors`, con `manifest.json` en formato version 3 y layout root) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de visión y el proyector de QEV-2B v3 sin cambios, con el encoder Qwen3.5 congelado. El language model conserva los bloques 1 a 16 de 24 y la normalización final, tomados de los pesos fusionados de QEV-2B v3; los bloques 17 a 24 se eliminan tras una sonda de profundidad que determinó que la decisión queda completa tras el bloque 16. El vocabulario se recorta a 32.768 de 248.320 filas, conservando todos los tokens producidos en los prompts de entrenamiento y desarrollo, todos los tokens especiales y de byte, y las fusiones necesarias para construirlos, con un tokenizer de byte-fallback reescrito y un `vocab-map.json`. Las peticiones que exceden el presupuesto se rechazan, nunca se truncan.

La cabeza de lectura es la del bloque 16 (cuatro slots de razonamiento, una vista de decisión y una binding head condicionada de rango 64), destilada desde la cabeza de profundidad completa sobre las preguntas de entrenamiento y seleccionada únicamente sobre datos de desarrollo. Las temperaturas y los umbrales de abstención se reajustaron para este paquete sobre las 3.000 filas del Calibration DEV de la release, con el mismo procedimiento que v3: sobre mitades disjuntas por grupo, la temperatura minimiza la NLL en una mitad y el umbral de abstención en la otra toma la mayor cobertura con un error empírico máximo del 15% y al menos 20 ejemplos aceptados. No se usaron filas del suite público ni del holdout. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Decisión tipada con probabilidades calibradas: devuelve una probabilidad por opción, una respuesta tipada y un flag de abstención separado en un solo forward pass.
- Clasificación zero-shot sobre evidencia textual y visual.
- Procesamiento multimodal de hasta cuatro imágenes por petición, con hasta 1.638.400 píxeles por imagen en modo accurate.
- Tres tipos de decisión con calibración propia: choice (temperatura 1,029, abstención por debajo de 0,301), score (temperatura 0,579, abstención por debajo de 0,454) y noul (temperatura 1,223, abstención por debajo de 0,674).
- Abstención calibrada: en el tipo noul alcanza una cobertura del 61,3% con una precisión del 71,3% en la mitad de política.
- Razonamiento de opciones mediante cuatro slots internos y una vista de decisión, sin generación de tokens de salida.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No se documentan capacidades de agente ni de razonamiento multi-paso generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación de contenido visual: el modelo puede clasificar memes e imágenes dañinas como decisión binaria o multiclase con probabilidad calibrada y abstención, adecuado para triaje previo a revisión humana; el benchmark Hateful Memes da 31,4 puntos, por lo que conviene usarlo como filtro de primera fase y no como decisor final.
- Extracción de información de documentos: con 92,3 puntos en KIE (CORD+FUNSD) y 80,9 en InfographicVQA, sirve para decidir el campo correcto entre opciones candidatas en formularios, recibos e infografías sin generar texto.
- Enrutamiento de consultas en atención al cliente: dada una consulta y un conjunto de categorías o intenciones, devuelve la probabilidad de cada una con abstención cuando la confianza es baja, lo que permite derivar a un humano los casos dudosos.
- Verificación de interfaces y agentes web: con 81,8 puntos en Mind2Web, puede puntuar si una acción o elemento de la página corresponde a un objetivo dado, útil para validar pasos de un agente de navegación antes de ejecutarlos.
- Evaluación de correspondencia imagen-texto: con 66,0 en Winoground y 56,2 en RealWorldQA, sirve para decidir qué descripción o par imagen-texto es correcto en tareas de recuperación y validación de datasets.
- Control de calidad en pipelines de datos multimodales: decidir si un par imagen-anotación cumple criterios definidos, usando la probabilidad calibrada para fijar umbrales de aceptación y la abstención para marcar casos a revisar.
- Clasificación de gráficos y figuras científicas: con 65,2 en CharXiv, puede seleccionar la interpretación correcta de un gráfico entre opciones, útil en herramientas de análisis documental.

## Benchmarks y rendimiento

Resultados en la mitad pública del JEV Decision Index vision suite (12.210 filas, 11 benchmarks, kit público y motor oficial `qev_decision_index:QEVEngine` cargando el repositorio desde el Hub en un commit fijado). Son ejecuciones propias del autor; la mitad privada del board la ejecutan los mantenedores y la puntuación completa no se conoce.

| Modelo | Parametros | Indice vision publico | Intervalo bootstrap 95% |
|---|---:|---:|---|
| QEV-1.3B | 1,31B | 62,15 | 60,7 a 63,5 |
| QEV-2B v3 (mismo kit y motor, ejecucion propia) | 2,21B | 62,27 | no disponible |

El modelo compacto queda a −0,12 puntos de su padre en las mismas filas (bootstrap emparejado por item, intervalo 95% de −0,90 a +0,70).

| Benchmark | QEV-1.3B | QEV-2B |
|---|---:|---:|
| CV-Bench (peso 1) | 71,1 | 71,8 |
| BLINK (peso 1) | 48,1 | 48,0 |
| RealWorldQA (peso 1) | 56,2 | 55,3 |
| CharXiv (peso 1) | 65,2 | 65,7 |
| InfographicVQA (peso 1) | 80,9 | 81,4 |
| Mind2Web (peso 1) | 81,8 | 83,6 |
| Winoground (peso 1) | 66,0 | 65,5 |
| KIE, CORD+FUNSD (peso 1) | 92,3 | 92,6 |
| Moderation, Hateful Memes (peso 1) | 31,4 | 31,6 |
| R-Bench-M (peso 0,5) | 19,5 | 15,4 |
| MMMU-Pro vision (peso 0,25) | 13,2 | 16,0 |

Calibración y abstención (mitad de política del Calibration DEV):

| Tipo | Temperatura | Abstención por debajo de | Precision | ECE | Cobertura |
|---|---:|---:|---:|---:|---:|
| choice | 1,029 | 0,301 | 89,5% | 0,019 | 100% |
| score | 0,579 | 0,454 | 88,6% | 0,077 | 100% |
| noul | 1,223 | 0,674 | 71,3% | 0,070 | 61,3% |

## Requisitos de hardware

- VRAM estimada: 2,76 GiB de pico en GPU con bf16, batch 1, según las mediciones del autor.
- GPU recomendadas: RTX 4060 Ti 8 GB es la plataforma de referencia medida; cualquier GPU consumer con al menos 4 GB de VRAM libre debería acomodar el modelo en bf16.
- Cabe en GPU consumer: sí, con margen amplio en tarjetas de 8 GB.
- Opciones de despliegue: motor `QEVEngine` de `qev_decision_index` o carga directa con `qev_runtime.option_model.OptionModel.load(path, device="cuda")` sobre un snapshot descargado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p95 en el peor caso de 630,4 ms y mediana p50 de 99,0 ms en RTX 4060 Ti 8 GB, batch 1, bf16, sobre 47 perfiles de petición de hasta 16 opciones a resolución completa (1,6 MP por imagen), con 3 ejecuciones de calentamiento y 30 cronometradas por perfil. El modelo padre QEV-2B v3 en modo accurate registra 736,4 ms de p95 y 122,9 ms de mediana con 4,44 GiB de pico.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice vision publico | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| QEV-1.3B | 1,31B | 8.192 tokens, 4 imagenes | 62,15 | Apache 2.0 | Hugging Face, requiere libreria `qev` |
| QEV-2B v3 | 2,21B | no disponible | 62,27 | Apache 2.0 (segun modelo base) | Hugging Face, requiere libreria `qev` |
| QEV-0.8B | no disponible | no disponible | no disponible | no disponible | Hugging Face, usado como control en las mediciones |

No se dispone de comparación con modelos de clasificación zero-shot de propósito general en la información proporcionada; la comparativa se limita a la familia QEV.

## Limitaciones y advertencias

- El modelo solo declara inglés; no se documenta soporte de otros idiomas.
- La puntuación del board completo no se conoce: solo se publica la mitad pública del JEV Decision Index y son ejecuciones propias del autor.
- El objetivo de error del 15% en abstención es una tasa observada en datos de desarrollo, no una garantía, y no se traslada a otros datos sin reajustar los umbrales.
- Cuando el modelo se abstiene, sigue devolviendo una respuesta; el consumidor debe comprobar el flag de abstención de forma explícita.
- Rendimiento bajo en MMMU-Pro vision (13,2) y R-Bench-M (19,5), y muy bajo en moderación con Hateful Memes (31,4): no es fiable como decisor único en esas tareas.
- El vocabulario recortado puede aumentar el número de tokens para texto fuera de los dominios cubiertos; las peticiones que exceden el presupuesto se rechazan, nunca se truncan.
- Solo se ofrece el modo accurate; el modo fast no está disponible en esta release.
- El cargador rechaza ficheros faltantes, extra o modificados según el SHA-256 del `manifest.json`, lo que exige usar exactamente los pesos publicados.
- Las revisiones hasta `e5cb6917b8421ca9b44a5a9f721d6229148217c1` mantienen el backbone en `backbone/`; versiones de `qev` anteriores a `9f3379cbcca6a63d43bd9cb9092f93d9e8e6371c` solo leen ese layout y requieren pasar `revision` explícita.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; al no generar texto libre, el riesgo principal es una probabilidad mal calibrada fuera de la distribución de desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ken-jo/QEV-1.3B
- Modelo base: https://huggingface.co/ken-jo/QEV-2B
- Dataset de resultados: https://huggingface.co/datasets/ken-jo/decision-index-results
- Repositorio de la librería qev: https://github.com/ken-jo/qev
