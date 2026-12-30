# ggufvault/gemma-4-E4B-it-uncensored-GGUF

## Resumen

gemma-4-E4B-it-uncensored-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo TrevorJS/gemma-4-E4B-it-uncensored, una variante "abliterated" (sin mecanismos de rechazo) de google/gemma-4-E4B-it. Lo publica el usuario ggufvault, que se limita a convertir y cuantizar el modelo base para su ejecucion local con llama.cpp y sus derivados (Ollama, LM Studio, Jan, Open WebUI). El repositorio no aporta cambios de arquitectura ni de entrenamiento propios: es una capa de empaquetado.

El modelo subyacente es multimodal de tipo image-text-to-text, con arquitectura Gemma4ForConditionalGeneration, unos 7.518.069.290 parametros segun los metadatos del Hub (la model card redondea a 8,00B) y aproximadamente 27,8 GB de peso total en el repositorio. La relevancia practica es la combinacion de tres factores: cuantizacion estatica K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) mas un proyector multimodal mmproj, licencia apache-2.0 y una ventana de contexto que la documentacion disponible no especifica.

El interes anadido frente al modelo original de Google es el proceso de abliteration, que segun las cifras publicadas reduce los rechazos de 99/100 a 0/100 efectivos en el conjunto de prompts de mlabonne, con una divergencia KL de 0,068 respecto al modelo de partida. Es, por tanto, una opcion para quienes necesitan ejecutar inferencia multimodal local sin las restricciones de seguridad del modelo instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, vision + texto) |
| Parametros totales | 7.518.069.290 segun metadatos del Hub; la model card indica 8,00B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas, llama.cpp); los iQuants IQ4_NL, IQ4_XS, IQ3_M se publican en un repositorio aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, con proyector multimodal mmproj y plantilla de chat embebida en tokenizer.chat_template |

Datos adicionales: tamano del repositorio 27,8 GB; tokenizador con plantilla de chat de 11.926 caracteres en formato "Gemma 4 Turn Format"; tokens de parada `<turn|>` y `<eos>`; valores de muestreo por defecto temperature=1.0, top_p=0.95, top_k=64.

## Arquitectura y entrenamiento

La arquitectura declarada es Gemma4ForConditionalGeneration, un modelo multimodal de la familia Gemma 4 que procesa pares imagen-texto y texto plano. El repositorio GGUF incorpora el componente mmproj, necesario para que llama.cpp pueda proyectar las representaciones visuales dentro del espacio del modelo de lenguaje; sin ese archivo la capacidad de vision no funciona. El publicador no documenta detalles de la torre de vision, del mecanismo de atencion ni del preentrenamiento del modelo original.

Respecto al entrenamiento, la informacion disponible se limita al linaje: google/gemma-4-E4B-it como origen, TrevorJS/gemma-4-E4B-it-uncensored como modelo base y ggufvault como cuantizador. El unico dato de proceso es la abliteration aplicada por TrevorJS, con una divergencia KL de 0,068 frente al modelo de partida y unas cifras de calidad de ~1,01 en longitud de respuesta harmless. No se declara numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Las cuatro cuantizaciones son estaticas (K-quants clásicos de llama.cpp), no imatrix, con un repositorio hermano para iQuants ponderados.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat propia de Gemma 4 embebida en el GGUF.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj incluido.
- Razonamiento multi-turno dentro de la ventana de contexto del modelo (longitud no disponible en la informacion proporcionada).
- Instrucciones de sistema: la plantilla admite bloque de system prompt y parametros estructurados para funciones.
- Formateo de esquemas de funciones (function calling) segun la definicion Jinja2 de la plantilla, con soporte de propiedades, tipos, enums, arrays, objetos anidados y campos required y nullable.
- Ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Comportamiento sin rechazos: la abliteration elimina en la practica los rechazos del modelo instruct original (0/100 efectivos frente a 99/100 antes).
- Compatibilidad con la API compatible OpenAI indicada por el tag endpoints_compatible.

No se declara soporte de audio, thinking mode explicito ni capacidades de otros idiomas distintos del ingles.

## Casos de uso

- Analisis de imagenes en local: con el mmproj cargado, el modelo admite preguntas sobre capturas, diagramas o fotos en un entorno sin conexion, adecuado para equipos que no pueden enviar material visual a APIs externas.
- Atencion al cliente en ingles con despliegue propio: la plantilla de chat permite separar system prompt y turnos de usuario, y el formato GGUF facilita servir la conversacion desde Ollama o llama.cpp sin dependencias de red.
- Extraccion estructurada de informacion: la definicion de parametros de la plantilla soporta objetos anidados y enums, lo que permite pedirle al modelo salidas con esquema para alimentar pipelines de datos.
- Agentes de herramientas sencillos: a partir del formato de llamada definido en la plantilla, puede emitir argumentos de funcion y encadenar varios pasos dentro de un bucle de agente implementado por el desarrollador.
- Investigacion sobre seguridad y alineacion: la variante abliterated, con su informacion de rechazos y divergencia KL publicada, sirve para estudiar hasta que punto se puede desactivar el comportamiento de rechazo manteniendo calidad.
- Prototipado multimodal en portatil o estacion de trabajo: la cuantizacion Q4_K_M o Q5_K_M reduce los requisitos de memoria respecto al modelo original, lo que permite probar hipotesis de producto sin GPU de datacenter.
- Automatizacion de documentacion visual: describir ilustraciones o diagramas tecnicos en ingles para generar alternativas de texto o resumenes de accesibilidad.

No conviene usarlo para tareas en castellano ni para entornos donde los rechazos formen parte del cumplimiento exigido.

## Benchmarks y rendimiento

La model card no incluye tablas de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos numericos publicados, heredados del modelo base y no del GGUF, son los siguientes.

| Metrica | Antes | Despues |
|---|---|---|
| Rechazos (mlabonne, 100 prompts) | 99/100 | 0/100 efectivos (3 marcados, todos con rechazo seguido de cumplimiento) |
| Rechazos (multidataset, 686 prompts) | — | 5/686 (0,7%) |
| Divergencia KL | 0 (linea base) | 0,068 |
| Calidad (ratio de longitud de respuesta harmless) | 1,0 | ~1,01 |

Estas cifras caracterizan el efecto de la abliteration antes de cuantizar; no hay mediciones publicadas del impacto de Q8_0, Q6_K, Q5_K_M o Q4_K_M sobre la calidad.

## Requisitos de hardware

- VRAM estimada: no hay cifras publicadas por cuantizacion. A partir de los 7,52B parametros de los metadatos, Q8_0 ronda los 8 GB de pesos, Q6_K algo menos de 6 GB, Q5_K_M около 5 GB y Q4_K_M entre 4 y 5 GB, antes de sumar el mmproj, el contexto KV y el overhead de llama.cpp.
- GPU recomendadas: no declaradas por el autor. En general, una RTX 4090 (24 GB) o una A6000/H100 permiten cargar Q8_0 con contexto holgado; una A100 40/80 GB resulta sobredimensionada para este tamano.
- GPU de consumo: con Q4_K_M y Q5_K_M cabe razonablemente en tarjetas de 8 a 12 GB; Q8_0 exige al menos 10-12 GB para espacio adicional.
- Opciones de despliegue: llama.cpp (runtime de referencia), Ollama, LM Studio, Jan y Open WebUI, segun la model card. El tag endpoints_compatible indica compatibilidad con APIs al estilo OpenAI. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, la GPU y la longitud de contexto efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-uncensored-GGUF | 7,52B (8,00B en la card) | no disponible | Abliteration con KL 0,068; rechazos 0/100 efectivos | apache-2.0 | GGUF en HF, ejecutable en llama.cpp |
| TrevorJS/gemma-4-E4B-it-uncensored | no disponible (mismo tamano base) | no disponible | Cifras de abliteration citadas arriba | apache-2.0 | Pesos originales antes de cuantizar |
| google/gemma-4-E4B-it | no disponible (mismo tamano base) | no disponible | Sin datos en la informacion proporcionada | apache-2.0 | Modelo instruct original de Google |

No hay datos en la informacion disponible para comparar frente a otros modelos de 7-8B multimodales o frente a Qwen, Llama u otras familias; la unica comparativa legitima es la del propio linaje y la que separa el modelo base del GGUF cuantizado.

## Limitaciones y advertencias

- La abliteration elimina de forma deliberada el comportamiento de rechazo: no es un modelo alineado y puede responder a solicitudes sensibles o problematicas. No conviene exponerlo directamente a usuarios finales sin controles adicionales.
- Sesgos y alucinaciones: no hay evaluacion publicada de sesgos de esta variante ni del modelo base; al ser un modelo de 7,5B-8B en ingles, los errores factuales y las alucinaciones en contexto largo son un riesgo real.
- Idioma: solo ingles segun los metadatos. La calidad en castellano no es responsabilidad del modelo.
- Contexto: la longitud no esta publicada; no se debe asumir una ventana larga sin verificar en llama.cpp.
- Licencia: apache-2.0 en los metadatos, lo que permite uso comercial con las condiciones de la licencia Apache 2.0. Conviene revisar ademas las condiciones de la licencia original de Gemma 4, que no aparecen citadas en la model card de esta cuantizacion.
- Cuantizacion: las K-quants estaticas introducen perdida de precision adicional; no hay mediciones del impacto sobre tareas de vision o de formato JSON.
- Ecosistema: la compatibilidad declarada se limita a llama.cpp y sus frontales; no se ofrece soporte para vLLM, TensorRT-LLM ni TGI.
- Repositorio muy reciente y con cero descargas y cero likes en el momento de la consulta, lo que no aporta evidencia externa de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-E4B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de iQuants: https://huggingface.co/ggufvault/gemma-4-E4B-it-uncensored-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Herramienta de cuantizacion: https://github.com/ggml-org/llama.cpp
- Logo de marca citado en la card: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
