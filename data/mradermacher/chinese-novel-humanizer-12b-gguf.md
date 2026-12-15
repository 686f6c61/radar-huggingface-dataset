# mradermacher/Chinese-Novel-Humanizer-12B-GGUF

## Resumen

Chinese-Novel-Humanizer-12B-GGUF es la version cuantizada en formato GGUF del modelo STIAMO/Chinese-Novel-Humanizer-12B, un modelo de lenguaje de aproximadamente 11.900 millones de parametros especializado en humanizacion de texto y reescritura de novela china. Lo publica mradermacher, un conocido autor de cuantizaciones GGUF en el ecosistema Hugging Face, y esta disenado para eliminar los patrones tipicos de texto generado por IA en narrativa china (frases formulaicas, ritmo mecanico, vocabulario repetitivo) y convertirlo en prosa mas natural.

El modelo base fue entrenado mediante tecnicas de aprendizaje por refuerzo (se citan GSPO, DR-GRPO, DAPO y KL-Cov) sobre una arquitectura de la familia Gemma, como indican los tags "gemma4" y la licencia "gemma". El paquete GGUF facilita su despliegue en entornos locales con llama.cpp, Ollama o cualquier runtime compatible con GGUF, con cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB). Es relevante para editores, escritores y desarrolladores que trabajan con narrativa en chino y necesitan una capa de postprocesado que haga pasar texto generado por IA como escritura humana.

La ficha se centra en la version GGUF publicada por mradermacher; los datos de arquitectura detallada, entrenamiento y benchmarks del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma (segun tag "gemma4" y licencia gemma); detalles no disponibles |
| Parametros totales | 11.907.350.576 (aprox. 11,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/safetensors |
| Tamano del repo | 83,4 GB |
| Pipeline | reinforcement-learning (text-humanization) |
| Modelo base | STIAMO/Chinese-Novel-Humanizer-12B |

## Arquitectura y entrenamiento

El modelo base hereda la arquitectura de la familia Gemma, segun los metadatos del repositorio (tag "gemma4" y licencia "gemma"). El pipeline declarado es reinforcement-learning, y los tags tecnicos (gspo, dr-grpo, dapo, kl-cov) indican que el ajuste se realizo con variantes de optimizacion de politica por refuerzo: GSPO, DR-GRPO, DAPO y una variante con control de divergencia KL. Este tipo de entrenamiento suele emplearse para alinear la salida del modelo con criterios de estilo y naturalidad que no se capturan bien con SFT puro.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion GGUF la realiza mradermacher con su pipeline habitual (convert_type: hf, quantize_version 2), ofreciendo tanto cuants estaticos como cuants ponderados/imatrix en un repositorio separado (`mradermacher/Chinese-Novel-Humanizer-12B-i1-GGUF`).

## Capacidades

- Humanizacion de texto: reescritura de prosa generada por IA para reducir marcas de estilo artificial en narrativa china.
- Reescritura de novela: transformacion de pasajes de ficcion manteniendo el contenido pero alterando ritmo, vocabulario y estructura.
- Generacion de texto en chino e ingles (los dos idiomas declarados).
- Ajuste fino con aprendizaje por refuerzo orientado a calidad estilistica (GSPO, DR-GRPO, DAPO, KL-Cov).
- Capacidad de ejecucion local mediante GGUF en llama.cpp, Ollama y runtimes compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Postprocesado de narrativa generada por IA: un pipeline de generacion de novelas chinas produce borradores con un LLM general y pasa cada capitulo por este modelo para eliminar frases formulaicas y ritmo mecanico antes de la publicacion.
- Edicion editorial asistida: editoriales que reciben manuscritos parcialmente generados con IA usan el modelo para homogeneizar el estilo y reducir patrones detectables por lectores.
- Plataformas de ficcion web: sitios de novelas por entregas en chino pueden integrar el modelo como capa de reescritura automatica para mejorar la naturalidad de textos enviados por autores que usan asistencia de IA.
- Traduccion y adaptacion de estilo: al soportar chino e ingles, puede usarse para reescribir traducciones al chino y ajustar su registro a prosa nativa.
- Despliegue local en estaciones de trabajo de escritores: con cuantizaciones Q4_K_M (7,5 GB) o Q5_K_M (8,6 GB) cabe en GPUs de consumo, permitiendo reescritura privada sin enviar manuscritos a la nube.
- Investigacion en humanizacion de texto: como modelo de referencia para experimentos academicos sobre deteccion de texto IA y tecnicas de evasion estilistica en chino.
- Generacion de variantes estilisticas: dado un pasaje, producir varias reescrituras con distinto tono o registro para que el autor elija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos + overhead de contexto):
  - Q2_K (4,9 GB): aprox. 5-6 GB de VRAM.
  - Q3_K_M (6,2 GB): aprox. 7-8 GB de VRAM.
  - Q4_K_S / Q4_K_M (7,1-7,5 GB): aprox. 8-9 GB de VRAM.
  - Q5_K_M (8,6 GB): aprox. 10-11 GB de VRAM.
  - Q6_K (9,9 GB): aprox. 11-12 GB de VRAM.
  - Q8_0 (12,8 GB): aprox. 14-15 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M; RTX 4080/4090 (16-24 GB) para Q5_K_M a Q8_0; A100/H100 para despliegues concurrentes o contexto largo.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en tarjetas de 12-16 GB; Q4_K_M es la opcion recomendada por el autor ("fast, recommended").
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime con soporte GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de una comparativa publicada con modelos de humanizacion de texto comparables. Como referencia estructural, todos los modelos de la familia Gemma comparten licencia Gemma y arquitectura similar, pero no hay cifras de benchmarks para este modelo.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chinese-Novel-Humanizer-12B-GGUF | 11,9 B | No disponible | Gemma | GGUF | Especializado en humanizacion de novela china |
| STIAMO/Chinese-Novel-Humanizer-12B | 11,9 B | No disponible | Gemma | Safetensors | Modelo base sin cuantizar |
| Otros modelos Gemma de ~12B | ~12 B | Variable | Gemma | Safetensors/GGUF | Generales, no especializados en humanizacion |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar especializado en narrativa china, puede arrastrar sesgos culturales y estilisticos propios del corpus de entrenamiento.
- Riesgo de alucinacion: no evaluado; al ser un modelo de reescritura, puede alterar hechos o detalles del texto original.
- Limitaciones de contexto o idioma: solo chino e ingles; la longitud de contexto no esta documentada, lo que dificulta planificar el procesado de capitulos largos.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso que impone Google para esta familia (incluye politica de uso aceptable y obligaciones de atribucion); revisar antes de uso comercial.
- Caveat de cuantizacion: las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio autor; para produccion se recomienda Q4_K_M o superior.
- El repositorio GGUF tiene 0 likes y 1438 descargas en el momento de la consulta, lo que indica adopcion limitada y poca validacion comunitaria.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad de la humanizacion frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Chinese-Novel-Humanizer-12B-GGUF
- Modelo base: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B
- Cuants imatrix/ponderados: https://huggingface.co/mradermacher/Chinese-Novel-Humanizer-12B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Chinese-Novel-Humanizer-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
