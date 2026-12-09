# houlahoula/houla-iron-maiden-2b-GGUF

## Resumen

houla-iron-maiden-2b es un ajuste fino (LoRA) del modelo Qwen/Qwen3.5-2B especializado en la banda británica de heavy metal Iron Maiden. Lo desarrolla el usuario houlahoula como proyecto de fan no oficial y resuelve un problema muy concreto: ofrecer un modelo pequeno, local y rapido que conozca hechos sobre la banda (miembros, discografia, canciones, giras) y que ademas sea capaz de escribir letras originales imitando su estilo. Se distribuye unicamente en formato GGUF cuantizado Q4_K_M, pensado para ejecutarse en llama.cpp, LM Studio, Ollama o llama.app.

El modelo parte de una arquitectura transformer densa de aproximadamente 1.880 millones de parametros (1.881.825.088 segun safetensors) y hereda la ventana de contexto de Qwen3.5-2B, que la model card fija en 8192 tokens en sus ejemplos de ejecucion. La innovacion tecnica destacable es la recuperacion y reentrenamiento del cabezal MTP (Multi-Token Prediction) de Qwen3.5, que se pierde al fusionar el adaptador LoRA y que, tras el ajuste, predice peor el estilo del modelo afinado. El autor lo reentrena para habilitar decodificacion especulativa y acelerar la generacion sin alterar el texto producido.

Es relevante ahora por dos motivos: demuestra un flujo de trabajo completo (LoRA, fusion, cuantizacion, reentrenamiento de cabezal MTP y decodificacion especulativa) sobre un modelo base pequeno, y lo hace con un caso de uso muy acotado y verificable. La licencia es Apache 2.0, la del modelo base. El entrenamiento se hizo por destilacion desde un modelo profesor (mistral-small-latest) sobre un corpus de 1520 respuestas generadas, sin usar letras reales de la banda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-2B), con cabezal MTP para decodificacion especulativa |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (segun los ejemplos de ejecucion de la model card) |
| Tipos de cuantizacion | Q4_K_M (modelo principal); Q8_0 para el cabezal MTP opcional; variante combinada con capa del prompter en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no se publican safetensors en el repo) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de unos 1,88 mil millones de parametros basado en Qwen3.5-2B. Sobre esa base se aplico un ajuste fino con LoRA de rango 32, 3 epocas y tasa de aprendizaje 0,0002; despues el adaptador se fusiono y el resultado se cuantizo a Q4_K_M. El razonamiento esta desactivado: la plantilla de chat nunca abre un bloque de etiquetas think, de modo que el modelo responde directamente sin cadena de pensamiento explicita.

El corpus de entrenamiento consta de 1520 respuestas escritas por un modelo profesor (mistral-small-latest) a partir de una hoja de hechos y una guia de estilo. La distribucion por categoria es: banda 80, miembros 200, albumes 240, canciones 200, directos 120, composicion de canciones 600 y trampas 80. No se usaron letras reales; las canciones son textos originales que imitan estructura, narrador, temas e imagenes de la banda. La innovacion tecnica principal es el reentrenamiento del cabezal MTP: al fusionar el LoRA se pierde esa capa y, ademas, el cabezal original predice peor el nuevo estilo. El autor congela el modelo afinado y entrena solo el cabezal con divergencia KL sobre las respuestas del corpus y una tasa de aprendizaje baja, habilitando decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles sobre Iron Maiden: hechos de la banda, miembros, albumes, canciones, giras y las historias detras de las canciones.
- Composicion de letras originales en el estilo de la banda (estructura, narrador, temas e imagenes), sin reproducir letras reales.
- Respuesta a preguntas factuales concretas (por ejemplo, quien escribio una cancion o que album siguio a otro).
- Decodificacion especulativa mediante cabezal MTP reentrenado, que acelera la generacion sin cambiar el texto.
- Modo conversacional segun el tag `conversational` del repositorio.
- Sin modo de razonamiento: la plantilla de chat no activa etiquetas think.
- Sin soporte declarado de tool calling, function calling, agentes, vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Asistente de trivia musical: responder preguntas sobre discografia, formaciones y giras de Iron Maiden en una app local, aprovechando el corpus especifico de 1520 respuestas y su bajo coste de ejecucion.
- Generacion creativa de letras: escribir textos originales en el estilo de la banda para proyectos de fans, juegos o ejercicios creativos, con la garantia de que no reproduce letras reales.
- Chatbot tematico para una comunidad de fans: conversaciones multi-turno en ingles dentro de la ventana de 8192 tokens, desplegado con llama.cpp u Ollama en hardware modesto.
- Demostracion tecnica de decodificacion especulativa: usar las dos variantes con cabezal MTP para medir la ganancia de velocidad en el hardware propio, ya que el autor no publica cifras.
- Base para experimentos de ajuste fino: servir como ejemplo reproducible de flujo LoRA, fusion, cuantizacion GGUF y reentrenamiento de cabezal MTP sobre un modelo de 2B.
- Prototipado rapido en local: validar ideas de producto conversacional especializado sin depender de APIs externas, gracias a los 3,3 GB del repositorio y a la licencia Apache 2.0.
- Educacion sobre la historia del heavy metal: explicar contextos de albumes y canciones en un entorno controlado y sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la aceleracion de la decodificacion especulativa no se ha medido para esta version y recomienda medirla en el hardware propio antes de adoptar el cabezal MTP.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 1,2-1,4 GB, por lo que la inferencia cabe holgadamente en GPUs de 4 GB o mas; con contexto de 8192 tokens hay que sumar la cache KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no aportan ventaja practica por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y llama.app, segun la model card. La variante con MTP integrado requiere llama.cpp con `--spec-type draft-mtp` y puede ser rechazada por herramientas que no reconocen cabezales MTP.
- Latencia y throughput: no disponibles; el autor no publica mediciones y advierte que la ganancia de la decodificacion especulativa depende del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| houla-iron-maiden-2b | 1,88 B | 8192 | Iron Maiden (hechos y estilo) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-2B (base) | 2 B aprox. | No disponible en la informacion | Proposito general | Apache 2.0 | No disponible en la informacion |
| mistral-small-latest (profesor) | No disponible en la informacion | No disponible en la informacion | Proposito general | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo ni de otras alternativas especializadas en la misma tematica en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno: puede confundir fechas, formaciones o listas de canciones y afirmarlas con seguridad; hay que verificar los hechos antes de confiar en ellos.
- Las canciones imitan un estilo; no son letras de la banda y no deben presentarse como tales.
- Solo ingles: no hay soporte multilingue declarado.
- Proyecto de fan no oficial, sin afiliacion ni respaldo de Iron Maiden ni de su management.
- Sin modo de razonamiento: no genera cadenas de pensamiento y puede fallar en tareas que requieran razonamiento multi-paso.
- No hay soporte declarado de tool calling ni de agentes.
- La variante con MTP integrado puede no cargar en herramientas que no reconocen cabezales MTP.
- La ganancia de velocidad de la decodificacion especulativa no esta medida y depende del hardware.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y el caracter no oficial del proyecto.
- Riesgo de alucinacion en datos factuales concretos (fechas, creditos de composicion, discografia) por el tamano del modelo y la naturaleza destilada del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/houlahoula/houla-iron-maiden-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
