# Huang-QS/MM-Tutor-3B-MLX-Q8

## Resumen

MM-Tutor-3B-MLX-Q8 es un ajuste fino ligero, en formato MLX de 8 bits, del modelo Qwen/Qwen2.5-3B-Instruct, desarrollado por Huang-QS en el contexto de un proyecto academico de la asignatura de Tecnologia Multimedia de la Universidad de Jiangnan (China). El modelo esta disenado como tutor educativo local para el curso de Tecnologia Multimedia, con enfasis en generacion aumentada por recuperacion (RAG) resistente a ruido segun la metodologia RAFT y en salidas estructuradas de caracter pedagogico.

Resuelve dos problemas concretos: la fidelidad de las respuestas cuando el contexto recuperado contiene pasajes de distraccion (evitando alucinaciones y rechazando preguntas fuera del dominio del curso) y la produccion de respuestas con una estructura fija que una interfaz frontend puede parsear y renderizar como tarjetas didacticas. La arquitectura subyacente es un transformer tipo Qwen2 (el de Qwen2.5-3B-Instruct), y el paquete distribuido ocupa 3,3 GB en el repositorio de Hugging Face.

Su relevancia actual es acotada pero clara: demuestra un flujo completo de ajuste mediante LoRA nativo con `mlx_lm`, fusion de pesos y despliegue 100 % offline en Apple Silicon, con una carga de 0,83 s, unos 21,6 tok/s de generacion y unos 3,6 GB de memoria unificada, sin coste de API. Es un modelo de nicho, orientado a docencia y a experimentacion con RAG fiel en equipos de escritorio con chip de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (familia Qwen2.5), ajustado con LoRA y fusionado |
| Parametros totales | ~3B (base Qwen/Qwen2.5-3B-Instruct; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la base Qwen2.5-3B-Instruct soporta hasta 32 768 tokens segun especificaciones publicas de Qwen; el modelo card no lo declara) |
| Tipos de cuantizacion | 8-bit MLX (pesos fusionados en 8 bits) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | No disponible (la model card no declara licencia; conviene verificar la de la base Qwen2.5-3B-Instruct, que es Apache 2.0 en el repositorio oficial de Qwen) |
| Formato de pesos | MLX / safetensors (repositorio de 3,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen/Qwen2.5-3B-Instruct en formato MLX de 8 bits y aplica un ajuste fino nativo con `mlx_lm.lora` sobre 12 capas, durante 180 pasos, con tasa de aprendizaje de 1e-5, `--mask-prompt`, acumulacion de gradiente de 4 y sin aparicion de NaN. La perdida de validacion descendio de 1,927 a 1,086. Posteriormente, los adaptadores se fusionaron al modelo base mediante `mlx_lm.fuse` y se exporto el resultado cuantizado en 8 bits.

El conjunto de datos de entrenamiento es propio y se denomina `data_mlx_v4`: 740 ejemplos de entrenamiento y 82 de validacion, con una longitud maxima de 768 tokens por ejemplo y sin filtracion del conjunto de test. Se compone de cuatro subconjuntos: RAG bilingue con metodo RAFT (asi como rechazo puro), conocimento general de informatica en varios puntos, respuestas pedagogicas con la estructura de cuatro secciones y diagnostico de experimentos de algoritmos con calculo programatico exacto. No se informa de fases de RLHF ni DPO; el entrenamiento se limita a LoRA supervisado.

La innovacion destacable no es arquitectonica sino metodologica: el uso de RAFT (Retrieval Augmented Fine-Tuning) para que el modelo aprenda a localizar la evidencia relevante entre fragmentos de ruido y a rechazar preguntas cuando la evidencia no esta en el contexto, junto con un esquema de salida fijo que facilita el renderizado en una interfaz educativa.

## Capacidades

- Generacion de texto conversacional en chino e ingles, orientada a tutoria academica.
- Respuesta aumentada por recuperacion con resistencia a distracones (RAFT): extraccion de la evidencia correcta dentro de contextos de recuperacion con varios parrafos.
- Rechazo controlado ante preguntas fuera del dominio del curso, en lugar de fabricar respuestas.
- Salida estructurada de cuatro secciones para preguntas de conocimiento del curso: `【核心原理】` (principio central), `【直观类比】` (analogia intuitiva), `【易错考点】` (errores frecuentes) y `【动手实验】` (experimento practico).
- Salida estructurada de tres secciones para correccion de experimentos de algoritmos: `【数值核验】` (verificacion numerica), `【定理对照】` (contraste con el teorema) y `【调参建议】` (recomendaciones de ajuste de parametros).
- Ejecucion local y offline en Apple Silicon mediante `mlx_lm`, con 0,83 s de carga y unos 21,6 tok/s de generacion.
- Sin soporte declarado de tool calling, vision, audio ni modo de razonamiento explicito con etiquetas think. La model card no menciona capacidades de agente ni multi-step reasoning.

## Casos de uso

- Tutoria de la asignatura de Tecnologia Multimedia: el modelo responde preguntas como el escaneo Zig-Zag de la codificacion JPEG generando las cuatro secciones pedagogicas, lo que permite verlo como tarjetas en un frontend.
- Sistema RAG docente resistente a ruido: dado un contexto recuperado con fragmentos irrelevantes de un repositorio de apuntes, el modelo extrae la evidencia correcta y cita su fuente; en la evaluacion declara una precision de cita del 100 % en un mini benchmark de 16 preguntas.
- Rechazo de consultas fuera de dominio: en un asistente de curso, el modelo puede negarse a responder sobre temas ajenos al temario en lugar de inventar, evitando la generacion de contenido erroneo en produccion.
- Correccion automatica de experimentos de algoritmos: al recibir los resultados numericos de un estudiante, el modelo produce la verificacion numerica, el contraste con el teorema y sugerencias de ajuste de parametros, con una estructura que un corrector automatico puede parsear.
- Despliegue local en aula o laboratorio sin conexion: un servidor OpenAI-compatible en el puerto 8090 con `mlx_lm server` permite ofrecer el asistente en portatiles con chip de Apple sin depender de servicios en la nube ni incurrir en costes de API.
- Prototipado rapido de sistemas de ensenanza: por su tamano (3,3 GB) y su tiempo de carga inferior al segundo, es adecuado para pruebas iterativas de prompts y esquemas de salida en un entorno de desarrollo con memoria unificada moderada.
- Evaluacion comparativa de tecnicas RAG: al publicar el autor el benchmark Mini-RAFT-Bench de 16 preguntas frente al modelo base, es util como referencia para comparar estrategias de ajuste RAFT y fusion de adaptadores.

## Benchmarks y rendimiento

El modelo card publica un benchmark propio denominado Mini-RAFT-Bench, de 16 preguntas, comparando el modelo ajustado con el Qwen2.5-3B (MLX Q8) original:

| Metrica | Qwen2.5-3B (MLX Q8) | MM-Tutor-3B v4 (MLX Q8) | Mejora |
|---|---:|---:|---:|
| Tasa de acierto con respuesta (12 preguntas) | 58,3 % (7/12) | 91,7 % (11/12) | +33,4 puntos |
| Precision de cita de fuente (12 preguntas) | 100,0 % (12/12) | 100,0 % (12/12) | Igual |
| Tasa de fidelidad global (16 preguntas) | 68,8 % (11/16) | 81,2 % (13/16) | +12,4 puntos |
| Tiempo de carga local | 0,85 s | 0,83 s | Ligeramente mejor |

Otros datos medidos: generacion de aproximadamente 21,6 tok/s y consumo de unos 3,6 GB de memoria unificada en Apple Silicon. No hay resultados publicados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- El modelo esta pensado y empaquetado para Apple Silicon con el runtime MLX: requiere una version de macOS y de `mlx-lm` compatibles con modelos de 8 bits.
- Memoria unificada: el autor informa de unos 3,6 GB de consumo durante la generacion; con el repo de 3,3 GB en disco, un Mac con 8 GB de memoria unificada es el minimo practico, y 16 GB da margen para el servidor y el frontend.
- No cabe de forma practica en GPU NVIDIA o AMD sin conversion previa: los pesos son safetensors en formato MLX de 8 bits, por lo que no son directamente cargables en vLLM, TGI ni llama.cpp.
- Opciones de despliegue: `python -m mlx_lm server --host 127.0.0.1 --port 8090` para un servidor compatible con la API de OpenAI, o `python -m mlx_lm generate` para inferencia por linea de comandos.
- Latencia y rendimiento declarados: 0,83 s de carga del modelo y unos 21,6 tok/s de generacion en el equipo del autor; no se especifica el chip concreto ni la longitud de salida medida.
- No se dispone de datos de VRAM estimada para GPU NVIDIA, ni de latencias en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| MM-Tutor-3B-MLX-Q8 | ~3B | No disponible (base Qwen2.5-3B, hasta 32 K segun Qwen) | zh, en | No disponible | MLX 8-bit, `mlx_lm` | Ajuste RAFT para tutoria; 21,6 tok/s en Apple Silicon |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32 768 tokens (especificacion oficial de Qwen) | multilingue, +29 idiomas | Apache 2.0 (segun el repositorio oficial de Qwen) | safetensors, GGUF, MLX, vLLM, llama.cpp | Modelo base; en el Mini-RAFT-Bench del autor obtiene 58,3 % de acierto frente al 91,7 % del ajustado |
| Qwen2.5-3B-Instruct (8-bit MLX) | 3B | 32 768 tokens | multilingue | Apache 2.0 | MLX 8-bit | Variante cuantizada del base usada como referencia en el benchmark del autor |
| Alternativas de ~3B para tutoria en castellano | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion sobre modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta entrenado con solo 740 ejemplos de entrenamiento y 82 de validacion, todos de hasta 768 tokens; su calidad fuera del dominio concreto del curso de Tecnologia Multimedia puede degradarse y no se han evaluado capacidades generales.
- El benchmark publicado tiene solo 16 preguntas (Mini-RAFT-Bench) y fue disenado por el propio autor; el margen estadistico es amplio y la comparativa con el modelo base es interna, no contra otros modelos.
- Solo cubre chino e ingles; no hay soporte declarado de castellano ni de otros idiomas, por lo que su uso en un blog o producto en castellano exigiria evaluacion previa.
- La licencia no esta declarada en la model card. Aunque el modelo base Qwen2.5-3B-Instruct se distribuye bajo Apache 2.0, la ausencia de licencia explicita en este repositorio es un riesgo para uso comercial y conviene aclararlo con el autor.
- El formato MLX lo ata a hardware de Apple; no se puede ejecutar directamente en servidores con GPU NVIDIA sin convertirlo o reentrenarlo a partir de la base.
- Las respuestas siguen un esquema rigido de cuatro o tres secciones que puede no encajar con conversaciones abiertas o tareas ajenas a la tutoria.
- Riesgo de alucinacion reducido pero no eliminado: la model card declara rechazo ante preguntas fuera del dominio, pero el umbral de rechazo no esta documentado ni evaluado exhaustivamente.
- Los pesos estan cuantizados en 8 bits; no se informa de la perdida de calidad respecto a la base en otros benchmarks.
- Proyecto academico con 0 descargas y 0 likes en el momento de la consulta: es un artefacto de trabajo, sin mantenimiento ni soporte garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Huang-QS/MM-Tutor-3B-MLX-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentacion de mlx-lm: https://github.com/ml-explore/mlx-lm
- No se han encontrado en la busqueda web otros enlaces relevantes (papers, blogs, repos o demos) asociados a este modelo.
