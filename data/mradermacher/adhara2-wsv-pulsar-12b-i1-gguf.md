# mradermacher/Adhara2-WSV-Pulsar-12B-i1-GGUF

## Resumen

Adhara2-WSV-Pulsar-12B-i1-GGUF es una cuantizacion en formato GGUF del modelo Adhara2-WSV-Pulsar-12B, publicada por el usuario mradermacher. El modelo base, desarrollado por hoilai-ltd, cuenta con 11.907.350.576 parametros (aproximadamente 12B) y esta disenado para inferencia local mediante llama.cpp y compatible con Ollama y otros runners de GGUF. Esta version concreta emplea cuantizaciones ponderadas con imatrix, una tecnica que ajusta la precision de los tensores segun su importancia para preservar la calidad en tasas de compresion agresivas.

La relevancia de esta publicacion radica en que pone a disposicion un catalogo amplio de cuantizaciones (desde IQ1_S hasta Q6_K) que permiten ejecutar un modelo de 12B en hardware de consumo, desde GPUs con 6-8 GB de VRAM hasta configuraciones de gama alta. El repo ocupa 140,4 GB en total porque incluye todas las variantes cuantizadas, no porque el modelo completo requiera ese espacio en una sola ejecucion.

No se dispone de informacion publica sobre la arquitectura exacta, el dataset de entrenamiento, la licencia ni los idiomas soportados del modelo base en la informacion proporcionada. Esta ficha se limita a los datos verificables del repositorio y advierte explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 12B, inferido del nombre y del tamano) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Adhara2-WSV-Pulsar-12B en la documentacion proporcionada. Por el nombre y el recuento de parametros (11.907.350.576) se trata de un modelo de aproximadamente 12B parametros, presumiblemente un transformer decoder-only, pero no se confirma ni el tipo de atencion, ni si emplea tecnicas como GQA, ni la composicion del dataset de entrenamiento.

Lo que si se documenta en el repo es el proceso de cuantizacion: se han generado cuantizaciones ponderadas con imatrix (importance matrix) a partir del modelo base en formato Hugging Face, convertidas con `convert_type: hf` y `quantize_version: 2`. La imatrix permite calcular la importancia relativa de cada tensor durante un proceso de calibracion, de modo que las cuantizaciones de baja precision (IQ1, IQ2, IQ3) preservan mejor la calidad que una cuantizacion uniforme equivalente. El autor etiqueta el repo con `nicoboss`, lo que sugiere el uso del pipeline de cuantizacion de ese autor. No hay informacion sobre RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable con llama.cpp y runners compatibles.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 12B, aunque no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Al ser una cuantizacion, hereda las capacidades del modelo base, pero estas no estan documentadas en el repo.

## Casos de uso

- Inferencia local en estaciones de trabajo: desplegar la variante Q4_K_M (en torno a 7-8 GB) en una GPU de consumo para generar texto y asistencia de codigo sin conexion, aprovechando el formato GGUF con llama.cpp.
- Prototipado rapido en portatiles: usar IQ3_XS o Q3_K_S en equipos con 8 GB de RAM unificada o VRAM limitada para validar flujos de generacion antes de escalar a una GPU mayor.
- Evaluacion comparativa de cuantizaciones: el repo incluye 24 variantes, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K sobre el mismo modelo base en tareas concretas del usuario.
- Servicio de generacion de texto en CPU: con llama.cpp y las variantes Q4_0 o Q4_1 se puede servir un endpoint de completado en servidores sin GPU, a costa de mayor latencia.
- Fine-tuning o destilacion posterior: usar el modelo base en safetensors (no esta version GGUF) como punto de partida, ya que las cuantizaciones no son adecuadas para reentrenamiento.
- Integracion en pipelines de agentes locales: si el modelo base soporta tool calling (no confirmado), las variantes Q5_K_M o Q6_K ofrecen la mayor fidelidad para tareas de razonamiento encadenado en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): IQ1_S en torno a 2-3 GB; IQ2_M en torno a 4 GB; Q3_K_M en torno a 5-6 GB; Q4_K_M en torno a 7-8 GB; Q5_K_M en torno a 8-9 GB; Q6_K en torno a 10-11 GB; Q4_0 y Q4_1 en torno a 6-7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes Q4_K_M y superiores; A100 o H100 solo si se busca throughput alto con lotes grandes.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB o una RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; las variantes IQ2/IQ3 caben en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runner compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Adhara2-WSV-Pulsar-12B-i1-GGUF | 11,9B | no disponible | no disponible | GGUF (24 cuantizaciones) | Hugging Face |
| Mistral-Nemo-12B (referencia de tamano) | 12B | 128K | Apache 2.0 | safetensors, GGUF | amplia |
| Gemma 2 9B (referencia de tamano) | 9B | 8K | Gemma Terms | safetensors, GGUF | amplia |

La comparativa con Mistral-Nemo y Gemma 2 se ofrece solo como referencia de categoria por tamano; no se dispone de datos de rendimiento del modelo Adhara2 que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia no esta indicada en el repo, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base en hoilai-ltd/Adhara2-WSV-Pulsar-12B antes de desplegarlo en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que impide evaluar riesgos de alucinacion o sesgo de forma documentada.
- Las cuantizaciones de baja precision (IQ1_S, IQ2_XXS, IQ2_XS) degradan la calidad de forma notable; no son recomendables para tareas de razonamiento o codigo en produccion.
- El repo ocupa 140,4 GB por incluir todas las variantes; descargar solo el archivo GGUF de la cuantizacion deseada.
- No se han publicado benchmarks ni evaluaciones independientes de esta cuantizacion.
- Al ser una cuantizacion de terceros (mradermacher), la calidad depende del proceso de imatrix y no del autor original; conviene validar sobre tareas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Adhara2-WSV-Pulsar-12B-i1-GGUF
- Modelo base: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Pulsar-12B
- llama.cpp (runner GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
