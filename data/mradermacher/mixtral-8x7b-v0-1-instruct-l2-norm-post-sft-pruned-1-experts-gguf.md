# mradermacher/Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-1-experts-GGUF

## Resumen

`mradermacher/Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-1-experts-GGUF` es una coleccion de cuantizaciones estaticas en formato GGUF del modelo `Na0s/Mixtral-8x7B-v0.1-instruct-l2-norm-post-Gates-LoRA-SFT-pruned-1-expert`, un derivado de Mixtral-8x7B-v0.1 al que se ha aplicado un ajuste fino supervisado (SFT) con LoRA sobre las puertas del router, normalizacion L2 posterior y una poda que elimina uno de los expertos. El trabajo de cuantizacion lo realiza mradermacher, un autor conocido por publicar versiones GGUF de modelos abiertos para su uso con llama.cpp, Ollama y otros runners locales.

El modelo base parte de la arquitectura MoE de Mixtral-8x7B-v0.1 (8 expertos, 2 activos por token) y conserva aproximadamente 41.065.517.056 parametros segun los metadatos del Hub. La relevancia de esta publicacion radica en que ofrece variantes de 15,1 GB (Q2_K) hasta 43,7 GB (Q8_0), lo que permite desplegar un modelo MoE de gran tamano en hardware de consumo o en servidores con VRAM limitada, a costa de la degradacion propia de las cuantizaciones bajas y de la poda de un experto.

No se dispone de informacion sobre la licencia, la longitud de contexto efectiva tras el ajuste o resultados de evaluacion en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixtral-8x7B-v0.1 con SFT LoRA en puertas del router, normalizacion L2 y poda de 1 experto) |
| Parametros totales | 41.065.517.056 (segun metadatos del Hub) |
| Parametros activos | no disponible (Mixtral-8x7B original activa ~12,9B por token; no confirmado tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; sin quants ponderados/imatrix en el momento de la publicacion) |

## Arquitectura y entrenamiento

El modelo deriva de Mixtral-8x7B-v0.1, un transformer con capas de mezcla de expertos (MoE) que en su version original contiene 8 expertos por capa y activa 2 por token. Sobre esa base, el autor `Na0s` aplico un ajuste fino supervisado con LoRA dirigido a las puertas del router, seguido de una normalizacion L2 y una poda que reduce el numero de expertos en uno, dando lugar al checkpoint `Mixtral-8x7B-v0.1-instruct-l2-norm-post-Gates-LoRA-SFT-pruned-1-expert`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La publicacion de mradermacher consiste exclusivamente en la conversion a GGUF y la generacion de cuantizaciones estaticas (Q2_K a Q8_0), sin quants ponderados ni imatrix en el momento de la publicacion. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo heredados de la base Mixtral-8x7B-v0.1, aunque no verificados tras el SFT y la poda.
- Soporte de cuantizacion para inferencia local en CPU y GPU mediante GGUF.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: las variantes Q4_K_M (25,0 GB) o Q4_K_S (23,4 GB) permiten ejecutar un MoE de ~41B en una estacion de trabajo con 24-32 GB de VRAM, suficiente para pruebas de concepto sin depender de la nube.
- Inferencia en servidores con VRAM limitada: la variante Q2_K (15,1 GB) cabe en GPUs de 16 GB, util para entornos donde el coste de memoria es la restriccion principal y se acepta cierta perdida de calidad.
- Evaluacion de tecnicas de poda de expertos: este checkpoint sirve como referencia practica para estudiar el impacto de eliminar un experto y aplicar SFT sobre las puertas del router en modelos MoE.
- Despliegue con llama.cpp u Ollama: el formato GGUF y las cuantizaciones disponibles permiten integrar el modelo en flujos locales sin infraestructura GPU dedicada.
- Investigacion sobre cuantizacion estatica: al publicarse sin quants imatrix, es util para comparar la degradacion de calidad entre cuantizaciones estaticas y ponderadas en arquitecturas MoE.
- Generacion de texto en ingles para tareas internas de bajo riesgo: como resumenes o borradores, aprovechando la ventana de contexto heredada de Mixtral (no confirmada tras el ajuste).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF): entre ~15 GB (Q2_K) y ~44 GB (Q8_0), mas overhead de contexto y cache KV.
- GPU recomendadas: A100 40/80 GB, H100 para las variantes Q6_K y Q8_0; RTX 4090 (24 GB) para Q4_K_S/Q4_K_M con contexto moderado; GPUs de 16 GB para Q2_K o IQ3_XS.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q2_K o IQ3_XS y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; el modelo tambien esta marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-1-experts-GGUF | 41,07B | no disponible | sin benchmarks publicados | no disponible | Hugging Face (GGUF) |
| mistralai/Mixtral-8x7B-v0.1 | 46,7B | 32K (original) | benchmarks publicados por Mistral | Apache 2.0 (original) | Hugging Face |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B | 32K (original) | benchmarks publicados por Mistral | Apache 2.0 (original) | Hugging Face |
| Otros GGUF de Mixtral-8x7B en mradermacher/TheBloke | ~46,7B | 32K (original) | equivalentes al original | Apache 2.0 (original) | Hugging Face |

Nota: los datos del modelo original provienen de la documentacion publica de Mistral; no se dispone de datos comparativos verificados para este checkpoint podado.

## Limitaciones y advertencias

- Licencia no disponible en la informacion proporcionada: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base antes de desplegarlo en produccion.
- Solo ingles: la model card declara `language: en`, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Poda de un experto y SFT sobre las puertas del router: pueden degradar la calidad respecto al Mixtral original; no hay evaluaciones publicadas que cuantifiquen el impacto.
- Cuantizaciones muy bajas (Q2_K, IQ3_XS): la propia model card advierte de que Q3_K_M tiene "lower quality"; se recomienda Q4_K_S/Q4_K_M o superiores para uso real.
- Sin quants ponderados ni imatrix en el momento de la publicacion, lo que limita la calidad de las cuantizaciones bajas frente a alternativas con imatrix.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se documentan mitigaciones especificas.
- Longitud de contexto no confirmada tras el ajuste; el modelo original de Mixtral-8x7B soporta 32K, pero no hay garantia de que se preserve.
- Repositorio de gran tamano (331,1 GB en total por alojar todas las cuantizaciones): la descarga selectiva de un unico fichero es imprescindible.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-1-experts-GGUF
- Modelo base: https://huggingface.co/Na0s/Mixtral-8x7B-v0.1-instruct-l2-norm-post-Gates-LoRA-SFT-pruned-1-expert
- Pagina de descargas del autor: https://hf.tst.eu/model#Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-1-experts-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
