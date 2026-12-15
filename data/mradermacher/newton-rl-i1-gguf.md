# mradermacher/newton-rl-i1-GGUF

## Resumen

`mradermacher/newton-rl-i1-GGUF` es el repositorio de cuantizaciones GGUF (formato i1, con ficheros imatrix) del modelo `OzLabs/newton-rl`, un modelo afinado mediante aprendizaje por refuerzo (GRPO) orientado a descubrimiento cientifico. Lo publica mradermacher, un conocido cuantizador de la comunidad open source, y no es un modelo original sino una redistribucion optimizada para inferencia local en llama.cpp y derivados.

El modelo base esta etiquetado con los tags `halo`, `grpo`, `reinforcement-learning`, `scientific-discovery` y `gpt-oss`, lo que sugiere que parte de un modelo de la familia GPT-OSS de OpenAI y se ha entrenado con GRPO sobre el dataset `OzLabs/newton-rl-bundle`. El repositorio ofrece 26 cuantizaciones distintas, desde IQ1_M (12,1 GB) hasta Q6_K (22,3 GB), lo que permite desplegarlo en un rango amplio de hardware, desde GPUs de consumo hasta servidores.

Es relevante ahora porque permite ejecutar localmente un modelo especializado en razonamiento cientifico con licencia Apache 2.0, sin depender de APIs propietarias, y porque la disponibilidad de cuantizaciones imatrix de alta calidad (i1) reduce la perdida de rendimiento respecto a las cuantizaciones estaticas tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia GPT-OSS, segun tags del modelo base) |
| Parametros totales | No disponible (el recuento del repo no es verificable) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_M, i1-IQ1_S, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix, version i1) |

## Arquitectura y entrenamiento

El modelo base `OzLabs/newton-rl` es un modelo de la familia GPT-OSS (segun el tag `gpt-oss` de la model card) afinado con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo sin modelo critico que se ha popularizado para tareas de razonamiento y descubrimiento cientifico. El entrenamiento se realizo sobre el dataset `OzLabs/newton-rl-bundle`, segun los metadatos del repositorio.

Esta publicacion concreta no es un entrenamiento nuevo, sino la cuantizacion del modelo base a formato GGUF mediante el pipeline de mradermacher (quantize_version 2, convert_type hf). Las cuantizaciones i1 emplean ficheros imatrix (importance matrix) generados a partir de datos de calibracion, lo que reduce la perdida de calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye el fichero `newton-rl.imatrix.gguf` (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles, con especial enfasis en tareas de descubrimiento cientifico (segun los tags `scientific-discovery` y `reinforcement-learning`).
- Capacidades conversacionales (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servidores de inferencia.
- No se ha documentado soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: solo ingles segun la model card; no disponible informacion adicional sobre otros idiomas.

## Casos de uso

- Investigacion cientifica asistida por IA en local: el modelo puede usarse para generar hipotesis, resumir literatura o proponer disenos experimentales, aprovechando su entrenamiento con GRPO orientado a descubrimiento cientifico y sin enviar datos sensibles a APIs externas.
- Prototipado de pipelines de razonamiento cientifico en entornos con GPU de consumo: las cuantizaciones Q4_K_M (15,9 GB) o Q5_K_M (17,0 GB) permiten ejecutar el modelo en una RTX 4090 o similar, facilitando experimentos reproducibles.
- Analisis de datos y generacion de codigo cientifico (Python, notebooks): util como asistente local para escribir scripts de analisis, aunque sin garantia documentada de tool calling.
- Educacion y divulgacion cientifica: generacion de explicaciones en ingles sobre conceptos de fisica, quimica o biologia, con la ventaja de que el modelo puede desplegarse en infraestructura propia.
- Evaluacion comparativa de tecnicas de RL (GRPO): investigadores que quieran reproducir o comparar el comportamiento de un modelo afinado con GRPO frente a alternativas SFT/DPO pueden usar estas cuantizaciones como referencia.
- Despliegue en servidores de inferencia compatibles con endpoints: gracias al tag `endpoints_compatible`, puede servirse mediante vLLM, llama.cpp server o TGI (segun formato) para aplicaciones internas de una organizacion.
- Experimentacion con cuantizaciones imatrix: el fichero imatrix incluido permite a desarrolladores generar sus propias cuantizaciones ajustadas a dominios especificos (por ejemplo, corpus cientifico propio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,1 GB (IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS) y 22,3 GB (Q6_K), segun el fichero GGUF elegido. Para uso recomendado, Q4_K_M (15,9 GB) o Q5_K_M (17,0 GB) requieren aproximadamente 16-18 GB de VRAM considerando overhead.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4_K_M a Q6_K; A100 40/80 GB o H100 para despliegue en servidor con mayor contexto o concurrencia.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas para cuantizaciones Q4_K_S/Q4_K_M; en GPUs de 12 GB solo con cuantizaciones IQ2/IQ3 (con perdida notable de calidad).
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, LM Studio y servidores compatibles con GGUF (llama.cpp server). No se documenta soporte nativo en vLLM o TGI para este formato concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (modelos afinados con GRPO para descubrimiento cientifico en formato GGUF) en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en ingles, el rendimiento en castellano u otros idiomas puede degradarse.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en contextos cientificos es especialmente critico y requiere verificacion humana.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, el modelo base `OzLabs/newton-rl` debe verificarse por si impone condiciones adicionales.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2, Q3) pueden degradar significativamente la calidad; se recomienda Q4_K_M o superior para uso serio. El recuento de parametros del repositorio no es verificable, por lo que no debe inferirse tamano ni VRAM a partir de el. La fecha de creacion del repositorio (2026-12-11) y el bajo numero de likes (0) sugieren un modelo poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/newton-rl-i1-GGUF
- Modelo base: https://huggingface.co/OzLabs/newton-rl
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/newton-rl-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/OzLabs/newton-rl-bundle
- Pagina de resumen del modelo: https://hf.tst.eu/model#newton-rl-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
