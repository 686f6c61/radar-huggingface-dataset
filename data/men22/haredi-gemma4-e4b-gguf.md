# MEN22/haredi-gemma4-e4b-gguf

## Resumen

`MEN22/haredi-gemma4-e4b-gguf` es un ajuste fino del modelo base `google/gemma-4-E4B-it` orientado a la comunidad judía ultraortodoxa (haredí). El autor, MEN22, lo ha entrenado para responder en hebreo estándar con un registro adecuado a ese público, aplicar un filtro de contenidos estricto (con rechazo explícito de temas prohibidos y una frase fija de reproche ante intentos de jailbreak) y operar como agente de código mediante tool calling en el formato de Gemma 4.

Se distribuye únicamente en formato GGUF con cuantización Q4_K_M, en un archivo de 5,3 GB, pensado para ejecutarse en LM Studio o llama.cpp sobre un equipo convencional con 16 GB de RAM y sin GPU dedicada. El modelo tiene 7.518.069.290 parámetros según los metadatos del Hub y está etiquetado como `base_model:google/gemma-4-E4B-it`.

Su relevancia es de nicho: no compite en benchmarks generales, sino que cubre un caso de uso muy concreto (asistente conversacional y agente de código en hebreo con moderación de contenido alineada con normas haredíes). La versión publicada es la inicial, con el autor indicando que prioriza calidad del hebreo frente a tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (derivado de google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | Hebreo (he) |
| Licencia | Gemma (terminos de uso de Gemma de Google) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 5,3 GB |
| Modelo base | google/gemma-4-E4B-it |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible; el modelo hereda la de `google/gemma-4-E4B-it`, cuyo diseño (transformer, atencion, etc.) no se especifica en la model card. Lo que si se documenta es el proceso de ajuste: se aplico un LoRA con rango 32 sobre datos en hebreo, incluyendo conocimiento extraido de la enciclopedia haredí "HaMichlol" y ejemplos de bloqueo de contenido y de uso como agente. Posteriormente se realizo una fase de DPO (Direct Preference Optimization) sobre pares de preferencia generados a partir de errores del propio modelo.

El ajuste tambien cubre el sistema de agente `KtavAgent`, con tool calling en el formato nativo de Gemma 4 y una restriccion operativa: una unica llamada a herramienta por mensaje. La decodificacion especulativa (MTP) no esta soportada en esta version, segun indica el autor.

## Capacidades

- Generacion de texto y conversacion multi-turno en hebreo.
- Redaccion, explicacion y resumen en hebreo estandar.
- Filtro de contenidos: rechazo de temas considerados prohibidos, con una frase fija de reproche ante intentos de jailbreak (aunque el autor advierte que no siempre se aplica de forma exacta y a veces se limita a un rechazo generico).
- Tool calling / function calling en el formato de Gemma 4, con una sola llamada por mensaje.
- Uso como agente de codigo mediante el sistema KtavAgent.
- Capacidad conversacional (tag `conversational`) y compatibilidad con endpoints.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en hebreo para consultas cotidianas: el modelo responde en hebreo estandar con registro adaptado al publico haredi, lo que lo hace adecuado para atencion en comunidades donde el hebreo coloquial o el registro laico no encajan.
- Moderacion de contenido en aplicaciones comunitarias: el filtro estricto integrado permite desplegar un chatbot que rechace temas no permitidos sin necesidad de una capa externa de moderacion, aunque conviene combinarlo con reglas propias por el riesgo de sobrebloqueo.
- Agente de codigo local en Windows: el autor publica un instalador (`MEN22/ktavagent-windows`) que conecta el modelo con un agente de codigo local; encaja en entornos sin GPU donde se requiere asistencia de programacion con tool calling.
- Generacion y resumen de textos en hebreo: redaccion de correos, resumenes de documentos y explicaciones, aprovechando el ajuste sobre datos de la enciclopedia haredi.
- Despliegue en equipos de bajos recursos: al caber en 16 GB de RAM sin GPU dedicada, sirve para prototipos, aulas o entornos de escritorio donde no hay infraestructura de inferencia.
- Integracion en LM Studio para pruebas rapidas: la model card detalla el flujo de importacion del archivo GGUF y el uso de la plantilla de chat de Gemma 4, lo que facilita evaluaciones por parte de usuarios no tecnicos.
- Base para ajustes posteriores en hebreo: al ser un LoRA + DPO sobre Gemma 4 E4B, puede servir como punto de partida para otros dominios en hebreo con requisitos de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que funciona en un equipo con 16 GB de memoria sin tarjeta grafica, con el archivo Q4_K_M de 5,3 GB.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos ~6-8 GB de VRAM para cargar el GGUF Q4_K_M completo con overhead; no se documentan pruebas concretas en RTX 4090, A100 o H100.
- Opciones de despliegue: LM Studio y llama.cpp (mencionados explicitamente); al ser GGUF, es compatible con el ecosistema llama.cpp (Ollama, entre otros) aunque no se documenta.
- Latencia y throughput: no disponibles.
- Nota: la decodificacion especulativa (MTP) no esta soportada, por lo que no se puede acelerar por esa via.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MEN22/haredi-gemma4-e4b-gguf | 7.518.069.290 | No disponible | Hebreo | Gemma | GGUF (Q4_K_M) | Ajuste haredi con filtro de contenido y agente |
| google/gemma-4-E4B-it | No disponible en la informacion | No disponible | Multilingue (segun modelo base) | Gemma | Safetensors (modelo base) | Modelo base sin ajuste ni filtro |
| Otros ajustes en hebreo | No disponible | No disponible | Hebreo | Variable | Variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Alucinacion: el autor advierte explicitamente de que el modelo puede inventar referencias bibliograficas, nombres y datos halajicos; no debe usarse como fuente y requiere verificacion contra el original.
- La frase fija de reproche ante jailbreak no siempre se aplica con precision; en algunos casos el modelo solo emite un rechazo generico.
- Sobrerrechazo: pueden producirse negativas ante peticiones legitimas, ya que el filtro esta disenado deliberadamente hacia el lado restrictivo ("mejor un rechazo de mas que una respuesta prohibida").
- Cobertura idiomatica limitada: solo hebreo; no se documenta soporte de otros idiomas.
- Tool calling restringido a una llamada por mensaje, lo que limita flujos de agente que requieran encadenar varias herramientas en un mismo turno.
- Sin decodificacion especulativa (MTP), lo que reduce el rendimiento en comparacion con implementaciones que si la soportan.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que incluyen obligaciones de atribucion y restricciones de uso; conviene revisarlos antes de desplegar en produccion.
- Version inicial: el autor la describe como la primera version, por lo que cabe esperar cambios en futuras iteraciones.
- No se documentan evaluaciones de seguridad independientes ni benchmarks publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MEN22/haredi-gemma4-e4b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Agente de codigo para Windows: https://huggingface.co/MEN22/ktavagent-windows
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
