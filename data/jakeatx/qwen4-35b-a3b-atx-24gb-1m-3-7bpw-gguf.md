# jakeatx/Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) realizada por el usuario independiente jakeatx. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.896.231.808 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion "A3B" indica esta activacion dispersa). Su proposito es permitir que la totalidad de las 42 capas del modelo, junto con la ventana de contexto completa de 1.048.576 tokens (1M), residan en una unica GPU consumer de 24 GB de la familia Ampere (RTX 3090 / 3090 Ti).

La cuantizacion emplea formatos propietarios de llamAmpere (AI6.5NL, AmpInt+, SJ-KVaRN) que no son compatibles con llama.cpp estandar; requiere llamAmpere v0.8.1 o superior. El archivo principal ocupa 16,63 GB (15,49 GiB) a 3,7 bits por peso e incluye una cabeza MTP integrada, ademas de un drafter DFlash 2 de 5 capas en Q5_K_M para decodificacion especulativa automatica. La tabla de embeddings N-gram de 20B por capa se distribuye por separado como acompanante externo.

Es relevante porque demuestra una estrategia de cuantizacion agresiva orientada a un objetivo de hardware concreto (24 GB) y contexto extremo (1M), con mediciones de divergencia KL frente al modelo BF16 de referencia, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 42 capas, con cabeza MTP integrada y hyper-connections |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 3,7 bpw global; formatos AI6.5NL (6,5 bits), AmpInt+ (3/4/5 bits), Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 42 capas, 35,9 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Incorpora expertos compartidos, hyper-connections y una cabeza MTP (Multi-Token Prediction) integrada. Una particularidad estructural es una tabla de embeddings N-gram de 20B por capa, que en esta distribucion se separa como archivo externo (companion). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion de jakeatx aplica una asignacion diferenciada por tipo de tensor: atencion sensible, expertos compartidos y cabeza de salida en AI6.5NL (6,5 bits) y AmpInt+ (4/5 bits); 84 tensores de expertos enrutados en formato AmpInt+ de 3 bits ponderado por Hessian y 36 en 4 bits; embeddings de tokens e hyper-connections en Q8_0; normas y compuertas en BF16. La cabeza MTP se preserva. El resultado son 3,7 bits por peso efectivos. Incluye un drafter DFlash 2 de 5 capas en Q5_K_M (346 MB) que llamAmpere descubre automaticamente para decodificacion especulativa cuando la VRAM lo permite, con retroceso limpio a la cabeza MTP si no cabe.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (se recomienda temperature=1.0, top_p=0.95, top_k=20).
- Procesamiento de imagen y video mediante el proyector multimodal opcional `mmproj-Qwen4-35B-A3B-BF16.gguf` (pipeline image-text-to-text).
- Razonamiento de multiples pasos y tareas agenticas (la model card reporta metricas KLD especificas para carga agentica).
- Recuperacion aumentada (RAG) sobre contextos de hasta 1M tokens.
- Generacion de codigo (la model card incluye mediciones de KLD especificas para codigo).
- Decodificacion especulativa mediante drafter DFlash 2 o cabeza MTP integrada.
- Servidor compatible con API OpenAI a traves de llama-server.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir grandes bases de codigo y responder preguntas sobre arquitectura, dependencias o refactorizaciones sin truncar, en una sola GPU de 24 GB.
- RAG de documentos extensos: indexacion y consulta sobre corpus de cientos de miles de tokens manteniendo todo el contexto en memoria, adecuado para busqueda semantica sobre manuales tecnicos o expedientes.
- Asistentes agenticos de larga duracion: la ventana de 1M permite mantener historiales de conversacion y trazas de herramientas extensas sin resumir, lo que reduce la perdida de informacion en tareas multi-paso.
- Inferencia local en estacion de trabajo con RTX 3090: el ajuste a 19.531 MiB deja 4.021 MiB libres bajo un techo de 23.552 MiB para la cache KV SJ-KVaRN 4/4 y buffers de computo, lo que posibilita despliegue en hardware consumer sin servidores multi-GPU.
- Procesamiento de imagen y video: con el proyector mmproj, el modelo puede describir, resumir o extraer informacion de contenido visual, util para catalogacion de archivos multimedia.
- Evaluacion de calidad de cuantizaciones: los datos de KLD frente a BF16 (0,030 medio, 94,3% de coincidencia de top token) permiten usar este modelo como referencia para comparar estrategias de cuantizacion en pipelines de investigacion.
- Generacion de codigo asistida en entornos con restricciones de privacidad: al ejecutarse localmente sin llamadas a la nube, es apto para entornos donde el codigo no puede salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona mediciones de divergencia KL frente al modelo BF16 de referencia, sobre 9 ejecuciones y 48.600 tokens puntuados (16.200 de codigo, 16.200 agenticos, 16.200 de RAG), usando cache KV SJ-KVaRN de 4 bits en ambos casos:

| Modelo | Tamano tronco | Tabla N-gram | KLD medio | Coincidencia top token | KLD codigo | KLD agentico | KLD RAG |
|---|---:|---|---:|---:|---:|---:|---:|
| ATX 24 GB 1M 3.7 bpw (este repo) | 16,63 GB | 8 bits | 0,030 | 94,3% | 0,039 | 0,033 | 0,017 |
| ATX 24 GB 1M 3.7 bpw | 16,63 GB | 5 bits | 0,030 | 94,3% | 0,039 | 0,032 | 0,018 |
| ATX 24 GB 1M 3.7 bpw | 16,63 GB | 4 bits | 0,030 | 94,2% | 0,040 | no disponible | no disponible |

Impacto de la tabla N-gram frente a BF16: la version de 8 bits coincide hasta 2 cifras significativas (dentro de 0,0003 KLD); la de 5 bits queda a ~1% (0,0002 KLD); la de 4 bits anade entre +0,0004 y +0,0008 KLD.

## Requisitos de hardware

- VRAM para inferencia: las 42 capas cargan residentes en 19.531 MiB en una tarjeta de 24 GB, dejando 4.021 MiB bajo un techo de 23.552 MiB para la cache KV completa de 1M tokens y buffers de computo.
- GPU objetivo: RTX 3090 / 3090 Ti (familia Ampere, RTX 30-series). Los formatos de cuantizacion son especificos de Ampere.
- Compatibilidad con llama.cpp estandar: no; requiere llamAmpere v0.8.1 o superior (Linux y Windows).
- Almacenamiento adicional: la tabla N-gram externa ocupa 21,76 GB (8 bits), 15,36 GB (5 bits) o 11,52 GB (4 bits); por defecto llamAmpere la transmite bajo demanda desde SSD NVMe sin usar VRAM.
- Proyector multimodal opcional: `mmproj-Qwen4-35B-A3B-BF16.gguf` del repositorio de companions.
- Despliegue: llama-server de llamAmpere con API compatible OpenAI en `http://127.0.0.1:8080`; flags recomendados `-c 1048576 -np 1 -fa on -ctk sjkvarn4 -ctv sjkvarn4`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con DFlash 2 se activa automaticamente a `-np 1` cuando la VRAM lo permite.
- Nota de configuracion: si se usa la cabeza MTP integrada a contexto completo en lugar de DFlash 2, pasar `--spec-draft-ubatch 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw (este repo) | 35,9B totales / ~3B activos | 1.048.576 | 3,7 bpw GGUF propietario (llamAmpere) | Apache 2.0 | Hugging Face, requiere llamAmpere |
| Qwen/Qwen4-35B-A3B (modelo base) | 35,9B totales / ~3B activos | 1M (segun model card del cuantizado) | BF16 y formatos estandar | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF estandar de Qwen4-35B-A3B | 35,9B totales / ~3B activos | Limitado por VRAM disponible | Q4_K_M, Q5_K_M, etc. (llama.cpp) | Apache 2.0 | Hugging Face, llama.cpp estandar |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada. La ventaja diferencial de este repositorio es el ajuste a 24 GB con contexto completo de 1M, a costa de requerir un runtime no estandar.

## Limitaciones y advertencias

- Requiere llamAmpere v0.8.1 o superior; no carga en llama.cpp estandar, lo que limita la portabilidad y el soporte de la comunidad.
- Los formatos de cuantizacion estan disenados para GPU Ampere (RTX 30-series); el comportamiento en otras arquitecturas no esta documentado.
- La tabla N-gram de 20B por capa es obligatoria y se distribuye por separado; sin ella el modelo no funciona correctamente.
- Perdida de calidad medible frente a BF16: KLD medio de 0,030 y 94,3% de coincidencia de top token; la calidad en codigo es la mas afectada (KLD 0,039).
- La ventana de 1M tokens solo cabe con cache KV SJ-KVaRN de 4 bits y bajo un techo de VRAM ajustado; configuraciones distintas pueden provocar desbordamiento.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; verificar antes de desplegar en produccion multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, lo que desaconseja su uso en produccion sin pruebas propias.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones de cuantizacion y el runtime llamAmpere deben evaluarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-1M-3.7bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de companions (tabla N-gram y proyector multimodal): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
