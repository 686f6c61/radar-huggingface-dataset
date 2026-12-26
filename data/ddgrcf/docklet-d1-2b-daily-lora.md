# DDGRCF/Docklet-d1-2B-Daily-LoRA

## Resumen

Docklet-d1-2B-Daily-LoRA es un adaptador LoRA de un solo proposito publicado por el usuario DDGRCF sobre el modelo base LiquidAI/d1-2B. Su tarea no es generar texto conversacional, sino clasificar la intencion del usuario en chino para que un companero virtual de un cliente Android (Docklet) elija una entre 24 reacciones silenciosas predefinidas (por ejemplo, saludar o quedar en silencio). El adaptador se distribuye en dos formatos equivalentes: safetensors para PEFT y GGUF para llama.cpp, y requiere cargar por separado el modelo base.

La relevancia de esta ficha reside en que demuestra un patron muy concreto de uso en el borde: un modelo de 2B parametros del que solo se entrena un subconjunto minimo (585.728 parametros, 44 tensores) en las proyecciones Q y V de las 11 capas de atencion, con el objetivo de ejecutarse en telefono con cuantizacion Q4_K_M del modelo base. El repo no distribuye pesos base ni vision, y la licencia deriva de LFM Open License v1.0.

El modelo base LiquidAI/d1-2B es un modelo de la familia d1 de LiquidAI, orientado a "System One" (decodificacion nativa de decisiones de un solo paso), y el adaptador usa ese mecanismo de lectura de opciones. La ficha describe un adaptador de tarea especifica, no un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 8, alpha 16) sobre LiquidAI/d1-2B; LoRA en proyecciones Q y V de las 11 capas de atencion (44 tensores) |
| Parametros totales | No disponible (el adaptador tiene 585.728 parametros entrenables; el tamano del modelo base no se indica en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (limite de entrada en movil, incluyendo pregunta y todas las opciones) |
| Tipos de cuantizacion | Modelo base oficial en Q4_K_M (GGUF); adaptador GGUF y safetensors |
| Idiomas soportados | Chino (zh) |
| Licencia | LFM Open License v1.0 (licencia "other" en HF; ver enlace a LICENSE) |
| Formato de pesos | safetensors (`adapter_model.safetensors`) y GGUF (`adapter.gguf`); requiere `adapter_config.json` y `questions.json` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base LiquidAI/d1-2B usando Unsloth. La configuracion es LoRA con rango 8 y alpha 16, aplicado solo a las proyecciones de consulta (Q) y valor (V) de las 11 capas de atencion del transformer, lo que da 44 tensores y 585.728 parametros entrenables. Antes del entrenamiento se eliminan la torre de vision y el proyector multimodal del modelo base, de modo que el adaptador opera exclusivamente sobre texto. El autor documenta que el modelo base utiliza una implementacion Python personalizada y que fue verificado con Transformers 5.18.0 y PEFT 0.22.0.

En cuanto a los datos, la version "diaria" se obtiene continuando el ajuste de una primera version entrenada con 50.688 muestras sinteticas, anadiendo 442 conversaciones sinteticas diarias y reproduciendo 240 muestras de la primera version. Tambien se menciona una rama de 20.224 ejemplos dificiles que solo se usa como contraste. No se documenta RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion destacable del modelo base es la lectura nativa "System One": un esquema de seleccion de una unica respuesta entre opciones, en el que el adaptador no genera texto libre sino que elige una etiqueta.

## Capacidades

- Clasificacion de intencion en una sola opcion entre 24 reacciones silenciosas, a partir de conversaciones multi-turno en chino.
- Lectura nativa de opciones mediante `questions.json`, que define las alternativas y su orden.
- Procesamiento de contexto multi-turno (turnos `user` y `assistant` con texto visible), hasta 1.024 tokens totales.
- Ejecucion en dispositivo ("on-device") con cuantizacion Q4_K_M via llama.cpp y llama-server.
- Integracion en Python con PEFT y con el cliente Docklet para Android.
- No genera respuestas conversacionales; no ejecuta comandos ni acciones del usuario.
- No incluye vision, audio ni tool calling.

## Casos de uso

- Aplicacion movil de mascota virtual: clasificar el mensaje del usuario en una de las 24 reacciones (saludo, quiet, celebracion, etc.) y delegar la animacion al motor de render del cliente.
- Asistentes de compania en Android con inferencia local: el adaptador corre sobre Q4_K_M (~1.10 GB de modelo base) y permite decidir la accion del personaje sin conexion.
- Clasificacion de intencion en dominios acotados: usar los 24 codigos de accion como taxonomia fija para un chat de bajo riesgo, con salida determinista y sin texto libre.
- Agentes embebidos con respuesta "no hablada": casos donde la salida no puede ser texto por motivos de seguridad o de interfaz, y solo se permite una etiqueta de accion.
- Investigacion sobre adaptacion eficiente en el borde: replica el pipeline (Unsloth, LoRA r=8, 44 tensores) para tareas de decision con modelos de 2B.
- Control de flujos de UI por voz o texto: mapear el intent clasificado a acciones de aplicacion (silencio, animacion, apertura de menu) con logica separada.
- Evaluacion comparativa de System One: banco de pruebas para medir la fiabilidad de la lectura de opciones nativa frente a clasificacion clasica en chino.

## Benchmarks y rendimiento

| Conjunto | Aciertos / total | Precision |
|---|---:|---:|
| Test independiente de habla diaria | 96 / 105 | 91,4% |
| Desarrollo de habla diaria | 112 / 126 | 88,9% |
| Test general | 121 / 144 | 84,0% |
| Test de casos dificiles | 65 / 72 | 90,3% |

Las evaluaciones usan Q4_K_M del modelo base mas este LoRA, datos sinteticos y 1.024 tokens de contexto. Se puntua la intencion preferida original, sin umbral de confianza ni reglas posteriores. El test de habla diaria cubre 21 de las 24 reacciones (no cubre "duel", "invite" ni "share"). De los 9 errores en diaria, 1 fue un fallo de silencio y 1 una celebracion falsa. El autor advierte que estos numeros no representan la precision con usuarios reales ni la latencia en telefono.

## Requisitos de hardware

- Modelo base oficial Q4_K_M de d1-2B: ~1.10 GB en disco/VRAM.
- El ejemplo del autor usa `-ngl 0 -t 4`, lo que sugiere ejecucion en CPU en un dispositivo movil; no se da cifra de VRAM para GPU.
- GPU recomendadas: no disponible en la informacion proporcionada; el adaptador esta orientado a CPU de telefono y a llama.cpp.
- Cabe en GPU de consumo: probablemente si, dado el tamano de ~1.10 GB del GGUF Q4_K_M; no se indican GPU concretas.
- Despliegue: llama.cpp b13718 con `llama-server` (endpoint `/v1/systemone`), y via PEFT 0.22.0 + Transformers 5.18.0.
- Latencia y throughput: no disponible. El autor indica explicitamente que los resultados no representan la velocidad de respuesta en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Docklet-d1-2B-Daily-LoRA | Adapter: 585.728; base no indicado | 1.024 tokens | 91,4% / 88,9% / 84,0% / 90,3% (ver tabla) | LFM Open License v1.0 | Hugging Face (PEFT/GGUF) |
| LiquidAI/d1-2B (base) | No disponible en esta ficha | No disponible en esta ficha | No disponible | LFM Open License v1.0 (enlace) | Hugging Face, GGUF Q4_K_M |
| Alternativas de clasificacion de intencion en chino de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: la busqueda web no proporciono datos verificables de modelos comparables en la misma tarea, por lo que la comparativa se limita al modelo base y se marca el resto como no disponible.

## Limitaciones y advertencias

- El adaptador no genera respuestas: solo elige una etiqueta. Cualquier texto que vea el usuario debe producirse en la aplicacion.
- Precision limitada: 9 errores en 105 casos de habla diaria, incluidos un fallo de silencio y una celebracion falsa. No debe usarse como unico control de seguridad.
- El autor indica que la aplicacion debe aplicar por su cuenta los ajustes de bloqueo, silencio y permisos del usuario.
- Los numeros proceden de datos sinteticos y no de usuarios reales; la generalizacion a produccion es desconocida.
- Solo chino (zh) y sin cubrir 3 de las 24 reacciones ("duel", "invite", "share") en el test diario.
- Contexto maximo de 1.024 tokens; al superarlo se descartan mensajes desde el principio y, si la ultima frase no cabe, se omite la decision.
- Riesgo de alucinacion no aplicable a la tarea (clasificacion cerrada), pero existe riesgo de clasificacion erronea.
- Licencia LFM Open License v1.0 ("other"): hay que revisar el documento antes de uso comercial redistribuido; el autor remite a LICENSE y NOTICE.
- No hay pesos base en este repo: es obligatorio descargar el d1-2B fijado en un commit concreto y auditar su codigo Python personalizado.
- Identidad del autor: usuario DDGRCF, sin verificacion de organizacion; 0 descargas y 0 likes en el momento de la consulta.
- El repo indica `inference: false` en la model card: el proyecto recomienda usar los archivos GGUF con llama.cpp o safetensors con PEFT, no la pipeline generica de transformers.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/DDGRCF/Docklet-d1-2B-Daily-LoRA
- Modelo base LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
- Revision fijada del base: https://huggingface.co/LiquidAI/d1-2B/tree/10e7671d44e4b37700020b1eed3f594c5f2af0b4
- GGUF Q4_K_M oficial: https://huggingface.co/LiquidAI/d1-2B-GGUF/resolve/929bede74eacc1f46df9785207e979717818c639/d1-2B-Q4_K_M.gguf
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/d1-2B/blob/10e7671d44e4b37700020b1eed3f594c5f2af0b4/LICENSE
- llama.cpp b13718: https://github.com/ggml-org/llama.cpp/releases/tag/b13718
