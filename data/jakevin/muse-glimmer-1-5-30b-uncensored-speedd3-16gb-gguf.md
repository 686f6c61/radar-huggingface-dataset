# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF es una cuantización GGUF de precisión mixta, publicada por Jakevin, del modelo base Muse-Glimmer-1.5-30B de Meta en su edición "Uncensored" (abliterada). Pertenece a una colección de cuatro niveles de cuantización bajo el esquema propietario Speed-D3, y este nivel de 16 GB es el recomendado por el autor como opción equilibrada ("balanced default", versión v3). El modelo original es un transformador denso multimodal (texto e imagen) de 27,85 mil millones de parámetros, y esta variante está optimizada para ejecutarse en hardware de consumo mediante llama.cpp.

El valor diferencial de esta ficha técnica reside en el método de cuantización: en lugar de aplicar un formato uniforme (como IQ4_XS en todo el modelo), Speed-D3 asigna distintos formatos de cuantización por tensor según su sensibilidad, usando una matriz de importancia (imatrix) multi-dominio en inglés, chino y código. El resultado, según las mediciones del autor, supera a las cuantizaciones uniformes equivalentes en perplexity y divergencia KL frente a la referencia BF16, manteniendo además velocidades de decodificación competitivas.

Es relevante ahora porque combina tres elementos poco habituales en un mismo repositorio: capacidades vision-language (image-text-to-text), pesos sin restricciones de seguridad (abliterated) y una receta de cuantización documentada y verificada con métricas held-out. El repositorio incluye el GGUF del modelo, el proyector multimodal sin cuantizar en BF16 y el archivo exacto de reglas de cuantización, listo para lanzar con `llama-server -hf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador denso (52 capas, GQA 32Q/2KV, head_dim=128, hidden=6656, ffn=19968, vocab=202048) con proyector multimodal |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ventana de atención deslizante de 2048 en capas sliding) |
| Tipos de cuantizacion | Speed-D3 mixto: iq3_s (32 unidades), iq4_xs (27), q4_k (18), q5_k (27); embed=q4_k, head=q6_k, attn_k/attn_v=q8_0, norms=f32; mmproj en BF16 |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16), con mmproj BF16 separado |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un transformador denso de 27,85 mil millones de parámetros con 52 capas. Su patrón de atención es híbrido en proporción 3:1: tres capas de atención deslizante (`sliding_attention`) con ventana de 2048 tokens y RoPE, seguidas de una capa de atención completa (`full_attention`) sin codificación posicional (NoPE). Usa agrupación de consultas GQA con 32 cabezas de consulta y 2 de clave-valor, dimensiones ocultas de 6656, FFN de 19968, RMSNorm centrado, vocabulario de 202.048 tokens y `final_logit_softcapping=20.0`. Sobre esta base se ha fusionado un LoRA "uncensored" que aplica una abliteración de la dirección de rechazo (rank-1 refusal-direction ablation), idéntica a la del repositorio de AtomicChat.

Sobre el entrenamiento del modelo base no hay datos publicados en la ficha (número de tokens, composición del dataset o uso de RLHF/DPO: no disponible). Lo que sí está documentado es el proceso de cuantización: se empleó una matriz de importancia multi-dominio combinando 9.577 fragmentos de AtomicChat con 40 fragmentos de chino y 40 de código, estrictamente disjuntos del conjunto de evaluación held-out. La receta de cuantización consta de 731 reglas ancladas en el archivo `tensor_types/speed_d3_16gb.types`, con verificación `--dry-run` de 0 fallbacks, cuantizando directamente desde BF16. Los tensores `attn_k` y `attn_v` están fijados a q8_0 (104 tensores) y todos los pesos de normalización a f32 (313 tensores), por su alta sensibilidad. La ficha también menciona compatibilidad con decodificación especulativa (tags `dflash` y `dflash2`), aunque sin detalles de configuración.

## Capacidades

- Generacion de texto conversacional en ingles y chino (pipeline conversational).
- Comprension de imagenes: pipeline image-text-to-text, con proyector multimodal BF16 incluido; verificado con `llama-mtmd-cli --jinja` sobre pruebas de colores, formas y texto en imagen.
- Ejecucion local via llama.cpp, incluido `llama-server` con lanzamiento directo `llama-server -hf`.
- Compatibilidad con decodificacion especulativa (tags dflash/dflash2), sin detalles publicados.
- Pesos sin restricciones de seguridad (abliterated): no aplica rechazos tipicos de alineacion, lo que habilita usos no filtrados.
- Soporte de tool calling, agentes o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Chatbot local sin filtros en ingles o chino: al estar abliterated y ser conversacional, permite despliegues donde el usuario controla completamente la politica de contenido, ejecutandose offline con llama.cpp.
- Analisis de imagenes en local: con el mmproj BF16 incluido, se puede describir, preguntar y razonar sobre imagenes desde un portatil o escritorio sin depender de APIs externas.
- Ejecucion en portatiles Apple Silicon de 16-24 GB: el GGUF de 15,2 GB mas el proyector de 3,9 GB cabe en un Mac con 24 GB de memoria unificada, con 11,35 tok/s de generacion medidos en un M4 Pro.
- Investigacion sobre cuantizacion: la receta exacta de 731 reglas, el imatrix multi-dominio y las metricas held-out la hacen util como referencia reproducible para estudios de precision mixta.
- Bilingüe EN/ZH en entornos con recursos limitados: las metricas muestran degradacion baja tambien en chino (ΔPPL +0,1231), util para aplicaciones que mezclan ambos idiomas.
- Experimentacion con decodificacion especulativa: los tags dflash/dflash2 indican preparacion para acelerar la inferencia con modelos borrador, aunque la configuracion concreta no esta documentada.

## Benchmarks y rendimiento

No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica una evaluacion held-out de perplexity y divergencia KL frente a la referencia BF16 exacta, medida con llama.cpp commit `d01252f` en un Apple M4 Pro de 64 GB (`-ngl 30` para la referencia BF16):

| Modelo | Tamano (GB) | EN PPL | EN ΔPPL | EN KLD | EN Top-1 | ZH PPL | ZH ΔPPL | ZH KLD | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SpeedD3-20GB | 19,499 | 7,4232 | +0,0153 | 0,00501 | 97,06% | 6,3738 | +0,0139 | 0,00589 | 97,22% | 97,35 | 9,58 |
| **SpeedD3-16GB (esta ficha)** | 15,199 | 7,5010 | +0,0931 | 0,02312 | 93,69% | 6,4829 | +0,1231 | 0,03151 | 92,63% | 101,15 | 11,35 |
| Uniform-IQ4_XS (baseline) | 15,218 | 7,5561 | +0,1481 | 0,02285 | 94,20% | 6,5186 | +0,1587 | 0,02987 | 93,22% | 105,99 | 12,90 |
| SpeedD3-12GB | 12,500 | 7,7407 | +0,3328 | 0,06221 | 90,55% | 6,7652 | +0,4054 | 0,08328 | 88,51% | 105,07 | 12,56 |
| SpeedD3-10GB | 9,800 | 8,4620 | +1,0541 | 0,17249 | 83,90% | 7,5405 | +1,1807 | 0,23348 | 80,75% | 105,56 | 13,08 |

Referencia BF16: EN PPL 7,4212 / ZH PPL 6,3598. El nivel 16 GB supera al baseline uniforme IQ4_XS en ΔPPL (EN y ZH) a cambio de una ligera perdida de throughput (11,35 frente a 12,90 tok/s en tg128). Tambien se reporta que la version v3 del recipe mejora la velocidad de decodificacion en Metal de 9,44 a 11,35 tok/s al eliminar q3_k. Las velocidades corresponden a Apple M4 Pro; no hay mediciones en GPUs NVIDIA.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF del modelo ocupa 15,199 GB y el mmproj BF16 otros 3,853 GB (19,051 GB de descarga total). Para inferencia solo texto, se necesita al menos 16 GB de VRAM o memoria unificada; con vision, alrededor de 20 GB.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cargar modelo y proyector completo; con 16 GB (RTX 4060 Ti 16GB, RTX 4080) cabe el modelo solo texto con offload parcial.
- Consumer GPUs: si cabe en tarjetas de 24 GB con todo cargado; en 16 GB solo con parte del modelo en CPU/RAM. En Apple Silicon, verificado en M4 Pro 64 GB; viable en Macs de 24 GB para uso solo texto.
- Despliegue: llama.cpp (requisito principal), con lanzamiento directo `llama-server -hf Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF`; tambien `llama-mtmd-cli` para vision. Ollama, vLLM o TGI: no disponible (GGUF de llama.cpp).
- Rendimiento medido: pp512 de 101,15 tok/s y tg128 de 11,35 tok/s en Apple M4 Pro; en GPUs NVIDIA no hay mediciones publicadas, aunque se espera un throughput superior al de las cuantizaciones uniformes equivalentes solo en Apple (en Metal), no necesariamente en CUDA.

## Comparativa con modelos similares

Comparativa con los otros niveles de la misma coleccion Speed-D3 y con el baseline uniforme equivalente:

| Modelo | Tamano (GB) | EN ΔPPL | EN Top-1 | tg128 (tok/s) | Licencia |
|---|---:|---:|---:|---:|---|
| SpeedD3-16GB (esta ficha) | 15,199 | +0,0931 | 93,69% | 11,35 | Apache 2.0 |
| SpeedD3-20GB | 19,499 | +0,0153 | 97,06% | 9,58 | Apache 2.0 |
| SpeedD3-12GB | 12,500 | +0,3328 | 90,55% | 12,56 | Apache 2.0 |
| Uniform-IQ4_XS | 15,218 | +0,1481 | 94,20% | 12,90 | Apache 2.0 |

Como alternativas de otros fabricantes con capacidades vision-language y tamano similar (~30 B) no hay datos comparativos publicados en la informacion disponible. El propio repositorio referencia la version original de AtomicChat (Muse-Glimmer-1.5-30B-Uncensored-GGUF), de la que esta cuantizacion replica la abliteracion rank-1.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se ha eliminado deliberadamente la direccion de rechazo, por lo que puede generar contenido perjudicial sin las salvaguardas habituales. Es responsabilidad del operador implantar filtros propios antes de cualquier despliegue publico.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion ni benchmarks de veracidad; al tratarse de una cuantizacion, la degradacion respecto al modelo base es medible (Top-1 del 93,69% en EN) pero el comportamiento del modelo base es desconocido.
- Idiomas limitados: solo ingles y chino estan documentados; el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: la ventana de atencion deslizante es de 2048 tokens en las capas sliding; la longitud de contexto efectiva total no esta publicada, lo que limita su uso en tareas de contexto muy largo.
- Rendimiento: las metricas de velocidad provienen exclusivamente de Apple M4 Pro con Metal; no hay datos para CUDA ni para otros backends.
- Licencia Apache 2.0: permite uso comercial, pero los terminos aplican al modelo base de Meta y a esta cuantizacion; conviene revisar cualquier restriccion adicional de Meta sobre el modelo original.
- Dependencia de llama.cpp: las metricas y el recipe estan verificados con un commit concreto (`d01252f`); versiones distintas pueden dar resultados diferentes, especialmente en el grafo multimodal.

## Enlaces

- Repositorio de la ficha: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version Uncensored original (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Coleccion completa Speed-D3 Uncensored: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Nivel 20 GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF
- Nivel 12 GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF
