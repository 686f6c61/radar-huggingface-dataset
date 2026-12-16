# cooler8/gpt-oss-120b-yejintuning12

## Resumen

`cooler8/gpt-oss-120b-yejintuning12` es un ajuste fino (fine-tune) del modelo `openai/gpt-oss-120b` de OpenAI, publicado por el usuario cooler8 en Hugging Face. El modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 116,8 mil millones de parámetros totales y 5,1 mil millones de parámetros activos, 36 capas y 128 expertos MoE por capa, con checkpoint nativo en formato MXFP4 de unos 60,77 GiB repartidos en 15 shards. La licencia es Apache-2.0.

El ajuste está orientado a razonamiento en coreano e inglés mediante destilación multi-profesor con datos verificados de modelos permisivos (Apache-2.0 y MIT). La innovación técnica declarada es una adaptación de router congelado (`lr_router = 0.0`) sobre los 4.608 expertos MoE nativos MXFP4, combinada con una fusión ortogonal de componentes de atención y sesgos de experto en una sola pasada de reempaquetado MXFP4 sin doble cuantización. El autor reporta mejoras en benchmarks coreanos como KoBALT, KMMLU-Pro, IFEval-Ko, CLIcK, Ko-MuSR y Com2-Ko frente a versiones anteriores de su propia serie.

El modelo está pensado para la pista K-AI Large Model (>30B) y se distribuye en safetensors con cuantización de 8 bits y formato MXFP4. Su relevancia radica en ser un ejemplo de ajuste fino de bajo coste sobre un MoE de frontera manteniendo la distribución de enrutamiento original, lo que reduce el riesgo de degradación en el formato Harmony nativo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 36 capas, 128 expertos por capa |
| Parametros totales | ~116.829B (según model card del autor) |
| Parametros activos | ~5.1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (checkpoint base), 8-bit (tag del repo) |
| Idiomas soportados | ko, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint MXFP4 en 15 shards, ~60.77 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-120b`, un transformer MoE con 36 capas y 128 expertos por capa, y conserva intactos los routers de todos los expertos (`lr_router = 0.0`) para mantener la distribución de enrutamiento original del modelo base. Sobre esa base se adaptan las proyecciones de atención en BF16, los sesgos de experto y los 4.608 expertos MoE nativos MXFP4 mediante una única pasada de reempaquetado MXFP4 en FP32, evitando el error de doble cuantización.

El entrenamiento combina destilación multi-profesor con profesores permisivos (Apache-2.0 y MIT): `ActionPower/ActionPower-ELLI-v3` (11.777 filas verificadas), `Qwen/Qwen3.5-397B-A17B-FP8` (2.107 filas verificadas) y anclas nativas del propio `gpt-oss-120b` en modo `@medium` con formato Harmony (7.095 filas, 33,8% del total). El pipeline incluye varias etapas de RLVR y optimización de política: CISPO, GSPO, Dr.GRPO, ReMix-RLVR v2, RECAP con bloqueo Ref-KL, POPO, forking de tokens de alta entropía (arXiv:2506.01939), OPSD, OPSDC, EOPD, SDPO y DASD. La etapa final realiza un transplante de componentes ortogonal (OrthGS para expertos, OrthSym para atención y sesgos) en FP32 y un reempaquetado único MXFP4.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento multi-paso con modo de pensamiento conciso (COPD) y etiquetas think.
- Cumplimiento del formato Harmony nativo del modelo base.
- Razonamiento matemático y STEM de varios pasos.
- Conocimiento lingüístico y cultural coreano (KoBALT, KMMLU, Com2-Ko).
- Instrucciones en coreano con métricas de IFEval-Ko y CLIcK.
- Razonamiento narrativo (Ko-MuSR) y marcadores múltiples (Multi-Marker-600).
- Capacidad de seguimiento de instrucciones estrictas y conformidad regulatoria en coreano.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano con cumplimiento de instrucciones medido por IFEval-Ko (0,9064 reportado), adecuado para asistentes de servicio al cliente en mercados coreanos.
- Generación de respuestas regulatorias y de licenciatura: los profesores de destilación cubren licenciatura y KMMLU, por lo que el modelo es útil para responder preguntas de exámenes profesionales coreanos con razonamiento explícito.
- Evaluación educativa en STEM: con Ko-MuSR (0,7453) y Com2-Ko (0,7120), puede emplearse en plataformas de tutoría que requieren razonamiento matemático y de ciencias en coreano.
- Análisis lingüístico coreano: su rendimiento en KoBALT (0,9857 de tasa final reportada) lo hace apto para tareas de corrección gramatical, análisis morfológico y evaluación de fluidez.
- Asistentes de razonamiento con formato Harmony: al conservar el formato Harmony nativo, puede integrarse en pipelines que esperan ese protocolo de mensajes sin reentrenamiento adicional.
- Generación de contenido cultural coreano: el profesor ELLI-v3 cubre cultura coreana, lo que permite tareas de redacción y divulgación cultural con matices locales.
- Investigación en destilación de MoE: el modelo sirve como referencia reproducible para estudiar adaptación de router congelado y fusión ortogonal de expertos en modelos MoE de gran escala.

## Benchmarks y rendimiento

El autor reporta resultados en su propio conjunto de evaluación `eval8` (8.209 ítems) y en benchmarks coreanos. No se han publicado resultados de benchmarks estándar independientes (MMLU, HumanEval, GSM8K) en la información disponible.

| Benchmark | Resultado reportado |
|---|---|
| kai7_strict | 0,6085 |
| kai7_mean4 | 0,6112 |
| KoBALT final_rate | 0,9857 (690/700) |
| KoBALT-700 | 0,4714 |
| IFEval-Ko | 0,9064 |
| KMMLU-Pro | 0,6145 |
| CLIcK | 0,7529 |
| Ko-MuSR | 0,7453 |
| Com2-Ko | 0,7120 |
| Multi-Marker-600 | 0,7067 |

Comparación con versiones previas de la misma serie según el autor: `yejintuning11` obtuvo kai7_strict 0,6077 y `base0` 0,5857, lo que supone +0,08%p y +2,28%p respectivamente. No se dispone de comparación con modelos externos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El checkpoint MXFP4 ocupa ~60,77 GiB en disco; la inferencia en MXFP4 requiere al menos esa huella de pesos más overhead de activaciones y KV cache, por lo que no cabe en GPUs de consumo.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del checkpoint (~60,77 GiB en MXFP4), se requiere hardware de clase servidor con al menos 80 GB de VRAM o despliegue multi-GPU.
- Cabe en GPU de consumo: no, según el tamaño del checkpoint.
- Opciones de despliegue: no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning12 | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b | ~116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-397B-A17B-FP8 | 397B totales / 17B activos | no disponible | Apache-2.0 | Hugging Face |
| zai-org/GLM-4.5-Air-FP8 | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita a los modelos citados en la model card como profesores o base. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado de forma independiente en la información disponible; los benchmarks reportados son del propio autor.
- Limitaciones de idioma: el modelo está orientado a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de `openai/gpt-oss-120b`, cuyas condiciones deben respetarse.
- Los resultados de benchmarks son autoinformados por el autor en su propio conjunto `eval8` y en benchmarks coreanos; no hay validación independiente.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El alcance del recuento de parámetros no está verificado según la información de Hugging Face.
- El checkpoint MXFP4 de ~60,77 GiB implica requisitos de hardware elevados y no es desplegable en GPUs de consumo.
- La model card contiene descripciones de técnicas de 2026 (OPSD, OPSDC, EOPD, SDPO, DASD) sin referencias verificables en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning12
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Profesor ActionPower-ELLI-v3: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Profesor Qwen3.5-397B-A17B-FP8: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Profesor AWAXIS-KR-31B: https://huggingface.co/Anserwise/AWAXIS-KR-31B
- Profesor GLM-4.5-Air-FP8: https://huggingface.co/zai-org/GLM-4.5-Air-FP8
- Paper CISPO: arXiv:2506.13585
- Paper GSPO: arXiv:2507.18071
- Paper Beyond the 80/20 Rule: arXiv:2506.01939
