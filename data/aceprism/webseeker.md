# ACEPrism/WebSeeker

## Resumen

WebSeeker es una familia de modelos especializados en tareas de navegacion web de horizonte largo (long-horizon web tasks), desarrollada por ACEPrism. Se trata de un fine-tuning de la familia Qwen3.5 que actua como agente de navegador: recibe instrucciones en lenguaje natural junto con observaciones visuales del navegador (capturas de pantalla) y genera acciones para completar tareas complejas que requieren multiples pasos. El repositorio publica dos variantes, de 9.4B y 27.4B parametros, ambas en BF16.

El modelo se entrena sobre trayectorias generadas por un profesor (teacher trajectories) a partir de tareas sintetizadas con WebRelay, un marco descrito en el paper arXiv:2612.02298. Su pipeline declarado es image-text-to-text, lo que confirma que el modelo consume imagenes (renders del navegador) ademas de texto, y produce texto estructurado como accion. La licencia es Apache-2.0, heredada de los modelos base Qwen3.5.

Es relevante ahora porque aborda uno de los cuellos de botella practicos de los agentes LLM: la ejecucion fiable de tareas web de varios pasos con retroalimentacion visual, un escenario donde los modelos generalistas suelen degradarse por acumulacion de errores. La publicacion incluye paper, pagina de proyecto y un repositorio con benchmark y juez, lo que facilita la evaluacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3.5); detalles internos no disponibles |
| Parametros totales | 9.4B (variante 9B) / 27.4B (variante 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en los pesos publicados; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards / 18.8 GB en 9B; 12 shards / 54.7 GB en 27B) |

## Arquitectura y entrenamiento

WebSeeker se construye mediante fine-tuning supervisado de dos checkpoints Qwen3.5 (9B y 27B) sobre trayectorias de un modelo profesor. Las tareas de entrenamiento se sintetizaron con WebRelay, el marco descrito en el paper asociado (arXiv:2612.02298). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion principal es la adaptacion del modelo base a un bucle de agente de navegador multimodal: el modelo recibe observaciones (image-text-to-text) y emite acciones. El chat template incluido difiere del de Qwen3.5 en dos puntos: conserva el razonamiento del asistente incluso antes del ultimo mensaje del usuario (desactivable con `preserve_thinking=false`) y no abre el bloque de pensamiento en el prompt de generacion, sino que el modelo emite `` por si mismo. Este diseno esta orientado a mantener el estado de razonamiento a lo largo de trayectorias multi-paso.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Control de navegador web mediante acciones generadas en formato texto, orientado a tareas de horizonte largo.
- Razonamiento multi-paso con estado persistente: el template conserva el pensamiento previo entre turnos.
- Modo de pensamiento explicito mediante bloques `` generados por el propio modelo.
- Interpretacion de observaciones visuales del navegador (capturas de pantalla) como entrada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de tareas web repetitivas: rellenar formularios, descargar informes o actualizar registros en portales internos, usando el modelo como controlador que interpreta la captura del navegador y emite la siguiente accion.
- Extraccion de datos de sitios sin API: el agente navega por listados y paginas de detalle, manteniendo el razonamiento entre pasos gracias al template que conserva el pensamiento previo.
- Testing end-to-end de aplicaciones web: el modelo actua como usuario sintetico que ejecuta flujos de compra, registro o reserva, validando que la interfaz responde correctamente en cada paso.
- Monitorizacion de portales y comparacion de precios: tareas de horizonte largo con multiples paginas donde la variante 27B aporta mayor capacidad de razonamiento y la 9B reduce coste por ejecucion.
- Asistentes de investigacion: recopilacion de informacion a traves de varias fuentes web, con el modelo decidiendo la secuencia de navegacion y sintetizando lo encontrado.
- Automatizacion de back-office en sectores regulados con requisitos de licencia permisiva: al ser Apache-2.0, puede desplegarse on-premise sin restricciones de uso comercial derivadas de la licencia del modelo.
- Evaluacion de agentes web en investigacion: uso del benchmark y juez publicados en el repositorio de WebRelay para medir y comparar el rendimiento de otros agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2612.02298) y al repositorio de benchmark y juez de WebRelay, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 19 GB para la variante 9B y 55 GB para la 27B, solo pesos.
- VRAM adicional para el contexto y las imagenes de entrada: no disponible con precision; en tareas multimodales con capturas de pantalla conviene reservar margen adicional.
- GPU recomendadas: A100 40/80 GB o H100 para la variante 27B en BF16; la variante 9B puede servirse en una sola GPU de 24 GB (RTX 4090, L40S) en BF16.
- Cabe en GPU de consumo: la variante 9B si, en tarjetas de 24 GB; la 27B no en BF16, y no se han publicado pesos cuantizados en el repositorio.
- Opciones de despliegue: al ser checkpoints compatibles con Qwen3.5, puede cargarse con librerias estandar de Hugging Face Transformers y servirse con frameworks que soporten Qwen3.5; no se confirman integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebSeeker 9B | 9.4B | no disponible | Agente web multimodal (fine-tune Qwen3.5) | Apache-2.0 | Hugging Face |
| WebSeeker 27B | 27.4B | no disponible | Agente web multimodal (fine-tune Qwen3.5) | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista multimodal | no disponible | Hugging Face |
| Qwen3.5-27B (base) | 27B | no disponible | Modelo generalista multimodal | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado con otros agentes web en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la informacion disponible; el rendimiento real en tareas web debe validarse con el benchmark de WebRelay.
- Modelo con muy pocas descargas y recien publicado: ecosistema y validacion externa limitados.
- Riesgo de alucinacion en la generacion de acciones: un paso incorrecto en una tarea de horizonte largo puede invalidar toda la trayectoria.
- Dependencia de la calidad de las observaciones visuales del navegador; cambios de layout o contenido dinamico pueden degradar el comportamiento.
- Idiomas soportados no declarados: no se garantiza un rendimiento uniforme fuera del idioma de entrenamiento, que tampoco se especifica.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones de los modelos base Qwen3.5 y de los datos de entrenamiento sintetizados.
- El chat template modificado es parte del comportamiento evaluado; usar el template estandar de Qwen3.5 puede alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/ACEPrism/WebSeeker
- Paper: https://arxiv.org/abs/2612.02298
- Pagina de proyecto: https://ace-prism.github.io/WebRelay/
- Benchmark y juez: https://github.com/ACE-Prism/WebRelay
- Modelo base 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base 27B: https://huggingface.co/Qwen/Qwen3.5-27B
