# mradermacher/Lythri-Gala-7B-Uncensored-i1-GGUF

## Resumen

Lythri-Gala-7B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada con la herramienta imatrix de mradermacher, del modelo base zaakirio/Lythri-Gala-7B-Uncensored. El modelo original es un derivado de 7.463.013.674 parametros (aproximadamente 7,5 mil millones) orientado a escritura creativa y conversacion, etiquetado como "abliterated", "decensored" y "uncensored", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para eliminar los filtros de contenido del modelo de partida. La model card menciona la etiqueta "gemma4", lo que sugiere que la arquitectura subyacente deriva de la familia Gemma.

La relevancia de esta ficha radica en que el repositorio ofrece un conjunto amplio de cuantizaciones GGUF (desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB) pensadas para ejecucion local en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF. El repositorio ocupa 111,0 GB en total y acumula 6040 descargas. La licencia declarada es Apache 2.0, con un enlace a la licencia del modelo base Lythri-Gala-7B.

La informacion disponible sobre el modelo base es escasa: no se detallan datos de entrenamiento, longitud de contexto, composicion del dataset ni resultados de benchmarks. Esta ficha refleja unicamente los datos verificables en los metadatos y la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta "gemma4" en la model card, sin detalle de capas ni atencion) |
| Parametros totales | 7.463.013.674 (aproximadamente 7,5 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. La model card incluye la etiqueta "gemma4" y el repositorio declara la libreria transformers, lo que apunta a una arquitectura de transformer decoder-only de la familia Gemma, pero no se especifican numero de capas, dimensiones de atencion, tipo de atencion (global o local) ni funcion de activacion. Tampoco se indica si el modelo emplea atencion lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, la model card no aporta numero de tokens, composicion del dataset ni si hubo fases de RLHF, DPO o similar. Las etiquetas "heretic", "abliterated", "decensored" y "uncensored" indican que el modelo base ha sido modificado mediante tecnicas de ablacion de direcciones de rechazo (abliteration), un procedimiento que identifica y elimina las direcciones del espacio de activaciones asociadas a la negativa a responder, con el objetivo de reducir los filtros de contenido sin reentrenar desde cero. La cuantizacion i1 de mradermacher se ha generado con un fichero imatrix (matriz de importancia) para mejorar la calidad de las cuantizaciones de baja precision, especialmente las de la familia IQ.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa y conversacion, segun las etiquetas "creative-writing" y "conversational".
- Modelo "uncensored"/"decensored": el filtrado de contenido se ha reducido mediante ablacion, por lo que responde a solicitudes que el modelo original rechazaria.
- La model card indica que se trata de un "vision model" y que los ficheros mmproj, si existen, estan en el repositorio estatico (mradermacher/Lythri-Gala-7B-Uncensored-GGUF). No se detalla el soporte multimodal concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Escritura creativa y narrativa: el modelo esta etiquetado como "creative-writing" y "companion", y su naturaleza decensored permite generar ficcion sin las restricciones tipicas de los modelos alineados. Se usaria con cuantizaciones Q4_K_M o Q5_K_M (5,4-5,8 GB) en equipos de consumo para generar relatos, dialogos y guiones.
- Personajes conversacionales y compania: las etiquetas "companion" y "conversational" indican un uso previsto de chat de rol o acompanamiento. La cuantizacion IQ3_M (4,8 GB) permite ejecutarlo en GPUs de 6-8 GB de VRAM con contexto moderado.
- Prototipado de chatbots sin filtros en entornos controlados: para investigacion sobre comportamiento de modelos sin alineacion, se puede desplegar con llama.cpp u Ollama y comparar respuestas frente a la version alineada.
- Evaluacion de tecnicas de abliteration: investigadores que estudian el efecto de la ablacion de direcciones de rechazo pueden usar estas cuantizaciones para medir degradacion de calidad entre niveles de cuantizacion (de IQ1_S a Q6_K) y comparar con el modelo base.
- Generacion local en portatiles con GPU integrada: las cuantizaciones IQ2_M (3,9 GB) o IQ3_XS (4,6 GB) permiten ejecutar el modelo en equipos con 6-8 GB de RAM/VRAM compartida, a costa de calidad.
- Fine-tuning o destilacion sobre respuestas sin filtro: el modelo puede servir como generador de datos sinteticos para tareas creativas donde se necesita diversidad y ausencia de negativas, usando la cuantizacion Q6_K (6,3 GB) para maximizar fidelidad al modelo original.
- Despliegue en servidores con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere compatibilidad con APIs tipo OpenAI a traves de motores como llama.cpp server o vLLM (este ultimo con soporte GGUF limitado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 3,4 GB con i1-IQ1_S; 3,9 GB con i1-IQ2_M; 4,8 GB con i1-IQ3_M; 5,4 GB con i1-Q4_K_M; 5,8 GB con i1-Q5_K_M; 6,3 GB con i1-Q6_K. Anadir entre 0,5 y 2 GB adicionales para la cache KV segun la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Para cuantizaciones Q4_K_M o superiores se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas usando cuantizaciones IQ2/IQ3; con 8 GB o mas se pueden usar Q4_K_M y Q5_K_M con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp, text-generation-webui y cualquier motor compatible con GGUF. El repositorio incluye ficheros multi-parte que deben concatenarse segun las instrucciones de TheBloke referenciadas en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Gala-7B-Uncensored-i1-GGUF (este) | 7,46 B | No disponible | Apache 2.0 | GGUF (i1, imatrix) | Decensored, solo ingles, etiqueta gemma4 |
| Lythri-Gala-7B-Uncensored (base, zaakirio) | 7,46 B | No disponible | Apache 2.0 | Safetensors/transformers | Modelo original sin cuantizar |
| Lythri-Gala-7B-Uncensored-GGUF (estatico, mradermacher) | 7,46 B | No disponible | Apache 2.0 | GGUF (estatico) | Mismas cuantizaciones sin imatrix; incluye mmproj para vision |
| Alternativas decensored de ~7B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se han proporcionado datos de benchmarks ni de modelos comparables alternativos en la informacion disponible, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Al ser un modelo "abliterated"/"uncensored", puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- La ablacion de direcciones de rechazo suele degradar capacidades de razonamiento, seguir instrucciones y seguridad; no hay benchmarks que cuantifiquen esta perdida.
- Solo soporta ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en un modelo de 7B sin datos de entrenamiento documentados, el riesgo es alto.
- La licencia Apache 2.0 se declara en el repositorio, pero el enlace apunta a la licencia del modelo Lythri-Gala-7B; conviene verificar la compatibilidad de la licencia del modelo base antes de uso comercial.
- La model card indica que es un modelo de vision, pero los ficheros mmproj no estan en este repositorio sino en el estatico; sin ellos, las capacidades visuales no estan disponibles en estas cuantizaciones.
- Las cuantizaciones IQ1 e IQ2 estan marcadas por el propio autor como "for the desperate" o "mostly desperate", con calidad muy baja; no se recomiendan para produccion.
- El repositorio ocupa 111 GB; la descarga de todas las variantes no es practica, conviene seleccionar una o dos cuantizaciones.
- No hay informacion sobre longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lythri-Gala-7B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/zaakirio/Lythri-Gala-7B-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Lythri-Gala-7B-Uncensored-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Lythri-Gala-7B-Uncensored-i1-GGUF
- Licencia del modelo Lythri-Gala-7B: https://huggingface.co/Lythri/Lythri-Gala-7B/blob/main/LICENSE
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
