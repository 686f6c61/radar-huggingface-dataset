# BH-Language-AI/lumi-vl-8b-cua-actions-v1

## Resumen

BH-Vision-2-8B-CURA es un adaptador LoRA sobre el modelo multimodal Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI, orientado a tareas de computer-use: a partir de una captura de pantalla y una intencion textual, el modelo emite una llamada de herramienta en JSON estricto que un ejecutor puede correr directamente. La nomenclatura CURA corresponde a Computer-Use Reasoning + Actions. Es la segunda generacion de la linea BH-Vision, que pasa de modelos de grounding sobre documentos y OCR a un agente que hace clic y desplaza la pantalla.

El adaptador tiene aproximadamente 465 MB (repositorio de 0,5 GB), se entrena con LoRA de rango 64 durante 200 pasos sobre 4.165 capturas recolectadas y hereda el adaptador de la etapa 2 de grounding. Las acciones soportadas son tap, click con boton, type y scroll, con coordenadas normalizadas en el rango 0-1000. La inferencia se plantea con el modo de razonamiento desactivado, imagenes de hasta 4 MP y salida JSON estricta.

Su relevancia actual esta en que ofrece una via ligera (adaptador, no modelo completo) para construir agentes de interfaz grafica sobre una base de 9B, con licencia Apache-2.0 y soporte de cuatro idiomas: bosnio, croata, serbio e ingles. La model card es inusualmente transparente sobre los fallos: type y el clic con boton derecho son debiles por falta de datos, mientras que scroll y tap son fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision Qwen3.5-VL + LLM Qwen3.5-9B) con adaptador LoRA r64 |
| Parametros totales | No disponible (adaptador de ~465 MB sobre base Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card no especifica cuantizaciones del adaptador) |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); la base en el formato de Qwen3.5-9B |

## Arquitectura y entrenamiento

El modelo combina un encoder de vision de Qwen3.5-VL que procesa capturas de pantalla de 2 a 4 MP con el LLM Qwen3.5-9B, sobre el que se aplica un adaptador LoRA de rango 64. El adaptador se inicializa desde el adaptador de la etapa 2 de grounding y se entrena durante 200 pasos con una tasa de aprendizaje de 2e-6. El entrenamiento se ejecuto en LUMI-G con 8 aceleradores MI250X el 24 de noviembre de 2026, sobre un total de 4.165 capturas recolectadas.

La distribucion de acciones en el conjunto de entrenamiento esta muy desbalanceada: 3.639 muestras de tap, 623 de click, 355 de scroll y solo 76 de type. Ese desbalance explica buena parte de las limitaciones observadas. La innovacion principal no es arquitectonica sino de formato: el modelo produce directamente un JSON de llamada de herramienta con coordenadas normalizadas 0-1000, pensado para ser ejecutado por un bucle de agente que captura un nuevo screenshot tras cada accion. La inferencia recomendada usa modo de razonamiento desactivado y salida JSON estricta.

## Capacidades

- Grounding visual sobre capturas de pantalla: localiza elementos de la interfaz y devuelve coordenadas normalizadas.
- Emision de acciones en JSON estricto: tap, click (con boton), type y scroll.
- Bucle de agente computer-use: captura, accion, nueva captura, con integracion en un ejecutor externo.
- Validez de JSON del 100 % en las pruebas reportadas.
- Soporte multilingue de instrucciones en bosnio, croata, serbio e ingles.
- Capacidad de grounding heredada de la etapa 2, con rendimiento cercano al de esa etapa en ScreenSpot-Pro.
- No se documenta soporte explicito de tool calling generico fuera del esquema de acciones CUA, ni capacidades de audio.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede recibir una captura de la app bajo test y una intencion ("pulsa el boton de enviar") y devolver la accion tap con coordenadas, integrándose en un runner de QA que valide flujos de UI sin selectores fragiles.
- Agentes de escritorio para tareas repetitivas: con el bucle captura-accion, se puede encadenar scroll y tap para recorrer listados largos o formularios, usando el scroll fiable (100 % en la evaluacion propia) para navegar.
- Asistentes de accesibilidad: dado que el modelo trabaja sobre la imagen de la pantalla, sirve para traducir instrucciones en lenguaje natural a acciones concretas para usuarios con dificultades motoras, en las cuatro lenguas soportadas.
- Extraccion guiada en aplicaciones legacy: cuando no hay API ni DOM accesible, el modelo localiza controles por vision y emite la accion correspondiente, lo que permite automatizar software antiguo o remoto por escritorio.
- Soporte remoto asistido: un operador describe la intencion y el modelo propone la accion sobre la captura del cliente, reduciendo el tiempo de resolucion en incidencias de interfaz.
- Pipelines de RPA con validacion estricta: al devolver siempre JSON valido, la salida se puede validar con un esquema antes de ejecutarla, lo que encaja en flujos donde una accion mal formada romperia el proceso.
- Prototipado de agentes GUI en entornos con recursos limitados: al ser un adaptador de ~465 MB sobre una base de 9B, permite experimentar con computer-use sin desplegar un modelo dedicado de mayor tamano.

## Benchmarks y rendimiento

| Prueba | Baseline (etapa 2) | actions-v1 | Delta |
|---|---|---|---|
| ScreenSpot-Pro (593 de 4.743, 26 apps) | 67,28 % | 66,10 % | -1,18 pp (dentro de 1 error estandar) |
| Validez de JSON | 100 % | 100 % | igual |
| scroll (evaluacion propia) | no disponible | 100 % (14/14) | nueva accion |
| tap con el prompt de acciones | no disponible | 16,7 % como tap (el resto click, semanticamente equivalente) | no disponible |
| click (posicion) | no disponible | posicion aproximada; el campo button a menudo no se emite | debil |
| type | no disponible | 0 % | debil |

Dato adicional de la model card: el ScreenSpot-Pro completo del modelo publicado de etapa 2 es 67,05 % sobre 4.743 items con razonamiento activado. El benchmark de grounding de la linea se publica con predicciones por item y scorer: ScreenSpot-Pro 1.355/1.581 = 85,71 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al cargar la base Qwen3.5-9B en bfloat16 mas el adaptador, se requiere una GPU con memoria suficiente para un modelo de 9B en precision completa, ademas del encoder de vision y las imagenes de hasta 4 MP.
- GPU recomendadas: A100 o H100 para despliegue comodo; el entrenamiento se hizo en 8xMI250X (LUMI-G).
- GPU de consumo: no se confirma que quepa en tarjetas consumer; depende de la cuantizacion de la base, que la model card no detalla.
- Opciones de despliegue: transformers con PEFT (procedimiento documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-8B-CURA | adaptador sobre 9B | no disponible | computer-use (grounding + acciones) | Apache-2.0 | Hugging Face |
| lumi-vl-8b-cua (etapa 2) | adaptador sobre base Qwen | no disponible | grounding GUI | no disponible en la informacion | Hugging Face (BH-Language-AI) |
| Qwen/Qwen3.5-9B | 9B | no disponible | modelo base multimodal | no disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos de terceros para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Las acciones estan limitadas por los datos: type (76 muestras) y clic derecho (86 muestras) son demasiado escasos frente a 3.639 de tap, por lo que el modelo tiende a elegir click o tap. La model card estima que se necesitan unas 10 veces mas datos para estas acciones.
- type obtiene un 0 % en la evaluacion reportada; no es apto para produccion en esa accion.
- El campo button del click a menudo no se emite, aunque la posicion se aproxima correctamente.
- El grounding baja 1,18 pp respecto a la etapa 2, dentro del ruido; la recomendacion del autor es usar el prompt de la etapa 2 para grounding y anadir acciones solo cuando se necesiten.
- Riesgo de alucinacion en la localizacion de elementos no verificado de forma independiente; las cifras son reportadas por el autor y parcialmente reproducibles segun su propio protocolo.
- Cobertura linguistica limitada a bs, hr, sr y en; no se documenta castellano.
- La model card advierte de que los mirrors (GitCode/AtomGit, CSDN) no se actualizan y pueden faltar correcciones, como el tokenizer del 2026-12-05; debe usarse la version de Hugging Face.
- Licencia Apache-2.0, sin restricciones de uso comercial documentadas para base y adaptador, aunque conviene verificar la licencia de la base Qwen3.5-9B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-actions-v1
- Modelo de etapa 2 (grounding): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark y scorer: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
