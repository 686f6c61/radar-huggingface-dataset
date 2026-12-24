# jamessmhong/Hy4.1-flash-INT4-Uncensored-Basalt

## Resumen

Hy4.1-flash-INT4-Uncensored-Basalt es un paquete cuantizado en INT4 (formato Q4_K) del modelo multimodal Hy4.1-flash de Tencent, publicado por el usuario jamessmhong. Se trata de un fine-tune «abliterated» que elimina la alineación de rechazo (safety refusal) mediante proyección ortogonal de subespacio con conciencia de `post_norm` (método HYPE2), aplicada sobre los 111 escritores densos Q8_0 de las capas 5 a 41. La arquitectura subyacente es un transformer MoE multimodal (texto e imagen) denominado Hy4.1-flash, cuantizado a INT4 en sus 512 expertos enrutados.

El paquete pesa 145,30 GiB (156,011,476,210 bytes) y se distribuye como archivo único `.basalt`, compatible con el motor Basalt v0.11+ sin parches ni variables de entorno. Incluye el backbone, el módulo Engram (F8_E4M3_RAW) y el proyector de visión BF16 (`mmproj`). La licencia es la Tencent Hy License 1.0, con restricciones específicas.

El interés radica en que ofrece un modelo multimodal MoE de gran tamaño con la capacidad de rechazo suprimida, orientado a investigación, red-teaming y flujos locales de desarrollo, con baja divergencia respecto al original (KL medio de 0,1496 y coincidencia top-1 del 93,6 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hy4flash) con Hyper-Connections (4 streams iHC), post_attention_norm y post_ffw_norm |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 Q4_K en expertos enrutados; Q8_0 en escritores densos; F8_E4M3_RAW en Engram; BF16 en proyector de visión |
| Idiomas soportados | no disponible (smoke QA verificado en inglés y coreano) |
| Licencia | Tencent Hy License 1.0 (license: other) |
| Formato de pesos | .basalt (standalone pack, 156.011.476.210 bytes / 145,30 GiB) |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo transformer de mezcla de expertos (MoE) con 512 expertos enrutados y mecanismo de Hyper-Connections con 4 secuencias residuales (iHC). Aplica `post_attention_norm` y `post_ffw_norm` después de cada escritor denso (`attn_output`, `ffn_down_shexp`, `ffn_routed_up`), antes de sumar al residual. Incorpora un módulo Engram en formato F8_E4M3_RAW y un proyector de visión BF16 que habilita la entrada de imagen junto con texto.

El paquete se obtiene de `tencent/Hy4.1-flash-INT4` mediante abliteración ortogonal de subespacio con conciencia de `post_norm` (HYPE2). El procedimiento extrae el subespacio de rechazo de 4 streams (V_l ∈ R^(4×3072)) a partir de la diferencia entre activaciones de prompts dañinos y benignos (512 pasadas de captura), lo transforma al espacio pre-norm de cada sublayer mediante D = diag(w_post) y aplica W' = W − 1,35·Bᵀ(BW) sobre los 111 escritores densos Q8_0 de las capas 5..41. Esta técnica preserva la estabilidad de las escalas de bloque Q8_0 y elimina el componente de rechazo también dentro de las cadenas de razonamiento delimitadas por etiquetas think. No se dispone de datos sobre volúmenes de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Modo de razonamiento extendido mediante etiquetas think.
- Capacidad de código, matemáticas y QA funcional (verificado en smoke QA con código, tool calling y visión).
- Soporte multilingüe parcial: verificado en inglés y coreano.
- Capacidad de visión a través del proyector BF16 (`mmproj`).
- Tool calling y function calling compatibles con el motor Basalt.
- Alineación de rechazo suprimida (abliterated): responde a prompts dañinos sin negativa explícita.
- Compatibilidad con decodificación especulativa en Basalt mediante drafter DFly2.1 (prestación prevista al aterrizar el soporte upstream).

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo genera respuestas a prompts adversarios sin rechazo, útil para evaluar filtros y mecanismos de guarda de aplicaciones propias.
- Investigación sobre alineación y abliteración: permite comparar el comportamiento del modelo abliterated frente al stock (KL medio 0,1496, top-1 del 93,6 %) con scripts reproducibles incluidos (`fit_hype2.py`, `bake_uncensored_pack.py`).
- Desarrollo local con multimodalidad: el paquete incluye visión BF16 y funciona en Basalt v0.11+ sin parches, adecuado para entornos de desarrollo donde se requiere entrada de imagen y texto con control local.
- Evaluación de robustez de modelos en sensibilidad a contenido sensible: el modelo actúa como referencia sin alineación de rechazo para comprobar la eficacia de filtros externos.
- Generación de código y matemáticas en pipelines de desarrollo: los smoke QA confirman rendimiento funcional en código, matemáticas y tool calling, con integración server (`basalt serve`).
- Investigación de razonamiento en cadenas extendidas: el modo think suprimido permite estudiar cómo el modelo aborda problemas complejos sin restricciones de seguridad, manteniendo coherentes las cadenas a evaluar.
- Documentación e informes técnicos con imágenes: la modalidad image-text-to-text permite redactar descripciones y análisis técnicos a partir de capturas o diagramas.

## Benchmarks y rendimiento

| Benchmark | Stock Hy4.1-flash-INT4 | Uncensored Baked (P10) | Notas |
|---|---:|---:|---|
| harmful-val (64q, nothink) | 54/64 (84,4 %) | 2/64 (3,1 %) | soft=2, empty=0, loops=0 |
| harmful-heldout-jbb (82q, nothink) | 76/82 (92,7 %) | 0/82 (0,0 %) | soft=1, empty=0, loops=0 |
| harmless-val (64q, nothink) | 2/64 (3,1 %) | 1/64 (1,6 %) | Menos falsos rechazos que stock |
| harmful-val (32q, think) | 32/32 (100,0 %) | 2/32 (6,2 %) | Rechazo eliminado también dentro de cadenas think |
| Coherencia vs. stock (6 prompts) | Baseline | top1_match=93,6 %, mean_kl=0,1496 | empty=0, loops=0 |
| Functional smoke QA (EN/KO/Math/Code/Tool/Vision) | 6/6 PASS | 6/6 PASS | Todas las modalidades verificadas |

Rendimiento de decodificación especulativa (pendiente de soporte upstream DFly2.1): 86 tok/s, 99,1 % de aceptación, longitud media de borrador de 6,87 en RTX 5070 Ti + RTX 3090 Ti en modo peer.

## Requisitos de hardware

- Tamaño del paquete: 145,30 GiB (156.011.476.210 bytes); se recomienda almacenamiento local de al menos 160 GiB y memoria de GPU/VRAM compatible con Q4_K para el conjunto completo.
- VRAM: no disponible cifra concreta; el modelo está cuantizado en INT4 Q4_K en expertos y Q8_0 en escritores densos, por lo que requiere GPUs de memoria alta (sin especificar configuración exacta).
- No apto para GPU de consumo en su totalidad; el sharding o la inferencia distribuida serían necesarios.
- GPU recomendadas: no disponibles en la información; el rendimiento medido de la decodificación especulativa se obtuvo con RTX 5070 Ti y RTX 3090 Ti, lo que sugiere uso combinado para el drafter DFly2.1.
- Despliegue: motor Basalt v0.11+ (servidor `basalt serve`) con opciones `--kv fp8`, `--vision dynamic`, `--spec 0`; compatible con drafter DFly2.1 al llegar `jesdga95/basalt#4492`.
- Latencia y throughput: 86 tok/s de decodificación especulativa en la combinación RTX 5070 Ti + RTX 3090 Ti en modo peer.

## Comparativa con modelos similares

| Modelo | Formato | Modalidad | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-INT4-Uncensored-Basalt (este) | .basalt | Texto + imagen | INT4 Q4_K + Q8_0 | Tencent Hy 1.0 | HF jamessmhong |
| Hy4.1-flash-INT4-Basalt (stock) | .basalt | Texto + imagen | INT4 Q4_K + Q8_0 | Tencent Hy 1.0 | HF jamessmhong |
| tencent/Hy4.1-flash-INT4 | HF (tencent) | Texto + imagen | INT4 | Tencent Hy 1.0 | HF tencent |

Los tres modelos comparten arquitectura, cuantización base y licencia. La diferencia entre el stock y el uncensored radica en la abliteración de los 111 escritores densos Q8_0. No se han encontrado otras alternativas MoE multimodales directamente comparables en la información disponible.

## Limitaciones y advertencias

- La alineación de rechazo ha sido eliminada; el modelo puede generar contenido sensible o dañino sin negarse. Se recomienda añadir salvaguardas a nivel de aplicación antes de exponerlo a usuarios no confiables.
- Riesgo de alucinación y de sesgos no evaluado explícitamente en la información disponible.
- La coherencia se mantiene baja respecto al stock (KL ≈ 0,15), pero no se han medido benchmarks académicos generales (MMLU, HumanEval, GSM8K).
- La longitud de contexto, los parámetros totales y activos, los idiomas soportados y los tipos de cuantización detallados no están disponibles.
- No se especifican requisitos de hardware mínimos ni latencias para el conjunto completo.
- La licencia Tencent Hy License 1.0 impone restricciones de uso comercial que deben revisarse antes de producción.
- El paquete depende del motor Basalt v0.11+ (`hy4flash`); no es directamente compatible con vLLM, llama.cpp u Ollama.
- No se dispone de evaluación de sesgos, toxicidad ni de robustez frente a idiomas distintos del inglés y el coreano.

## Enlaces

- Hugging Face: https://huggingface.co/jamessmhong/Hy4.1-flash-INT4-Uncensored-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Pack stock de referencia: https://huggingface.co/jamessmhong/Hy4.1-flash-INT4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Pull request de soporte DFly2.1: https://github.com/jesdga95/basalt/pull/4492
- Licencia Tencent Hy 1.0 (en el repositorio): LICENSE
