# mradermacher/Llama-Nephilim-Metamorphosis-v1-8B-GGUF

## Resumen

Llama-Nephilim-Metamorphosis-v1-8B-GGUF es la version cuantizada en formato GGUF del merge Llama-Nephilim-Metamorphosis-v1-8B, publicado por el usuario mradermacher a partir del trabajo original de grimjim. Se trata de un modelo de lenguaje de 8.030.261.312 parametros (8B) obtenido mediante tecnicas de fusion de modelos (mergekit), sobre una base de la familia Llama 3.1, con licencia llama3.1 y entrenado unicamente para ingles.

El modelo esta disenado para generacion de texto conversacional en local y en entornos con recursos limitados, ya que la cuantizacion GGUF permite ejecutarlo con llama.cpp y sus derivados en GPU de consumo. Es relevante porque los merges de modelos de 8B ofrecen una alternativa economica para tareas de chat y generacion de texto sin necesidad de infraestructura de servidor, y la disponibilidad de cuantizaciones desde Q2_K hasta f16 facilita ajustar el equilibrio entre calidad y consumo de memoria.

Este repositorio contiene exclusivamente los pesos cuantizados estaticos (static quants); el modelo original sin cuantizar se encuentra en el repositorio grimjim/Llama-Nephilim-Metamorphosis-v1-8B. La model card no documenta detalles de entrenamiento, arquitectura interna ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia Llama 3.1, segun base_model) |
| Parametros totales | 8.030.261.312 (8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF |
| Tamano del repo | 71,8 GB |
| Modelo base | grimjim/Llama-Nephilim-Metamorphosis-v1-8B |
| Libreria | transformers (etiqueta del Hub); pesos en GGUF para llama.cpp |
| Fecha de creacion | 2024-10-15 |
| Descargas | 416 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion especifica sobre la arquitectura interna mas alla de la herencia que indica la etiqueta del modelo base (Llama 3.1) y el uso de mergekit como herramienta de fusion. El modelo es un merge de pesos, no un entrenamiento desde cero, por lo que su comportamiento combina caracteristicas de los modelos originales fusionados; la model card no detalla que modelos intervinieron ni los hiperparametros del merge (estrategia, pesos por capa, etc.).

Tampoco se documentan datos de entrenamiento: numero de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. La unica informacion tecnica disponible es el proceso de cuantizacion estatica aplicado por mradermacher (quantize_version 2, output_tensor_quantised 1) para generar los ficheros GGUF del repositorio, asi como la existencia de una version aparte con cuantizaciones ponderadas/imatrix.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno (etiqueta conversational).
- Razonamiento y generacion de texto general, asumible por la herencia Llama 3.1 pero no documentado en la model card.
- Codigo y matematicas: no disponible (no documentado).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un portatil con llama.cpp u Ollama usando una cuantizacion Q4_K_M (5,0 GB) y mantener conversaciones multi-turno para pruebas de desarrollo sin depender de APIs externas.
- Prototipado rapido de chatbots: al ser un modelo de 8B en GGUF, permite iterar sobre prompts y plantillas de chat en local antes de mover una aplicacion a un modelo mayor en produccion.
- Generacion de texto creativo en ingles: redaccion de borradores, resumenes y reescritura de textos en un entorno sin conexion, aprovechando la licencia llama3.1 para uso personal o comercial segun sus terminos.
- Evaluacion comparativa de merges: investigadores que estudian el efecto de la fusion de modelos pueden usar estas cuantizaciones como una de las variantes a comparar frente al modelo base sin cuantizar.
- Inferencia en CPU o hardware modesto: con cuantizaciones Q2_K (3,3 GB) o Q3_K_S (3,8 GB) puede desplegarse en maquinas sin GPU dedicada, util para demos y entornos educativos.
- Pipeline de generacion de texto por lotes en ingles: usando el formato GGUF con llama.cpp en CPU/GPU, se pueden procesar grandes volumenes de textos cortos (clasificacion ligera, expansiones de prompt, variaciones) sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia segun cuantizacion: Q2_K 3,3 GB; Q3_K_S 3,8 GB; Q3_K_M 4,1 GB; Q3_K_L 4,4 GB; IQ4_XS 4,6 GB; Q4_K_S 4,8 GB; Q4_K_M 5,0 GB; Q5_K_S 5,7 GB; Q5_K_M 5,8 GB; Q6_K 6,7 GB; Q8_0 8,6 GB; f16 16,2 GB (tamanos de fichero; la VRAM real anade margen para el contexto KV).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M/Q5_K_M (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100/H100 solo si se quiere servir en lote o con contexto muy largo, ya que el modelo es pequeno para esas GPUs.
- GPU de consumo: si, cabe en consumer GPU; las cuantizaciones Q2_K a Q4_K_M caben en tarjetas de 4-8 GB, y Q6_K/Q8_0 en tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros frontends compatibles con GGUF; el repositorio esta etiquetado como endpoints_compatible en el Hub.
- Version con cuantizacion ponderada/imatrix disponible en un repositorio separado, recomendada por el autor como alternativa de mayor calidad a igual tamano.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-Nephilim-Metamorphosis-v1-8B-GGUF | 8B | No disponible | llama3.1 | GGUF | Merge cuantizado, solo ingles |
| grimjim/Llama-Nephilim-Metamorphosis-v1-8B | 8B | No disponible | llama3.1 | safetensors (original) | Version sin cuantizar del mismo modelo |
| Llama 3.1 8B Instruct (Meta) | 8B | 128.000 tokens (segun documentacion estandar de Llama 3.1) | llama3.1 | safetensors/GGUF | Modelo original de referencia de la misma familia |
| Otros merges 8B en GGUF de mradermacher | 8B | No disponible | variable | GGUF | Misma metodologia de cuantizacion estatica |

La comparativa se limita a estos datos: no hay informacion en la fuente sobre el rendimiento relativo del merge frente a Llama 3.1 8B ni frente a otros merges.

## Limitaciones y advertencias

- El modelo esta orientado exclusivamente a ingles; su uso en castellano u otros idiomas no esta soportado ni evaluado.
- Al ser un merge sin benchmarks publicados en la fuente, no hay evidencia cuantitativa de su calidad frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos de 8B; no se han documentado mitigaciones especificas (RLHF/DPO no descritos).
- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar de Llama 3.1 es previsible que arrastre los sesgos del modelo original, pero no hay analisis publicado en la fuente.
- Restricciones de licencia: licencia llama3.1; el uso comercial esta sujeto a los terminos de la Llama 3.1 Community License (incluidos requisitos de atribucion y politicas de uso aceptable). Revisar los terminos antes de desplegar en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q6_K/Q8_0 para mejor calidad.
- Longitud de contexto no documentada en la fuente; conviene verificarla en el config del modelo base antes de usarlo con contextos largos.
- El repositorio contiene solo pesos GGUF; no incluye tokenizer ni configuracion de transformers en formato safetensors, por lo que debe usarse con llama.cpp o derivados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-Nephilim-Metamorphosis-v1-8B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/grimjim/Llama-Nephilim-Metamorphosis-v1-8B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Llama-Nephilim-Metamorphosis-v1-8B-i1-GGUF
- Guia de uso de GGUF (referencia de la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Pagina de resumen del modelo: https://hf.tst.eu/model#Llama-Nephilim-Metamorphosis-v1-8B-GGUF
