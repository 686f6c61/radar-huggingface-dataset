# arunachala-ai/thuli-arunachala-ai-gguf

## Resumen

Thuli Arunachala AI es un modelo de lenguaje de 7.463 millones de parametros afinado para funcionar como tutor academico de estudiantes de ingenieria de la Universidad Anna (Tamil Nadu, India). Lo desarrollan los estudiantes del Departamento de IA y Ciencia de Datos del Arunachala Hitech College of Engineering, con la mentoria de Zyora Labs, y esta publicado bajo licencia Apache 2.0. La ficha que nos ocupa es la version cuantizada en GGUF del modelo base `arunachala-ai/thuli-arunachala-ai`, pensada para ejecutarse en el portatil de un estudiante sin GPU dedicada.

El modelo resuelve un problema muy concreto: ofrecer explicaciones de conceptos de ingenieria, generacion y depuracion de codigo, resolucion de problemas numericos paso a paso y respuestas en formato de examen de la Universidad Anna, incluyendo el conocimiento de la estructura de los reglamentos R2021 y R2025. Ademas, esta disenado para responder en ingles o en tanglish (mezcla de tamil e ingles habitual entre los estudiantes de la region) y para rechazar la invencion de codigos de asignatura inexistentes.

La relevancia actual del modelo es doble: por un lado, demuestra un caso de uso de IA open source aplicada a educacion localizada, con un conjunto de evaluaciones propio y verificable; por otro, su empaquetado GGUF con un cuantizado Q4_K_M de 5,0 GB y un proyector multimodal opcional de 532 MB lo hacen desplegable en hardware de consumo, con velocidades medidas de 35 tok/s en Apple M5 y 12-20 tok/s en portatiles convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; la model card no detalla la arquitectura interna) |
| Parametros totales | 7.463.013.674 (7,46 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los comandos de ejemplo de llama.cpp; la model card no declara un maximo oficial) |
| Tipos de cuantizacion | Q4_K_M (5,0 GB) para el modelo; Q8 (532 MB) para el proyector multimodal `mmproj-thuli-q8.gguf` |
| Idiomas soportados | ingles (en) y tamil (ta); con capacidad de responder en tanglish cuando se le solicita |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones ocultas) ni sobre el proceso de entrenamiento: no se indica el numero de tokens utilizados, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Lo unico verificable es el recuento de parametros del safetensors (7,46 B) y el hecho de que el modelo base es `arunachala-ai/thuli-arunachala-ai`, sobre el que se aplica la cuantizacion Q4_K_M.

El aspecto diferencial del entrenamiento, segun la model card, es el dominio de especializacion: el modelo conoce la estructura de los reglamentos academicos R2021 y R2025 de la Universidad Anna y ha sido ajustado para no inventar codigos de asignatura que no existen. Tambien se ha trabajado la alternancia de idioma ingles/tanglish y la produccion de JSON valido, capacidades que aparecen explicitamente en el conjunto de evaluaciones del autor.

## Capacidades

- Generacion de texto y explicacion de conceptos de ingenieria con ejemplos, cubriendo las seis ramas evaluadas por el autor.
- Generacion de codigo completo en ocho lenguajes de programacion y depuracion de codigo existente.
- Resolucion de problemas numericos con pasos intermedios explicitos.
- Preparacion de respuestas en formato de examen de la Universidad Anna.
- Generacion de flashcards y cuestionarios de estudio.
- Respuesta en ingles o en tanglish segun la peticion del usuario.
- Conocimiento de la estructura de los reglamentos R2021 y R2025 de la Universidad Anna.
- Rechazo controlado de codigos de asignatura inexistentes (capacidad evaluada con 8/8 en la model card).
- Salida en JSON valido (6/6 en las evaluaciones del autor).
- Comprension de imagenes de apuntes, diagramas y escritura a mano mediante el proyector multimodal opcional `mmproj-thuli-q8.gguf`.
- Endpoint compatible con la API de OpenAI a traves de `llama-server`.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Tutoria academica de ingenieria: el modelo explica conceptos de las seis ramas cubiertas con ejemplos y resuelve dudas paso a paso, lo que lo hace adecuado como companero de estudio en asignaturas del grado.
- Preparacion de examenes de la Universidad Anna: genera respuestas en el formato esperado por la universidad y conoce la estructura de los reglamentos R2021 y R2025, de modo que el estudiante puede practicar con el formato real.
- Generacion y depuracion de codigo en el portatil del estudiante: con el cuantizado Q4_K_M de 5,0 GB y llama.cpp, el modelo escribe codigo completo en ocho lenguajes y corrige errores sin necesidad de GPU dedicada.
- Estudio con apuntes fotografiados: cargando el proyector multimodal opcional, el modelo puede leer fotos de notas, diagramas y escritura a mano, util para digitalizar y consultar material de clase.
- Creacion de material de repaso: genera flashcards y cuestionarios a partir de los temas solicitados, con salida en JSON valido para integrarla en aplicaciones de estudio.
- Soporte bilingue para estudiantes tamiles: responde en tanglish cuando se le pide, lo que reduce la barrera idiomatica en la explicacion de conceptos tecnicos.
- Despliegue local sin conectividad: al ejecutarse con llama.cpp sobre CPU (12-20 tok/s en portatiles tipicos), funciona en entornos con internet limitado o para preservar la privacidad de los apuntes del estudiante.

## Benchmarks y rendimiento

La model card incluye un conjunto de evaluaciones propio del autor, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K). Se reproducen tal cual:

| Area | Resultado |
|---|---|
| Explicar conceptos (6 ramas) | 12 / 12 |
| Dar codigo completo (8 lenguajes) | 12 / 12 |
| Depurar y corregir codigo | 4 / 4 |
| Resolver problemas numericos con pasos | 6 / 6 |
| Rechazar codigos de asignatura desconocidos | 8 / 8 |
| Correccion factual | 8 / 8 |
| Ingles cuando se solicita | 10 / 10 |
| Tanglish cuando se solicita | 5 / 5 |
| Salida JSON valida | 6 / 6 |
| Comprobaciones end-to-end de la app | 26 / 26 |

Rendimiento de inferencia medido por el autor:

| Maquina | Generacion |
|---|---|
| Apple M5, 16 GB (Metal) | 35 tok/s |
| Servidor de 48 nucleos, solo CPU | 22 tok/s |
| Portatil tipico de estudiante, CPU | 12-20 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: 8 GB minimo, 16 GB recomendable.
- Disco: 6 GB para el modelo; 6,5 GB si se anade el proyector multimodal.
- VRAM estimada para inferencia: el cuantizado Q4_K_M ocupa 5,0 GB, por lo que cabe en GPUs de consumo con 6-8 GB de VRAM; en CPU no requiere VRAM.
- GPU recomendadas: no se especifican modelos concretos; el autor destaca la aceleracion en Apple Silicon (Metal) y no exige GPU dedicada.
- Cabe en GPU de consumo: si, con 6-8 GB de VRAM para el modelo en Q4_K_M; el proyector multimodal anade 532 MB.
- Opciones de despliegue: llama.cpp (`llama-server`), la aplicacion `npx thuli` (descarga motor y modelo y abre en el navegador) y cualquier cliente compatible con el endpoint OpenAI en `http://127.0.0.1:8080/v1`.
- Latencia y throughput: 35 tok/s en Apple M5 con Metal, 22 tok/s en servidor de 48 nucleos solo CPU y 12-20 tok/s en portatiles tipicos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones publicadas con modelos de la misma categoria en la informacion proporcionada. Como referencia de categoria, se trata de un modelo de 7,46 B parametros bajo licencia Apache 2.0, desplegable en GGUF sobre hardware de consumo, lo que lo situa en la franja de modelos abiertos de ~7-8 B; sin embargo, no se han publicado resultados que permitan una comparacion rigurosa con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Thuli Arunachala AI (GGUF) | 7,46 B | 4096 (usado en ejemplos) | Apache 2.0 | GGUF | Tutor de ingenieria Universidad Anna, ingles/tanglish |
| Alternativas de ~7-8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede afirmar cosas incorrectas con seguridad, especialmente codigos de asignatura, creditos, formulas y respuestas de examen; debe verificarse siempre contra el plan de estudios oficial.
- Riesgo de alucinacion en contenido academico: aunque se evalua el rechazo de codigos de asignatura inexistentes (8/8), no hay garantia fuera del conjunto evaluado.
- Sesgos conocidos: no documentados en la model card; al estar especializado en el contexto educativo de la Universidad Anna, su cobertura fuera de ese dominio es limitada.
- Limitaciones de idioma: solo se declaran ingles y tamil; el tanglish se trata como capacidad adicional, no como idioma formalmente soportado.
- Limitacion de contexto: los ejemplos de despliegue usan 4096 tokens; no se declara un maximo oficial y ventanas mayores no estan verificadas.
- Las evaluaciones presentadas son internas del autor, no benchmarks estandar revisados por terceros.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta pensado como companero de estudio y no como fuente de referencia academica.
- No se documenta soporte de tool calling ni de razonamiento agente multi-paso, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arunachala-ai/thuli-arunachala-ai-gguf
- Modelo base: https://huggingface.co/arunachala-ai/thuli-arunachala-ai
- Model card del modelo base (desglose completo de evaluaciones): https://huggingface.co/arunachala-ai/thuli-arunachala-ai
