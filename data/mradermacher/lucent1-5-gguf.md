# mradermacher/Lucent1.5-GGUF

## Resumen

Lucent1.5-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Lucent1.5, publicado originalmente por LucentAIs y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) basado en la arquitectura Qwen2, orientado a generacion de codigo y conversacion en ingles. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de esta ficha radica en que las cuantizaciones GGUF permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas derivadas como Ollama o LM Studio, algo imposible con los pesos completos en precision f16. El repositorio ofrece 12 variantes de cuantizacion que van desde 3,1 GB (Q2_K) hasta 15,3 GB (f16), cubriendo un rango amplio de presupuestos de memoria.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados mas alla del ingles declarado en la model card, ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base Lucent1.5 emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar y mecanismos de atencion agrupada (GQA) habituales en la familia Qwen2. El repositorio GGUF no aporta detalles sobre el numero de capas, dimensiones de atencion, cabezas o tamaño de vocabulario, por lo que esos datos no estan disponibles en la informacion proporcionada.

Tampoco se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o SFT. La model card solo indica que el modelo esta orientado a codigo y conversacion y que fue desarrollado por LucentAIs. Las cuantizaciones de mradermacher son estaticas (quantize_version 2, output_tensor_quantised 1) y se generaron a partir del modelo base en formato Hugging Face; existe ademas un repositorio separado de cuantizaciones ponderadas/imatrix (Lucent1.5-i1-GGUF) que no se detalla aqui.

## Capacidades

- Generacion de texto en ingles con enfoque conversacional.
- Generacion y asistencia de codigo, segun las etiquetas declaradas (`code`, `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse en un portatil con GPU de consumo usando Q4_K_M (4,8 GB) para autocompletado y explicacion de fragmentos de codigo en ingles, sin depender de APIs externas.
- Chat conversacional en entornos con privacidad estricta: al caber en 4-5 GB de VRAM con cuantizaciones Q4, es adecuado para desplegar un asistente conversacional en maquinas sin conexion a internet o con requisitos de soberania de datos.
- Prototipado rapido de aplicaciones LLM: los desarrolladores pueden integrar el modelo via llama.cpp u Ollama para validar prompts y flujos conversacionales antes de migrar a un modelo mayor o a una API en la nube.
- Generacion de documentacion tecnica en ingles: el sesgo hacia codigo y conversacion lo hace util para redactar docstrings, README y comentarios de codigo a partir de fragmentos fuente.
- Educacion y experimentacion: al ser un modelo de 7,6 B con licencia Apache 2.0 y cuantizaciones ligeras, es apropiado para cursos y talleres donde se ensena inferencia local y cuantizacion GGUF.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base, util para equipos que calibran despliegues.
- Integracion en pipelines de CI/CD para revision de codigo asistida: con Q4_K_S o Q4_K_M y llama.cpp se puede ejecutar en runners con GPU modestas para sugerencias de revision, siempre que el contexto requerido no exceda el limite no documentado del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamaño del archivo GGUF mas overhead de contexto):
  - Q2_K (3,1 GB): aproximadamente 4 GB de VRAM.
  - Q3_K_M (3,9 GB): aproximadamente 5 GB de VRAM.
  - IQ4_XS (4,4 GB): aproximadamente 5,5 GB de VRAM.
  - Q4_K_S (4,6 GB) y Q4_K_M (4,8 GB): aproximadamente 6 GB de VRAM; recomendados por el autor como "fast, recommended".
  - Q5_K_M (5,5 GB): aproximadamente 7 GB de VRAM.
  - Q6_K (6,4 GB): aproximadamente 8 GB de VRAM.
  - Q8_0 (8,2 GB): aproximadamente 10 GB de VRAM.
  - f16 (15,3 GB): aproximadamente 17 GB de VRAM; el autor lo califica como "overkill".
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4 a Q8; A100 o H100 no son necesarias para un modelo de 7,6 B, pero pueden usarse para mayor throughput.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4, y en GPUs de 8-12 GB con Q5/Q6/Q8.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Lucent1.5-GGUF (este) | 7,6 B | no disponible | Apache 2.0 | Si (12 cuantizaciones) | Enfoque codigo y conversacion en ingles |
| Qwen2-7B-Instruct (GGUF) | 7,6 B | 32.768 tokens (segun documentacion publica de Qwen2) | Apache 2.0 | Si | Misma arquitectura base; referencia natural de la familia Qwen2 |
| Mistral-7B-Instruct (GGUF) | 7,2 B | 32.768 tokens (segun documentacion publica de Mistral) | Apache 2.0 | Si | Alternativa popular de 7 B con licencia permisiva |
| Llama-3.1-8B-Instruct (GGUF) | 8,0 B | 131.072 tokens (segun documentacion publica de Meta) | Llama 3.1 Community License | Si | Mayor contexto, pero licencia con restricciones adicionales |

La comparativa se basa en datos publicos de los modelos de referencia; no se dispone de benchmarks del modelo Lucent1.5 para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles, es probable que presente sesgos linguisticos y culturales propios de datasets en ese idioma.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM de 7,6 B sin benchmarks publicados, debe validarse en el dominio de uso antes de produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el unico idioma declarado es el ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion proporcionada.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M degradan la calidad segun el propio autor ("lower quality" en Q3_K_M); para produccion se recomienda Q4_K_M o superior. El repositorio tiene 0 likes y 2117 descargas en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion comunitaria. No hay informacion sobre el proceso de entrenamiento del modelo base, lo que dificulta evaluar su fiabilidad.
- El modelo base Lucent1.5 no dispone de model card detallada en la informacion proporcionada; los datos de arquitectura y entrenamiento son inferidos de las etiquetas y del tamaño de pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lucent1.5-GGUF
- Modelo base: https://huggingface.co/LucentAIs/Lucent1.5
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Lucent1.5-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Lucent1.5-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
