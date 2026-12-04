# Kiriti-Ray/binding-clip

## Resumen

BindingCLIP es un experimento de investigación sobre generalización composicional en modelos visión-lenguaje, publicado por el desarrollador independiente Kiriti-Ray. No es un modelo de propósito general, sino una familia de cuatro variantes compactas (entre 977.451 y 1.082.529 parámetros) entrenadas desde cero para responder una pregunta concreta: si un modelo sigue emparejando correctamente imágenes y descripciones cuando colores y formas familiares aparecen en combinaciones nuevas. El trabajo se enmarca en el benchmark CLEVR-CoGenT, que separa la distribución de entrenamiento de la de evaluación para forzar esta prueba.

La relevancia del modelo no está en su tamaño ni en sus capacidades generales, sino en su resultado empírico: en un split disjunto de CLEVR-CoGenT, la variante "factorized pair" (977.451 parámetros) ordena la descripción correcta por encima de las dos alternativas el 86,1% de las veces, frente al 40,5% del modelo que aprende puntuaciones de pares de regiones. La diferencia de 45,5 puntos porcentuales sugiere que factorizar la predicción de color y forma por separado mejora la robustez ante recombinaciones, a costa de un rendimiento algo menor en la distribución original.

El modelo se distribuye con pesos en safetensors y licencia MIT, está implementado en PyTorch y no incluye pipeline declarado en Hugging Face. Su utilidad es principalmente académica y de referencia para quien investigue grounding visual, ranking de descripciones o sesgos composicionales en arquitecturas pequeñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Variantes basadas en stem convolucional, vision transformer de cuatro capas y encoder de descripciones; la variante factorized usa stem en escala de grises más rama convolucional RGB |
| Parametros totales | 977.451 (factorized pair), 1.026.689 (global), 1.067.905 (unary), 1.082.529 (learned pair) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las descripciones del dataset CLEVR están en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

BindingCLIP evalúa cuatro variantes con funciones de puntuación distintas sobre una base compartida. Las tres primeras (global, unary y learned pair) comparten un stem convolucional, un vision transformer de cuatro capas y un encoder de descripciones. La variante factorized separa la predicción de color a partir de parches RGB y la de forma a partir de parches en escala de grises, combina las log-probabilidades de cada frase y agrega sobre pares ordenados de parches que satisfacen la relación izquierda/derecha de la descripción. Las variantes con grounding puntúan sobre una rejilla de 6 × 6.

El entrenamiento se realizó desde cero en un MacBook Pro con chip M5 Max, minimizando entropía cruzada sobre tres descripciones candidatas por imagen (la verdadera, una con los colores intercambiados y otra con la relación espacial invertida). La supervisión de localización usa las anotaciones de escena de CLEVR. La motivación de puntuar regiones frente a frases proviene de PowerCLIP (CVPR 2026). Los checkpoints se seleccionaron con el split de condición A y el primer slice de condición B; el slice disjunto de condición B se evaluó una vez fijados los checkpoints, lo que refuerza la validez del resultado principal.

## Capacidades

- Ranking de descripciones candidatas para una imagen: dado un par imagen-descripción y alternativas, devuelve una puntuación que permite ordenarlas.
- Discriminación de intercambios de color entre dos objetos de una escena.
- Discriminación de inversiones espaciales izquierda/derecha.
- Generalización composicional a combinaciones de color y forma no vistas durante el entrenamiento (evaluada en CLEVR-CoGenT).
- Localización aproximada de regiones asociadas a cada frase de la descripción (en las variantes con grounding).
- No soporta tool calling, function calling, agentes, modo thinking, visión general, audio ni generación de texto libre.
- Capacidad multilingüe: no disponible; el entrenamiento y la evaluación se limitan a descripciones de CLEVR en inglés.

## Casos de uso

- Investigación en generalización composicional: usar las cuatro variantes como línea base reproducible para medir cómo distintas funciones de puntuación resisten recombinaciones de atributos en CLEVR-CoGenT.
- Evaluación de sesgos de binding en modelos visión-lenguaje: emplear el modelo factorized como referencia de lo que una arquitectura pequeña puede lograr en emparejamiento color-forma y contrastarlo con modelos mayores.
- Docencia y divulgación: el reducido tamaño (menos de 1,1 millones de parámetros) y el entrenamiento en un solo portátil lo hacen adecuado para explicar grounding visual y ranking de descripciones en un curso.
- Prototipado de verificación de descripciones en dominios sintéticos: en pipelines con escenas de objetos geométricos etiquetados, el modelo puede filtrar descripciones incorrectas antes de pasarlas a un sistema mayor.
- Estudio de arquitecturas de puntuación: comparar empíricamente scoring global, unario, de pares aprendidos y factorizado sobre el mismo dataset para decidir qué diseño conviene en una aplicación concreta.
- Reproducción de experimentos: el repositorio de GitHub y los informes JSON de resultados permiten replicar las métricas y auditar los intervalos de confianza calculados por bootstrap.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre CLEVR-CoGenT. La exactitud conjunta cuenta un ejemplo solo si la descripción verdadera supera estrictamente a las dos alternativas.

| Variante | Parametros | Condicion A | Primera condicion B | Condicion B disjunta |
|---|---:|---:|---:|---:|
| Global | 1.026.689 | 39,5% | 13,5% | 14,5% |
| Unary | 1.067.905 | 41,2% | 15,8% | 17,3% |
| Learned pair | 1.082.529 | 93,9% | 39,9% | 40,5% |
| Factorized pair | 977.451 | 88,8% | 86,2% | 86,1% |

Desglose en condición B disjunta:

| Variante | Intercambio de color | Inversion espacial | Conjunta, solo formas distintas | Conjunta, todas (IC 95%) |
|---|---:|---:|---:|---:|
| Global | 25,7% | 51,3% | 8,0% | 14,5% (13,3-15,7%) |
| Unary | 33,4% | 49,8% | 12,7% | 17,3% (16,1-18,5%) |
| Learned pair | 46,7% | 80,1% | 24,9% | 40,5% (38,6-42,3%) |
| Factorized pair | 87,7% | 94,4% | 83,0% | 86,1% (84,6-87,5%) |

La ventaja del modelo factorized sobre learned pair en condición B disjunta es de 45,5 puntos porcentuales (intervalo pareado del 95%: +43,5 a +47,8, con 1.000 remuestreos bootstrap). En condición A, el modelo learned pair supera al factorized en 5,1 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de las variantes, dado el tamaño de menos de 1,1 millones de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el entrenamiento original se hizo en un MacBook Pro con M5 Max, por lo que la inferencia en CPU o en GPUs de gama baja es viable.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores, así como en Apple Silicon mediante MPS.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos de gran tamaño.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| BindingCLIP (factorized) | 977.451 | No disponible | 86,1% de exactitud conjunta en condición B disjunta | MIT | Pesos en Hugging Face y código en GitHub |
| BindingCLIP (learned pair) | 1.082.529 | No disponible | 40,5% en la misma prueba | MIT | Igual |
| CLIP original | No disponible en esta ficha | No disponible | No evaluado en este experimento | No disponible | Público |
| PowerCLIP | No disponible en esta ficha | No disponible | Inspiración metodológica, sin comparación directa publicada aquí | No disponible | Público |

No se dispone de resultados de modelos comparables en la misma prueba dentro de la información proporcionada; la comparativa se limita a las variantes internas del propio trabajo.

## Limitaciones y advertencias

- El modelo no es un sistema de visión-lenguaje de propósito general: solo puntúa descripciones candidatas sobre escenas sintéticas de tipo CLEVR con dos objetos y relaciones espaciales explícitas.
- El vocabulario y la gramática están restringidos al dominio de CLEVR; no se ha evaluado en imágenes reales ni en descripciones libres.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el ranking puede ser erróneo en escenas fuera de distribución o con más de dos objetos.
- La ventaja del modelo factorized se midió con checkpoints fijados antes de evaluar el slice disjunto; los intervalos reflejan variación entre imágenes, no entre reentrenamientos.
- En condición A (distribución original) el modelo learned pair supera al factorized, por lo que la elección de variante depende del escenario de despliegue.
- No hay información sobre sesgos demográficos, geográficos o culturales porque el dataset es sintético y no contiene personas.
- La licencia MIT permite uso comercial, pero el modelo carece de garantías y su aplicabilidad fuera de investigación es muy limitada.
- No se documentan requisitos de formato de entrada, tokenizador ni instrucciones de uso más allá de los scripts del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiriti-Ray/binding-clip
- Pesos versión v0.1.0: https://huggingface.co/Kiriti-Ray/binding-clip/tree/v0.1.0
- Repositorio GitHub: https://github.com/Kiriti96-Ray/binding-clip
- Paper de PowerCLIP (CVPR 2026): https://openaccess.thecvf.com/content/CVPR2026/papers/Kawamura_PowerCLIP_Powerset_Alignment_for_Contrastive_Pre-Training_CVPR_2026_paper.pdf
- Resultados condición A: reports BOOTSTRAP valA.json en el repositorio
- Resultados primera condición B: reports/valB.json en el repositorio
- Resultados condición B disjunta: reports/valB-offset1000.json en el repositorio
- Escena de ejemplo: examples/cogent-valB.png en el repositorio
- Descripciones candidatas de ejemplo: examples/captions.json en el repositorio
