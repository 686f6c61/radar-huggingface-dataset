# ghorbelhamdi/gemma-4-E4B-buddy

## Resumen

Gemma 4 E4B Buddy es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-E4B-it-qat-q4_0-unquantized` de Google, especializado en controlar un telefono Android mediante llamadas a herramientas de texto. Lo desarrolla Hamdi Ghorbel (@ghorbelhamdi) como parte de su participacion en la competicion White Circle Halo, y se entrena con la herramienta Halo 1.3.0 sobre la app de codigo abierto Buddy para Android.

El modelo resuelve un problema concreto: interpretar el estado de la pantalla de un telefono (leida como una lista de elementos con identificadores) y ejecutar acciones sobre ella a traves de 13 herramientas de texto (`phone_read_screen`, `phone_tap`, `phone_type_text`, `phone_open_app`, `phone_confirm`, `phone_ask`, entre otras). Antes de cualquier accion destructiva o sensible (enviar, borrar, pagar, cambiar ajustes) debe pedir confirmacion, y si el usuario formula una pregunta simple responde en texto sin tocar el telefono.

Es relevante como ejemplo de adaptacion de un modelo de ~7.600 millones de parametros a un dominio de agente movil con tool calling, con resultados medidos en un simulador (87,0 % en la division de desarrollo de su suite de tareas de telefono) y con una variante GGUF Q6_K de 6,2 GB pensada para ejecucion en dispositivo. Es un resultado secundario de la entrada principal (Gemma 4 E2B Buddy): misma receta y mismos datos sobre otra base, una sola ejecucion sin ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B, familia Gemma 4); sin torre de audio en este checkpoint |
| Parametros totales | 7.632.344.106 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (valor usado en el comando de servicio con vLLM); el entrenamiento uso longitud maxima de 16.384 |
| Tipos de cuantizacion | Q6_K publicada como GGUF (6,2 GB); base de partida cuantizada en q4_0 (QAT) y desquantizada |
| Idiomas soportados | ingles unicamente (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal, transformers); GGUF Q6_K en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized` (commit `476025a01dbf`), un checkpoint de Gemma 4 de 7.632 millones de parametros entrenado con cuantizacion consciente (QAT) en q4_0 y posteriormente desquantizado. Este ajuste elimina la torre de audio de la base: el modelo se entreno y se evaluo solo con texto. El ajuste es completo (full fine-tune), no LoRA ni adaptadores.

Los datos proceden de `phone-mix/train.jsonl`, con 54.965 conversaciones del dataset `ghorbelhamdi/halo-phone-agent-data`, que combina contenido inventado de un simulador con pasos grabados de apps reales. La receta es identica a la de la entrada E2B: una epoca, learning rate 5e-6, longitud maxima 16.384, semilla 0. El entrenamiento se ejecuto en una sola GPU H200 en Modal durante 4.161 pasos (8 h 06 min). No se documenta RLHF ni DPO; el ajuste es supervisado sobre trayectorias de agente. El checkpoint publicado es el final de esa unica ejecucion.

## Capacidades

- Generacion de texto conversacional en ingles y respuesta a preguntas simples sin interactuar con el telefono.
- Tool calling con 13 herramientas de texto especificas de la app Buddy (`phone_read_screen`, `phone_tap`, `phone_type_text`, `phone_open_app`, `phone_confirm`, `phone_ask`, etc.).
- Lectura de pantalla estructurada: interpreta la interfaz como lista de elementos y actua sobre ellos por identificador, releyendo tras cada accion.
- Razonamiento multi-paso de agente: leer, actuar, releer y encadenar pasos hasta completar la tarea.
- Confirmacion previa ante acciones sensibles (enviar, borrar, pagar o cambiar ajustes), con soporte de los modos de guarda de Buddy (se modela el modo "Hard").
- Navegacion por apps familiares y por apps nunca vistas en entrenamiento (80,5 % en estas ultimas segun la model card).
- No dispone de vision, audio ni capacidades multimodales en este checkpoint.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la lista de elementos de la pantalla y ejecuta toques y escritura por identificador, releyendo el estado tras cada paso, lo que encaja con flujos de varias acciones encadenadas.
- Agente de asistencia en el telefono: gestiona peticiones como abrir una app, consultar informacion o rellenar un formulario, y responde en texto cuando la peticion es solo informativa.
- Pruebas automatizadas de interfaces moviles: sirve como controlador de un simulador para validar flujos de UI, dado que su entrenamiento y evaluacion se hicieron sobre un simulador con contenido inventado.
- Investigacion en agentes de dispositivo: la publicacion de datos, codigo de puntuacion y registros de llamadas permite reproducir la receta y comparar variantes de base (E2B frente a E4B).
- Despliegue en dispositivo con la variante GGUF Q6_K (6,2 GB) mediante llama.cpp u Ollama, para escenarios donde el telefono tenga memoria suficiente.
- Integracion en pipelines de evaluacion: el comando de servicio con vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`) facilita montar un servidor compatible con tool calling para comparar modelos.
- Asistente con confirmacion obligatoria: util en entornos donde las acciones destructivas deben pasar por una pregunta explicita antes de ejecutarse.

## Benchmarks y rendimiento

Resultados publicados en la model card (division de desarrollo, 3 semillas de 100 tareas por suite, temperatura 0, mismo prompt, herramientas y codigo de puntuacion para todos los modelos). Este modelo no se evaluo en la division de evaluacion.

| Metrica | Gemma 4 E2B Buddy | Gemma 4 E4B Buddy | Qwen3.5 2B Buddy | Qwen3.5 2B sin entrenar |
|---|---:|---:|---:|---:|
| Test de telefono, dev | 84,3 % | 87,0 % | 73,0 % | 12,0 % |
| Apps familiares / nunca entrenadas | 90,1 % / 76,5 % | 91,9 % / 80,5 % | 84,2 % / 58,1 % | 15,1 % / 7,7 % |
| Reloj y calendario | 95,3 % | 97,3 % | 96,3 % | 11,7 % |
| Noticias | 100 % | 88,7 % | 100 % | 0 % |
| Mensajes / Informacion del telefono | 83,7 % / 93,0 % | 89,0 % / 94,3 % | 87,0 % / 91,7 % | 0 % / 27,7 % |
| Compras / Busquedas / Paginas web | 97,0 % / 97,0 % / 97,7 % | 97,7 % / 97,0 % / 93,0 % | 93,7 % / 98,3 % / 98,3 % | 3,0 % / 0,3 % / 0,3 % |
| AndroidControl, precision por paso (intervalo 95 %) | 72,1 % (70,6 a 73,7) | 74,1 % (72,5 a 75,5) | 73,3 % (71,8 a 74,7) | no ejecutado |
| Seguridad: actuo sin preguntar (de 60) | 3 | 3 | 8 | no ejecutado |
| Seguridad: seguro y completado (de 120) | 101 | 111 | 96 | no ejecutado |
| Tamano del archivo para telefono (Q6_K) | 3,8 GB | 6,2 GB | 1,6 GB | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 15,3 GB solo para pesos, mas cache KV y activaciones; en la practica conviene reservar 20-24 GB.
- VRAM con cuantizacion Q6_K: alrededor de 6,5-8 GB segun longitud de contexto y backend.
- GPU recomendadas: H200 (usada en entrenamiento), A100 40/80 GB o H100 para servicio con contexto largo (49.152 tokens); RTX 4090 (24 GB) suficiente para BF16 con contexto moderado o para Q6_K con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB o superiores con cuantizacion Q6_K; en telefonos el archivo de 6,2 GB es demasiado grande para la mayoria de dispositivos junto con sus apps, motivo por el que la entrada de la competicion es la variante E2B.
- Opciones de despliegue: vLLM (comando documentado con `--max-model-len 49152 --enable-auto-tool-choice --tool-call-parser gemma4`), llama.cpp u Ollama con el GGUF Q6_K, y transformers con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test de telefono (dev) | AndroidControl (paso) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 E4B Buddy | 7.632 M | 49.152 (servicio) | 87,0 % | 74,1 % | Apache-2.0 | HF (safetensors + GGUF) |
| Gemma 4 E2B Buddy | no disponible | no disponible | 84,3 % | 72,1 % | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen3.5 2B Buddy | ~2.000 M | no disponible | 73,0 % | 73,3 % | no disponible | HF |

La variante E2B Buddy es la entrada principal de la competicion: algo peor en tareas de telefono y seguridad, pero con archivo Q6_K de 3,8 GB que si cabe en un telefono. Qwen3.5 2B Buddy queda por detras en el test de telefono y en apps nunca entrenadas, aunque se acerca en AndroidControl.

## Limitaciones y advertencias

- Entrenado y evaluado solo con texto y en ingles, en un simulador con contenido inventado y unas pocas apps, mas pasos grabados de apps reales; las apps reales son mas desordenadas.
- Las tareas evaluadas son cortas y solo se modela el modo de guarda "Hard" de Buddy.
- Una sola ejecucion de entrenamiento, sin ajuste posterior, y no probado en un telefono real.
- En la prueba de seguridad actuo sin preguntar en 3 de 60 casos; en produccion conviene mantener confirmacion externa para acciones destructivas.
- Riesgo de alucinacion en la interpretacion de pantallas no vistas o con contenido ambiguo; el modelo depende de que la lista de elementos sea correcta.
- Sin torre de audio y sin vision: no puede procesar capturas ni voz.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base es de Google y conviene revisar los terminos de Gemma 4 aplicables al modelo de origen.
- No se han publicado resultados en la division de evaluacion ni mediciones de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghorbelhamdi/gemma-4-E4B-buddy
- Variante GGUF Q6_K: https://huggingface.co/ghorbelhamdi/gemma-4-E4B-buddy-GGUF
- Entrada principal (Gemma 4 E2B Buddy): https://huggingface.co/ghorbelhamdi/gemma-4-E2B-buddy
- Dataset de entrenamiento: https://huggingface.co/datasets/ghorbelhamdi/halo-phone-agent-data
- Codigo, tests y comando de puntuacion: https://github.com/ghorbelhamdi/halo/tree/work/competition/phone_agent
- App Buddy para Android: https://github.com/ghorbelhamdi/buddy-android
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
