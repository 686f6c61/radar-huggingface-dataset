# BigFamTLLM/no-base-anneal

## Resumen

NORKI-no (identificador de repositorio `BigFamTLLM/no-base-anneal`) es un modelo de lenguaje en noruego de 2.115.305.088 parametros, desarrollado por el equipo BigFamTLLM en el marco del proyecto de la asignatura IN5640 de la Universidad de Oslo (otono de 2026). Se trata de un modelo base entrenado desde cero sobre texto en noruego (bokmal y nynorsk), con un tokenizador BPE propio de 32.000 tokens, y sometido a una fase final de annealing. Es el modelo de referencia del proyecto: los otros dos modelos publicados (NORKI-ml y NORKI-da) parten de modelos multilingue y danes respectivamente y se adaptan despues al noruego, mientras que este se entrena directamente en el idioma.

La arquitectura es de tipo Qwen3, con 36 capas, dimension oculta de 2.176, 34 cabezas de atencion (17 cabezas KV) y embeddings atados. El modelo vio 26.480 millones de tokens en noruego durante el preentrenamiento y la fase de annealing, y su longitud de contexto es de 4.096 tokens. Se distribuye en precision bfloat16 y en formato safetensors, con un tamano de repositorio de 4,2 GB.

Su relevancia es principalmente academica y metodologica: permite comparar de forma controlada tres rutas de entrenamiento (desde cero, adaptacion desde multilingue y adaptacion desde danes) sobre el mismo corpus y el mismo tokenizador. No es un modelo conversacional ni esta afinado para seguir instrucciones, por lo que su uso practico se limita a completado de texto, evaluacion de verosimilitud y como punto de partida para fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only), 36 capas, hidden size 2.176, 34 cabezas de atencion (17 KV heads), embeddings atados |
| Parametros totales | 2.115.305.088 (2,12B; 2,05B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Noruego: `no`, `nb` (bokmal), `nn` (nynorsk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion decoder-only: 36 capas transformer con atencion multi-cabeza agrupada (34 cabezas de consulta y 17 de clave-valor), dimension oculta de 2.176 y embeddings atados entre la capa de entrada y la de salida. El tokenizador es un BPE entrenado especificamente para noruego con un vocabulario de 32.000 tokens, compartido por los tres modelos NORKI, lo que garantiza comparaciones controladas entre rutas de entrenamiento.

El entrenamiento consistio en un preentrenamiento desde cero sobre 26.480 millones de tokens de texto noruego, seguido de una fase corta de annealing. No hubo ajuste supervisado (instruction tuning) ni aprendizaje por refuerzo ni ajuste por preferencias (sin RLHF, DPO ni GRPO). El modelo se evalua con NorEval 1.1 mediante LM Evaluation Harness, con puntuacion por log-verosimilitud en tareas de eleccion multiple y decodificacion greedy en tareas de expresiones idiomaticas. La innovacion metodologica principal del proyecto no es arquitectonica sino experimental: la comparacion de tres rutas de entrenamiento (desde cero, adaptacion desde multilingue con 80 % de ingles, y adaptacion desde danes) sobre el mismo corpus, tokenizador y esquema de annealing.

## Capacidades

- Generacion de texto en noruego bokmal y nynorsk por continuacion de contexto.
- Completado de texto y few-shot prompting mediante ejemplos en el propio prompt (formato documento-inicio / documento-completado).
- Puntuacion de verosimilitud de texto noruego (util para filtrado, scoring o deteccion de anomalias linguisticas).
- Ortografia noruega: 0,844 de exactitud en NCB con 0 shots y 0,875 con 1 shot.
- Comprension lectora basica en noruego (NorQuAD, F1 de 0,241 con 0 shots).
- Completado de expresiones idiomaticas en bokmal y nynorsk (NorIdiom, exact match de 0,232 y 0,452 con 0 shots).
- Punto de partida para fine-tuning supervisado o RL posterior (no incluidos en la publicacion).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No dispone de modo thinking, vision ni audio.
- No dispone de plantilla de chat ni de marcas de turno conversacional.

## Casos de uso

- Completado de texto noruego en editores y correctores: el modelo puede continuar fragmentos de texto administrativo, periodistico o literario en bokmal y nynorsk, aprovechando su tokenizador de 32.000 tokens especifico para el idioma, que reduce la fragmentacion respecto a tokenizadores multilingues.
- Puntuacion de verosimilitud para filtrado de corpus: al ser un modelo base, la log-verosimilitud por token es directamente util para descartar texto mal formado, traducciones automaticas deficientes o contenido en otros idiomas dentro de un pipeline de curacion de datos noruegos.
- Generacion aumentada por recuperacion (RAG) con recuperador externo: el modelo puede completar respuestas a partir de pasajes recuperados, aunque su conocimiento parametrico es debil (0,298 de exactitud en conocimiento del mundo bokmal, apenas por encima del azar); el contexto recuperado debe aportar los hechos.
- Clasificacion y etiquetado por few-shot: tareas de analisis de sentimiento, clasificacion tematica o extraccion de entidades en noruego mediante prompts con ejemplos, sin necesidad de fine-tuning, aprovechando la ventana de 4.096 tokens para incluir varios ejemplos.
- Base para fine-tuning supervisado en dominio especifico: el modelo es un punto de partida razonable para ajuste con datos de un sector concreto (legal, sanitario, administracion publica noruega), dado su entrenamiento exclusivo en noruego y su tamano manejable de 2,12B parametros.
- Investigacion comparativa sobre rutas de entrenamiento: sirve como referencia controlada frente a NORKI-ml y NORKI-da en estudios sobre adaptacion linguistica, transferencia entre lenguas nordicas y efecto del annealing.
- Evaluacion de robustez linguistica: el modelo permite medir el impacto de erratas, ausencia de caracteres ae/oe/aa, mezcla con sueco, danes o ingles y pistas enganosas en tareas de eleccion multiple en noruego.

## Benchmarks y rendimiento

Resultados de NorEval 1.1 con LM Evaluation Harness, promediados sobre todas las variantes de prompt de cada conjunto de datos. Eleccion multiple puntuada por log-verosimilitud; expresiones idiomaticas por decodificacion greedy. En negrita, el mejor de los tres modelos publicados. Datos de la tabla 9 del informe del proyecto.

| Grupo de tarea | Metrica | Shots | NORKI-no | NORKI-ml | NORKI-da |
|---|---|---|---|---|---|
| Ortografia (NCB) | acc | 0 | 0,844 | 0,843 | **0,858** |
| Comprension lectora (NorQuAD) | F1 | 0 | **0,241** | 0,240 | 0,224 |
| Conocimiento del mundo, bokmal | acc | 0 | 0,298 | **0,304** | **0,304** |
| Conocimiento del mundo, nynorsk | acc | 0 | 0,311 | **0,323** | 0,319 |
| Expresiones idiomaticas, bokmal (NorIdiom) | em | 0 | 0,232 | **0,271** | 0,254 |
| Expresiones idiomaticas, nynorsk (NorIdiom) | em | 0 | 0,452 | **0,537** | 0,488 |
| Ortografia (NCB) | acc | 1 | 0,875 | 0,861 | **0,879** |
| Comprension lectora (NorQuAD) | F1 | 1 | 0,236 | 0,268 | **0,284** |
| Conocimiento del mundo, bokmal | acc | 1 | 0,300 | 0,301 | **0,304** |
| Conocimiento del mundo, nynorsk | acc | 1 | 0,323 | **0,326** | 0,323 |
| Expresiones idiomaticas, bokmal (NorIdiom) | em | 1 | 0,276 | **0,305** | 0,286 |
| Expresiones idiomaticas, nynorsk (NorIdiom) | em | 1 | 0,539 | **0,598** | 0,551 |
| Suite de robustez, limpia | acc_norm | - | 0,376 | **0,407** | 0,399 |

En las 12 celdas de NorEval, los dos modelos adaptados nunca son significativamente peores que el modelo entrenado desde cero, y el multilingue es significativamente mejor en 5 celdas (diferencia superior al doble del error estandar combinado). Las ganancias se concentran en comprension lectora y completado de expresiones idiomaticas; la ortografia esta saturada y el conocimiento del mundo se mantiene cerca del azar en los tres modelos.

En la prueba de robustez se perturbaron las preguntas de tres conjuntos bokmal de eleccion multiple (Belebele, NorCommonsenseQA y NRK-Quiz-QA) de nueve formas: erratas, omision de ae/oe/aa, noruego nynorsk, palabras en sueco, danes o ingles, una frase irrelevante y una pista enganosa. Este modelo obtiene 0,376 en preguntas limpias y pierde 0,039 de media bajo perturbacion. Las erratas y las palabras de lenguas vecinas apenas afectan; casi toda la perdida procede de la pista enganosa (-0,299), y los otros dos modelos se comportan igual.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,3 GB solo para pesos (2,12B parametros x 2 bytes), mas memoria para activaciones y cache KV (36 capas, 17 KV heads, contexto de 4.096 tokens).
- En cuantizacion de 8 bits: alrededor de 2,2 GB para pesos; en 4 bits: alrededor de 1,2 GB. No se publican checkpoints cuantizados oficiales, por lo que habria que generarlos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en bfloat16 o con cuantizacion. Para entrenamiento o fine-tuning completo se recomienda A100 40/80 GB o H100.
- Cabe en GPU consumer: si, con holgura en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`), y servidores compatibles con la API de transformers. No se documenta soporte verificado en llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NORKI-no (este modelo) | 2,12B | 4.096 | Noruego desde cero, base, annealing | no disponible | Hugging Face, 339 descargas |
| NORKI-ml | no disponible en la informacion | 4.096 (compartido) | Multilingue (80 % ingles) adaptado a noruego | no disponible | Hugging Face |
| NORKI-da | no disponible en la informacion | 4.096 (compartido) | Danes adaptado a noruego | no disponible | Hugging Face |

Los tres modelos comparten arquitectura, tokenizador, datos noruegos y esquema de annealing, y son intercambiables en cualquier script. En las 12 celdas de NorEval, NORKI-ml es significativamente mejor que NORKI-no en 5 y nunca significativamente peor; NORKI-da ocupa una posicion intermedia. No se dispone de datos sobre otros modelos noruegos externos al proyecto para una comparacion mas amplia.

## Limitaciones y advertencias

- Es un modelo base, no un chatbot: no sigue instrucciones ni mantiene conversaciones; usado como asistente rinde mal.
- No tiene plantilla de chat y a menudo no se detiene por si solo; es obligatorio fijar `max_new_tokens`.
- No ha recibido ajuste de seguridad: entrenado con texto web, puede producir salidas falsas, sesgadas u ofensivas.
- Conocimiento del mundo muy debil: 0,298 de exactitud en bokmal y 0,311 en nynorsk, apenas unos puntos por encima del azar; cualquier dato factual que emita debe tratarse como no verificado.
- Riesgo alto de alucinacion en tareas factuales y de respuesta a preguntas sin contexto recuperado.
- Tamano reducido (2,12B parametros, 26,48B tokens noruegos) frente a los modelos abiertos actuales, lo que limita su capacidad de razonamiento y su cobertura linguistica.
- Ventana de contexto de solo 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Ambito linguistico restringido a noruego (bokmal y nynorsk); no se documenta competencia en otras lenguas.
- Licencia no disponible: no se puede confirmar el permiso para uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Sensibilidad a pistas enganosas en el prompt: la perdida de 0,299 bajo hint enganoso es el mayor punto debil de robustez del modelo.
- El identificador del repositorio (`no-base-anneal`) no coincide con el nombre comercial del modelo (NORKI-no); conviene verificar la referencia correcta en integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BigFamTLLM/no-base-anneal
- Modelo base: https://huggingface.co/BigFamTLLM/no-base
- NORKI-ml: https://huggingface.co/BigFamTLLM/NORKI-ml
- NORKI-da: https://huggingface.co/BigFamTLLM/NORKI-da
- Informe del proyecto BigFamTLLM (IN5640, Universidad de Oslo, otono de 2026): no disponible como enlace en la informacion proporcionada
- NorEval 1.1: no disponible como enlace en la informacion proporcionada
- LM Evaluation Harness: no disponible como enlace en la informacion proporcionada
