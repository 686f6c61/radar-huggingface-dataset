# mradermacher/Qwen4-35B-A3B-calibrated-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-calibrated-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `abacusai/Smaug-Qwen4-35B-A3B-calibrated`, publicada por el cuantizador mradermacher el 23 de diciembre de 2026. El modelo subyacente es un Qwen4 de arquitectura MoE (mezcla de expertos) con 35B parametros nominales y 3B activos por token, afinado por Abacus.AI con tecnicas de calibracion orientadas a reducir alucinaciones.

El repositorio proporciona 11 cuantizaciones estaticas en el rango de 25,7 GB (Q2_K) a 60,4 GB (Q8_0), ademas de dos ficheros `mmproj` (proyecciones multimodales) en Q8_0 y f16, lo que indica que el modelo base soporta entrada de vision. Todos los ficheros estan en formato GGUF, listos para su uso con llama.cpp, Ollama, LM Studio o servidores compatibles.

Su relevancia practica es doble: por un lado, ofrece un modelo MoE de gran calidad en un formato ejecutable localmente con requisitos de VRAM razonables gracias a que solo se activan 3B parametros por token; por otro lado, el ajuste de calibracion del modelo base esta especificamente orientado a mitigar alucinaciones, un problema critico en despliegues de produccion. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 56.376.690.560 (metadatos Hub); denominacion comercial 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun model card; no se enumeran otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de arquitectura MoE con 35B parametros nominales y 3B activos por token. Los metadatos del Hub indican un total real de 56.376.690.560 parametros almacenados, lo que es coherente con un modelo MoE densamente empaquetado cuyos expertos se activan de forma dispersa. La model card no proporciona detalles sobre el numero de capas, cabezas de atencion, dimension de embeddings ni numero de expertos por capa.

El ajuste procede de `abacusai/Smaug-Qwen4-35B-A3B-calibrated`, una variante afinada con calibracion para reducir alucinaciones, segun las etiquetas de la model card (`hallucination`, `calibration`, `dial`). No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye ficheros `mmproj`, lo que confirma el soporte de entrada multimodal (vision) en el modelo base. Las cuantizaciones son estaticas (no imatrix), y el autor remite a su repositorio `Qwen4-35B-A3B-calibrated-i1-GGUF` para las versiones con cuantizacion ponderada por imatrix.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y procesamiento de contexto conversacional con arquitectura MoE de activacion dispersa.
- Entrada multimodal (vision) mediante los ficheros `mmproj` suministrados.
- Ajuste especifico contra alucinaciones mediante la calibracion aplicada por Abacus.AI.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema `transformers`.
- No se documentan capacidades de tool calling, function calling ni de agentes multi-paso en la informacion disponible.
- No se documentan modos de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con un ajuste orientado a reducir alucinaciones, lo que reduce el riesgo de respuestas inventadas en entornos de soporte donde la precision factual es critica.
- Despliegue local en estaciones de trabajo con GPU de 48 GB: la cuantizacion Q8_0 (60,4 GB) o Q6_K (51,8 GB) permite ejecutar un MoE de 35B con 3B activos por token con latencia baja y sin depender de la nube.
- Servidores de inferencia con llama.cpp o Ollama: las cuantizaciones Q4_K_S/Q4_K_M (35,3-36,7 GB) encajan en GPUs de 48 GB y ofrecen el mejor compromiso tamano/velocidad para APIs internas de generacion de texto.
- Aplicaciones con entrada de imagen: el par `mmproj` Q8_0 o f16 permite descripcion y analisis de imagenes en pipelines que combinen texto y vision dentro del ecosistema GGUF.
- Prototipado e investigacion en modelos MoE: el repositorio ofrece 11 niveles de cuantizacion para estudiar el efecto de la precision en calidad y rendimiento de un mismo modelo base en un rango de 25,7 a 60,4 GB.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q2_K (25,7 GB) permite ejecutar el modelo en GPUs consumer de 24-32 GB con perdida de calidad asumida, util para pruebas de concepto y desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos del Hub incluyen puntuaciones de MMLU, HumanEval, GSM8K ni de ningun otro benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion y tamano del fichero GGUF (sin contar la cache KV):
  - Q2_K: 25,7 GB; Q3_K_S: 27,9 GB; Q3_K_M: 29,6 GB; Q3_K_L: 31,0 GB.
  - IQ4_XS: 31,8 GB; Q4_K_S: 35,3 GB; Q4_K_M: 36,7 GB.
  - Q5_K_S: 40,8 GB; Q5_K_M: 41,6 GB.
  - Q6_K: 51,8 GB; Q8_0: 60,4 GB.
  - Ficheros `mmproj`: 0,7 GB (Q8_0) y 1,0 GB (f16), adicionales si se usa modo multimodal.
- GPU recomendadas:
  - Q4_K_S/Q4_K_M: A100 40/80 GB, L40S, RTX A6000 (48 GB).
  - Q8_0/Q6_K: A100 80 GB, H100 80 GB, H200.
  - Q2_K/Q3_K_S: RTX 4090 (24 GB) o RTX 3090 (24 GB) al limite; se requiere gestionar la cache KV para que no se desborde a memoria del sistema.
- Cabe en GPU consumer solo en cuantizaciones muy bajas (Q2_K en 24 GB es ajustado) y con opciones de offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).
- Para cuantizaciones de mayor calidad, el autor recomienda su repositorio con imatrix: `mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria y tamano con datos verificables para establecer una comparativa.

## Limitaciones y advertencias

- El modelo esta etiquetado con ingles como unico idioma en la model card; no se documenta soporte multilingue, a pesar de que la arquitectura base sea de Qwen4.
- Aunque el ajuste de calibracion reduce alucinaciones, el riesgo de alucinacion no es cero; cualquier despliegue en produccion debe incluir verificacion de contenido.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa del rendimiento del modelo.
- No se documentan capacidades de tool calling, function calling ni de agentes, lo que limita su uso en pipelines que dependan de estas funciones.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar la calidad del modelo en tareas de razonamiento y precision factual; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- La licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones del modelo base y del ajuste de Abacus.AI.
- Al ser cuantizaciones estaticas, la calidad de las cuantizaciones de baja precision puede ser inferior a las equivalentes con imatrix; el autor ofrece versiones i1 en un repositorio separado.
- El repositorio ocupa 413 GB por contener todas las cuantizaciones; la descarga de un solo fichero es la forma recomendada de uso.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-calibrated-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-calibrated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-calibrated-i1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-calibrated-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador (nethype GmbH): https://www.nethype.de/
