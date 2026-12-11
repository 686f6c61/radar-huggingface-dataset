# lucyknada/ScarletKc-3.0-Flash-exl3

## Resumen

ScarletKc-3.0-Flash-exl3 es una cuantizacion EXL3 del modelo multimodal ScarletKc/ScarletKc-3.0-Flash, publicada por el usuario lucyknada. El pipeline declarado es image-text-to-text, lo que indica que el modelo base acepta imagenes y texto como entrada y genera texto. Esta publicacion no es un modelo original sino una familia de pesos cuantizados con ExLlamaV3, pensada para reducir los requisitos de memoria de la inferencia manteniendo la calidad del modelo original.

El repositorio ocupa 153,1 GB e incluye siete variantes de cuantizacion autocuadradas con distintos niveles de bits por peso (desde 2,17 hasta 6,08 bpw), organizadas en ramas separadas. La licencia declarada es Apache 2.0, heredada del modelo base. El modelo se publico el 6 de diciembre de 2026 y, en el momento de redactar esta ficha, cuenta con 5 descargas y 1 like, por lo que se trata de una publicacion reciente y de difusion muy limitada.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de gran tamano en entornos con VRAM limitada mediante cuantizacion EXL3, siempre que se disponga de ExLlamaV3 v1.7.0 o de la rama main. No obstante, la informacion publicada sobre el modelo base (parametros, contexto, idiomas, datos de entrenamiento) es practicamente inexistente en la model card, lo que limita la evaluacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 autocuadrada: 2,17 bpw (H3, NG8), 2,65 bpw (H4, NG8), 3,17 bpw (H4, NG8), 3,65 bpw (H5, NG8), 4,17 bpw (H5, NG8), 5,13 bpw (H6, NG8), 6,08 bpw (H6, NG8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), organizado en ramas por nivel de cuantizacion |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ScarletKc-3.0-Flash. El pipeline image-text-to-text indica que se trata de un modelo multimodal capaz de procesar imagenes junto con texto, pero la model card no detalla si emplea un transformer denso, una mezcla de expertos (MoE), un encoder visual acoplado a un decoder de lenguaje o cualquier otra variante. Tampoco se especifican el numero de parametros, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Respecto a esta publicacion concreta, la innovacion tecnica es la cuantizacion EXL3 autocuadrada, que genera pesos comprimidos con distintos niveles de bits por peso y distintos parametros de cabecera (H3, H4, H5, H6) y de grupo (NG8). Esta tecnica permite elegir un equilibrio entre calidad y huella de memoria. La model card indica que se requiere ExLlamaV3 v1.7.0 o la rama main para cargar los pesos, y recomienda ajustes de muestreo concretos: top_k 20, top_p 0,95 y temperature 1,0 en modo thinking, o top_k 20, top_p 0,80 y temperature 0,7 en modo no thinking. Se desaconseja el muestreo de vocabulario completo (top_k 0, top_p 1,0).

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline image-text-to-text declarado.
- Procesamiento de imagenes junto con instrucciones textuales, aunque no se detalla el tipo de tareas visuales soportadas (descripcion, VQA, OCR u otras).
- Modo thinking y modo no thinking, segun las notas de muestreo incluidas en la model card.
- Compatibilidad con ExLlamaV3 para inferencia eficiente en GPU.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue de un modelo multimodal en GPU de consumo: las variantes de 2,17 bpw y 2,65 bpw reducen drasticamente la huella de memoria y permiten ejecutar el modelo en tarjetas con VRAM limitada, a costa de cierta perdida de calidad.
- Prototipado de aplicaciones de vision y lenguaje: la variante de 4,17 bpw ofrece un equilibrio razonable entre calidad y memoria para experimentar con tareas image-text-to-text en entornos de desarrollo.
- Servicio de inferencia con ExLlamaV3: integracion en servidores que ya utilicen ExLlamaV3 v1.7.0 o superior, aprovechando la carga nativa de pesos EXL3 y los ajustes de muestreo recomendados.
- Evaluacion comparativa de cuantizaciones: al ofrecer siete niveles de bpw, permite medir el impacto de la compresion en la calidad de salida sobre el mismo modelo base.
- Investigacion sobre cuantizacion autocuadrada: util para estudiar el comportamiento de EXL3 con cabeceras H3-H6 y grupos NG8 en modelos multimodales de gran tamano.
- Entornos con restricciones de almacenamiento: al poder descargar solo la rama de cuantizacion necesaria en lugar de los 153,1 GB completos, se facilita el uso en maquinas con disco limitado.
- Atencion al cliente multimodal: si el modelo base lo permite, se podria usar para responder consultas que incluyan capturas de pantalla o imagenes, aunque esta capacidad no esta documentada en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta, ya que se desconoce el numero de parametros del modelo base. Como referencia, el tamano del repositorio completo es de 153,1 GB, pero cada rama de cuantizacion ocupa una fraccion de ese total segun su nivel de bpw.
- GPU recomendadas: no disponible. La model card solo exige ExLlamaV3 v1.7.0 o la rama main, sin especificar GPU minimas.
- Compatibilidad con GPU de consumo: no confirmada. Las variantes de menor bpw (2,17 y 2,65) son las candidatas a caber en GPU de consumo, pero no se aportan cifras de VRAM.
- Opciones de despliegue: ExLlamaV3 (requisito explicito), TabbyAPI (mencionado en las notas de muestreo con la opcion use_generation_config). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para formato EXL3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y el modelo base carece de datos publicos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de las cuantizaciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- La cuantizacion introduce perdida de calidad respecto al modelo original, especialmente en las variantes de menor bpw (2,17 y 2,65). No se aportan metricas de degradacion.
- Requiere ExLlamaV3 v1.7.0 o la rama main; no es compatible con otros runners sin conversion previa.
- El muestreo debe seguir los ajustes recomendados por el autor; el muestreo de vocabulario completo puede degradar la calidad de salida.
- Licencia Apache 2.0 heredada del modelo base, lo que en principio permite uso comercial, pero se recomienda verificar la licencia y las condiciones del modelo base ScarletKc/ScarletKc-3.0-Flash antes de un despliegue en produccion.
- Publicacion con muy poca difusion (5 descargas, 1 like) y sin documentacion tecnica detallada; la trazabilidad y el soporte son limitados.
- El modelo base es de autoria no verificada en la informacion disponible; conviene auditar su procedencia antes de usarlo en entornos sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Rama 2,17 bpw (H3, NG8): https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3/tree/2.17bpw_h3_ng8
- Rama 2,65 bpw (H4, NG8): https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3/tree/2.65bpw_h4_ng8
- Rama 3,17 bpw (H4, NG8): https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3/tree/3.17bpw_h4_ng8
- Rama 3,65 bpw (H5, NG8): https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3/tree/3.65bpw_h5_ng8
- Rama 4,17 bpw (H5, NG8): https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3/tree/4.17bpw_h5_ng8
- Rama 5,13 bpw (H6, NG8): https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3/tree/5.13bpw_h6_ng8
- Rama 6,08 bpw (H6, NG8): https://huggingface.co/lucyknada/ScarletKc-3.0-Flash-exl3/tree/6.08bpw_h6_ng8
