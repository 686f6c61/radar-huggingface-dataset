# mradermacher/gemma-Kannada-Instruct-GGUF

## Resumen

`gemma-Kannada-Instruct-GGUF` es una colección de cuantizaciones en formato GGUF del modelo `charanhu/gemma-Kannada-Instruct`, publicada por el usuario mradermacher. El modelo base es un ajuste fino de la familia Gemma de Google (2.500 millones de parametros) orientado a instrucciones, presumiblemente especializado en el idioma kannada, aunque la model card solo declara `en` como idioma soportado. Esta publicacion no aporta pesos originales ni entrenamiento propio: su valor esta en ofrecer los pesos ya convertidos a GGUF en once niveles de cuantizacion distintos, desde Q2_K hasta f16.

El interes practico de esta ficha es limitado pero concreto: permite ejecutar un modelo de ~2,5B parametros en hardware de consumo mediante llama.cpp u Ollama, sin necesidad de GPU dedicada en las cuantizaciones mas agresivas. El repositorio ocupa 23,4 GB en total, aunque cada fichero individual de cuantizacion pesa entre 1,3 GB (Q2_K) y 5,1 GB (f16).

Es importante senalar que la informacion disponible es escasa: no se detallan datos de entrenamiento, licencia, benchmarks ni composicion del dataset. La model card es una plantilla generica de mradermacher centrada en los ficheros GGUF, no en las caracteristicas del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma, segun modelo base) |
| Parametros totales | 2.506.172.416 (~2,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun model card; el nombre sugiere Kannada, no confirmado) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Tamano del repo | 23,4 GB |
| Modelo base | charanhu/gemma-Kannada-Instruct |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de lo inferible del modelo base: se trata de un transformer decoder-only de la familia Gemma con aproximadamente 2,5 mil millones de parametros. El modelo original `charanhu/gemma-Kannada-Instruct` parece ser un ajuste fino por instrucciones, probablemente mediante SFT, aunque no se especifican los datos, el numero de tokens ni si se aplico RLHF o DPO.

Esta publicacion concreta no entrena ningun modelo: unicamente realiza la conversion de los pesos originales a formato GGUF y genera cuantizaciones estaticas. La model card indica que no se han generado cuantizaciones con imatrix (weighted) y que, de no aparecer en una semana, probablemente no se planifiquen salvo peticion en la seccion de discusiones de la comunidad.

## Capacidades

- Generacion de texto conversacional en el formato de instrucciones del modelo base.
- Conversacion multi-turno (tag `conversational` en Hugging Face).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, etc.).
- Capacidades multilingues: la model card solo declara `en`, aunque el nombre del modelo sugiere orientacion al kannada; no confirmado.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte explicito de agentes ni multi-step reasoning.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (1,7 GB) el modelo cabe en cualquier portatil moderno con 8 GB de RAM y permite iterar sobre prompts sin coste de API.
- Despliegue en dispositivos de bajos recursos: la version Q2_K (1,3 GB) puede ejecutarse en Raspberry Pi 5 o telefonos de gama alta mediante llama.cpp, util para demos offline.
- Experimentacion con modelos Gemma pequenos: sirve como banco de pruebas para comparar tecnicas de prompting o fine-tuning sobre una base de 2,5B parametros.
- Generacion de texto en ingles en entornos air-gapped: al ser un fichero GGUF autocontenido, puede desplegarse en maquinas sin conexion a internet.
- Educacion e investigacion: util para estudiar el impacto de la cuantizacion en la calidad de salida comparando Q2_K frente a Q8_0 sobre el mismo modelo.
- Base para ajustes finos ligeros: al estar disponible en f16 (5,1 GB), puede servir como punto de partida para LoRA o QLoRA sobre el modelo original, aunque para ello es preferible usar los pesos safetensors del modelo base.
- Integracion en pipelines de CI/CD para pruebas de regresion de prompts: el bajo coste de inferencia permite ejecutar suites de evaluacion en cada commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (incluye overhead de contexto minimo):
  - Q2_K: ~1,5 GB
  - Q3_K_M: ~1,8 GB
  - Q4_K_M: ~2,0 GB
  - Q5_K_M: ~2,3 GB
  - Q6_K: ~2,5 GB
  - Q8_0: ~3,2 GB
  - f16: ~5,5 GB
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 y superiores (GTX 1650, RTX 3050, RTX 4060). Para f16 se recomienda RTX 3060 12 GB o superior. En A100/H100 el modelo es sobredimensionado y no aprovecha su ancho de banda.
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 en GPUs con 4 GB o mas. f16 requiere 6 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. Tambien es posible usar vLLM o TGI, pero no estan optimizados para GGUF y no se recomienda para este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa, un modelo de 2,5B en Q4_K_M suele generar entre 20 y 60 tokens/s en GPUs consumer modernas y entre 5 y 15 tokens/s en CPU de escritorio, pero estos valores no proceden de mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-Kannada-Instruct-GGUF (este) | 2,5B | no disponible | no disponible | GGUF | Cuantizaciones de un fine-tune de Gemma |
| Gemma 2B (original, Google) | 2,5B | 8K | Gemma Terms of Use | safetensors, GGUF | Base oficial, con contexto documentado |
| Phi-2 (Microsoft) | 2,7B | 2K | MIT | safetensors, GGUF | Alternativa de tamano similar con licencia permisiva |
| Qwen2.5-3B-Instruct (Alibaba) | 3,1B | 32K | Apache 2.0 | safetensors, GGUF | Contexto mucho mayor y licencia permisiva |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que la eleccion frente a alternativas deberia basarse en la licencia (que aqui no esta clara) y en el soporte real del idioma kannada, que tampoco esta verificado.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card; antes de uso comercial debe consultarse la licencia del modelo base `charanhu/gemma-Kannada-Instruct` y, en ultima instancia, los terminos de Gemma de Google.
- El idioma declarado es unicamente `en`, lo que contradice el nombre del modelo (Kannada). No hay evidencia de que el modelo funcione bien en kannada.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos de 2,5B, especialmente en tareas de conocimiento factual.
- No se documenta la longitud de contexto soportada; asumir valores conservadores (probablemente 8K si hereda de Gemma 1, pero no confirmado).
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable; la model card recomienda Q4_K_M como equilibrio y Q8_0 como mejor calidad.
- No hay cuantizaciones imatrix disponibles, lo que limita la calidad en tamanos pequenos frente a alternativas de otros publicadores.
- El repositorio no incluye los pesos originales en safetensors, solo GGUF.
- Es un modelo de 2,5B: no es adecuado para tareas complejas de razonamiento, codigo o matematicas que requieran modelos de mayor escala.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-Kannada-Instruct-GGUF
- Modelo base: https://huggingface.co/charanhu/gemma-Kannada-Instruct
- Pagina de descargas del publicador: https://hf.tst.eu/model#gemma-Kannada-Instruct-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
