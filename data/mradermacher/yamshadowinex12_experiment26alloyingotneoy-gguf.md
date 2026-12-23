# mradermacher/YamshadowInex12_Experiment26Alloyingotneoy-GGUF

## Resumen

YamshadowInex12_Experiment26Alloyingotneoy-GGUF es la version cuantizada en formato GGUF del modelo de fusion YamshadowInex12_Experiment26Alloyingotneoy, publicado por MaziyarPanahi y cuantizado por mradermacher. Se trata de un modelo de generacion de texto en ingles con aproximadamente 7.241 millones de parametros, derivado de un merge de modelos y distribuido bajo licencia Apache 2.0.

El modelo esta pensado para ejecucion local mediante llama.cpp y motores compatibles con GGUF, lo que permite desplegarlo en hardware de consumo. La relevancia practica de esta ficha radica en que mradermacher ofrece un abanico completo de cuantizaciones estaticas (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), facilitando la eleccion del equilibrio entre calidad y recursos de memoria.

No se dispone de informacion publica sobre la arquitectura interna del modelo base, los datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada, por lo que varios apartados se limitan a lo que consta en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida de la libreria transformers; detalles internos no disponibles) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (merge) de modelos, segun la etiqueta "merge" del repositorio, publicada por MaziyarPanahi bajo el nombre YamshadowInex12_Experiment26Alloyingotneoy. La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf) a partir de los pesos en formato Hugging Face.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El autor de la cuantizacion indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicar el repositorio, solo las estaticas.

## Capacidades

- Generacion de texto en ingles.
- Compatible con text-generation-inference y con el ecosistema transformers.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.

## Casos de uso

- Ejecucion local en equipos de consumo: con cuantizaciones Q4_K_M (4,5 GB) o Q4_K_S (4,2 GB) el modelo cabe en GPUs de 8 GB de VRAM, lo que permite prototipar aplicaciones de generacion de texto sin depender de la nube.
- Despliegue en servidores con llama.cpp u Ollama: el formato GGUF es el nativo de estas herramientas, por lo que la integracion es directa y no requiere conversion adicional.
- Experimentacion con modelos fusionados: al tratarse de un merge, es util para investigadores que quieran evaluar el comportamiento de fusiones de modelos de ~7 B en tareas de generacion en ingles.
- Generacion de texto en pipelines de bajo coste: la version Q2_K (2,8 GB) permite ejecutar el modelo en hardware muy limitado, aunque con menor calidad, para tareas no criticas.
- Pruebas de calidad frente a tamano: el repositorio incluye 12 cuantizaciones distintas, lo que facilita comparar el impacto de la cuantizacion en la calidad de salida para un mismo modelo base.
- Uso como base para fine-tuning o evaluacion posterior: los pesos originales en Safetensors estan disponibles en el modelo base de MaziyarPanahi, lo que permite partir de ellos si se necesita reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K (2,8 GB): ~3-4 GB de VRAM.
  - Q3_K_S (3,3 GB) a Q3_K_L (3,9 GB): ~4-5 GB de VRAM.
  - IQ4_XS (4,0 GB), Q4_K_S (4,2 GB), Q4_K_M (4,5 GB): ~5-6 GB de VRAM.
  - Q5_K_S (5,1 GB) y Q5_K_M (5,2 GB): ~6-7 GB de VRAM.
  - Q6_K (6,0 GB): ~7-8 GB de VRAM.
  - Q8_0 (7,8 GB): ~9-10 GB de VRAM.
  - f16 (14,6 GB): ~16 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para cuantizaciones altas; A100 o H100 para f16 y despliegues con mucho contexto.
- Cabe en GPU de consumo: si, desde cuantizaciones Q2_K hasta Q8_0 en tarjetas de 8-12 GB; f16 requiere GPU de gama alta o profesional.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (para el modelo base en Safetensors), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YamshadowInex12_Experiment26Alloyingotneoy-GGUF | ~7,24 B | No disponible | Apache 2.0 | GGUF | Merge cuantizado, solo ingles |
| MaziyarPanahi/YamshadowInex12_Experiment26Alloyingotneoy | ~7,24 B | No disponible | Apache 2.0 | Safetensors | Modelo base del que deriva |
| Mistral-7B-Instruct-v0.3 | ~7,24 B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF | Referencia de la categoria 7 B, multilingue |
| Llama-3.1-8B-Instruct | ~8 B | 128.000 tokens | Llama 3.1 Community | Safetensors, GGUF | Referencia 8 B con contexto largo |

La comparativa con Mistral-7B y Llama-3.1-8B se ofrece como referencia de la categoria de tamano; no se dispone de datos de rendimiento del modelo Yamshadow para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo soporta ingles; no se indica capacidad multilingue.
- Al ser un merge sin documentacion tecnica publica, no hay garantias sobre el comportamiento en dominios especificos ni sobre la calidad frente al modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el riesgo habitual de los modelos de ~7 B.
- La cuantizacion Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- No hay cuantizaciones imatrix/ponderadas disponibles en el repositorio, lo que limita las opciones de calidad intermedia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las licencias de los modelos originales fusionados, que no se detallan en la informacion proporcionada.
- El repositorio tiene un tamano de 63,9 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YamshadowInex12_Experiment26Alloyingotneoy-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_Experiment26Alloyingotneoy
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#YamshadowInex12_Experiment26Alloyingotneoy-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
