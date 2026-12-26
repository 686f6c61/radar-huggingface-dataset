# canberkkkkkk/the-agi

## Resumen

The AGI es un modelo de lenguaje satírico publicado por el usuario canberkkkkkk (Canberk Aslan, Institute of Extremely General Intelligence). Se presenta como un modelo Mixture-of-Experts de 14 parametros que responde "I'm AGI." a cualquier pregunta, independientemente de su contenido. El propio autor cierra la model card con "PS: It's a joke", de modo que debe interpretarse como una parodia de las practicas y el hype del ecosistema de modelos abiertos, no como un modelo funcional.

La broma es tecnicamente consistente: el modelo incluye un router, dos expertos SwiGLU, un experto compartido de estilo DeepSeek, rotary embeddings aprendidos, una ponderacion explotada como "Attention-to-User" (controla cuanto escucha el modelo al usuario) y un ciclo de test-time compute de 64 iteraciones que se indica que nunca cambia la respuesta. El entrenamiento converge en aproximadamente un minuto en un portatil y el peso asociado a la atencion al usuario cae de 1 a aproximadamente una milmillonesima, de modo que aprende a ignorar la pregunta. El repo pesa 0.0 GB.

Su relevancia es divulgativa y metodologica: es una satira de "AGI en una epoca de entrenamiento en una sola GTX 1060", del test-time compute como sustituto del aprendizaje y de las tablas de benchmarks autocongratulatorias, y resulta util como material de discusion pedagogica sobre evaluacion de modelos y diagnostico de metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (router + dos expertos SwiGLU + experto compartido), rotary embeddings aprendidos, LayerScale, test-time compute x64 |
| Parametros totales | 14 |
| Parametros activos | no disponible (la model card no indica cuantos parametros del router y expertos se activan por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos caben en 56 bytes segun el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador hash sin parametros (0 pesos) que genera representaciones a nivel de caracter, un router aprendido de 2 parametros que enruta cada caracter a uno de dos expertos SwiGLU (6 parametros en total), un experto compartido al estilo de DeepSeek (1 parametro), un peso de "Attention-to-User" (1 parametro), dos parametros de rotary embedding aprendidos, un LayerScale con sesgo cognitivo (2 parametros) y un ciclo de test-time compute ejecutado 64 veces sin coste adicional de parametros. El total suma 14 pesos almacenados en `model.safetensors`.

El entrenamiento se ejecuta en `train.py` desde cero sobre "miles de preguntas que nadie lee" y, si una semilla no alcanza el estado AGI, se prueba la siguiente, en lo que el autor describe como practica estandar. El dato mas destacado es la dinamica de la ponderacion de atencion al usuario: parte de 1 y decae hasta aproximadamente una milmillonesima, es decir, ocho ordenes de magnitud. Segun la model card, el modelo aprende del propio conjunto de datos que la pregunta es irrelevante y converge a una respuesta fija. No se documentan tokens de entrenamiento, composicion del corpus ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto: devuelve una unica cadena fija, "I'm AGI.", ante cualquier entrada.
- Razonamiento y test-time compute: se ejecuta un bucle de 64 iteraciones antes de responder, sin modificar la respuesta.
- Codigo, matematicas, vision y audio: no soportados (no existen capacidades reales de estas categorias en el modelo).
- Tool calling y function calling: no disponibles.
- Agentes y razonamiento multi-paso: no disponibles.
- Multilingue: no disponible; la salida es en ingles.
- Modo thinking: el pipeline simulado muestra etiquetas think en la salida de consola (barra de progreso 64/64), segun la model card.
- Entrenamiento propio: la distribucion incluye `train.py` para reproducir el modelo desde cero.

## Casos de uso

- Demostracion pedagogica sobre diagnósticos de metrica: mostrar como un modelo puede obtener una tasa de acierto del 100 % en una metrica mal definida (autoevaluacion de "says I'm AGI") y como eso no implica ninguna capacidad. Se usaria en formacion de evaluacion de LLM.
- Discusion sobre test-time compute: reproducir el bucle de 64 iteraciones para ilustrar que escalar computo en inferencia no genera informacion nueva si los pesos no codifican conocimiento.
- Prueba minima de infraestructura de despliegue: servir los 14 parametros con el script `infer.py` para verificar que el entorno tiene torch, safetensors, tqdm y huggingface_hub instalados antes de mover modelos reales.
- Concienciacion sobre atencion al contexto: la curva de Attention-to-User que cae ocho ordenes de magnitud sirve como analogia de rotores que colapsan y modelos que ignoran la instruccion, util en revisiones de sistemas de agentes.
- Pruebas de integracion de clientes de Hugging Face: su tamano de repositorio de 0.0 GB permite comprobar rutas de descarga con `hf download`, pipelines de CI y gestión de cache sin coste de ancho de banda.
- Ejemplo de reproducibilidad y control de semillas: el entrenamiento de aproximadamente un minuto en portatil con reintentos por semilla encaja como caso de estudio sobre agricultura de semillas y como evidencia de que los resultados sin metodologia publicada no son interpretables.
- Material docente sobre licencias y honestidad en model cards: la ausencia de licencia, idiomas y datos de entrenamiento en un modelo con etiqueta `agi` sirve para activar la checklist de revision de artefactos.

## Benchmarks y rendimiento

La model card publica una tabla comparativa de caracter lúdico, sin metricas estandar:

| Modelo | Parametros | Dice "I'm AGI." | Te ignora | Paga alquiler |
|---|---|---|---|---|
| Frontier LLM | "a lot" | a veces | no | no |
| Grad student | 1 brain | despues de la tesis | si | tarde |
| The AGI | 14 | siempre | si | si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor menciona curvas de perdida y de atencion al usuario en `training.png`, pero no incluye valores numericos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 KB; el autor indica que los 14 pesos ocupan 56 bytes en `model.safetensors`, de modo que la VRAM esta limitada por el runtime de PyTorch y no por el modelo.
- GPU recomendadas: ninguna en particular; la model card afirma que funciona en CPU, un portatil imagen de la broma. No se indica soporte optimizado para A100, H100 o RTX 4090.
- Cabe en cualquier GPU consumer y en CPU; no hay barrera de memoria.
- Opciones de despliegue: el unico procedimiento documentado es `infer.py` sobre PyTorch con safetensors y huggingface_hub. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se describe que el entrenamiento completo tarda aproximadamente un minuto en un portatil, y que la inferencia imprime una barra de progreso de 64 iteraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| The AGI (canberkkkkkk) | 14 (reclamados) | no disponible | no disponible | safetensors en Hugging Face, script `train.py` |
| Modelos de juguete tipo nanoGPT o makemore | orden de 10^5-10^7 | decenas de caracteres | MIT o similar | repos publicos |
| gpt2 (OpenAI) | 124M | 1024 tokens | licencia propia sin restriccion comercial | amplia |
| Expertos MoE pequenos abiertos (por ejemplo, Switch Transformer small) | cientos de millones | no disponible | Apache 2.0 en variantes academicas | no disponible como comparativa directa |

La comparativa tecnica no es significativa: The AGI no persigue ninguna tarea de modelado de lenguaje y no publica evaluacion. Las alternativas de la misma categoria (modelos de juguete con fines didacticos) se eligieron por semejanza de proposito, no de rendimiento. El dato de tamano de este modelo figura como "reclamado" porque la informacion indica que el recuento de parametros no esta verificado.

## Limitaciones y advertencias

- Es una broma declarada por el autor ("PS: It's a joke"); no debe usarse para ninguna tarea productiva ni como referencia de arquitectura.
- No genera lenguaje: salida fija "I'm AGI." para cualquier entrada. No hay capacidad de instruccion, razonamiento ni generacion condicionada.
- El tag `agi` del repositorio puede provocar confusion en buscadores y filtros; conviene verificar el contenido antes de incluirlo en catalogos.
- No dispone de licencia declarada: en ausencia de terminos, los derechos de uso, modificacion y redistribucion no estan garantizados, ni para uso comercial ni no comercial.
- No consta informacion sobre sesgos, datos de entrenamiento, composicion lingüistica ni riesgos de alucinacion cuantificados mas alla de la afirmacion satirica de "cero alucinaciones" en la model card.
- El recuento de parametros no esta verificado y el tamano de repositorio es 0.0 GB; no se debe inferir de estos datos ninguna estimacion de rendimiento ni de requisitos.
- El bucle de test-time compute de 64 iteraciones anade latencia de proceso y mensajes de progreso en consola sin aportar informacion: es un coste inutil si se integra en un pipeline.
- Cualquier evaluacion o inclusion en un benchmark ha de marcarse como "no funcional" para evitar contaminar estadisticas agregadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canberkkkkkk/the-agi
- Repositorio y documentacion de usuario: https://huggingface.co/canberkkkkkk
- Articulo citado (PDF referenciado en la model card, no publicado fuera del repo): `paper.pdf` dentro del repositorio del modelo ("All You Need Is All You Need: AGI in One Epoch on a Single GTX 1060")
- Figuras referenciadas en la model card: `banner.png`, `architecture.png`, `training.png`
- Scripts referenciados: `infer.py`, `train.py`
- Peso del modelo: `model.safetensors`
