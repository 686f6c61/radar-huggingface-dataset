# ExclusiveMoviesOfficial/Qwen2.5-1.5B

## Resumen

Repositorio de pesos de tipo base (solo preentrenamiento) de Qwen2.5-1.5B, publicado por la cuenta ExclusiveMoviesOfficial el 15 de diciembre de 2026 y actualizado el 25 de diciembre de 2026. El modelo corresponde a la arquitectura Qwen2.5-1.5B, desarrollada originalmente por el equipo Qwen de Alibaba (el enlace de licencia de la model card apunta al repositorio oficial Qwen/Qwen2.5-1.5B), que es un transformer causal de 1,54 mil millones de parametros con atencion de query agrupada (12 cabezas de query y 2 de clave/valor), 28 capas y 32.768 tokens de longitud de contexto.

El modelo resuelve tareas de generacion de texto y prediccion de tokens mediante continuacion de contexto, con mejoras declaradas en conocimiento, codigo, matematicas, comprension de datos estructurados y soporte multilingue (mas de 29 idiomas segun la documentacion de Qwen2.5, aunque la model card de este repositorio declara unicamente ingles). Es relevante ahora porque el historial de pesos y la declaracion de licencia han sido modificados: la model card incluye secciones de procedencia, verificacion y comprobabilidad que indican que el backbone de entrenamiento no esta registrado, que no existe prueba de carga ni registro de ejecucion y que la medicion de parametros no es reproducible desde la documentacion. La licencia de este repositorio es propietaria (Proprietary License of EXCLUSIVE MOVIES LTD), distinta de la licencia del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con RoPE, SwiGLU, RMSNorm, sesgo de atencion QKV y embeddings de palabras ligados (tied) |
| Parametros totales | 1.543.714.304 (1,54 B segun la model card; 1,31 B no-embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (la model card de Qwen2.5 declara soporte de hasta 128K en la serie; este repositorio base declara 32.768) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; sin GGUF ni cuantizaciones publicadas en este repositorio) |
| Idiomas soportados | Ingles (declarado en la model card: `language: en`; la documentacion de Qwen2.5 menciona mas de 29 idiomas) |
| Licencia | Propietaria: exclusive-movies-ltd / `proprietary-exclusive-movies-ltd`; los terminos del autor original se incluyen en `LICENSE-UPSTREAM` |
| Formato de pesos | safetensors (`model.safetensors`); libreria `transformers` |
| Cabezas de atencion | 12 de query, 2 de clave/valor (GQA) |
| Capas | 28 |
| Tamano del repositorio | 3,1 GB |
| Descargas y likes | 175 descargas, 0 likes (a 26 de diciembre de 2026) |
| Etapa de entrenamiento | Preentrenamiento (base), no instruct-tuned |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo decoder-only basado en Qwen2, con posiciones rotatorias (RoPE), funciones de activacion SwiGLU, normalizacion RMSNorm, sesgo QKV en la atencion y embeddings de palabras ligados a la matriz de salida. La atencion usa query : clave/valor de 12 : 2, lo que reduce los requisitos de memoria en clave/valor. El contexto maximo declarado para este repositorio base es de 32.768 tokens; la serie Qwen2.5 anuncia soporte de 128K en sus modelos instruct-postrained, y generacion de hasta 8K tokens.

El entrenamiento es de solo preentrenamiento (etapa base) y no se han publicado en esta model card datos sobre el numero de tokens, composicion del dataset, tecnicas de RLHF o DPO, ni preferencias o alineamiento alguno; la propia model card advierte que no recomienda usar modelos base para conversacion y sugiere aplicar post-entrenamiento (SFT, RLHF, preentrenamiento continuo). Las referencias tecnicas de Qwen2.5 y Qwen2 (arXiv:2407.10671) se enlazan, pero sus resultados no estan reproducidos en el repositorio. Las secciones de procedencia indican que el backbone de entrenamiento y la exportacion del tokenizador no estan registrados, que no se ha ejecutado una prueba de descarga y carga, y que no existe registro de ejecucion (comando, kernel, archivo de metricas ni metadatos del checkpoint) que permita reproducir las cifras reportadas.

## Capacidades

- Generacion de texto y continuacion de contexto (modelo base, sin plantilla de chat estandar).
- Conocimiento declarado mejorado en codigo, matematicas y tareas de razonamiento sobre la generacion Qwen2, segun la documentacion de Qwen2.5.
- Comprension de datos estructurados, en particular tablas, y generacion de salidas estructuradas como JSON (capacidad declarada en la serie Qwen2.5; no verificada en este repositorio).
- Generacion de textos largos de mas de 8K tokens (declarado en la serie Qwen2.5).
- Soporte multilingue declarado por la serie Qwen2.5 (mas de 29 idiomas: chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros); este repositorio declara unicamente ingles.
- Soporte de tool calling / function calling: no disponible en esta model card; se trata de un modelo base y no de una version instruct con soporte documentado de llamadas a herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible para este checkpoint base.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Completado de texto y experimentos de investigacion en NLP: al ser un checkpoint base, se utiliza para tareas de continuacion de texto, fine-tuning posterior (SFT, DPO) y evaluacion de representaciones; encaja por su tamano reducido (1,54 B) y su formato safetensors cargable con `transformers`.
- Fine-tuning de dominio (por ejemplo, atencion al cliente, clasificacion, generacion tecnica): se parte del modelo base y se aplican datos propios; el contexto de 32.768 tokens permite alimentar documentos extensos durante el ajuste.
- Generacion y asistencia de codigo tras post-entrenamiento: la serie Qwen2.5 declara mejoras en programacion y matematicas; en este repositorio no hay evidencia de esas mejoras en el checkpoint base, por lo que cualquier uso de codigo requiere validacion y, probablemente, fine-tuning especifico.
- Analisis y generacion de datos estructurados (JSON, tablas) tras ajuste: adecuado para pipelines de extraccion de campos y normalizacion de datos, con validacion de esquema obligatoria por tratarse de un modelo base.
- Despliegue en entornos con GPU de consumo: sus 1,54 B de parametros y 12 : 2 de GQA permiten servir el modelo en tarjetas de gama media-baja para prototipos y generacion de texto asincrona.
- Investigacion sobre procedencia y seguridad de artefactos del Hub: este repositorio es un caso de estudio de pesos con licencia propietaria distinta de la upstream, con secciones de procedencia no registrada y sin prueba de carga, por lo que puede usarse para probar herramientas de auditoria de model cards.
- Evaluacion comparativa de modelos base pequenos: util para reproducir curvas de perplejidad y facilidad de adaptacion frente a modelos de tamano similar (por ejemplo, Qwen2.5-0.5B o Qwen3-1.7B), siempre que se documente la licencia aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. La model card remite al blog de Qwen2.5 para evaluaciones detalladas y a la documentacion de requisitos de memoria y throughput, pero no incluye tablas ni valores numericos propios; ademas, las secciones de checkability indican que la medicion de parametros no se acompana de metadatos de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 3,1 GB solo para pesos, mas memoria para activaciones y clave/valor; en la practica se recomienda reservar entre 4 y 8 GB para lotes pequenos con contexto moderado.
- Si se cuantiza a 8 bits (no se publica GGUF en este repositorio; se aplicaria cuantizacion posterior): aproximadamente 1,6 GB de pesos; a 4 bits, alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB, como RTX 3060 o RTX 4060 Ti; en tarjetas de 24 GB (RTX 4090, A5000) permite lotes grandes y contextos cercanos a los 32K; en A100/H100 sobra capacidad y solo tendria sentido para despliegue de alto throughput o ajuste fino.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizacion, y en 8-12 GB en bf16 con contexto moderado.
- Opciones de despliegue: `transformers` (la libreria declarada, version 4.37.0 o superior para evitar `KeyError: 'qwen2'`), vLLM, TGI (`text-generation-inference` aparece en los tags) y llama.cpp/Ollama solo si se genera una cuantizacion GGUF, que no se proporciona en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a la documentacion de benchmarks de velocidad de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/Qwen2.5-1.5B | 1,54 B | 32.768 tokens | Propietaria (EXCLUSIVE MOVIES LTD) | Hub, 175 descargas, 0 likes | Checkpoint base con procedencia no registrada y sin prueba de carga |
| Qwen/Qwen2.5-1.5B (upstream) | 1,54 B | 32.768 tokens (base; 128K en la serie) | Licencia original de Qwen, enlazada como terminos upstream | Repositorio oficial con documentacion, evaluaciones y model card | Version de referencia con la misma arquitectura |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens | Licencia original de Qwen | Repositorio oficial | Mismo linaje, menor capacidad |
| Qwen3-1.7B | 1,7 B | Longitud no disponible en esta informacion | Licencia original de Qwen | Repositorio oficial | Generacion posterior de la familia; no evaluada aqui |

No se dispone de datos de rendimiento de este repositorio frente a los modelos anteriores, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento: la propia model card desaconseja usarlo para conversacion directa; sin post-entrenamiento genera continuaciones y puede no seguir instrucciones.
- La licencia del repositorio es propietaria (Proprietary License of EXCLUSIVE MOVIES LTD) y difiere de la licencia original de Qwen, cuyos terminos se conservan en `LICENSE-UPSTREAM`; antes de cualquier uso comercial o de redistribucion hay que revisar ambas licencias.
- Procedencia no registrada: la model card indica que no se documenta el backbone de entrenamiento ni la exportacion del tokenizador, y que no se ha ejecutado ninguna prueba de descarga y carga. Riesgo de artefacto no verificado.
- No existe registro de ejecucion (comando, kernel, metricas o metadatos del checkpoint) que respalde las cifras reportadas; la cifra de parametros no es reproducible desde la documentacion.
- Riesgo de alucinacion y de contenido sesgado propio de un modelo base entrenado sin alineamiento; requiere filtros, validacion de esquema y evaluacion antes de produccion.
- Idiomas: el repositorio declara solo ingles, aunque la documentacion de Qwen2.5 mencione mas de 29 idiomas; el rendimiento fuera de ingles no esta garantizado en este checkpoint.
- Contexto declarado de 32.768 tokens; las afirmaciones de 128K corresponden a la serie Qwen2.5 y no estan verificadas para este artefacto.
- No hay cuantizaciones GGUF publicadas en este repositorio; los despliegues con llama.cpp u Ollama requieren convertir y cuantizar por cuenta propia.
- El historial de actualizaciones (creado el 2026-12-15, actualizado el 2026-12-25) y la autoria de la cuenta (ExclusiveMoviesOfficial) no coinciden con el autor original del modelo; conviene auditar los pesos antes de integrarlos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-1.5B
- Repositorio oficial de referencia: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia original de Qwen enlazada en la model card: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- arXiv:2407.10671 (Qwen2 Technical Report): https://arxiv.org/abs/2407.10671
