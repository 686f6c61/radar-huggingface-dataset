# hongzhuyi/CodeAsVAE-Qwen3.5-9B-SFT

## Resumen

CodeAsVAE-Qwen3.5-9B-SFT es un checkpoint de ajuste fino supervisado (SFT) de la primera etapa del proyecto Code-as-VAE, construido sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla el usuario hongzhuyi y se publica bajo licencia Apache 2.0. El modelo aborda un problema poco convencional: tratar el codigo como un espacio latente de compresion (un VAE implicito) para reconstruir video, combinando generacion de codigo con semantica de interprete y planificacion de tasa-distorsion.

El checkpoint se entrena sobre cuatro fuentes de datos: semantica de interprete sintetica, clips renderizados de forma procedural, planes reales de tasa-distorsion de video (denominados "plan 2") y trayectorias interactivas de uso de herramientas en multiples turnos. Esto lo situa en la interseccion entre modelos multimodales, agentes conversacionales y reconstruccion de video mediante codigo.

Con 9.409.813.744 parametros y un repositorio de 18,8 GB en formato safetensors, es un modelo de escala media-alta orientado a pipeline image-text-to-text. Su relevancia actual radica en explorar la reconstruccion de video como tarea generativa de codigo, un enfoque distinto al de los codecs neuronales convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B, familia qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de la familia qwen3_5 con pipeline image-text-to-text, y aplica un ajuste fino supervisado de etapa 1 sobre el paradigma Code-as-VAE. La innovacion central es conceptual: el codigo generado actua como representacion latente comprimida que, al ejecutarse sobre un interprete, reconstruye el video de entrada. El entrenamiento combina semantica de interprete sintetica, clips renderizados proceduralmente, planes reales de tasa-distorsion de video y trayectorias de uso de herramientas en multiples turnos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, ni detalles de atencion o decodificacion especulativa. La model card solo confirma la etapa SFT y las cuatro categorias de datos. El modelo base es un finetune de Qwen/Qwen3.5-9B, por lo que hereda su arquitectura multimodal subyacente.

## Capacidades

- Generacion de codigo orientada a reconstruccion de video: produce programas que, ejecutados, reconstruyen clips.
- Comprension image-text-to-text: procesa entradas de imagen y texto de forma conjunta.
- Razonamiento sobre semantica de interprete: modela el efecto de ejecutar codigo como transformacion de datos.
- Planificacion de tasa-distorsion: trabaja con planes de compresion de video reales.
- Uso de herramientas en multiples turnos: soporta trayectorias interactivas de tool-use.
- Comportamiento de agente multimodal conversacional (tag conversational).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Reconstruccion de video mediante codigo: dado un clip, el modelo genera un programa que lo reconstruye al ejecutarse, util para investigacion en codecs neuronales basados en codigo.
- Investigacion en representaciones latentes: permite estudiar el codigo como espacio latente comprimido (Code-as-VAE) en experimentos de compresion.
- Generacion de clips procedurales: sirve para sintetizar contenido de video a partir de descripciones, apoyandose en los datos de render procedural del entrenamiento.
- Agente multimodal con herramientas: puede integrarse en flujos conversacionales donde el modelo invoca herramientas para manipular o analizar video e imagen.
- Planificacion de compresion de video: aplicable a experimentos de asignacion de tasa-distorsion sobre secuencias reales.
- Prototipado de pipelines image-text-to-text: util como checkpoint de partida para tareas que combinen imagen y texto con generacion de codigo.
- Evaluacion de semantica de interprete: banco de pruebas para medir como el modelo razona sobre la ejecucion de programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 19-20 GB solo para pesos, mas memoria para activaciones y KV cache.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S; una RTX 4090 de 24 GB queda muy justa y puede requerir cuantizacion.
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) solo con cuantizacion (8 bits o inferior); no se confirman pesos GGUF en el repositorio.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI o llama.cpp no estan confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeAsVAE-Qwen3.5-9B-SFT | 9.409.813.744 | no disponible | image-text-to-text / reconstruccion de video por codigo | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | multimodal image-text-to-text | segun modelo base | Hugging Face |
| Codecs neuronales de video (p. ej. enfoques VAE dedicados) | variable | no aplica | compresion/reconstruccion de video | variable | variable |

La comparacion directa con codecs neuronales no esta disponible en la informacion proporcionada; el unico punto de referencia confirmado es su modelo base Qwen3.5-9B.

## Limitaciones y advertencias

- Modelo de investigacion en etapa SFT (stage 1): no se documenta alineacion posterior (RLHF/DPO), por lo que puede presentar salidas poco refinadas.
- Riesgo de alucinacion en la generacion de codigo y en la reconstruccion: no hay datos de evaluacion que lo cuantifiquen.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Longitud de contexto no disponible, lo que limita la planificacion de cargas de contexto largo.
- Sin datos de benchmarks: no es posible validar su calidad frente a alternativas.
- Cero descargas y cero likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B para uso comercial.
- Uso en produccion no recomendado sin evaluacion propia dada la ausencia de metricas y de casos validados.

## Enlaces

- Hugging Face: https://huggingface.co/hongzhuyi/CodeAsVAE-Qwen3.5-9B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog, repositorio o demo de Code-as-VAE: no disponibles en la informacion proporcionada.
