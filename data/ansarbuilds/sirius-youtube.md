# ansarbuilds/Sirius-YouTube

## Resumen

Sirius-YouTube es un clasificador de texto en formato cross-encoder, derivado del modelo de embeddings BAAI/bge-small-en-v1.5 y destilado desde Sirius-Core (a su vez destilado de Qwen3-32B). Lo desarrolla el usuario ansarbuilds y su funcion es actuar como router binario para youtube.com: distingue contenido formativo genuino (tutoriales practicos, clases, walkthroughs de codigo o fiscalidad, etiquetado como ON_TASK) de contenido de procrastinacion productiva, gaming, musica regional, comedia o clickbait (etiquetado como RABBIT_HOLE).

El modelo es relevante por su perfil de despliegue: con unos 33 millones de parametros y un artefacto ONNX cuantizado a int8 de apenas 32,49 MB, ofrece una latencia p50 de 6,03 ms en CPU Apple M4 con ventana de 256 tokens. Esto lo hace apto para ejecutarse en el propio navegador o en un servicio ligero de clasificacion en tiempo real, sin GPU.

Se distribuye bajo licencia MIT y forma parte de un sistema de dos etapas junto a Sirius-Core, que actua como primer filtro. El repositorio ocupa 0,1 GB y el modelo esta pensado especificamente para el dominio de YouTube en ingles, no como clasificador generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (cross-encoder) derivado de BAAI/bge-small-en-v1.5 |
| Parametros totales | ~33 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (ventana de inferencia declarada) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | no disponible (entrenado sobre plantillas sinteticas en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX cuantizado int8 (32,49 MB) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en la arquitectura BERT de bge-small-en-v1.5, reutilizada como base y afinada para clasificacion binaria de relevancia. El modelo evalua conjuntamente el par (consulta o contexto, titulo o metadatos del video) y emite una puntuacion que, con umbral 0,81, decide entre ON_TASK y RABBIT_HOLE.

El entrenamiento se realizo exclusivamente sobre plantillas sinteticas deterministas (helpful_videos.py, build_v2_dataset.py, build_v3_dataset.py) con replay por divergencia KL (train_v3_local.py), partiendo del modelo Sirius-Core, destilado a su vez de Qwen3-32B bajo licencia Apache-2.0. El autor declara cero registros de navegacion personal y cero salidas de OpenAI, Anthropic o Google/Gemma. La innovacion principal es el enfoque de destilacion en cascada con datos sinteticos y un router dual (Sirius-Core + Sirius-YouTube) para reducir falsos positivos.

## Capacidades

- Clasificacion binaria de videos de YouTube en ON_TASK (tutoriales, clases, walkthroughs) frente a RABBIT_HOLE (vlogs, gaming, musica, comedia, clickbait).
- Puntuacion de relevancia tipo cross-encoder con umbral configurable (0,81 en los benchmarks publicados).
- Inferencia en CPU con latencia de milisegundos de un digito (p50 6,03 ms, p95 11,59 ms en Apple M4).
- Integracion como segundo etapa de un router dual junto a Sirius-Core.
- Ejecucion via ONNX Runtime, apta para entornos sin GPU y potencialmente para navegador.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de distracciones en extensiones de navegador: el modelo clasifica en milisegundos cada video sugerido en youtube.com y permite ocultar los RABBIT_HOLE, ejecutandose en ONNX Runtime dentro del propio navegador gracias a sus 32,49 MB.
- Herramientas de productividad y enfoque para usuarios con TDAH: integrado en un bloqueador de distracciones, decide si una sugerencia es formativa o una perdida de tiempo, con latencia imperceptible en CPU.
- Router de recomendaciones en aplicaciones educativas: dado un titulo y metadatos, el sistema prioriza tutoriales y clases sobre vlogs de "un dia en la vida de un ingeniero de IA".
- Moderacion de contenido en plataformas de aprendizaje: clasificacion de catalogos de video para separar material didactico de contenido de entretenimiento antes de indexarlo.
- Pipeline de curacion de datasets: etiquetado automatico de grandes volumenes de titulos de YouTube para construir corpus de tutoriales tecnicos.
- Segunda etapa de un sistema de recuperacion: combinado con Sirius-Core, refina candidatos con un cross-encoder ligero antes de presentarlos al usuario, reduciendo falsos positivos (0 ON_TASK false nudges en el split bloqueado).
- Servicio de clasificacion de bajo coste: desplegado en CPU en un contenedor pequeno, atiende peticiones con throughput alto sin necesidad de GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| helpful_bench.json (174 videos generales de YouTube) | 89,7% (156/174) |
| Router dual (Sirius-Core v3 + Sirius-YouTube v3) sobre v3_realworld_bench.json (231 filas) | 91,3% precision / 96,0% recall (95/99) |
| Router dual sobre sirius_bench.json, split de test bloqueado (364 filas) | 94,9% recall (148/156), 0 falsos ON_TASK |
| Tamano ONNX int8 | 32,49 MB |
| Latencia en CPU M4 (p50 / p95) | 6,03 ms / 11,59 ms |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible; las metricas son propias del autor sobre conjuntos de evaluacion especificos del dominio.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU y su artefacto ONNX int8 ocupa 32,49 MB.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede ejecutarlo, pero el diseno apunta a CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (navegador, Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: ONNX Runtime (CPU o Web), con conversion posible a otros runtimes ONNX-compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 6,03 ms y p95 de 11,59 ms en Apple M4 CPU con ventana de 256 tokens; el throughput no se especifica, pero con esa latencia un solo nucleo puede atender cientos de peticiones por segundo en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sirius-YouTube | ~33 M | 256 tokens | Clasificacion binaria de videos de YouTube | MIT | Hugging Face (ONNX int8) |
| BAAI/bge-small-en-v1.5 (base) | ~33 M | 512 tokens | Embeddings y reranking generico | MIT | Hugging Face |
| Cross-encoders BERT pequenos (p. ej. MiniLM) | 22-33 M | 256-512 tokens | Clasificacion y reranking generico | MIT/Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada; la comparacion se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con plantillas sinteticas: puede generalizar mal a titulos y metadatos reales fuera de los patrones cubiertos.
- Dominio muy restringido a youtube.com y a contenido en ingles; no se declaran idiomas soportados.
- Ventana de 256 tokens: no procesa transcripciones ni descripciones largas.
- Umbral de decision fijado en 0,81 para los benchmarks; cambiarlo altera precision y recall y requiere revalidacion.
- Riesgo de sesgo derivado de las plantillas sinteticas y de la destilacion desde Qwen3-32B, no evaluado por el autor.
- No es un modelo generativo: no admite tool calling, agentes, vision ni audio.
- Aunque la licencia es MIT, el uso comercial exige verificar las obligaciones heredadas de la cadena de destilacion (bge-small-en-v1.5 y Qwen3-32B, Apache-2.0).
- Solo 78 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ansarbuilds/Sirius-YouTube
- Sirius-Core (modelo complementario): https://huggingface.co/ansarbuilds/Sirius-Core
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
