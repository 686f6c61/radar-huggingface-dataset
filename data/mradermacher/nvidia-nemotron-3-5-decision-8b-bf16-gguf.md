# mradermacher/NVIDIA-Nemotron-3.5-Decision-8B-BF16-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-BF16-GGUF es la version cuantizada en formato GGUF del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicado por el usuario mradermacher a partir del modelo base de NVIDIA. Se trata de un modelo de 8.489.553.920 parametros (aproximadamente 8,5 mil millones) orientado a tareas de decision, clasificacion y generacion de salida estructurada, segun las etiquetas de la model card del cuantizador.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16), lo que permite desplegarlo en hardware de consumo con llama.cpp u otros runtimes compatibles con GGUF, algo que el formato BF16 original no facilita. El modelo declara soporte para ingles y multilingue, y su licencia es OpenMDW 1.1.

Al tratarse de una ficha elaborada a partir de la informacion disponible en el Hub, no se dispone de detalles sobre la arquitectura interna, los datos de entrenamiento ni los benchmarks del modelo base, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, multilingual |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (derivado de BF16) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. Los metadatos del Hub indican el uso de `custom_code` y la libreria `transformers`, y la model card del cuantizador incluye las etiquetas `pytorch`, `sglang` y `vllm`, lo que sugiere compatibilidad con esos runtimes de inferencia, pero no se detalla si se trata de un transformer denso, un modelo MoE u otra variante.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El unico dato de procedencia es que este repositorio es una cuantizacion estatica del modelo `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, y que el cuantizador indica que no dispone de cuantizaciones ponderadas o con imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto y tareas de decision, segun las etiquetas `decision-model` y `classification`.
- Generacion de salida estructurada (`structured-output`), orientada a respuestas con formato controlado.
- Clasificacion de entradas.
- Soporte multilingue declarado en los metadatos (ingles y multilingue).
- Compatibilidad con endpoints (`endpoints_compatible`) y modo conversacional.
- Compatibilidad declarada con transformers, sglang y vllm en el modelo base.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Clasificacion de tickets o solicitudes: el modelo puede recibir texto de entrada y devolver una etiqueta de categoria gracias a su orientacion a clasificacion y salida estructurada, integrándose en un pipeline de triaje previo a un sistema de atencion al cliente.
- Enrutamiento de consultas en un sistema RAG: usar el modelo como decisor que determine si una pregunta requiere recuperacion documental, busqueda web o respuesta directa, aprovechando su naturaleza de decision-model.
- Validacion de salidas estructuradas: emplearlo para comprobar o generar JSON con campos definidos en flujos de extraccion de datos, donde la salida estructurada reduce la necesidad de post-procesado.
- Moderacion y filtrado de contenido: clasificar mensajes de usuario en categorias de riesgo o relevancia antes de pasarlos a un modelo generativo mayor, con un coste computacional bajo al ejecutarse en GGUF.
- Despliegue en local o en el borde: al disponer de cuantizaciones desde 3,5 GB (Q2_K) hasta 9,1 GB (Q8_0), puede ejecutarse en equipos con GPU de consumo o incluso en CPU mediante llama.cpp para tareas de decision en entornos sin acceso a la nube.
- Evaluacion comparativa de cuantizaciones: servir como caso de estudio para medir el impacto de Q4_K_M frente a Q8_0 en tareas de clasificacion, dado que el repositorio publica todos los niveles de cuantizacion estandar.
- Prototipado de agentes con decision binaria: usar el modelo como componente que decide el siguiente paso en un flujo multi-paso (por ejemplo, continuar o detener), aunque no se documenta soporte explicito de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion elegida: aproximadamente 3,5 GB para Q2_K, 4,0-4,7 GB para las variantes Q3, 4,8-5,3 GB para IQ4_XS y Q4, 6,0-6,2 GB para Q5, 7,1 GB para Q6_K, 9,1 GB para Q8_0 y 17,1 GB para f16 (tamanos de archivo declarados en la model card; la VRAM real sera algo superior por el contexto y los buffers de ejecucion).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, las cuantizaciones Q4_K_M y Q5_K_M son las mas adecuadas para GPU de consumo con 8-12 GB de VRAM; Q8_0 requiere al menos 12 GB; f16 requiere 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores; las variantes Q2_K y Q3_K_S podrian caber en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, entre otros) para las cuantizaciones; el modelo base declara compatibilidad con transformers, sglang y vllm, aunque estos ultimos no consumen GGUF directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de contexto que permitan una comparativa rigurosa con modelos de la misma categoria. La informacion disponible no identifica alternativas comparables con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-BF16-GGUF | 8.489.553.920 | no disponible | openmdw-1.1 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo orientado a clasificacion y salida estructurada, conviene validar el formato de las respuestas en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; los idiomas declarados son ingles y multilingue, sin detalle de cobertura por idioma.
- Restricciones de licencia: la licencia es OpenMDW 1.1; deben revisarse sus terminos antes de un uso comercial, ya que la informacion proporcionada no detalla las condiciones concretas.
- El repositorio es una cuantizacion de terceros (mradermacher) del modelo de NVIDIA; la calidad de las cuantizaciones de baja precision (Q2_K, Q3_K) puede degradar notablemente las tareas de clasificacion.
- El cuantizador indica que no hay cuantizaciones ponderadas ni con imatrix disponibles en el momento de la publicacion.
- El tamano del repositorio (75,9 GB) incluye todas las variantes de cuantizacion; descargar solo el archivo GGUF necesario.
- No se documenta soporte de tool calling ni de agentes; no asumir esas capacidades sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Decision-8B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NVIDIA-Nemotron-3.5-Decision-8B-BF16-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
