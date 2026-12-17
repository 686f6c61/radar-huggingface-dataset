# mradermacher/DVI-MODEL-8B-GGUF

## Resumen

DVI-MODEL-8B-GGUF es la version cuantizada en formato GGUF del modelo DVI-MODEL-8B, desarrollado por el usuario Clobax-Creator y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 7.615 millones de parametros, derivado de un merge realizado mediante SLERP (Spherical Linear Interpolation), una tecnica de fusion de pesos que combina dos o mas checkpoints para obtener un modelo resultante con caracteristicas hibridas.

El modelo esta orientado a tareas conversacionales en ingles y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos. Su relevancia practica radica en la disponibilidad de cuantizaciones GGUF de distintos niveles (desde Q2_K hasta f16), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o herramientas compatibles, sin necesidad de GPUs de datacenter.

La informacion publicada sobre el modelo base es limitada: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks. Esta ficha recoge exclusivamente los datos disponibles en la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta); modelo resultante de un merge SLERP |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |
| Tamano del repositorio | 68,1 GB (incluye todas las cuantizaciones) |
| Modelo base | Clobax-Creator/DVI-MODEL-8B |
| Dataset declarado | Clobax-Creator/Dvidata |

## Arquitectura y entrenamiento

El modelo base DVI-MODEL-8B es el resultado de una fusion SLERP entre checkpoints, segun las etiquetas de la model card (`SLERP`, `merge`). La interpolacion esferica de pesos es una tecnica habitual para combinar modelos fine-tuned sobre la misma arquitectura y obtener un modelo que hereda capacidades de ambos progenitores. No se especifica que modelos se fusionaron, ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO.

El dataset declarado es Clobax-Creator/Dvidata, del que no se publican detalles sobre composicion, tamano o proceso de curacion. La model card de la version GGUF no aporta informacion adicional sobre la arquitectura interna (tipo de atencion, uso de RoPE, normalizacion, etc.), por lo que estos datos deben considerarse no disponibles. La cuantizacion GGUF fue realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, lo que indica un proceso estandar de conversion desde el formato Hugging Face.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del Hub.
- Razonamiento y generacion de codigo: no hay evidencia publicada especifica; debe evaluarse empiricamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Chat conversacional en ingles en local: el modelo puede desplegarse con llama.cpp u Ollama usando cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB), adecuadas para GPUs de consumo de 8-12 GB de VRAM en conversaciones de un solo turno o multi-turno cortas.
- Prototipado rapido de asistentes: al estar disponible en GGUF y bajo licencia Apache 2.0, sirve para validar flujos conversacionales antes de invertir en modelos mayores.
- Integracion en aplicaciones de escritorio: la cuantizacion Q4_K_S (4,6 GB) permite empaquetar el modelo en herramientas de escritorio con requisitos moderados de memoria.
- Evaluacion comparativa de merges SLERP: investigadores interesados en el efecto de la fusion de pesos pueden usar este modelo como caso de estudio frente al modelo base sin fusionar.
- Generacion de texto en entornos sin GPU: las cuantizaciones Q2_K (3,1 GB) y Q3_K_S (3,6 GB) permiten inferencia en CPU con llama.cpp, aunque con perdida de calidad.
- Filtrado y clasificacion de texto en ingles: para tareas simples de etiquetado o resumen en un unico idioma, un modelo de 7,6B cuantizado a Q5_K_M ofrece un equilibrio razonable entre calidad y coste computacional.
- Base para fine-tuning ligero: al distribuirse bajo Apache 2.0 y en formato transformers, puede servir como punto de partida para ajustes con LoRA en dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: aproximadamente 3,1 GB
  - Q3_K_S: aproximadamente 3,6 GB
  - Q4_K_S / Q4_K_M: aproximadamente 4,6-4,8 GB
  - Q5_K_S / Q5_K_M: aproximadamente 5,4-5,5 GB
  - Q6_K: aproximadamente 6,4 GB
  - Q8_0: aproximadamente 8,2 GB
  - f16: aproximadamente 15,3 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para f16; para cuantizaciones Q4-Q5 basta una GPU de 8-12 GB.
- Cabe en GPU de consumo: si, con cuantizaciones Q2_K a Q6_K en GPUs de 8 GB o superiores; Q8_0 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DVI-MODEL-8B-GGUF | 7,6B | No disponible | Apache 2.0 | GGUF | Merge SLERP, solo ingles |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | GGUF, safetensors | Modelo consolidado, multilingue |
| Mistral 7B Instruct | 7,2B | 32K | Apache 2.0 | GGUF, safetensors | Multilingue, ampliamente soportado |
| Qwen 2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | GGUF, safetensors | Multilingue, buen rendimiento en codigo |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de benchmarks del DVI-MODEL-8B que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un merge de modelos no identificados, los sesgos heredados son desconocidos.
- Riesgo de alucinacion: sin benchmarks publicados, el riesgo no puede acotarse; se recomienda evaluacion empirica antes de uso en produccion.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: la ausencia de benchmarks, de documentacion sobre el dataset y de detalles de arquitectura hace recomendable tratar este modelo como experimental y validar su comportamiento en el dominio concreto de uso.
- El modelo es una cuantizacion de terceros (mradermacher) del modelo base de Clobax-Creator; la calidad final depende tanto del merge original como del proceso de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DVI-MODEL-8B-GGUF
- Modelo base: https://huggingface.co/Clobax-Creator/DVI-MODEL-8B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/DVI-MODEL-8B-i1-GGUF
- Pagina de descarga de mradermacher: https://hf.tst.eu/model#DVI-MODEL-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
