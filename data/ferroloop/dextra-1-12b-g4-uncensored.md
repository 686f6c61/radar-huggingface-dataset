# FerroLoop/Dextra-1-12B-G4-Uncensored

## Resumen

Dextra-1-12B-G4-Uncensored es un modelo de vision-lenguaje (VLM) de 12.000 millones de parametros desarrollado por FerroLoop, derivado mediante fine-tuning de google/gemma-4-12B-it. El modelo esta especializado en tareas de comprension de interfaces graficas (GUI grounding) y computer-use, es decir, interpretar capturas de pantalla y localizar elementos interactivos para automatizar la interaccion con aplicaciones de escritorio y web. Su nombre indica una variante "uncensored" o "abliterated", obtenida mediante tecnicas de ablacion de direcciones de rechazo para reducir las negativas del modelo base ante peticiones sensibles.

La arquitectura se etiqueta como gemma4_unified dentro de la libreria transformers, con pipeline image-text-to-text y pesos en formato safetensors. El contexto, los parametros activos y la composicion del dataset de entrenamiento no estan documentados en la informacion disponible. Su relevancia radica en cubrir un nicho concreto, los agentes de computer-use y el seguimiento de trayectorias de cursor, sobre una base multimodal de Gemma 4 con licencia Apache 2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta gemma4_unified), vision-lenguaje |
| Parametros totales | 12B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | Ingles (tag en); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-12B-it |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un modelo multimodal de la familia Gemma 4 orientado a instrucciones, y se publica como fine-tune del mismo. La etiqueta de arquitectura gemma4_unified sugiere una unificacion de los modulos de texto y vision dentro de un unico transformer, aunque no se detallan el numero de capas, la dimension oculta ni el mecanismo de atencion. Los tags indican especializacion en GUI grounding, computer-use, pure-vision y cursor-trajectory, lo que apunta a un entrenamiento adicional con datos de capturas de pantalla, anotaciones de elementos de interfaz y trayectorias de cursor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La designacion "uncensored" y el tag "abliterated" indican que se aplico una ablacion de direcciones de rechazo en los pesos, un procedimiento que reduce la probabilidad de respuestas negativas del modelo base pero que no se documenta en detalle (capas afectadas, magnitud de la ablacion, evaluacion posterior).

## Capacidades

- Generacion de texto conversacional e instruccional en ingles.
- Comprension de imagenes y texto combinados (image-text-to-text).
- GUI grounding: localizacion de elementos de interfaz en capturas de pantalla a partir de instrucciones en lenguaje natural.
- Computer-use: soporte para agentes que operan aplicaciones mediante clics y acciones sobre la interfaz.
- Seguimiento de trayectorias de cursor (cursor-trajectory), orientado a modelar secuencias de interaccion.
- Modo "uncensored": menor tasa de rechazo ante peticiones sensibles gracias a la ablacion.
- Capacidades multilingues: solo ingles confirmado; otros idiomas no disponibles.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio (RPA con vision): el modelo recibe una captura de pantalla y una instruccion ("pulsa el boton Guardar") y devuelve las coordenadas del elemento, sustituyendo selectores fragiles por comprension visual.
- Agentes de computer-use para navegacion web: integrado en un bucle de agente que observa la pantalla, decide la siguiente accion y ejecuta clics o escritura, util para tareas de rellenado de formularios o extraccion de datos.
- Testing de interfaces de usuario: generacion de trayectorias de cursor y acciones para pruebas automatizadas de aplicaciones, aprovechando el entrenamiento en cursor-trajectory.
- Asistencia a usuarios mediante soporte visual: el modelo interpreta capturas de pantalla enviadas por el usuario y responde con pasos concretos para resolver un problema en una aplicacion.
- Automatizacion de flujos internos en empresas: agentes que operan software heredado sin API, donde la unica via de integracion es la interfaz grafica.
- Investigacion en agentes multimodales: base para experimentos de grounding y planificacion visual, con licencia Apache 2.0 que permite publicar derivados y resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 24 GB para los 12B parametros, mas overhead de activaciones y procesador de vision; en la practica, 32 GB o mas para contexto largo.
- Cuantizacion a 8 bits: en torno a 12-13 GB de VRAM; cuantizacion a 4 bits: en torno a 7-8 GB, aunque no se confirman pesos GGUF publicados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para despliegue en produccion; RTX 4090 (24 GB) viable en bf16 con contexto moderado o en 8 bits con holgura.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion 4 bits, potencialmente en RTX 3090/4080 (16-24 GB); en tarjetas de 12 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura gemma4_unified.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dextra-1-12B-G4-Uncensored | 12B | no disponible | GUI grounding, computer-use, uncensored | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| google/gemma-4-12B-it | 12B | no disponible | VLM generalista instruccional | Gemma terms (no confirmado como Apache 2.0) | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | 7B | hasta 128K en variantes documentadas | VLM generalista con grounding | Apache 2.0 | Hugging Face, ecosistema amplio |
| UI-TARS (variantes 7B/72B) | 7B/72B | no disponible | Agentes GUI y computer-use | Apache 2.0 en variantes abiertas | Hugging Face y GitHub |

La comparativa se limita a categoria y especialidad; no hay datos de rendimiento de Dextra-1-12B-G4-Uncensored para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 4 hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: presente como en cualquier VLM; en GUI grounding puede devolver coordenadas plausibles pero incorrectas, por lo que conviene validar acciones antes de ejecutarlas.
- La ablacion "uncensored" reduce las negativas de seguridad, lo que aumenta el riesgo de generar contenido inapropiado o de seguir instrucciones daninas; requiere filtros y politicas de uso en produccion.
- Limitaciones de contexto e idioma: solo ingles confirmado; el contexto no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-12B-it puede estar sujeto a los terminos de Gemma, cuya compatibilidad con la relicenciacion Apache 2.0 no esta verificada en la informacion disponible.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia publica de evaluacion independiente, por lo que debe validarse antes de desplegarlo.
- No se confirman pesos cuantizados ni soporte en motores de inferencia distintos de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1-12B-G4-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
