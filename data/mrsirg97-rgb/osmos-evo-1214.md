# mrsirg97-rgb/osmos-evo-1214

## Resumen

`osmos-evo-1214` es un paquete de cuantizacion GGUF nativo para `libosmos` del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer MoE de 748.000 millones de parametros totales con 16.000 millones activos y 1 millon de tokens de contexto, publicado bajo licencia MIT. El pack lo mantiene el usuario `mrsirg97-rgb` y se distribuye en dos variantes: `osmos-evo-1214` (154,85 GB, 2,23 bpw) y `osmos-evo-1214-s` (124,69 GB, 1,81 bpw), esta ultima pensada para equipos con 128 GB de memoria unificada como Strix Halo.

La cuantizacion se calibra directamente desde los pesos nativos MXFP4/FP8 del modelo base usando activaciones reales por experto, e incluye dos componentes compartidos: un Engram MXFP8 sin perdidas (202,76 GB) y un drafter DSpark de tres capas en `IQ2_XS` (4,68 GB) para decodificacion especulativa. Es relevante porque permite ejecutar localmente un MoE de casi 750B con contexto de 1M en hardware de consumo o estaciones de trabajo, algo imposible con los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | 748B |
| Parametros activos | 16B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ1_S, Q2_K, Q6_K, Q8_0, BF16, F32 (segun tensor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multishard: 6 shards en variante estandar, 5 en variante `-s`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (384 expertos enrutados) de 748B totales y 16B activos. La cuantizacion `osmos-evo-1214` aplica `IQ2_XXS` a los expertos enrutados de las capas 0-19, `gate/up` en `IQ2_XXS` y `down` en `Q2_K` para las capas 20-37, y `IQ2_XS`/`Q2_K` en las capas 38-39; los tensores densos (embeddings, `shexp`, atencion, `output`, `engram_kv`) se mantienen en `Q8_0`/`Q6_K`, con compresor/indexador en BF16 y normas/routers en F32.

La variante `-s` reduce los expertos a 38 tensores `IQ2_XXS` y 82 `IQ1_S`, calibrada sobre un corpus equilibrado de 393.000 tokens (WikiText-2, Wikipedia, FineWeb-Edu, codigo de sistemas y dialogos UltraChat/GSM8K/DSML) con encogimiento Empirical Bayes por experto. Ambas variantes comparten el Engram MXFP8 y el drafter DSpark `IQ2_XS` de tres capas, que habilita decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de largo contexto (hasta 1M tokens).
- Capacidad de codigo y matematicas heredada del modelo base (sin datos especificos de benchmarks en la informacion disponible).
- Decodificacion especulativa mediante el drafter DSpark incluido.
- Soporte de tool calling y agentes: la model card reporta metricas especificas de "Agent / Code" (KLD y Top-1) que indican evaluacion en tareas de agente y codigo.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Memoria externa mediante el componente Engram MXFP8 (202,76 GB).

## Casos de uso

- Inferencia local de un MoE de 748B en estaciones de trabajo: la variante `-s` (124,69 GB) cabe en equipos de 128 GB de memoria unificada como Strix Halo, permitiendo ejecutar el modelo sin GPU de datacenter.
- Analisis de documentos largos: con 1M de tokens de contexto, el modelo puede procesar libros completos, bases de codigo o expedientes extensos en una sola pasada.
- Agentes autonomos multi-paso: las metricas de "Agent" reportadas en la model card (Top-1 98,13% en la variante estandar) indican que el pack mantiene calidad para flujos de agente y tool calling.
- Generacion y revision de codigo: la evaluacion "Agent / Code" sugiere uso en pipelines de asistencia a programacion, con la ventaja de ejecucion local.
- Despliegue con decodificacion especulativa: el drafter DSpark incluido acelera la generacion en escenarios de baja latencia.
- Experimentacion en investigacion: permite estudiar el comportamiento de un MoE de 748B en hardware asequible, con dos niveles de calidad/compromiso (2,23 bpw y 1,81 bpw).
- Uso comercial: la licencia MIT del pack y del modelo base facilita la integracion en productos comerciales sin restricciones de licencia.

## Benchmarks y rendimiento

| Metrica | `osmos-evo-1214` (2,23 bpw) | `osmos-evo-1214-s` (1,81 bpw) | Referencia FP8/MXFP4 |
|---|---:|---:|---:|
| Tamano | 154,85 GB (144,2 GiB) | 124,69 GB (116,1 GiB) | n/a |
| Wiki10K KLD | 0,16011 ±0,00543 | 0,29257 ±0,00859 | 0 |
| Wiki10K Top-1 | 90,54% | 86,41% | n/a |
| Wiki10K PPL | 2,0370 | 2,3130 | 1,8408 |
| Agent/Code KLD | 0,02436 ±0,00281 | 0,03539 ±0,00331 | 0 |
| Agent Top-1 | 98,13% | 97,59% | n/a |
| Agent PPL | 1,3047 | 1,2809 | 1,3082 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Variante `osmos-evo-1214`: ~144,2 GiB de memoria para pesos (154,85 GB), mas el Engram MXFP8 de 202,76 GB si se usa el componente completo; requiere estacion de trabajo o servidor con 256 GB+ de RAM/VRAM.
- Variante `osmos-evo-1214-s`: ~116,1 GiB de pesos (124,69 GB), disenada explicitamente para equipos con 128 GB de memoria unificada (Strix Halo).
- GPU recomendadas: no especificadas; el pack esta orientado a `libosmos` y kernels GPU/NPU de tipo `IQ1_S`/`IQ2_XXS` en la variante `-s`.
- Cabe en GPU de consumo: no en GPUs de consumo estandar (24 GB); solo en configuraciones de memoria unificada de 128 GB o superiores.
- Opciones de despliegue: `libosmos` (runtime nativo del pack); compatibilidad con llama.cpp/Ollama/vLLM no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles; se menciona que la variante `-s` usa kernels de ruta rapida GPU/NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `osmos-evo-1214` | 748B (16B activos) | 1M | MIT | GGUF | 154,85 GB, 2,23 bpw |
| `osmos-evo-1214-s` | 748B (16B activos) | 1M | MIT | GGUF | 124,69 GB, 1,81 bpw, para 128 GB |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | 748B (16B activos) | 1M | MIT | MXFP4/FP8 | Pesos originales de referencia |

Alternativas de otros autores con el mismo tamano o tarea: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida medible: la variante `-s` empeora Wiki10K PPL de 1,8408 a 2,3130 y Top-1 de referencia a 86,41%; la variante estandar a 2,0370 y 90,54%.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas de seguridad o sesgos.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue fuera del ingles sin evaluacion previa.
- Requiere el runtime `libosmos`; la compatibilidad con otros motores (llama.cpp, Ollama, vLLM) no esta confirmada.
- El repositorio tiene 0 descargas y 1 like, con creacion en diciembre de 2026: ecosistema y soporte comunitario muy limitados.
- El Engram MXFP8 (202,76 GB) y el drafter (4,68 GB) son componentes adicionales que deben descargarse aparte de los shards principales.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base DeepSeek-V4.1-Flash-1214 antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrsirg97-rgb/osmos-evo-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
