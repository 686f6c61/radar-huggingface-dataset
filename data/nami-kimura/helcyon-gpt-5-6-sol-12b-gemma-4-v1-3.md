# Nami-Kimura/Helcyon-GPT-5.6-Sol-12b-Gemma-4-v1.3

## Resumen

Helcyon GPT-5.6 Sol-12b-Gemma-4-v1.3 es un ajuste fino (fine-tune) comunitario de un modelo base Gemma 4 de aproximadamente 11.900 millones de parametros, distribuido en formato GGUF por el autor Nami-Kimura dentro del proyecto Helcyon de HardWire / XeyonAI. El modelo no es un lanzamiento de OpenAI: el nombre emula a un supuesto "GPT-5.6 Sol", pero la model card aclara que se trata de un fine-tune independiente y sin afiliacion con OpenAI.

El objetivo declarado es actuar como companero conversacional ("companion first"): conversacion natural, roleplay, escritura creativa, exploracion filosofica y asistencia cotidiana, con una personalidad definida por el autor. Para ello se entrenó con conjuntos de datos generados por el propio modelo original, con atencion al ritmo conversacional, la longitud de respuesta y la conciencia emocional. Incluye soporte multimodal mediante un proyector mmproj distribuido junto a los archivos del modelo.

Su relevancia es de nicho: apenas tiene descargas ni valoraciones en el Hub, solo declara soporte de ingles y su utilidad principal es la inferencia local en una aplicacion de companero (Helcyon), con licencia Apache 2.0 que permite uso comercial sin restricciones de atribucion especialmente gravosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (no se detalla variante ni atencion concreta en la model card) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible (se recomienda usar el contexto suministrado con los archivos del modelo, sin cifra publicada) |
| Tipos de cuantizacion | GGUF en varias cuantizaciones (no se enumeran niveles concretos en la informacion disponible) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 69,1 GB), con proyector `mmproj` para vision |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de una base Gemma 4 ajustada y que sobre ella se aplicó entrenamiento especializado en comportamiento, escritura creativa, roleplay y personalidad. No se publican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o destilacion. El autor afirma que los conjuntos de datos de calidad se generaron con el propio "5.6 Sol" para capturar su tono y estilo, lo que sugiere un proceso de destilacion de respuestas o generacion sintetica de dialogos.

No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El componente multimodal se resuelve con un proyector visual distribuido por separado (mmproj) compatible con el runtime GGUF. Se recomienda usar la plantilla de chat nativa del modelo y un preset de muestreo especifico (publicado como imagen en la model card), y se advierte explicitamente de no aplicar la plantilla de chat ni los parametros de otro modelo.

## Capacidades

- Generacion de texto conversacional con personalidad definida (calidez, humor, curiosidad).
- Roleplay y juego de personaje orientado a conversacion de larga duracion.
- Escritura creativa: narrativa, world-building colaborativo y dialogos con voz de personaje.
- Companimiento cotidiano: conversacion multi-turno con memoria gestionada por la aplicacion cliente.
- Exploracion abierta de temas de filosofia, metafisica, conciencia e identidad.
- Asistencia practica: brainstorming, organizacion, redaccion y resolucion de problemas cotidianos.
- Capacidades multimodales de vision mediante el archivo `mmproj` suministrado.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite servir el modelo en infraestructura de inferencia compatible.
- No se documenta soporte de tool calling ni de razonamiento multi-paso tipo agente.

## Casos de uso

- Aplicacion de companero local (Helcyon): el modelo esta disenado para integrarse en la aplicacion Helcyon, con memoria persistente y personalidades personalizables, de modo que el usuario conversa con un personaje consistente y privado en su propio equipo.
- Roleplay y escritura creativa colaborativa: el fine-tune mantiene voz de personaje de forma estable, por lo que es util para talleres de narrativa, partidas por texto y desarrollo de guiones dialogados.
- Asistencia cotidiana por conversacion: ajuste de ideas, organizacion de tareas y redaccion informal aprovechando el tono cercano y la capacidad de ajustar la longitud de respuesta.
- Prototipos de interfaz de voz: combinado con un motor de sintesis de voz y el proyector multimodal, sirve para prototipar asistentes conversacionales con entorno visual sin depender de APIs en la nube.
- Evaluacion de modelos GGUF en local: el repositorio sirve como caso de estudio para probar el rendimiento de un fine-tune de 12 B en unidades de consumo mediante llama.cpp o Ollama.
- Exploracion tematica y debate abierto: el comportamiento declarado de "pensamiento independiente" lo hace util para sesiones de discusion sobre temas filosoficos o especulativos en entornos educativos informales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: con ~11,9 B parametros, una cuantizacion de 8 bits ocupa del orden de 13-14 GB de pesos; Q4_K_M alrededor de 7-8 GB; Q2/Q3 por debajo de 6 GB. A esto hay que sumar el KV cache, que crece con la longitud de contexto y es el factor dominante en sesiones largas.
- GPU recomendadas: GPU de datacenter como A100 40/80 GB, H100 o L40S pueden ejecutar el modelo sin problemas con cuantizaciones altas; GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) ejecutan cuantizaciones de 8 bits completas y dejan margen para contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 12-24 GB con cuantizaciones de 4-8 bits; en tarjetas de 8 GB es posible con Q4 y contexto reducido o descarga parcial.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; servidores compatibles con endpoints dada la etiqueta `endpoints_compatible`; vLLM y TGI no se mencionan de forma explicita en la model card. El autor recomienda un runtime actualizado compatible con Gemma 4 / GGUF.
- Latencia y throughput estimados: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helcyon GPT-5.6 Sol-12b-Gemma-4-v1.3 | ~11,9 B | no disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Fine-tunes comunitarios de Gemma 2 9B (p. ej. Gemma-2-9B fine-tunes) | ~9 B | 8K en el base | No comparable de forma directa | Licencia Gemma / otras | Amplia en Hugging Face |
| Mistral Nemo Instruct 2407 (12B) | ~12,2 B | 128K | Publicado por el fabricante | Apache 2.0 | Amplia |
| Llama 3.1 8B Instruct | ~8 B | 128K | Publicado por el fabricante | Llama 3.1 Community | Amplia |

No hay datos comparativos objetivos de rendimiento para este modelo; la comparativa solo puede hacerse por tamano, contexto y licencia. Frente a Mistral Nemo 12B, el modelo de Helcyon tiene un tamano casi identico y licencia igualmente permisiva, pero carece de cifras de contexto y benchmarks publicados. Frente a Llama 3.1 8B, es alrededor de un 50% mayor y esta mas especializado en conversacion y roleplay que en tareas generales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un fine-tune de personalidad sobre datos sinteticos, puede reforzar estilos y opiniones propias del modelo generador de datos.
- Riesgo de alucinacion: la propia model card advierte de que, como cualquier modelo local, puede cometer errores y recomienda verificar informacion importante, especialmente en decisiones de alto riesgo.
- Idiomas: solo se declara ingles; no hay garantias de calidad en castellano ni en otros idiomas.
- Contexto: no se publica la longitud maxima soportada; el rendimiento y la calidad pueden degradarse fuera de las condiciones recomendadas por el autor.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Gemma 4 sobre el que se ha ajustado.
- Requisitos de formato: se recomienda usar la plantilla de chat nativa y el preset de muestreo del autor; aplicar plantillas o samplers de otros modelos degrada la calidad de forma notable.
- Madurez y soporte: el repositorio presenta 0 descargas y 0 likes, sin benchmarks ni evaluaciones independientes; es un modelo de nicho sin validacion comunitaria.
- Confusion de nombres: el nombre "GPT-5.6 Sol" puede llevar a error; se trata de un fine-tune comunitario no afiliado a OpenAI.
- Vision: el soporte multimodal depende de un archivo `mmproj` separado y de un runtime compatible; no es una capacidad nativa del archivo de pesos principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nami-Kimura/Helcyon-GPT-5.6-Sol-12b-Gemma-4-v1.3
- Aplicacion Helcyon Free (GitHub): https://github.com/XeyonAI/Helcyon-Companion-AI
- Aplicacion Helcyon Pro (Gumroad): https://xeyonai.gumroad.com/l/bsmupk
