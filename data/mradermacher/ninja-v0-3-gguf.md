# mradermacher/ninja-v0.3-GGUF

## Resumen

ninja-v0.3-GGUF es la coleccion de cuantizaciones en formato GGUF de ninja-v0.3, un modelo de 772.845.888 parametros (~0,77 B) desarrollado por BoghdadyJR y cuantizado por mradermacher. El modelo esta orientado al uso de herramientas y agentes (function calling / tool use), con soporte de ingles y arabe, y esta construido sobre la familia Qwen3.5-0.8B segun los metadatos y la licencia referenciada. Segun las etiquetas del repositorio, el entrenamiento incluye una etapa de DPO (Direct Preference Optimization).

El repositorio publica cuantizaciones estaticas en un rango amplio de calidad, desde Q2_K (0,5 GB) hasta f16 (1,7 GB), ademas de dos variantes del proyector multimodal (mmproj-Q8_0 y mmproj-f16), lo que permite desplegar el modelo en equipos muy modestos. El tamano reducido y la familia base lo hacen interesante para inferencia en local, prototipado de agentes y escenarios multilingues ingles-arabe con restricciones de hardware.

La ficha corresponde a la version cuantizada por mradermacher; el modelo original en pesos completos es BoghdadyJR/ninja-v0.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (segun los tags, derivada de Qwen3.5; detalles no publicados en la informacion disponible) |
| Parametros totales | 772.845.888 (~0,77 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 (proyector multimodal) |
| Idiomas soportados | ingles (en), arabe (ar) |
| Licencia | Apache-2.0 (license_link apunta a Qwen/Qwen3.5-0.8B) |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato Hugging Face/transformers |
| Familia / etiquetas | qwen3.5, agent, function-calling, tool-use, arabic, dpo, conversational |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (numero de capas, dimension de embeddings, tipo de atencion ni configuracion de RoPE). Los metadatos y etiquetas indican que el modelo se apoya en la familia Qwen3.5 (la licencia referencia Qwen/Qwen3.5-0.8B) y que pesa aproximadamente 0,77 B de parametros en precision completa, lo que lo situa en la categoria de modelos de menos de mil millones de parametros.

Segun las etiquetas, el modelo ha pasado por una fase de DPO (Direct Preference Optimization) y esta afinado para conversacion, uso de herramientas y function calling, con soporte especifico de arabe. No se ha publicado informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion es de tipo estatico y sin coleccion imatrix, generada por mradermacher a partir de los pesos originales de BoghdadyJR/ninja-v0.3.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational`).
- Uso de herramientas y function calling (etiquetas `function-calling` y `tool-use`).
- Orientado a flujos de agentes (etiqueta `agent`), con razonamiento en varios pasos implicito en ese diseno.
- Multilingue: ingles y arabe.
- Afinado mediante DPO para preferencias de respuesta.
- Soporte multimodal segun los ficheros `mmproj` incluidos (proyector vision-lenguaje), aunque la model card no documenta que modalidades cubre ni como activarlo.
- Compatible con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Agentes de tool calling en local: el modelo esta explicitamente afinado para function calling y puede invocar APIs y funciones desde flujos de agente en una maquina de sobremesa, con cuantizaciones Q4_K_M o Q5_K_M que ocupan menos de 0,7 GB en disco y memoria.
- Asistentes de atencion al cliente en ingles y arabe: la combinacion de soporte de ambos idiomas y formato conversacional permite desplegar un chatbot bilingue en entornos con recursos limitados.
- Automatizacion de pipelines de datos con llamadas a herramientas: encadenar consultas a bases de datos o servicios REST con un modelo pequeno y de baja latencia en servidores sin GPU dedicada.
- Prototipado de agentes multi-paso: usar la etiqueta `agent` como base para experimentos de razonamiento iterativo con herramientas antes de escalar a modelos mas grandes.
- Aplicaciones educativas o de traduccion asistida ingles-arabe: con cuantizaciones ligeras (Q3_K_M o Q4_K_S) en portatiles o equipos sin GPU.
- Clasificacion y extraccion estructurada: aprovechar function calling para forzar salidas JSON en tareas de extraccion de informacion en entornos de produccion de bajo coste.
- Inferencia en el borde o en contenedores pequenos: las cuantizaciones Q2_K y Q3_K_S (0,5 GB) permiten ejecutar el modelo en dispositivos con poca memoria o en pipelines con muchas instancias concurrentes.
- Experimentos multimodales con el proyector mmproj (0,2-0,3 GB) si la documentacion del modelo base confirma el soporte de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio cuantizado no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluacion de function calling, y la model card original de BoghdadyJR/ninja-v0.3 no aparece en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas un margen para la cache KV y activaciones. Entre 0,5 GB (Q2_K) y 0,9 GB (Q8_0); f16 requiere unos 1,7 GB.
- GPU recomendadas: el modelo cabe en practicamente cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090), en CPU y en Apple Silicon. No se requiere A100 ni H100; de hecho, el modelo es demasiado pequeno para aprovechar su capacidad.
- Cabe en consumer GPU: si, en modelos desde 4 GB de VRAM incluso con f16 y contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (soporte GGUF), TGI; tambien puede cargarse desde transformers con los pesos originales. La etiqueta `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (0,77 B) se espera una latencia muy baja en GPU consumer y CPU moderna, pero no hay cifras publicadas.
- El proyector multimodal mmproj anade 0,2-0,3 GB si se usa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ninja-v0.3-GGUF | 0,77 B | no disponible | Apache-2.0 | GGUF (mradermacher), base en BoghdadyJR/ninja-v0.3 |
| Qwen3.5-0.8B (familia base referenciada) | ~0,8 B | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos <1B para tool calling (p. ej., variantes de Qwen3) | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento comparativo publicados en la informacion disponible, por lo que la comparativa se limita a parametros, licencia y disponibilidad. No se dispone de contexto ni benchmarks para los modelos alternativos citados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar afinado con DPO y orientado a ingles y arabe, los sesgos culturales y linguisticos dependen del dataset, que no se describe.
- Riesgo de alucinacion: no evaluado; en modelos de ~0,77 B el riesgo de alucinacion es alto en tareas de conocimiento abierto, y no hay benchmarks que lo cuantifiquen.
- Limitaciones de contexto e idioma: solo se declaran ingles y arabe; la longitud de contexto no se especifica, lo que impide planificar tareas con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia referenciada apunta a Qwen/Qwen3.5-0.8B, por lo que conviene revisar las condiciones de la familia base antes de desplegar en produccion.
- Caveat de cuantizacion: las cuantizaciones Q2_K, Q3_K_S y Q3_K_M degradan la calidad; el propio cuantizador marca Q3_K_M como "lower quality" y recomienda Q4_K_S o Q4_K_M. No hay cuantizaciones imatrix/weighted disponibles de momento.
- Caveat multimodal: se incluyen ficheros mmproj, pero la model card no documenta como activar ni que modalidades soporta; no asumir vision sin verificarlo con el modelo base.
- Repositorio recien creado (30-12-2026) con 0 descargas y 0 likes: sin validacion externa ni evaluaciones comunitarias.
- El pipeline no esta declarado en los metadatos del Hub, lo que puede afectar a la deteccion automatica por parte de herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ninja-v0.3-GGUF
- Modelo base (pesos completos): https://huggingface.co/BoghdadyJR/ninja-v0.3
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Modelo de referencia Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Overview y lista de descargas: https://hf.tst.eu/model#ninja-v0.3-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gracias del cuantizador: https://www.nethype.de/
