# mradermacher/Noctorne-12B-i1-GGUF

## Resumen

Noctorne-12B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Noctorne-12B, publicada por el usuario mradermacher. El modelo original lo desarrolla priyansupanda y esta orientado a roleplay, narracion, escritura creativa y conversacion sin censura. Esta version no es un modelo nuevo, sino una redistribucion optimizada para inferencia local mediante llama.cpp y herramientas compatibles.

El modelo base cuenta con 11.907.350.576 parametros (aproximadamente 12B) y esta etiquetado con la arquitectura gemma4, lo que sugiere que deriva de la familia Gemma. La licencia declarada es Apache 2.0. El repositorio incluye cuantizaciones con imatrix (metodo i1), que suelen ofrecer mejor calidad por bit que las cuantizaciones estaticas equivalentes.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 12B en hardware de consumo con perdidas controladas de calidad, ofreciendo desde variantes de 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K). La model card menciona que es un modelo de vision, aunque los ficheros mmproj, si existen, se alojan en el repositorio estatico hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (segun tags del autor) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix opcional para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original en la informacion proporcionada. Los tags indican "gemma4", lo que apunta a una variante de la familia Gemma de Google, pero no se confirma el numero de capas, dimensiones ocultas, tipo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si es verificable es el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas mediante imatrix (marcadas con el prefijo i1), que emplean una matriz de importancia calculada sobre un corpus para asignar mas bits a los tensores mas sensibles. La model card indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar. El fichero imatrix.gguf (0,1 GB) se incluye para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto creativo: roleplay, narracion y escritura creativa, segun los tags del autor.
- Conversacion multi-turno: etiquetado como conversational, orientado a dialogos sostenidos.
- Modo sin censura: el tag uncensored indica que el modelo no aplica filtros de contenido en la generacion.
- Capacidad de vision: la model card indica que es un modelo de vision, aunque los ficheros mmproj se alojan en el repositorio estatico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (en).
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional local: el modelo esta entrenado y etiquetado especificamente para roleplay, por lo que puede mantener personajes coherentes en sesiones largas. Las cuantizaciones Q4_K_M (7,5 GB) permiten ejecutarlo en GPUs de consumo con 8-12 GB de VRAM.
- Escritura creativa asistida: para generar borradores de relatos, dialogos o ficcion, el tag creative-writing y la ausencia de censura permiten explorar generos y tonos que otros modelos rechazan.
- Narracion interactiva y juegos de texto: la combinacion de storytelling y conversational encaja en motores de ficcion interactiva que requieren respuestas coherentes turno a turno.
- Prototipado de chatbots sin filtros: util para investigacion sobre comportamiento de modelos sin alineacion restrictiva, evaluando sesgos y riesgos en entornos controlados.
- Despliegue en hardware limitado: las variantes IQ2/IQ3 (3,7-5,8 GB) permiten ejecutar un modelo de 12B en equipos con 6-8 GB de VRAM o en CPU con llama.cpp, a costa de calidad.
- Fine-tuning o experimentacion con cuantizaciones propias: el fichero imatrix incluido permite generar cuantizaciones personalizadas con llama.cpp para ajustar el equilibrio tamano/calidad.
- Generacion de contenido multimodal (si se usa el mmproj del repo estatico): la model card indica que es un modelo de vision, por lo que podria procesar imagenes junto a texto, aunque no se detallan las capacidades concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto):
  - i1-IQ1_S (3,1 GB): ~4 GB de VRAM.
  - i1-IQ2_M (4,5 GB): ~5,5 GB de VRAM.
  - i1-IQ3_M (5,8 GB): ~7 GB de VRAM.
  - i1-Q4_K_M (7,5 GB): ~9 GB de VRAM.
  - i1-Q5_K_M (8,6 GB): ~10 GB de VRAM.
  - i1-Q6_K (9,9 GB): ~11,5 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones Q4-Q6; A100 o H100 no son necesarias para un modelo de este tamano, pero permitirian ejecutar Q6_K con contexto largo y alto throughput.
- Cabe en GPU de consumo: si. Las variantes IQ2 e IQ3 caben en GPUs de 6-8 GB; Q4_K_M en 8-12 GB; Q6_K en 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Noctorne-12B-i1-GGUF | ~12B | no disponible | Apache 2.0 | GGUF (i1) | Roleplay, creativo, sin censura, vision segun model card |
| Noctorne-12B (original) | ~12B | no disponible | Apache 2.0 | safetensors | Pesos completos, requiere GPU de mayor VRAM |
| Noctorne-12B-GGUF (estatico) | ~12B | no disponible | Apache 2.0 | GGUF estatico | Mismo modelo, cuantizaciones sin imatrix; aloja mmproj |
| Alternativas de rol sin censura de ~12B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin censura: el tag uncensored implica que puede generar contenido sensible, ofensivo o inapropiado. No es apto para produccion orientada al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; en tareas de conocimiento general puede inventar datos.
- Idioma: solo se declara ingles. El rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Vision: aunque la model card indica que es un modelo de vision, los ficheros mmproj no estan en este repositorio; deben descargarse del repositorio estatico, y no se detallan las capacidades reales.
- Cuantizaciones de muy baja calidad: las variantes IQ1 e IQ2 (3,1-4,5 GB) degradan notablemente la coherencia; el autor las describe como "for the desperate" o "mostly desperate".
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener restricciones adicionales no reflejadas en esta ficha; conviene verificar el repositorio original.
- Fecha de creacion inusual (2026-12-10): conviene verificar la procedencia y vigencia del repositorio antes de integrarlo en pipelines de produccion.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Noctorne-12B-i1-GGUF
- Modelo base: https://huggingface.co/priyansupanda/Noctorne-12B
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Noctorne-12B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Noctorne-12B-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
