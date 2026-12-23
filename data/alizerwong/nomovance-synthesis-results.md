# AlizerWong/nomovance-synthesis-results

## Resumen

`AlizerWong/nomovance-synthesis-results` es un repositorio de resultados experimentales de síntesis de pesos, no un modelo único con pesos publicados. El autor, AlizerWong, documenta en su model card un conjunto de candidatos (R43, R45, R86, R87-Text, R84-ASR, R98, R99, R89V, REL76, R96-Speech, R93, R101 y R102) obtenidos mediante métodos de resolución numérica que generan nuevos pesos desplegables a partir de modelos existentes.

La propuesta técnica se divide en dos rutas: compilar nuevas funcionalidades dentro de arquitecturas preexistentes (por ejemplo, R43 pasa de 7/56 a 55/56 en problemas de composición de múltiples pasos) y sintetizar modelos nuevos desde cero a partir de múltiples fuentes (por ejemplo, R99 genera una arquitectura de seis capas de 32,27M de parámetros). Los tamaños abarcan desde 7,83M hasta 1,61B de parámetros.

El repositorio tiene 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, y no publica pesos ni pipeline de inferencia en la información disponible. Su relevancia es experimental: documenta una línea de investigación sobre compilación y fusión de pesos con métricas verificables por candidato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Variable por candidato: transformers de texto, modelos de visión, ASR y vídeo; no se detalla la arquitectura interna de cada uno |
| Parametros totales | Desde 7,83M (R89V) hasta 1,6106B (R93); candidatos principales: 1.544B (R43/R45), 1.552B (R98), 1.036292B (R101), 1.543212B (R102), 38,02M (REL76), 33,36M (R87-Text), 32,27M (R99), 22,71M (R86), 37,76M (R84-ASR), 95,61M (R96-Speech) |
| Parametros activos | No disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los volúmenes se estiman en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible; se mencionan "分片清单" (listas de fragmentos) y volúmenes en GB, pero no se especifica safetensors, GGUF ni otro formato |

## Arquitectura y entrenamiento

La model card describe dos metodologías. La primera conserva un tronco reutilizable y compila nuevas funciones mediante resolución numérica: R43 compila combinaciones de cálculo multi-paso sobre un modelo de 1.544B; R86 fusiona tres fuentes semánticas en un modelo de 22,71M; R87-Text integra tres orígenes en un modelo de texto independiente de 33,36M; R84-ASR combina cuatro modelos de voz en un transcriptor de 37,76M; R98 conserva el tronco de un modelo de código e incorpora puntuación semántica.

La segunda ruta construye el modelo objetivo desde cero a partir de múltiples fuentes: R99 genera una arquitectura de seis capas y todos sus pesos (32,27M); R89V sintetiza una arquitectura visual de cuatro etapas (7,83M); REL76 compila la computación interna de tres modelos Pythia en un LM generativo independiente (38,02M). Los candidatos R93, R101 y R102 documentan recompilaciones matemáticas completas de modelos de mil millones de parámetros, con verificaciones de coincidencia de predicciones (124/124 y 14/14 en R93; 98% de coincidencia en 50 vídeos de Kinetics-mini en R101; 35/35 fragmentos con hash coincidente y coseno de logits de 0,99994 en R102).

No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en modelos de la familia REL76 y en los candidatos de mil millones de parámetros (R43, R45, R98, R93, R102).
- Razonamiento matemático multi-paso y composición de operaciones: R43 alcanza 55/56 en problemas de combinación no vistos y 14/14 en dependencias de dos pasos; R45 obtiene 48/49 en combinaciones no vistas y 7/7 en recursión de seis pasos.
- Similitud semántica: R86 obtiene 85,51 en BIOSSES (Spearman ×100); R87-Text promedia 82,54 en tres pruebas públicas de 11.406 pares; R99 evalúa 11.656 pares en cuatro pruebas públicas.
- Clasificación de intención y texto: R99 reporta 56,17% en Banking77 y 46,71% MAP en AskUbuntu.
- Visión por computador: R89V obtiene 62,47% en ImageNette y 35,12% en ImageWoof (línea base aleatoria del 10%).
- Reconocimiento de voz: R84-ASR reduce el WER de 50,08% a 47,75% en 96 muestras reservadas de MINDS; R96-Speech logra 96,3973% en palabras clave y 92,7234% en intención sobre 6.874 muestras de SUPERB.
- Clasificación de vídeo: R101 mantiene un 98% de coincidencia de predicciones en 50 vídeos de validación de Kinetics-mini.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso conversacional ni capacidades multilingües.

## Casos de uso

- Investigación en compilación de pesos: usar los candidatos como referencia reproducible para validar métodos de síntesis numérica de pesos frente a los modelos fuente, comparando métricas por candidato.
- Evaluación de fusión semántica: emplear R86 o R87-Text como punto de partida para experimentos de similitud semántica con las pruebas públicas citadas (BIOSSES, 11.406 pares), verificando si la fusión supera a la media aritmética (82,87 frente a 82,54).
- Prototipado de modelos de voz ligeros: R84-ASR (37,76M) y R96-Speech (95,61M) permiten explorar transcripción y clasificación de intención en entornos con recursos limitados, aunque sin pesos publicados no es posible desplegarlos directamente.
- Verificación de recompilación matemática: R93, R101 y R102 sirven como casos de estudio para auditar que una recompilación de pesos produce predicciones equivalentes (124/124 en R93, 98% en R101, coseno 0,99994 en R102).
- Estudio de arquitecturas sintetizadas: R99 y R89V permiten analizar si una arquitectura generada desde cero (seis capas, 32,27M; cuatro etapas, 7,83M) alcanza capacidad medible frente a líneas base geométricas o aleatorias.
- Benchmark de razonamiento composicional: R43 y R45 son adecuados para reproducir pruebas de combinaciones controladas y recursión, con métricas explícitas de mejora frente a la mejor fuente única (7/56 a 55/56; 1/14 a 14/14).
- Análisis de fidelidad de tareas: R96-Speech y R98 permiten comparar la retención de capacidad tras la compilación (por ejemplo, MMLU College CS de 42% a 45% y BIOSSES de 0,1902 a 0,4733 en R98).

## Benchmarks y rendimiento

| Candidato | Prueba | Resultado | Referencia |
|---|---|---|---|
| R43 | 56 problemas de combinación no vistos | 55/56 | Mejor fuente única: 7/56 |
| R43 | Dependencias de dos pasos | 14/14 | Mejor fuente única: 1/14 |
| R45 | 49 combinaciones no vistas | 48/49 | No disponible |
| R45 | Recursión de seis pasos | 7/7 | No disponible |
| R86 | BIOSSES (Spearman ×100) | 85,51 | Mejor fuente: 81,64; media aritmética: 82,87 |
| R87-Text | Tres pruebas semánticas (11.406 pares) | 82,54 de media | Mejor fuente: 82,10; E5 mismo tamaño: 81,29 |
| R84-ASR | WER en 96 muestras MINDS | 47,75% | Mejor fuente: 50,08% |
| R98 | MMLU College CS | 45% | Coder original: 42% |
| R98 | BIOSSES (correlación) | 0,4733 | Coder original: 0,1902 |
| R99 | Banking77 | 56,17% | No disponible |
| R99 | AskUbuntu MAP | 46,71% | No disponible |
| R89V | ImageNette | 62,47% | Aleatorio: 10% |
| R89V | ImageWoof | 35,12% | Aleatorio: 10% |
| REL76 | PPL de texto largo (alineado por capas) | 305,63 | 780,53 |
| R96-Speech | SUPERB palabras clave / intención | 96,3973% / 92,7234% | Cercano al original |
| R93 | Coincidencia de predicciones | 124/124 y 14/14 | No disponible |
| R101 | Coincidencia en Kinetics-mini (50 vídeos) | 98% | No disponible |
| R102 | Hash de fragmentos / coseno de logits | 35/35 / 0,99994 | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los volúmenes en BF16 indicados permiten estimar aproximadamente 3,09 GB (R43/R45), 3,104 GB (R98), 3,227 GB (R93), 2,073 GB (R101), 3,087 GB (R102), 191,22 MB (R96-Speech), 76,04 MB (REL76), 66,72 MB (R87-Text), 64,54 MB (R99), 75,52 MB (R84-ASR), 45,42 MB (R86) y 15,66 MB (R89V).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; los candidatos de decenas de millones de parámetros (R86, R87-Text, R99, R84-ASR, R89V, REL76) serían compatibles en teoría con GPUs de consumo por volumen, pero no hay pesos publicados para verificarlo.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nomovance-synthesis-results (candidatos) | 7,83M a 1,6106B | No disponible | Métricas por candidato (ver tabla) | No disponible | Repositorio de resultados, sin pesos publicados |
| Pythia (fuente citada en REL76) | No especificado en la ficha | No disponible | No disponible | No disponible | No disponible |
| E5 (referencia en R87-Text) | Mismo tamaño que R87-Text (33,36M) | No disponible | 81,29 en las tres pruebas semánticas | No disponible | No disponible |
| Coder original (referencia en R98) | 1.552B | No disponible | MMLU College CS 42%; BIOSSES 0,1902 | No disponible | No disponible |

La información proporcionada no permite una comparativa completa con alternativas comerciales o de código abierto equivalentes; los únicos puntos de referencia son los modelos fuente citados en la propia model card.

## Limitaciones y advertencias

- El repositorio no publica pesos, pipeline ni formato de inferencia; los candidatos descritos no son desplegables directamente a partir de esta información.
- No se declara licencia, por lo que no puede asumirse uso comercial ni redistribución.
- No se especifican idiomas soportados, longitud de contexto ni tipos de cuantización.
- Las métricas son autoinformadas por el autor y corresponden a conjuntos de prueba pequeños (56, 49, 96, 50 muestras en varios casos), lo que limita la generalización de los resultados.
- No hay evidencia de evaluación en tareas conversacionales, tool calling, agentes o multilingüismo.
- El riesgo de alucinación y los sesgos no están documentados.
- Los volúmenes en GB son estimaciones en BF16 o cifras de informes originales; no se garantiza su correspondencia con artefactos descargables.
- La fecha de creación indicada (2026-12-23) es posterior a la fecha actual en el momento de redactar esta ficha, lo que debe tenerse en cuenta al verificar la información.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlizerWong/nomovance-synthesis-results
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
