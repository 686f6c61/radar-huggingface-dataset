# mradermacher/TinyQwex-4x620M-MoE-GGUF

## Resumen

TinyQwex-4x620M-MoE-GGUF es la version cuantizada en formato GGUF del modelo TinyQwex-4x620M-MoE, un modelo de tipo Mezcla de Expertos (MoE) obtenido mediante merge de varias instancias de Qwen/Qwen1.5-0.5B con herramientas como mergekit y lazymergekit. El modelo original lo desarrolla Isotonic, mientras que esta version cuantizada la publica mradermacher dentro de su coleccion habitual de quants estáticos para llama.cpp y derivados. Los metadatos del Hub indican 1.242.448.896 parametros totales de pesos completos y una arquitectura de 4 expertos derivados de una base de 0,5B, coherente con la nomenclatura "4x620M".

Se trata de un experimento de fusion de modelos pequenos orientado a la investigacion y a la ejecucion en hardware muy limitado, no a un modelo de proposito general de alta calidad. Su relevancia actual reside en que permite probar arquitecturas MoE de menos de 1,5B parametros efectivos, con cuantizaciones que van desde 0,6 GB (Q2_K) hasta 2,6 GB (f16), lo que facilita la experimentacion en portatiles y GPUs de gama de entrada. La informacion disponible sobre entrenamiento, contexto y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), generada por merge de Qwen/Qwen1.5-0.5B con mergekit/lazymergekit |
| Parametros totales | 1.242.448.896 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (base Qwen1.5-0.5B: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 11,3 GB con todos los quants); modelo base en formato HF/transformers |

## Arquitectura y entrenamiento

El modelo subyacente (Isotonic/TinyQwex-4x620M-MoE) es un MoE construido mediante fusion de checkpoints derivados de Qwen/Qwen1.5-0.5B, usando las herramientas mergekit y lazymergekit. La nomenclatura "4x620M" sugiere cuatro expertos de aproximadamente 620M parametros cada uno, aunque los metadatos del Hub registran 1.242.448.896 parametros totales, por lo que la correspondencia exacta entre expertos y parametros no esta documentada en la informacion disponible. No se especifica cuantos expertos se activan por token ni el mecanismo de enrutamiento.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, si hubo ajuste por instrucciones, RLHF o DPO. Al tratarse de un merge de Qwen1.5-0.5B, hereda las limitaciones de la base original. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Los quants publicados por mradermacher son estaticos (quantize_version 2) y existe una variante con quants ponderados/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional basica (tag "conversational" en el Hub).
- Razonamiento y generacion de codigo muy limitados por el tamano reducido de la base (0,5B) y la naturaleza experimental del merge; no hay evaluaciones publicadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponible.

## Casos de uso

- Experimentacion con arquitecturas MoE en local: el modelo permite cargar un MoE de ~1,24B parametros cuantizado en Q4_K_M (0,9 GB) con llama.cpp u Ollama para estudiar el comportamiento de merges MoE en hardware modesto.
- Pruebas de pipeline de cuantizacion y despliegue: util como sujeto de pruebas para validar flujos de descarga, ejecucion y comparacion de quants (Q2_K a f16) en herramientas como llama.cpp o LM Studio.
- Docencia y formacion en IA open source: con 0,6-1,4 GB por cuant, cabe en portatiles sin GPU y sirve para ilustrar conceptos de MoE y fusion de modelos en talleres practicos.
- Prototipado de chatbots conversacionales basicos en ingles: su tag conversacional permite prototipar interfaces de chat extremadamente ligeras en entornos con recursos minimos, asumiendo calidad limitada.
- Evaluacion comparativa de tecnicas de merge (mergekit/lazymergekit): util como linea base para comparar merges de Qwen1.5-0.5B frente a otras combinaciones de expertos.
- Inferencia en CPU con presupuesto de memoria reducido: las variantes Q2_K/Q3_K (0,6-0,8 GB) permiten ejecutar generacion de texto en equipos con poca RAM como demostracion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,6 GB (Q2_K) y 1,4 GB (Q8_0) segun cuantizacion; f16 ocupa 2,6 GB. A esto hay que sumar el overhead del contexto KV, no cuantificado en la informacion disponible.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM puede ejecutar las variantes Q4/Q5; no se requieren A100, H100 ni RTX 4090, que resultan sobredimensionadas para este modelo.
- Compatibilidad con GPU de consumo: si, cabe en practicamente cualquier GPU consumer (GTX 1050 Ti, RTX 2060, RTX 3060, etc.) e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores GGUF compatibles; el modelo original soporta transformers y el repo tiene el tag endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyQwex-4x620M-MoE-GGUF | 1,24B totales (MoE, activos no disponibles) | no disponible | sin benchmarks | Apache 2.0 | GGUF en HF |
| Qwen/Qwen1.5-0.5B (modelo base) | 0,5B | no disponible en la info | benchmarks publicados por Qwen, no recogidos aqui | Apache 2.0 | transformers, GGUF de terceros |
| Modelos MoE pequenos equivalentes (p. ej. merges 4x0.5B de la comunidad) | ~1B-2B | no disponible | sin benchmarks comparables | variable | HF |

No hay datos de benchmarks para establecer una comparativa de rendimiento fiable; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Alucinacion: al derivar de una base de 0,5B y un merge sin evaluacion publicada, el riesgo de alucinacion en tareas factuales o de codigo es alto.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Sesgos: no documentados, pero heredados del modelo base Qwen1.5-0.5B y de los datos de entrenamiento originales.
- Contexto: no se documenta la longitud de contexto soportada por el merge; no asumir ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones de la base Qwen1.5-0.5B (tambien Apache 2.0) y del propio merge.
- Naturaleza experimental: el modelo es un merge de investigacion con solo 195 descargas y 1 like en el Hub; no debe usarse en produccion sin evaluacion propia.
- Al ser una cuantizacion de terceros (mradermacher), la calidad del quant depende del proceso y la variante (Q2_K tiene perdida notable; Q4_K_M o Q6_K son preferibles).
- Parametros activos por token no documentados: dificulta estimar coste de inferencia real en el MoE.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/TinyQwex-4x620M-MoE-GGUF
- Modelo base: https://huggingface.co/Isotonic/TinyQwex-4x620M-MoE
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/TinyQwex-4x620M-MoE-i1-GGUF
- Pagina resumen de mradermacher: https://hf.tst.eu/model#TinyQwex-4x620M-MoE-GGUF
- Modelo Qwen base citado en tags: https://huggingface.co/Qwen/Qwen1.5-0.5B
- Guia sobre ficheros GGUF (enlace de la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de quants (gist): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
