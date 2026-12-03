# mradermacher/Gemma-4-26B-A4B-Arabic-Max-It-i1-GGUF

## Resumen

Gemma-4-26B-A4B-Arabic-Max-It-i1-GGUF es una cuantizacion en formato GGUF del modelo noman-asif/Gemma-4-26B-A4B-Arabic-Max-It, un ajuste fino orientado a arabe y dialecto saudita sobre la arquitectura Gemma 4. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF, y emplea cuantizaciones ponderadas con fichero imatrix (i1) para preservar la calidad en tamanos reducidos. El modelo base parte de una arquitectura MoE (mezcla de expertos) con 25.233.142.046 parametros totales, segun los safetensors publicados.

El modelo resuelve el problema de disponer de un asistente conversacional y de razonamiento en arabe con soporte explicito de dialecto saudita, chain-of-thought y etiquetas think, algo poco frecuente en modelos abiertos. El ajuste fino se ha realizado con QLoRA y DPO sobre dos datasets especificos: Arabic-Reasoning-Instruct-30k y Arabic-Preference-DPO-6k. La licencia Apache 2.0 facilita su uso comercial, y la publicacion de multiples cuantizaciones permite desplegarlo desde entornos de gama alta hasta equipos de consumo.

La relevancia actual radica en la combinacion de tres factores: un modelo de gran capacidad (26B) en formato MoE, un enfoque linguistico especifico para arabe y dialecto saudita, y una bateria completa de cuantizaciones GGUF listas para llama.cpp y Ollama. El repositorio ocupa 301 GB e incluye desde cuantizaciones IQ1 de 8,4 GB hasta Q6_K de 22,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), ajuste fino con QLoRA y DPO |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repositorio | 301,0 GB |
| Vision | si (modelo de vision; los ficheros mmproj, si existen, estan en el repositorio estatico) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Gemma 4, con 25,2 mil millones de parametros totales. El ajuste fino se realizo mediante QLoRA sobre el modelo Gemma 4 base, seguido de una fase de optimizacion por preferencias con DPO. Los datasets empleados son Arabic-Reasoning-Instruct-30k, orientado a instrucciones de razonamiento en arabe, y Arabic-Preference-DPO-6k, para la alineacion por preferencias. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del corpus.

La innovacion principal del repositorio es la cuantizacion i1 (imatrix), que utiliza un fichero de importancia de matrices para ponderar la cuantizacion y reducir la perdida de calidad respecto a cuantizaciones estaticas equivalentes. El autor indica que las cuantizaciones IQ suelen superar a las no-IQ de tamano similar. El modelo conserva capacidades de vision, aunque los ficheros mmproj no se incluyen en este repositorio i1, sino en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional en arabe, con soporte especifico de dialecto saudita.
- Razonamiento explicito con chain-of-thought y etiquetas think.
- Capacidades de vision (modelo multimodal; requiere ficheros mmproj del repositorio estatico).
- Soporte bilingue arabe-ingles.
- Ajuste por preferencias (DPO) para alinear respuestas con preferencias humanas.
- Compatibilidad con vLLM y endpoints compatibles, segun los tags del repositorio.
- Uso con transformers y con el ecosistema GGUF (llama.cpp, Ollama).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el razonamiento chain-of-thought esta documentado.

## Casos de uso

- Atencion al cliente en arabe y dialecto saudita: el modelo puede gestionar conversaciones multi-turno con matices dialectales gracias a su ajuste especifico, adecuado para mercados del Golfo.
- Asistentes de razonamiento en arabe: el entrenamiento con Arabic-Reasoning-Instruct-30k permite resolver problemas paso a paso y explicar el razonamiento, util en educacion y tutoria.
- Traduccion y adaptacion arabe-ingles: el soporte bilingue permite tareas de traduccion, reescritura y localizacion de contenido entre ambos idiomas.
- Analisis de documentos con vision: al ser un modelo multimodal, puede procesar imagenes y documentos escaneados en arabe, extrayendo y razonando sobre el contenido.
- Despliegue en entornos con recursos limitados: las cuantizaciones i1-Q4_K_S (15,6 GB) e i1-Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPU de consumo de gama alta con un equilibrio razonable entre calidad y velocidad.
- Investigacion en dialectologia arabe: el ajuste en dialecto saudita lo hace util para estudiar variacion linguistica y para construir corpus anotados.
- Integracion en pipelines de inferencia locales: el formato GGUF y la compatibilidad con llama.cpp y Ollama facilitan su uso en entornos sin conectividad o con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): i1-IQ1_S ~8,4 GB; i1-IQ2_M ~10,5 GB; i1-IQ3_S ~12,3 GB; i1-IQ4_XS ~14,0 GB; i1-Q4_K_S ~15,6 GB; i1-Q4_K_M ~16,9 GB; i1-Q5_K_M ~19,2 GB; i1-Q6_K ~22,7 GB.
- GPU recomendadas: para cuantizaciones Q4-K-M o superiores, GPU con 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100). Para cuantizaciones IQ2 e IQ3, GPU de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con cuantizaciones Q4 o inferiores; en GPUs de 12 GB solo con cuantizaciones IQ2 o IQ3.
- Opciones de despliegue: llama.cpp, Ollama, y vLLM para el modelo base en safetensors; el repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE, el numero de parametros activos condiciona el rendimiento, pero ese dato no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Arabic-Max-It-i1-GGUF | 25,2B (MoE) | no disponible | Apache 2.0 | GGUF | Ajuste en arabe y dialecto saudita, vision, cuantizaciones i1 |
| Gemma-4-26B-A4B-Arabic-Max-It (base) | 25,2B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo sin cuantizar; ficheros mmproj para vision |
| Gemma-4-26B-A4B-Arabic-Max-It-GGUF (estatico) | 25,2B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo autor; incluye mmproj |
| Otros modelos arabes abiertos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre datasets especificos de arabe y dialecto saudita, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: inherente a los modelos generativos; las cuantizaciones muy bajas (IQ1, IQ2) incrementan la perdida de calidad y el riesgo de respuestas incoherentes.
- Limitaciones de contexto e idioma: solo se declaran arabe e ingles; el rendimiento fuera de estos idiomas no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y de los datasets empleados.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 estan marcadas por el autor como de baja calidad o "for the desperate"; para produccion se recomienda Q4_K_M o superior. Los ficheros mmproj para vision no estan en este repositorio, sino en el estatico.
- El repositorio es una cuantizacion de terceros; la responsabilidad sobre el ajuste fino recae en el autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Arabic-Max-It-i1-GGUF
- Modelo base: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-Max-It
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-Arabic-Max-It-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-26B-A4B-Arabic-Max-It-i1-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset de preferencias DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
