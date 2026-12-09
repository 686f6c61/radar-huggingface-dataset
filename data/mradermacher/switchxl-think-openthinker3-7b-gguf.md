# mradermacher/SwitchXL-Think-OpenThinker3-7B-GGUF

## Resumen

SwitchXL-Think-OpenThinker3-7B-GGUF es la version cuantizada en formato GGUF del modelo BSC-LT/SwitchXL-Think-OpenThinker3-7B, publicada por mradermacher. El modelo base es un transformer de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) afinado con SFT sobre el dataset toroe/ReasonXL-SFT, orientado a razonamiento con cadena de pensamiento y a la capacidad de alternar el idioma del razonamiento (switchable-reasoning-language). La licencia es Apache 2.0.

Esta publicacion no es un modelo nuevo, sino un conjunto de cuantizaciones estaticas en GGUF del modelo original, pensadas para ejecucion local con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.). El repositorio ocupa 68,1 GB e incluye 12 variantes de cuantizacion, desde Q2_K (3,1 GB) hasta f16 (15,3 GB), lo que permite desplegar el modelo en hardware de consumo.

La relevancia de esta ficha radica en que el modelo base esta etiquetado como razonador y multilingue con control del idioma del razonamiento, una capacidad poco comun en modelos de 7B. Al estar disponible en GGUF, se puede evaluar en equipos sin GPU de datacenter. No obstante, la informacion publicada sobre el modelo base es muy limitada: no se documentan contexto, composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de OpenThinker3-7B, segun el nombre); detalles no disponibles |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (etiqueta `language: en` en la model card); capacidades multilingues declaradas en tags, sin detalle |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 68,1 GB |
| Libreria | transformers |
| Modelo base | BSC-LT/SwitchXL-Think-OpenThinker3-7B |
| Dataset de entrenamiento | toroe/ReasonXL-SFT |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer de aproximadamente 7,6 mil millones de parametros. El nombre del modelo base (OpenThinker3-7B) sugiere una linea derivada de modelos de razonamiento abiertos, pero no se confirma en la model card. El entrenamiento indicado es SFT (supervised fine-tuning) sobre el dataset toroe/ReasonXL-SFT, sin que se documenten el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion declarada en las etiquetas es el "switchable-reasoning-language": la capacidad de alternar el idioma en el que el modelo genera su cadena de pensamiento. No se especifica el mecanismo tecnico que lo implementa ni los idiomas concretos soportados mas alla del ingles. Tampoco se documentan tecnicas como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento con cadena de pensamiento (tags `reasoning` y `chain-of-thought`).
- Razonamiento con idioma conmutable (tag `switchable-reasoning-language`), es decir, separar el idioma del pensamiento del idioma de la respuesta.
- Capacidades multilingues declaradas en tags, aunque la model card solo lista ingles como idioma.
- Afinado mediante SFT para seguir instrucciones y formatos de razonamiento.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Razonamiento local en hardware de consumo: con las cuantizaciones Q4_K_M (4,8 GB) o Q5_K_M (5,5 GB) el modelo cabe en GPUs de 8-12 GB de VRAM, lo que permite ejecutar un modelo de razonamiento en un portatil o estacion de trabajo sin cloud.
- Prototipado de pipelines de chain-of-thought: el formato GGUF se integra con llama.cpp y permite experimentar con prompts de razonamiento y comparar cuantizaciones sin necesidad de infraestructura GPU dedicada.
- Evaluacion del razonamiento con idioma conmutable: util para investigar si separar el idioma del pensamiento del de la respuesta mejora la calidad en tareas multilingues, aunque la documentacion al respecto es escasa.
- Asistentes conversacionales autoalojados: al ser Apache 2.0, se puede desplegar en entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Educacion e investigacion: modelo de 7B con licencia permisiva para estudiar tecnicas de SFT y razonamiento en entornos academicos con recursos limitados.
- Despliegue en CPU: las variantes Q2_K (3,1 GB) y Q3_K_S (3,6 GB) permiten inferencia en CPU con llama.cpp, adecuadas para pruebas de concepto o entornos sin GPU.
- Integracion en aplicaciones de escritorio: al estar en GGUF, se puede empaquetar con Ollama o LM Studio para asistentes locales sin dependencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo de cuantizacion mas overhead. Q4_K_M ronda 4,8 GB de pesos; con contexto y cache KV se recomienda 6-8 GB de VRAM. Q8_0 (8,2 GB) requiere 10-12 GB. f16 (15,3 GB) requiere 18-20 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 solo para f16 o para servir multiples peticiones.
- Cabe en GPU de consumo: si, desde Q2_K (3,1 GB) hasta Q6_K (6,4 GB) en GPUs de 8 GB; Q8_0 en GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors es compatible con transformers y potencialmente con vLLM o TGI (no confirmado para este modelo concreto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SwitchXL-Think-OpenThinker3-7B (este) | 7,6B | no disponible | Apache 2.0 | GGUF, safetensors | Razonamiento con idioma conmutable |
| OpenThinker3-7B (familia de origen) | ~7B | no disponible | no disponible | safetensors | Modelo de razonamiento base del que deriva el nombre |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | 128K (tipico en la familia Qwen2.5) | MIT/Apache segun variante | safetensors, GGUF | Razonador 7B ampliamente cuantizado y evaluado |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Modelo generalista con buen soporte de tool calling |

La comparacion es orientativa: no se dispone de datos de benchmarks del modelo de esta ficha, por lo que no se puede establecer una comparacion de rendimiento rigurosa. Las cifras de contexto de los modelos alternativos corresponden a sus familias y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Informacion muy escasa: la model card del modelo base no documenta contexto, dataset, composicion de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion: al ser un modelo de razonamiento de 7B sin datos de evaluacion publicados, la fiabilidad en tareas factuales no esta verificada.
- Sesgos: no se documentan sesgos conocidos; el dataset de SFT (ReasonXL-SFT) no esta descrito en la informacion disponible.
- Idioma: la model card lista solo ingles; las capacidades multilingues aparecen en tags pero sin detalle de idiomas ni calidad. El castellano no esta confirmado.
- Contexto: no disponible, lo que impide planificar casos de uso con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y los terminos del modelo base y del dataset de SFT por posibles restricciones heredadas.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Formato GGUF: pensado para llama.cpp y derivados; no es directamente compatible con vLLM o TGI sin conversion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SwitchXL-Think-OpenThinker3-7B-GGUF
- Modelo base: https://huggingface.co/BSC-LT/SwitchXL-Think-OpenThinker3-7B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/SwitchXL-Think-OpenThinker3-7B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#SwitchXL-Think-OpenThinker3-7B-GGUF
- Dataset de SFT: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
