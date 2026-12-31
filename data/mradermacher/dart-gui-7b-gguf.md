# mradermacher/dart-gui-7b-GGUF

## Resumen

`mradermacher/dart-gui-7b-GGUF` es la version cuantizada en formato GGUF del modelo `dart-gui/dart-gui-7b`, un modelo conversacional de aproximadamente 7.600 millones de parametros (7.615.616.512 segun los metadatos del Hub) orientado a tareas de interfaz grafica (GUI), publicado por el usuario mradermacher el 13 de octubre de 2025. El modelo base pertenece al proyecto dart-gui y esta etiquetado como conversacional y solo en ingles.

La relevancia de esta ficha radica en que ofrece el modelo en cuantizaciones GGUF listas para usar con llama.cpp, Ollama o cualquier runtime compatible, lo que permite ejecutar un modelo de 7B en hardware de consumo. Incluye tambien ficheros `mmproj` (multi-modal supplement), lo que sugiere que el modelo base admite entrada multimodal, aunque la model card no detalla que modalidades.

No se dispone de informacion sobre la arquitectura interna, el contexto, el entrenamiento ni la licencia del modelo base en la informacion proporcionada; esta ficha documenta lo que el repositorio GGUF expone explicitamente y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el tag `transformers` del Hub) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |
| Tamano del repositorio | 70,4 GB |
| Libreria | transformers |
| Modelo base | `dart-gui/dart-gui-7b` |
| Descargas / likes | 453 descargas, 0 likes |
| Fecha de creacion | 2025-10-13 |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo base: solo indica que es una cuantizacion estatica de `dart-gui/dart-gui-7b` generada con el pipeline de mradermacher (`quantize_version: 2`, `convert_type: hf`, `output_tensor_quantised: 1`). El tag `transformers` del Hub sugiere una arquitectura transformer estandar, pero no se confirma en la informacion disponible.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. La presencia de ficheros `mmproj` (multi-modal supplement) en el repositorio indica que el modelo base incorpora algun componente multimodal que se proyecta junto al modelo de lenguaje, pero la model card no especifica si se trata de vision, audio u otra modalidad. Las cuantizaciones disponibles son todas estaticas; el autor indica que no tiene previsto generar cuantizaciones con imatrix/weighted en el momento de publicar la ficha.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`, `en`).
- Entrada multimodal: el repositorio incluye ficheros `mmproj` en Q8_0 y f16, lo que indica soporte de algun tipo de entrada multimodal, aunque la modalidad concreta no se detalla.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, codigo, matematicas ni modo thinking en la informacion disponible.
- Capacidades multilingues: solo ingles segun el campo `language`.

## Casos de uso

- Ejecucion local de un modelo conversacional de 7B en portatil o estacion de trabajo: las cuantizaciones Q4_K_S (4,6 GB) y Q4_K_M (4,8 GB) caben en GPUs de consumo de 8 GB y permiten conversacion en ingles sin conexion.
- Integracion en aplicaciones de escritorio o agentes GUI: dado el nombre del proyecto (`dart-gui`) y la presencia de `mmproj`, el modelo esta orientado a tareas de interfaz grafica; se usaria como componente de lenguaje en pipelines que procesan capturas o descripciones de pantalla, aunque la modalidad exacta debe verificarse en el modelo base.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF con cuantizaciones desde Q2_K (3,1 GB) hasta Q8_0 (8,2 GB) permite ajustar el equilibrio calidad/memoria segun el hardware disponible.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, util para medir el impacto de la cuantizacion en la calidad de salida antes de fijar una version para produccion.
- Despliegue en entornos con memoria limitada: Q2_K (3,1 GB) y Q3_K_S (3,6 GB) permiten ejecutar el modelo en equipos con 4-6 GB de VRAM o incluso en CPU, a costa de calidad.
- Servicio de chat en ingles para nichos tecnicos: al ser un modelo de 7B especializado en GUI, puede emplearse como asistente de documentacion o ayuda contextual en aplicaciones de escritorio en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~3,1 GB; Q3_K_S ~3,6 GB; Q3_K_M ~3,9 GB; Q3_K_L ~4,2 GB; IQ4_XS ~4,4 GB; Q4_K_S ~4,6 GB; Q4_K_M ~4,8 GB; Q5_K_S ~5,4 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB. A estos hay que sumar el fichero `mmproj` (1,0 GB en Q8_0 o 1,5 GB en f16) si se usa la parte multimodal, mas el espacio de la cache KV segun el contexto.
- GPU recomendadas: no hay datos especificos del modelo; por tamano, Q4_K_M cabe en RTX 3060/4060 de 8 GB, RTX 4070/4080/4090 de 12-24 GB, A100 y H100 sin problema. f16 requiere ~16 GB o mas (RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q4 o inferiores; Q8_0 requiere 10-12 GB para dejar margen a la cache KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia del Hub. No se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de especificaciones de contexto, por lo que no es posible una comparativa rigurosa con alternativas de la misma categoria. A modo orientativo, se compara con otros modelos conversacionales de ~7B disponibles en GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| dart-gui-7b (este) | ~7,6 B | no disponible | no disponible | Si (12 cuantizaciones + mmproj) | Solo ingles, orientado a GUI, multimodal segun mmproj |
| Mistral 7B Instruct | ~7,2 B | 8K-32K segun version | Apache 2.0 | Si | Referencia generalista en ingles |
| Llama 3.1 8B Instruct | ~8 B | 128K | Llama 3.1 Community | Si | Multilingue, tool calling |
| Qwen2.5 7B Instruct | ~7,6 B | 128K | Apache 2.0 | Si | Multilingue, buen rendimiento en codigo |

Los datos de Mistral, Llama y Qwen provienen de conocimiento general y no de la informacion proporcionada; verificar antes de usar en produccion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; consultar el repositorio del modelo base `dart-gui/dart-gui-7b` antes de desplegar.
- Solo ingles: el campo `language` del Hub indica unicamente `en`; no hay soporte documentado de castellano ni otros idiomas.
- Sin datos de benchmarks ni de contexto: no se conoce la ventana de contexto maxima ni la calidad en tareas estandar, lo que impide garantizar su idoneidad en produccion.
- Cuantizaciones estaticas sin imatrix: el autor indica que no hay cuantizaciones weighted/imatrix, por lo que las versiones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad mas de lo habitual.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion; como cualquier modelo de 7B, es propenso a inventar contenido, especialmente en tareas fuera de su dominio.
- Modalidad multimodal no especificada: la presencia de `mmproj` indica entrada multimodal, pero no se detalla que tipo ni como usarla; requiere consultar la documentacion del modelo base.
- Repositorio de 70,4 GB: descargar el repo completo es costoso; conviene bajar solo la cuantizacion necesaria.
- Modelo con 0 likes y 453 descargas: adopcion muy baja, sin validacion comunitaria que respalde su calidad.
- Sin informacion sobre sesgos: no disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/dart-gui-7b-GGUF
- Modelo base: https://huggingface.co/dart-gui/dart-gui-7b
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#dart-gui-7b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador: https://www.nethype.de/
