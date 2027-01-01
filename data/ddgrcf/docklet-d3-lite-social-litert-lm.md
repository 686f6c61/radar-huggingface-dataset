# DDGRCF/Docklet-D3-Lite-Social-LiteRT-LM

## Resumen

Docklet D3 Lite Social es un modelo de clasificación de texto derivado de `vllm-sr/d3-lite` y publicado por el usuario DDGRCF en formato LiteRT-LM (Google). Su función es muy concreta: seleccionar la acción, la orientación y la amplitud de movimiento de los avatares de la aplicación Docklet, tanto en chats individuales como grupales. No genera texto conversacional ni imágenes: recibe una representación textual del estado del chat y devuelve un código de dos letras que la aplicación traduce a una animación de interfaz.

El modelo se obtiene por ajuste fino (fine-tuning) mediante LoRA sobre el tronco de texto de `vllm-sr/d3-lite` y emplea el protocolo `d3-dual-v1`, con dos cabezas de clasificación que comparten la codificación del texto. Se distribuye como un único archivo `d3.litertlm` de 687.128.601 bytes (el repositorio completo ocupa 1,4 GB) y está pensado para inferencia en LiteRT-LM 0.21.0, con backend de CPU. Es relevante para desarrolladores que integren animaciones reactivas en chats multiagente sin depender de un modelo generativo completo.

El alcance es deliberadamente limitado: solo idioma chino, ventana de 128 tokens y salida restringida a un código de dos caracteres. No debe confundirse con un modelo de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con dos cabezas de clasificación compartiendo encoder (protocolo d3-dual-v1) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 posiciones (escenario + miembros + mensajes: máximo 122 tokens) |
| Tipos de cuantización | INT4 (proyecciones gate y up del MLP, grupos de 32 pesos), INT8 (embeddings y resto de matrices grandes), FP32 (activaciones y lectura) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`d3.litertlm`, 687.128.601 bytes) |

## Arquitectura y entrenamiento

El modelo parte del tronco de texto de la revisión fijada `vllm-sr/d3-lite` (commit `6c01fba14e74f63b70e1ef442b0b6d1b934339d5`) y del LoRA del paso 4.261 de Docklet, y se continúa entrenando durante 3.269 pasos adicionales. El conjunto de entrenamiento consta de 104.604 vistas sintéticas, de las cuales 31.733 llevan etiqueta de expresión; las dos cabezas de clasificación (intención y expresión) comparten la representación codificada. Los LoRA Q/V de seis capas con atención completa ya están fusionados en los pesos publicados.

La cuantización es mixta: las proyecciones gate y up del MLP usan INT4 en grupos de 32 pesos, los embeddings y el resto de matrices grandes usan INT8, y las activaciones y la lectura se mantienen en FP32. La inferencia se ejecuta con LiteRT-LM 0.21.0, con sampler configurado a `top_k=1`, `top_p=1.0`, `temperature=1.0` y semilla fija, y un máximo de 3 tokens de salida. El marcado de conversación se gestiona con etiquetas especiales del tipo `im_end`, `fim_pad` y `fim_prefix`; el prompt debe añadirlas manualmente y escapar secuencias `|` iniciales antes de ejecutar el prefill sobre el estado textual del chat.

## Capacidades

- Clasificación de intención y expresión de personajes en chats individuales y grupales, devolviendo un código de dos letras.
- Generación de acciones de interfaz: acción (un carácter), pose (un carácter) y amplitud, según el protocolo `d3-dual-v1`.
- Manejo de contexto multiagente: hasta 122 tokens combinados entre escenario, miembros (self, peer1, peer2) y mensajes.
- Retención de los últimos ocho mensajes, con recorte por antigüedad y truncado por puntos de código Unicode si una sola entrada excede el límite.
- Soporte de chat grupal con direccionamiento por `rol@destinatarios` y estados `direct` y `group`.
- No genera chat, imágenes ni audio.
- No dispone de tool calling, razonamiento multi-paso ni modo de pensamiento.
- Solo chino.

## Casos de uso

- Animación base de avatares en chats individuales: el cliente construye una cadena de estado con el perfil del personaje y el mensaje del usuario, ejecuta inferencia y traduce el código de dos letras a la animación correspondiente del avatar.
- Chats grupales con varios personajes: el modelo recibe `group` como primera línea, seguido de `self`, `peer1` y `peer2` con sus metadatos (herramienta, ID de imagen, personalidad y estado de trabajo) y de mensajes con destinatarios, y decide quién debe reaccionar y con qué pose.
- Reacciones silenciosas o nulas: el modelo puede indicar silencio, ausencia de objetivo o que el destinatario no está presente, evitando animaciones erróneas en pantalla; la propia model card recomienda no sustituir a un peer ausente por otro.
- Dinámica de personajes en asistentes multiagente: se aplica en entornos donde varios agentes conversan y la interfaz necesita una señal visual coherente sin coste de un modelo generativo completo.
- Prototipado plegable en dispositivos: al ser un archivo único LiteRT-LM con ejecución en CPU (por ejemplo, `Backend.CPU(thread_count=6)`), encaja en proyectos de UI que requieren integración rápida sin servidor GPU.
- Control de estado de animación en pipelines de interfaz: el código de salida es determinista con `top_k=1`, lo que permite validar y probar el mapeo de animación mediante pruebas unitarias sobre `questions.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. La model card incluye únicamente la evaluación interna siguiente, realizada en GPU de escritorio sobre un conjunto sintético de rutina diaria:

| Prueba | Resultado |
|---|---|
| Rutina diaria sintética (coincidencia exacta) | 97/105 |
| Escenarios difíciles (intención) | 69/72 |
| Personajes registrados, multijugador (intención) | 176/212 |
| Personajes registrados, multijugador (intención y expresión) | 153/212 |
| Reproducciones omitidas / erróneas (rutina diaria) | 0 / 0 |
| Reproducciones omitidas / erróneas (multijugador) | 10 / 3 |
| Latencia mediana por decisión completa (sin carga de motor) | 136,6 ms |

Estos valores no representan la precisión en conversación real ni la velocidad en teléfono.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está cuantizado en INT4/INT8 y el archivo pesa 687 MB, pero la model card no ofrece cifras de memoria de ejecución.
- Ejecución documentada en CPU mediante LiteRT-LM 0.21.0 (`Backend.CPU` con `thread_count=6`), con `max_num_tokens=128` y activaciones en FP32.
- GPU recomendadas: no disponible; las pruebas se realizaron en "GPU de escritorio", sin modelo especificado.
- Idoneidad en GPU de consumo: no disponible en la documentación. El diseño de cuantización mixta apunta a despliegues en dispositivos móviles y escritorio, pero no se detallan requisitos mínimos.
- Opciones de despliegue: LiteRT-LM (motor principal). No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 136,6 ms por decisión completa en GPU de escritorio, excluyendo la carga del motor y sin datos de throughput.

## Comparativa con modelos similares

No hay comparativas publicadas ni modelos comparables documentados en la información disponible. Los modelos de clasificación de inteligencia de personajes en chats no tienen una categoría estándar con la que contrastar parámetros, contexto o licencia. El tronco subyacente `vllm-sr/d3-lite` puede consultarse como referencia, pero no se aportan métricas comparativas.

## Limitaciones y advertencias

- Solo admite chino; cualquier texto en otro idioma queda fuera de su entrenamiento.
- La ventana de 128 tokens obliga a recortar mensajes; entradas largas se truncan por antigüedad y, si exceden, por puntos de código Unicode, con la consecuente pérdida de contexto.
- No es un modelo de chat ni de generación abierta: la salida siempre es un código de dos Letras y no debe integrarse como chatbot.
- Las evaluaciones publicadas usan datos sintéticos; la propia model card reconoce que no reflejan precisión en conversación real y que los errores de reproducción en multijugador fueron 10 omitidos y 3 erróneos frente a 13 de 212 casos.
- El paquete de entrenamiento se generó antes de una corrección en los perfiles de personaje, por lo que puede arrastrar sesgos de la versión previa.
- El protocolo `d3-dual-v1` requiere actualizar la lógica de entrada y de decodificación en la aplicación antes de usar esta versión; el mapeo de caracteres a etiquetas depende del orden de `questions.json` y del alfabeto fijo definido por el autor.
- La licencia Apache 2.0 permite uso comercial, pero la aplicación asume responsabilidad sobre los avatares y el contenido mostrado.
- No hay soporte de tool calling ni razonamiento multi-paso; el estado de trabajo de cada personaje se pasa como texto y el modelo no lo infiere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DDGRCF/Docklet-D3-Lite-Social-LiteRT-LM
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Revisión fijada del modelo base: https://huggingface.co/vllm-sr/d3-lite/tree/6c01fba14e74f63b70e1ef442b0b6d1b934339d5
- Fichero de etiquetas referenciado en la model card: `questions.json` (disponible en el repositorio del modelo)
- Sumas de verificación referenciadas: `SHA256SUMS` (disponible en el repositorio del modelo)
- LiteRT-LM: no disponible en los datos proporcionados.
