# meetara-lab/meetara-medgemma-1.5-4b-it-gguf

## Resumen

meetara-medgemma-1.5-4b-it-gguf es una distribucion cuantizada en formato GGUF del modelo google/medgemma-1.5-4b-it, un modelo vision-lenguaje de 4.000 millones de parametros orientado al ambito medico. Lo publica meetara-lab dentro del proyecto meeTARA (Mental & Emotional Empathetic Technology for Adaptive Response & Assistance), que anade una capa de guia de sistema orientada a asistencia empatica y empaqueta el modelo junto con el proyector de vision (`mmproj`) necesario para procesar imagenes medicas.

El modelo resuelve la necesidad de ejecutar un LLM medico multimodal en hardware modesto: al estar cuantizado a Q4_K_M, el archivo principal ocupa 2,32 GB y el proyector de vision 0,79 GB, lo que permite inferencia local con llama.cpp. Es relevante ahora porque los modelos medicos abiertos de tamano medio con capacidad de vision siguen siendo escasos y su cuantizacion GGUF facilita despliegues en entornos con recursos limitados, como consultas, dispositivos de borde o prototipos de soporte clinico.

El modelo esta etiquetado unicamente en ingles (`en`) y su pipeline es `image-text-to-text`. El repositorio acumula 737 descargas y 0 likes desde su creacion en septiembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); detalles internos no disponibles |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `n_ctx=4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes en el repo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other (la model card indica "Apache 2.0 / Health AI Terms") |
| Formato de pesos | GGUF (LLM + proyector de vision `mmproj` en GGUF) |

Ficheros del repositorio:

| Fichero | Descripcion | Tamano |
|---|---|---|
| `meetara-medgemma-1.5-4b-it-Q4_K_M.gguf` | LLM medico cuantizado a 4 bits | 2,32 GB |
| `meetara-vl-medgemma-1.5-4b-it.gguf` | Proyector de vision (`mmproj`) | 0,79 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/medgemma-1.5-4b-it` mas alla de su naturaleza vision-lenguaje (pipeline `image-text-to-text`) y su tamano de 3.880.263.168 parametros. Se trata de un modelo instruction-tuned, segun las etiquetas del repositorio, derivado de la familia MedGemma de Google DeepMind.

Esta distribucion concreta no aporta datos sobre tokens de entrenamiento, composicion del dataset, ni procesos de RLHF o DPO. La contribucion de meetara-lab es la conversion a GGUF con cuantizacion Q4_K_M, el empaquetado del proyector de vision para uso multimodal en llama.cpp y la inclusion de una guia de sistema meeTARA orientada a respuestas empaticas. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con enfoque medico: preguntas y respuestas sobre salud, educacion sanitaria y explicacion de sintomas.
- Comprension de imagenes medicas en modo multimodal: la model card cita radiografias, tomografias (CT) y lesiones cutaneas como ejemplos de entrada.
- Resumen de hallazgos en imagenes: el ejemplo de la model card pide "Describe the findings in this X-ray".
- Conversacion multi-turno (etiqueta `conversational`).
- Modo solo texto para consultas medicas sin imagen.
- Guia de sistema meeTARA integrada para respuestas de apoyo emocional y asistencia adaptativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Soporte educativo en salud: el modelo responde preguntas sobre sintomas y autocuidado en modo solo texto, como ilustra el ejemplo de la model card sobre pasos de autocuidado para una cefalea tensional leve. Es adecuado por su ajuste al dominio medico y su ejecucion local.
- Triaje preliminar con imagenes: cargando el LLM y el `mmproj` en llama.cpp, se pueden enviar radiografias o imagenes de lesiones cutaneas junto a un prompt para obtener un resumen descriptivo de hallazgos, util como apoyo a la decision clinica (no diagnostico).
- Asistencia en radiologia de baja complejidad: el modelo puede generar descripciones estructuradas de estudios de imagen para revision posterior por un radiologo colegiado, gracias a su capacidad image-text-to-text.
- Prototipos de aplicaciones de salud mental: la capa meeTARA de guia empatica permite construir asistentes conversacionales de apoyo emocional en entornos controlados, con la advertencia de que no sustituyen a profesionales.
- Despliegue en dispositivos de borde o consultas con hardware limitado: al ocupar 2,32 GB en Q4_K_M, el modelo cabe en GPUs de consumo y permite inferencia offline sin conexion a servicios en la nube.
- Integracion en pipelines de documentacion clinica: generacion de resumenes y explicaciones en ingles a partir de texto e imagenes asociadas a un caso, como paso previo a revision humana.
- Educacion y formacion de personal sanitario: simulaciones de preguntas y respuestas sobre casos con imagenes para practicar la interpretacion de hallazgos, siempre con supervision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB en modo solo texto con Q4_K_M (2,32 GB de pesos mas overhead de contexto); en modo multimodal, sumar el proyector de vision (0,79 GB), lo que situa el total en torno a 3,5-4,5 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para multimodal; A100, H100 o RTX 4090 ofrecen margen amplio y mayor throughput, aunque el modelo es pequeno para ellas.
- GPU de consumo: cabe en GPUs consumer de gama media como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB) o superiores; en GPUs de 4-6 GB puede requerir reducir el contexto (`n_ctx`).
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` para multimodal, `llama-cli` para solo texto) y `llama-cpp-python`; el repositorio incluye la etiqueta `endpoints_compatible`. No se documentan instrucciones para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-medgemma-1.5-4b-it-gguf | 3,88 B | no disponible | Texto + imagen | other (Apache 2.0 / Health AI Terms) | GGUF en Hugging Face |
| google/medgemma-1.5-4b-it (base) | ~4 B | no disponible | Texto + imagen | other (terminos de salud de Google) | Pesos originales en Hugging Face |
| meetara-gemma4-e2b-it-gguf (mismo autor) | no disponible | no disponible | Texto | other | GGUF en Hugging Face |
| meetara-gemma4-e4b-it-gguf (mismo autor) | no disponible | no disponible | Texto | other | GGUF en Hugging Face |

La comparativa se limita a los modelos enlazados en la propia model card; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con alternativas medicas de otros autores.

## Limitaciones y advertencias

- No es una herramienta diagnostica: la model card indica explicitamente que no sustituye a un profesional sanitario ni a un radiologo certificado; su uso es educativo y de apoyo a la decision clinica.
- Riesgo de alucinacion: al ser un modelo de 4 B en dominio medico, puede generar afirmaciones incorrectas o inventadas sobre hallazgos o tratamientos; toda salida requiere revision humana.
- Idioma: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia: etiquetada como `other`, con referencia a "Apache 2.0 / Health AI Terms"; las condiciones exactas para uso comercial dependen de los terminos del modelo base de Google y deben verificarse antes de produccion.
- Contexto: la longitud de contexto no esta documentada; el ejemplo oficial usa `n_ctx=4096`, por lo que no debe asumirse una ventana mayor.
- Uso en emergencias: la model card advierte de contactar con los servicios de emergencia locales ante situaciones urgentes.
- Repositorio con 0 likes y 737 descargas: la adopcion y validacion comunitaria son limitadas; conviene evaluar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-1.5-4b-it-gguf
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Familia Gemma en Hugging Face: https://huggingface.co/models?search=gemma
- meeTARA Gemma 4 E2B: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- meeTARA Gemma 4 E4B: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Aplicacion meeTARA (GitHub): https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
