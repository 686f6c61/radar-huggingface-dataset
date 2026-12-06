# ansarbuilds/Sirius-Core

## Resumen

Sirius-Core v3 es un clasificador de texto basado en un cross-encoder BERT, afinado a partir de `BAAI/bge-small-en-v1.5` y distribuido por el usuario ansarbuilds. Su tarea es concreta: dado un objetivo de usuario en lenguaje natural y una traza de ventanas o pestanas abiertas, decide si la ventana activa avanza hacia ese objetivo (`ON_TASK`), es tangencialmente relevante (`BORDERLINE`) o constituye una distraccion (`RABBIT_HOLE`). El modelo se presenta como un "detector de deriva de foco" que funciona en local, sin conexion y sobre CPU.

El modelo es deliberadamente pequeno: 33 millones de parametros, empaquetado como ONNX cuantizado a int8 de 32,49 MB. Esa compacidad le permite ejecutarse en el navegador o en el escritorio con una latencia declarada de 7,08 ms de mediana en un Apple M4 para ventanas de 256 tokens. La relevancia practica esta en el nicho: herramientas de productividad y bienestar digital que necesitan clasificar contexto de navegacion en tiempo real sin enviar datos a la nube.

La licencia es MIT y el entrenamiento se hizo por destilacion desde `Qwen/Qwen3-32B-AWQ` con etiquetas suaves, complementado con negativos sinteticos generados programaticamente. No se usaron registros personales de navegacion ni salidas de modelos propietarios. El repositorio ocupa 0,1 GB y acumula 82 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (cross-encoder), derivado de BAAI/bge-small-en-v1.5 |
| Parametros totales | 33 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en el ejemplo de uso) |
| Tipos de cuantizacion | int8 (ONNX); pesos PyTorch originales tambien disponibles |
| Idiomas soportados | no disponible (el modelo base es predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_quantized.onnx`), safetensors/PyTorch para el checkpoint base |
| Etiquetas de salida | 3 clases: ON_TASK (0), BORDERLINE (1), RABBIT_HOLE (2) |
| Tamano del artefacto int8 | 32,49 MB |
| Umbral de decision recomendado | 0,81 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder BERT pequeno: recibe como entrada una cadena que concatena el objetivo del usuario y la ventana activa con su contexto (aplicacion, titulo, dominio y, opcionalmente, un fragmento de texto), separados por el token `[SEP]`, y produce logits sobre tres clases. La eleccion de cross-encoder, frente a un bi-encoder con similitud coseno, permite modelar interacciones entre el objetivo y la ventana, algo necesario para detectar casos de titulo enganoso donde el texto superficial parece relevante pero el contenido no lo es.

El entrenamiento combina dos fuentes. Por un lado, destilacion de etiquetas suaves desde `Qwen/Qwen3-32B-AWQ` mediante el script `distill_teacher.py`, lo que transfiere la capacidad de juicio de un modelo grande a uno diminuto. Por otro, negativos duros sinteticos generados de forma programatica (`factory.py`, `build_v2_dataset.py`, `build_v3_dataset.py`) y entrenamiento con replay de divergencia KL (`train_v3_local.py`). El autor declara explicitamente que no se usaron registros personales de navegacion ni salidas de OpenAI, Anthropic o Google/Gemma. La cuantizacion int8 mantiene un 98,4% de acuerdo con la version PyTorch, segun la model card.

## Capacidades

- Clasificacion de texto en tres clases orientada a la deteccion de deriva de foco respecto a un objetivo declarado.
- Manejo de ventanas con titulo enganoso gracias a la incorporacion opcional de fragmentos (`SNIPPET:`) que revelan el contenido real.
- Distincion entre utilidades cotidianas legitimas (gestores de contrasenas, calculadora, doble factor) y distracciones reales (redes sociales, compras personales, contenido de entretenimiento).
- Inferencia offline en CPU, sin llamadas de red, con latencia de milisegundos.
- Ejecucion en navegador mediante ONNX Runtime Web, gracias al tamano reducido del artefacto int8.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido. Es un clasificador, no un modelo generativo.

## Casos de uso

- Extension de navegador de enfoque: el modelo se ejecuta en el propio navegador con ONNX Runtime Web y clasifica cada cambio de pestana activa contra el objetivo que el usuario ha escrito, mostrando un aviso discreto solo cuando la prediccion es `RABBIT_HOLE` con probabilidad superior al umbral.
- Aplicacion de escritorio de bienestar digital: un demonio local captura la ventana activa y su titulo, construye la cadena `app | title | domain` y consulta al modelo en menos de 15 ms (p95), sin enviar metadatos de navegacion fuera del dispositivo.
- Filtrado de ruido en asistentes de investigacion: antes de pasar una pestana a un pipeline de resumen o extraccion, el clasificador descarta las que no son pertinentes al objetivo de la sesion, reduciendo coste y ruido en etapas posteriores.
- Moderacion de sesiones de estudio o trabajo profundo: en entornos educativos o de coworking, el modelo puede alimentar paneles agregados de deriva de foco sin registrar contenido sensible, ya que solo emite una etiqueta de tres valores.
- Enrutado en herramientas de gestion de tareas: al capturar una ventana, el clasificador decide si debe ofrecerse como candidata a enlace de una tarea existente (`ON_TASK`) o ignorarse (`BORDERLINE`, `RABBIT_HOLE`), reduciendo falsos positivos en la captura automatica.
- Investigacion sobre atencion y productividad: sirve como linea base reproducible y ligera para experimentos de deteccion de distraccion, con un benchmark publico de 231 ventanas reales de macOS y conjuntos de prueba bloqueados.
- Preprocesado en asistentes personales con restricciones de privacidad: al no requerir GPU ni conexion, encaja en dispositivos de bajos recursos o en entornos donde la politica prohibe enviar titulos de ventanas a servicios externos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado |
|---|---|
| `v3_realworld_bench.json` (231 ventanas macOS), precision / recall de RABBIT_HOLE | 92,2% / 96,0% (95/99 y 2/95 falsos avisos en ON_TASK) |
| `v2_realworld_bench.json` (14 casos de titulo enganoso con `SNIPPET:`) | 92,9% (13/14) |
| `sirius_bench.json`, split de test bloqueado (364 trazas no vistas) | 90,4% de recall (141/156, 0 falsos avisos en ON_TASK) |
| Tamano del ONNX int8 | 32,49 MB |
| Acuerdo PyTorch frente a ONNX int8 | 98,4% |
| Latencia en CPU Apple M4 (p50 / p95) | 7,08 ms / 13,27 ms |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, GLUE, etc.) en la informacion disponible; el modelo esta evaluado unicamente sobre sus propios conjuntos de la tarea.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. En GPU ocuparia menos de 0,1 GB en int8.
- GPU recomendadas: ninguna en particular; cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja frente a CPU para este tamano.
- CPU: funciona en Apple M4 con p50 de 7,08 ms; se espera un rendimiento aceptable en cualquier CPU de escritorio reciente, aunque el autor solo publica la cifra de M4.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060 en adelante) e incluso en dispositivos moviles con ONNX Runtime.
- Despliegue: ONNX Runtime (Python, C++, Web), con tokenizador de Hugging Face; tambien es posible servir el checkpoint PyTorch con Transformers. No se mencionan integraciones con vLLM, TGI o llama.cpp, que no aplican a un clasificador de este tamano.
- Throughput: no publicado; con 7 ms por inferencia en un solo hilo, el limite practico esta en el preprocesado y en el numero de ventanas a clasificar por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sirius-Core v3 | 33 M | 256 tokens | Clasificacion de deriva de foco (3 clases) | MIT | Hugging Face, ONNX int8 |
| BAAI/bge-small-en-v1.5 (base) | 33 M | 512 tokens | Embeddings de recuperacion | MIT | Hugging Face |
| Cross-encoders de reranking tipo `ms-marco-MiniLM-L-6-v2` | 22 M | 512 tokens | Reranking de pares consulta-documento | Apache 2.0 | Hugging Face |
| Clasificadores de toxicidad o topicos basados en DistilBERT | 66 M | 512 tokens | Clasificacion multietiqueta generica | Apache 2.0 | Hugging Face |

La comparacion directa es limitada: Sirius-Core esta especializado en una tarea propietaria (deriva de foco) para la que no existen equivalentes publicos con el mismo benchmark. Frente a los cross-encoders genericos, la diferencia esta en el dominio y en el formato de entrada, no en la arquitectura.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado en ingles; no hay informacion sobre rendimiento en castellano ni en otros idiomas.
- La ventana de contexto es de 256 tokens, por lo que titulos y fragmentos largos se truncan y pueden perder la senal que distingue una distraccion.
- Los benchmarks son internos del autor, con conjuntos propios y no verificados de forma independiente; los resultados pueden no generalizar a otros sistemas operativos, navegadores o habitos de navegacion.
- La salida es una etiqueta de tres clases con un umbral fijado en 0,81; el autor no documenta calibracion fuera de ese umbral ni curvas de precision-recall completas.
- Riesgo de falsos negativos en distracciones disfrazadas de utilidad (por ejemplo, una pestana de documentacion tecnica abierta como evasion) y de falsos positivos en utilidades poco comunes.
- El modelo no genera texto ni razona; no debe usarse como asistente conversacional ni para tareas fuera de la clasificacion de ventanas.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte.
- El entrenamiento por destilacion desde Qwen3-32B puede heredar sesgos del profesor, aunque el autor no documenta evaluaciones de sesgo.
- El uso previsto implica observar titulos de ventanas del usuario; cualquier despliegue debe gestionar consentimiento y minimizacion de datos aunque la inferencia sea local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ansarbuilds/Sirius-Core
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo profesor citado: https://huggingface.co/Qwen/Qwen3-32B-AWQ
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales del autor.
