# gogamza/kotag-0.8b

## Resumen
kotag-0.8B es un modelo de etiquetado de secuencias (token classification) especializado en coreano, desarrollado por el usuario gogamza. Se trata de un ajuste fino de todos los parametros de Qwen/Qwen3.5-0.8B con una cabeza de lectura compartida de 255 opciones que permite etiquetar cada caracter o palabra y puntuar candidatos de texto completo en una sola pasada hacia adelante, sin generacion autoregresiva de texto. Esta disenado para alimentar la version 2 de PyKoSpacing (KoSpacing v2), enmascarado de datos personales (PII) en coreano y mas de 15 tareas de PLN guiadas por instrucciones.

La relevancia del modelo radica en su enfoque: en lugar de generar texto para corregir espacios o faltas de ortografia, realiza una unica pasada de inferencia que produce etiquetas directamente. Segun la model card, esto se traduce en una latencia de 18 ms por frase en una GPU NVIDIA GB10, unas 33 veces mas rapido que el modelo generativo base (586 ms) con una calidad muy superior en tareas de espaciado. Con 853 millones de parametros, es un modelo compacto que puede desplegarse en hardware modesto.

El modelo esta publicado bajo licencia Apache 2.0, soporta exclusivamente el idioma coreano y se distribuye en formato safetensors con un repositorio de 12 GB que incluye pesos, cabeza de lectura, configuracion de decision y vocabulario de correccion ortografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), ajuste fino completo con cabeza de lectura lineal de 255 opciones |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card menciona bfloat16 y float32 para CPU) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo + readout.safetensors), configuracion JSON auxiliar |

## Arquitectura y entrenamiento
kotag-0.8B parte de Qwen/Qwen3.5-0.8B, un transformer de 853 millones de parametros, y se somete a un ajuste fino de todos los parametros. La innovacion principal es una cabeza de lectura compartida de 255 opciones que se aplica sobre las representaciones del modelo: cada opcion corresponde a una etiqueta posible (por ejemplo, "0: siguiente caracter pegado" o "1: espacio despues de este caracter"), y el modelo puntua cada unidad del texto (caracter o palabra) en una sola pasada. Ademas, la misma cabeza permite puntuar candidatos de texto completo mediante el modo `choose`, lo que habilita tareas como correccion ortografica o enmascarado de PII sin generar tokens.

El entrenamiento utiliza instrucciones y criterios definidos en el prompt (instrucciones, unidad de etiquetado y descripcion de cada opcion), lo que permite reutilizar el modelo para tareas de etiquetado arbitrarias en zero-shot mediante preguntas personalizadas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo se distribuye con un `decision_config.json` que incluye los codigos de opcion, una temperatura de calibracion y parametros de decision, asi como un `spell_vocab.json.gz` para el corrector ortografico.

## Capacidades
- Etiquetado de secuencias a nivel de caracter y de palabra en una sola pasada, sin generacion de texto.
- Espaciado de palabras en coreano (word spacing) y reparacion de espaciado ruidoso (`fix()`), preservando espacios validos.
- Correccion ortografica y deteccion de errores (`spell()`), con modos de seguridad para minimizar cambios innecesarios.
- Enmascarado de informacion personal identificable (PII) en dialogos coreanos, con 7 tipos de entidad.
- Reconocimiento de entidades nombradas (NER) configurable mediante instrucciones y criterios (por ejemplo, personas, lugares y fechas).
- Mas de 15 tareas de PLN guiadas por instrucciones, incluyendo preguntas zero-shot personalizadas y mapas de calor de sentimiento.
- Soporte de etiquetado arbitrario mediante la definicion de instrucciones, unidad y criterios en el prompt.
- No soporta tool calling ni function calling de forma nativa; su naturaleza es de clasificacion, no de agente generativo.
- Capacidades multilingues limitadas al coreano.

## Casos de uso
- Normalizacion de texto coreano en pipelines de NLP: el modelo puede insertar espacios correctos en texto sin espaciado (por ejemplo, procedente de OCR o de mensajes de chat) con un Word F1 de 0.849, integrándose como paso previo a tokenizacion o analisis morfologico.
- Reparacion de espaciado en produccion editorial: la funcion `fix()` corrige espaciado ruidoso manteniendo los espacios validos (Word F1 0.917, precision de edicion 0.949), adecuada para preprocesar articulos o transcripciones antes de su publicacion.
- Correccion ortografica en asistentes de escritura: `spell()` corrige errores tipicos con un Edit F1 de 0.722 en tests sinteticos y 0.907 en erratas reales no vistas, por lo que puede integrarse en editores o correctores en linea para usuarios coreanos.
- Enmascarado de PII en atencion al cliente: el modelo detecta y enmascara 7 tipos de datos personales en dialogos (recall de caracteres 99.0%, fila completa 94.8%), util para cumplir requisitos de privacidad antes de almacenar o analizar conversaciones.
- Extraccion de entidades en documentos: mediante instrucciones personalizadas, puede etiquetar nombres de personas, lugares y fechas (Span F1 0.857 en KLUE-NER), lo que sirve para indexar o anonimizar documentos legales y administrativos.
- Procesamiento de bajo coste en CPU o GPU modesta: al requerir una sola pasada y 18 ms por frase en GPU, es viable para servicios de alto volumen que no pueden asumir el coste de un modelo generativo.
- Demos interactivas y prototipado: los ejemplos incluidos (`demo.py`, `demo_spell.py`, `demo_writer.py`) permiten levantar interfaces web locales para probar etiquetado, correccion y escritura asistida sin infraestructura adicional.

## Benchmarks y rendimiento

| Capacidad | Benchmark | Puntuacion v1.6 | Comparacion |
|---|---|---|---|
| Espaciado de palabras | Wikipedia (espacios eliminados) | Word F1 0.849 | KoSpacing v1: 0.824 |
| Reparacion de espaciado (`fix()`) | Wikipedia (espaciado ruidoso) | Word F1 0.917; precision de edicion 0.949 | KoSpacing v1: 0.820 |
| Ortografia (general) | Test sintetico (1.000 frases) | Edit F1 0.722; precision 0.843; texto limpio conservado 98.5% (modo seguro 99.2%) | no disponible |
| Ortografia (real y curada) | Curado (45) / erratas reales no vistas (380) | Edit F1 0.955 / 0.907 | Ediciones en dominio formal -37.0% frente a v1.5 |
| Enmascarado de PII | Dialogos KDPII (7 tipos) | Fila completa 94.8%; recall de caracteres 99.0% | KLUE-NER nombres Span F1 0.857 |
| Velocidad en GPU | Frase unica (NVIDIA GB10) | 18 ms (0 tokens generados) | 33x mas rapido que Qwen/Qwen3.5-0.8B generativo (586 ms, F1 0.326) |

## Requisitos de hardware
- VRAM estimada para inferencia: con 853 millones de parametros, en bfloat16 requiere aproximadamente 1,7 GB para los pesos, mas overhead de activaciones y la cabeza de lectura; en float32, unos 3,4 GB.
- GPU recomendadas: NVIDIA GB10 (usada en los benchmarks), asi como cualquier GPU con al menos 4 GB de VRAM; la model card menciona soporte de kernels rapidos mediante `flash-linear-attention` en GPU NVIDIA.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con dtype float32 (la model card indica `--device cpu` para las demos).
- Opciones de despliegue: el modelo se usa principalmente mediante las librerias `kotag.py` y `spell.py` incluidas en el repositorio, o mediante PyKoSpacing v2 (`pip install "pykospacing[v2]"`). Tambien puede cargarse con `transformers` puro (`AutoModel`, `AutoTokenizer`) y safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 18 ms por frase en NVIDIA GB10; no se proporcionan datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotag-0.8B | 853 M | no disponible | Etiquetado de secuencias coreano (espaciado, PII, ortografia) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | 853 M | no disponible | Generacion de texto multilingue | no disponible | Hugging Face |
| KoSpacing v1 | no disponible | no disponible | Espaciado de palabras coreano | no disponible | GitHub (haven-jeon/PyKoSpacing) |

La comparacion directa con KoSpacing v1 muestra mejoras en espaciado (F1 0.849 frente a 0.824) y en reparacion de espaciado (0.917 frente a 0.820). Frente a Qwen3.5-0.8B generativo, kotag-0.8B es 33 veces mas rapido y obtiene un F1 muy superior en la tarea de espaciado (0.849 frente a 0.326). No se dispone de datos de otros modelos especializados en etiquetado coreano para una comparacion mas amplia.

## Limitaciones y advertencias
- El modelo esta especializado exclusivamente en coreano; no es adecuado para otros idiomas.
- No es un modelo generativo: no puede producir texto libre ni mantener conversaciones; su salida son etiquetas y puntuaciones.
- No soporta tool calling ni function calling, lo que limita su uso en arquitecturas de agentes.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni riesgos de alucinacion; al ser un clasificador, el riesgo de alucinacion textual es bajo, pero puede producir etiquetas erroneas en dominios alejados de los datos de entrenamiento.
- La correccion ortografica en texto limpio conserva el 98.5% de los casos (99.2% en modo seguro), por lo que existe un pequeno porcentaje de ediciones no deseadas; se recomienda usar el modo seguro en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de las licencias de las dependencias (PyKoSpacing, flash-linear-attention) y del modelo base Qwen3.5-0.8B.
- El repositorio ocupa 12 GB, un tamano considerable para un modelo de 853 millones de parametros, probablemente por incluir multiples artefactos y versiones; conviene revisar el contenido antes de descargarlo.
- No se han publicado datos sobre la longitud de contexto soportada, lo que impide garantizar el rendimiento en textos muy largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gogamza/kotag-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio PyKoSpacing: https://github.com/haven-jeon/PyKoSpacing
- Documentacion de instrucciones del modelo (PROMPT.md): incluida en el repositorio del modelo
- Demos interactivas: `examples/demo.py`, `examples/demo_spell.py`, `examples/demo_writer.py` en el repositorio del modelo
