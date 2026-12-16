# Aitherium/AitherApex-552B-1214-MixedV3-Hadamard

## Resumen

AitherApex-552B-1214-MixedV3-Hadamard es una cuantizacion de precision mixta en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, desarrollada por Aitherium. Se trata de una compresion sin poda (384/384 expertos enrutados por capa) que combina rotacion Fast Walsh-Hadamard por bloques de 128 elementos, planificacion global de precision mediante un problema de mochila multiple convexa (MCKP) con curva Zipf de tres niveles, y una tabla Engram cuantizada a 2,50 bits con PTQ2_A32. El resultado ocupa 249,43 GB en disco frente a los 514,57 GB del profesor en BF16, manteniendo una divergencia KL media de 0,0884 y un 88,28% de coincidencia Top-1 con el modelo original.

El modelo esta pensado para despliegue en entornos con 64 GB de RAM o mas, segun las etiquetas del repositorio, e incluye mejoras de E/S mediante io_uring y kernels CUDA propios (awzeal_deepseek_v4.cu). Su relevancia actual radica en que demuestra que es posible reducir a la mitad el espacio de disco de un modelo MoE de gran escala sin degradar significativamente la calidad, superando en todas las metricas de calidad a la cuantizacion Unsloth UD-IQ1_M con un tamano total ligeramente inferior (249,43 GB frente a 250,40 GB).

La arquitectura subyacente es un transformer MoE con 384 expertos enrutados por capa y 40 capas, con atencion MLA y expertos compartidos. El modelo solo soporta ingles y chino, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1-Flash-1214) con atencion MLA |
| Parametros totales | 552B (segun el nombre del modelo; no se detalla desglose en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion uso 512 tokens de contexto en 8 fragmentos) |
| Tipos de cuantizacion | MXFP4 nativo (10.704 expertos), PTQ2_A32 con H_128 (992 expertos), PTQ2_0 con H_128 (34.384 expertos), Q8_0 en atencion y expertos compartidos, BF16 en token_embd, PTQ2_A32 en tabla Engram |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE con 384 expertos enrutados por capa y 40 capas (L0..39). Aitherium aplica una cuantizacion post-entrenamiento (PTQ) de precision mixta sobre el modelo sin podar ningun experto. La planificacion de precision se realiza globalmente sobre los 46.080 expertos enrutados mediante un problema de mochila multiple convexa (MCKP) con curva Zipf de tres niveles (gamma = 0,85): los expertos mas activos (el 20% superior en L14 concentra el 49,6% de los tokens) se asignan a MXFP4 nativo sin perdida (10.704 expertos, aproximadamente el 55% del trafico de tokens), 992 expertos usan PTQ2_A32 con rotacion Hadamard, y 34.384 usan PTQ2_0 con rotacion Hadamard. No hay ningun experto en 1 bit.

La innovacion tecnica principal es la rotacion Fast Walsh-Hadamard fusionada en un warp (H_128, flag LB2_FLAG_HADAMARD_128 = 8) implementada en awzeal_deepseek_v4.cu, que iguala la varianza de valores atipicos en grupos de 128 elementos sin memoria compartida y con cancelacion DC exacta mediante q8_1.s = scale * sum(aq). Esto reduce el error L2 relativo de los expertos al 9,46% (PTQ2_A32) y al 11,60% (PTQ2_0). Ademas, la tabla Engram se cuantiza a 2,50 bits con PTQ2_A32 (40 B / 128, asimetrico 4 x g=32), ocupando 61,45 GB frente a los 208,90 GB de Q8_0, con solo +0,0013 de KLD adicional (0,2 sigma). La atencion MLA y los expertos compartidos de las 40 capas permanecen en Q8_0, y los embeddings en BF16.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y matemáticas (evaluado en dominios de pruebas matemáticas, física y lógica).
- Generacion de codigo en Python, CUDA, Rust, C y SQL.
- Soporte de tool calling y JSON para llamadas a funciones (evaluado en el corpus de evaluacion).
- Razonamiento multi-paso y agentes (inferido de la evaluacion en dominios de logica y tool-calling).
- Capacidad de contexto largo (etiqueta de evaluacion en log de contexto largo; longitud exacta no disponible).
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta Python, CUDA, Rust, C y SQL, y puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de pruebas, aprovechando su ventana de contexto (longitud no especificada) para manejar archivos completos.
- Atencion al cliente automatizada en ingles y chino: el modelo gestiona conversaciones multi-turno y tool calling, adecuado para entornos bilingues donde se requiera invocar APIs de backend.
- Razonamiento matematico y fisico: los benchmarks de evaluacion incluyen dominios de pruebas matematicas y fisica, lo que lo hace util para asistencia en investigacion y resolucion de problemas tecnicos.
- Generacion de consultas SQL y analisis de datos: el modelo ha sido evaluado en dominios de SQL y puede generar consultas complejas a partir de lenguaje natural.
- Procesamiento de documentacion tecnica bilingue: con soporte para chino tecnico e ingles, es adecuado para traduccion y resumen de documentacion tecnica entre ambos idiomas.
- Analisis de logs y redes Linux: la evaluacion incluye dominios de redes Linux y logs de contexto largo, util para diagnostico automatizado de infraestructura.
- Despliegue en entornos con 64 GB de RAM: gracias a la cuantizacion mixta y las optimizaciones de E/S con io_uring, es viable en estaciones de trabajo de gama alta sin GPU de datacenter.

## Benchmarks y rendimiento

Evaluacion sobre 2.040 posiciones de tokens puntuadas (8 fragmentos x 512 de contexto, segunda mitad puntuada) en un corpus de 12 dominios, usando la formula KLD de llama-perplexity con p_log_base > -16,0. El profesor BF16 tiene PPL = 5,4768.

| Modelo | Backbone | Tabla Engram | Disco total | PPL medio | KLD medio ± EE | Top-1 | Top-5 | NaNs |
|---|---|---|---|---|---|---|---|---|
| BF16 Teacher | 305,67 GB | Q8_0 (208,90 GB) | 514,57 GB | 5,4768 | 0,0000 | 100,00% | 100,00% | 0 |
| AitherApex-552B-1214-MixedV3-Hadamard (este repo) | 187,98 GB | PTQ2_A32 (61,45 GB) | 249,43 GB | 5,6435 | 0,0884 ± 0,0029 | 88,28% | 99,71% | 0 |
| Unsloth UD-IQ1_M (ablation Q8_0 Engram) | 139,81 GB | Q8_0 (208,90 GB) | 348,71 GB | 5,8731 | 0,1079 ± 0,0040 | 87,84% | no disponible | 0 |
| Unsloth UD-IQ1_M (headline <251 GB) | 139,81 GB | IQ4_NL (110,60 GB) | 250,40 GB | 5,8694 | 0,1093 ± 0,0040 | 87,45% | no disponible | 0 |
| AitherApex v3.0 (PTQ2_A32 uniforme, Q8_0 Engram) | 181,75 GB | Q8_0 (208,90 GB) | 390,66 GB | 5,8009 | 0,1199 ± 0,0045 | 85,98% | 98,68% | 0 |
| AitherApex v3.0 (PTQ2_A32 uniforme, PTQ2_A32 Engram) | 181,75 GB | PTQ2_A32 (61,45 GB) | 243,20 GB | 5,7970 | 0,1213 ± 0,0048 | 86,27% | 98,38% | 0 |
| Unsloth UD-IQ1_S (referencia externa) | 122,38 GB | IQ4_NL (110,60 GB) | 232,98 GB | 6,1663 | 0,1437 ± 0,0052 | 84,46% | no disponible | 0 |
| AitherApex-MixedImatrix-Full384 (v2) | 138,95 GB | IQ4_NL (110,60 GB) | 249,56 GB | 6,4583 | 0,2748 ± 0,0085 | 80,25% | 95,98% | 0 |
| AitherApex-PTQ1_0-Full384 (v1) | 127,64 GB | Q8_0 (208,90 GB) | 336,55 GB | 7,5497 | 0,4603 ± 0,0128 | 73,92% | 92,75% | 0 |

Percentiles KLD (mediana / p95 / p99) de este modelo: 0,0404 / 0,3245 / 0,6179. La degradacion de PPL respecto al profesor es de +0,1666 (factor 1,030x), frente a +0,3925 (1,072x) de Unsloth UD-IQ1_M.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 249,43 GB en disco; la memoria necesaria para inferencia completa depende de la implementacion y del offload, no disponible en la informacion proporcionada. La etiqueta 64gb-ram sugiere que el autor lo ha disenado para ejecutarse con 64 GB de RAM del sistema, probablemente con offload parcial a GPU.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, se requiere un entorno con al menos 250 GB de almacenamiento y memoria combinada GPU+RAM suficiente; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible; el tamano total de 249,43 GB excede la VRAM de cualquier GPU consumer individual, por lo que requeriria offload a RAM del sistema.
- Opciones de despliegue: el formato es GGUF, compatible con llama.cpp y Ollama. El autor menciona kernels CUDA propios (awzeal_deepseek_v4.cu) y optimizaciones de E/S con io_uring, lo que sugiere soporte en llama.cpp con parches especificos. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | Disco total | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AitherApex-552B-1214-MixedV3-Hadamard | 552B (MoE) | no disponible | 0,0884 | 249,43 GB | MIT | Hugging Face |
| Unsloth UD-IQ1_M (DeepSeek-V4.1-Flash-1214) | 552B (MoE) | no disponible | 0,1093 | 250,40 GB | MIT (heredada) | Hugging Face |
| Unsloth UD-IQ1_S (DeepSeek-V4.1-Flash-1214) | 552B (MoE) | no disponible | 0,1437 | 232,98 GB | MIT (heredada) | Hugging Face |
| AitherApex-MixedImatrix-Full384 (v2) | 552B (MoE) | no disponible | 0,2748 | 249,56 GB | MIT | Hugging Face |

La comparativa se limita a cuantizaciones del mismo modelo base DeepSeek-V4.1-Flash-1214, ya que no se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte documentado para otros idiomas.
- La longitud de contexto no esta especificada en la informacion disponible; la evaluacion se realizo con 512 tokens de contexto, lo que no permite confirmar el rendimiento en contextos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion introduce una divergencia KL de 0,0884 respecto al BF16, con un 11,72% de tokens donde el Top-1 difiere del profesor.
- La licencia MIT permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash-1214 puede tener condiciones adicionales no detalladas en la informacion proporcionada.
- El modelo requiere 249,43 GB de almacenamiento y, segun la etiqueta 64gb-ram, al menos 64 GB de RAM del sistema; no es desplegable en hardware consumer estandar sin offload.
- Las optimizaciones de E/S con io_uring y los kernels CUDA propios pueden requerir parches especificos de llama.cpp no incluidos en la distribucion estandar.
- No se han publicado datos sobre sesgos, seguridad o evaluaciones de alineacion en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-16) y el modelo base DeepSeek-V4.1-Flash-1214 son posteriores al conocimiento disponible; verificar la disponibilidad y el soporte de la comunidad antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior v2: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedImatrix-Full384
- Version anterior v1: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
