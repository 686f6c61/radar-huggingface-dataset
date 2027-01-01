# Me-Daniel/Agnes-3.1-Flash-GGUF

## Resumen

Agnes-3.1-Flash-GGUF es la cuantización GGUF de Agnes-3.1-Flash, un modelo multimodal (texto e imagen) de tipo Mixture-of-Experts desarrollado por Agnes AI y adaptado para llama.cpp por el usuario Me-Daniel. El modelo base esta orientado a programacion, tareas de oficina y uso de herramientas, con un modo de razonamiento que puede desactivarse para respuestas rapidas. Su ventana de contexto alcanza 128K tokens y soporta conversaciones multi-turno con llamada a funciones.

La relevancia de esta publicacion radica en que comprime un modelo de 63.175.741.952 parametros (aproximadamente 63,2 mil millones) hasta un archivo de pesos de unos 13 GB, manteniendo una divergencia KL un 16% menor que la de la cuantizacion IQ2_S de Numaro al mismo tamano. Esta disenado para ejecutarse en GPU de 16 GB y en Mac de 24 GB, sin necesidad de parches en llama.cpp, lo que lo hace accesible para despliegue local en equipos de consumo.

El modelo incluye una capa draft para decodificacion especulativa y una tabla de consulta (lookup table) de 11,5 GB que permanece en el SSD. La licencia es Apache 2.0 y los idiomas soportados declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas recurrentes; 4 capas se ejecutan tres veces en bucle |
| Parametros totales | 63.175.741.952 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (32K recomendado en GPU de 16 GB) |
| Tipos de cuantizacion | GGUF: IQ1_S (expertos gate/up de capas en bucle), 2,3-2,6 bits (expertos de las ultimas 20 capas), 4 bits o mas en el resto (mayoritariamente 6-8 bits), tabla de consulta IQ4_NL (4,5 bits) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos partes, descarga de 25,4 GB incluyendo tabla de consulta de 11,5 GB) |

## Arquitectura y entrenamiento

Agnes-3.1-Flash es un transformer de tipo Mixture-of-Experts segun las etiquetas del repositorio y la descripcion de la model card. Una particularidad estructural es que cuatro de sus capas se ejecutan tres veces en bucle. La cuantizacion explota esta repeticion redondeando las tres copias de forma que sus errores se cancelen parcialmente, lo que acerca el archivo un 7% al original al mismo tamano. Como consecuencia, las capas en bucle necesitan menos bits: sus expertos `gate` y `up` estan a 1,56 bits (IQ1_S), y el espacio liberado se asigno a los expertos de las ultimas 20 capas (2,3 a 2,6 bits).

Los datos de importancia para la cuantizacion (imatrix) se generaron con respuestas del propio modelo usando su plantilla de chat, texto plano y codigo en siete lenguajes de programacion. Se aplico un ajuste del 5% a la baja en la fuerza de los expertos de las ultimas capas, que con redondeo estandar quedaban demasiado intensos, lo que mejoro especialmente en codigo. La plantilla de chat es la de Agnes AI sin cambios y en 10 de 10 chats de prueba llama.cpp produjo el mismo texto que el codificador propio de Agnes AI. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y codigo.
- Comprension de imagenes junto con texto (pipeline image-text-to-text); la model card reporta 10 de 10 preguntas sobre imagenes respondidas correctamente.
- Razonamiento configurable: pensamiento activado por defecto, con niveles de esfuerzo `low`, `medium` y `xhigh`, y posibilidad de desactivarlo (`enable_thinking: false`) para respuestas rapidas.
- Uso de herramientas: llamada a funciones (tool calling) con una puntuacion del 84,0% en BFCL (400 pruebas).
- Tareas matematicas: 97,5% en GSM8K (200 pruebas).
- Seguimiento de instrucciones: 69,9% en IFEval (541 pruebas).
- Capacidad multilingue limitada a ingles y chino.
- Decodificacion especulativa mediante una capa draft incluida en el archivo (`--spec-type draft-mtp`); el autor verifico que funciona, pero no midio la ganancia de velocidad.
- Compatibilidad con endpoints.

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto y desactivar el modo de razonamiento para respuestas rapidas en interacciones sencillas.
- Asistente de programacion local: con 69,9% en IFEval y una divergencia KL de 0,114 en codigo respecto al original, es adecuado para autocompletado, refactorizacion y explicacion de codigo en equipos sin GPU de gran capacidad.
- Automatizacion de oficina con documentos: su composicion de cuantizacion prioriza calidad en documentos (KL de 0,291) y soporta ventanas de 32K en GPU de 16 GB para resumir y analizar documentacion extensa.
- Pipelines de agentes con tool calling: el 84,0% en BFCL permite integrarlo en flujos que invocan APIs externas; la model card advierte de que solo se probaron llamadas simples, no ejecuciones de agente largas.
- Analisis de imagenes en local: el modelo responde preguntas sobre imagenes (test de 10 de 10), util para extraccion de informacion de capturas o documentos escaneados en despliegues con 24 GB de GPU (17,4 GiB de memoria grafica a 128K con imagenes).
- Despliegue en portatiles Mac de 24 GB: llama.cpp asigna unos 16 GiB al GPU por defecto, suficiente para 32K de contexto en modo texto segun las estimaciones del autor.
- Prototipado de investigacion en entornos de consumo: el archivo de 13 GB de tensor data permite evaluar un MoE de 63 mil millones de parametros en una GPU de 16 GB, facilitando pruebas de tecnicas de cuantizacion y razonamiento.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan este archivo GGUF con el original en 8 bits y con Numaro IQ2_S:

| Test | Este archivo | Original (8 bits) | Numaro IQ2_S |
|---|---:|---:|---:|
| Llamada a herramientas (BFCL, 400) | 84,0% | 83,5% | 85,3% |
| Matematicas (GSM8K, 200) | 97,5% | 98,5% | 96,5% |
| Seguimiento de instrucciones (IFEval, 541) | 69,9% | 71,7% | no disponible |
| Respuestas en bucle (de 541) | 49 | 30 | no disponible |
| Preguntas sobre imagenes | 10 de 10 | no disponible | no disponible |
| Velocidad de escritura (1 chat, RTX PRO 6000) | 160 tokens/s | no disponible | 155 tokens/s |

Divergencia KL respecto al original (BF16), menor es mejor:

| Texto | Este archivo | Numaro IQ2_S | Diferencia |
|---|---:|---:|---:|
| Respuestas de chat | 0,098 | 0,132 | 26% menor |
| Documentos | 0,291 | 0,324 | 10% menor |
| Codigo | 0,114 | 0,128 | 11% menor |
| Promedio | no disponible | no disponible | 16% menor |

Las pruebas se ejecutaron con razonamiento activado y un maximo de 8.192 tokens por respuesta; las respuestas cortadas en ese limite cuentan como incorrectas. El autor senala que las diferencias en las tres puntuaciones de tarea entran dentro del margen de casualidad y que el archivo entra en bucle mas a menudo que el original.

## Requisitos de hardware

- Memoria grafica medida en una RTX PRO 6000 de 96 GB: 13,7 GiB para texto a 32K con el build del autor, 13,9 GiB con la descarga oficial de llama.cpp, 14,5 GiB con imagenes a 32K, 15,5 GiB a 64K y 17,4 GiB a 128K con imagenes.
- La capa draft anade 0,6 GiB.
- GPU de 16 GB: contexto de 32K en modo texto (`--no-mmproj`); con imagenes el margen es ajustado si la tarjeta tambien mueve la pantalla.
- GPU de 24 GB: contexto de 128K.
- Mac de 24 GB: contexto de 32K en modo texto.
- El autor no probo las filas anteriores en esas maquinas; se derivan de las mediciones en la RTX PRO 6000.
- El rendimiento estimado es de 160 tokens/s en un chat sobre RTX PRO 6000.
- Opciones de despliegue: llama.cpp version b13186 o superior, mediante `llama-server` con `-hf`; otras aplicaciones construidas sobre llama.cpp tambien requieren versiones recientes. No se mencionan vLLM, Ollama ni TGI.
- La tabla de consulta ocupa 11,5 GB en el SSD y llama.cpp la lee bajo demanda, por lo que debe mantenerse activado el mapeo en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-GGUF (13G) | 63,2 mil millones (MoE) | 128K | BFCL 84,0%; GSM8K 97,5%; IFEval 69,9%; KL 0,098 en chat | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Agnes-3.1-Flash (8 bits) | 63,2 mil millones (MoE) | 128K | BFCL 83,5%; GSM8K 98,5%; IFEval 71,7%; referencia de KL | no disponible | Modelo base Agnes-AI |
| Numaro IQ2_S | mismo tamano que este archivo | no disponible | BFCL 85,3%; GSM8K 96,5%; KL 0,132 en chat | no disponible | repositorio de cuantizacion |

La comparativa se limita a las variantes del mismo modelo base y a la cuantizacion alternativa de Numaro, ya que la informacion proporcionada no incluye otros modelos de la categoria.

## Limitaciones y advertencias

- El archivo entra en bucles de repeticion con razonamiento largo: 49 de 541 respuestas frente a 30 del original en IFEval.
- Solo se probaron llamadas a herramientas simples, no ejecuciones de agente de varios pasos.
- La calidad en seguimiento de instrucciones (69,9%) es inferior a la del original en 8 bits (71,7%).
- Las pruebas se ejecutaron con un limite de 8.192 tokens por respuesta; en IFEval se cortaron 116 de 541 respuestas con este archivo y 112 con el original.
- El soporte multilingue declarado es solo ingles y chino; no hay datos de castellano.
- Las estimaciones de memoria para GPU de 16 GB, GPU de 24 GB y Mac de 24 GB no se probaron directamente, solo se derivaron de mediciones en una RTX PRO 6000.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, datos de entrenamiento ni metodo de alineacion.
- La licencia Apache 2.0 permite uso comercial, pero no se aportan mas condiciones en la informacion disponible.
- La tabla de consulta de 11,5 GB en SSD exige mantener el mapeo en memoria activado para no degradar la carga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Agnes-3.1-Flash-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
