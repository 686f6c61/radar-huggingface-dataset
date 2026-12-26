# frank8465/Swift-1.5-Qwen3.8-Flash-Next-GPTQ-W4A8-Radiance-AMD-R9700

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-GPTQ-W4A8-Radiance-AMD-R9700 es una cuantización GPTQ de 4 bits (W4A8) del modelo ukisai/Swift1.5-Qwen3.8-Flash-Next, publicada por frank8465 y empaquetada en el formato propietario `.rad` para el motor de inferencia radiance sobre GPUs AMD RDNA4 (`gfx1201`). El modelo base es un transformer de tipo MoE con visión, cabezal de decodificación especulativa MTP y una tabla PLE de n-gramas; el checkpoint BF16 ocupa 335,3 GiB y esta versión lo reduce a 113,7 GiB (2,95× de compresión).

La relevancia del artefacto es doble. Por un lado, demuestra que un MoE de gran tamaño puede servirse en hardware AMD de consumo profesional (dos Radeon AI PRO R9700) con un despliegue tensor-parallel de 2 vías y unos 190 tokens/s en decodificación con 44,5k de contexto. Por otro, documenta de forma inusualmente rigurosa el coste de la cuantización: con 10 millones de tokens de calibración (10× el estándar de 1M) y 24 expertos por capa protegidos en BF16, consigue una divergencia KL media de 0,01314 frente al BF16 y un 97,92 % de acuerdo top-1.

No es un modelo listo para `pip install transformers`: solo carga en radiance, y el repositorio arrastra la cadena de licencias del modelo raíz Qwen/Qwen3.8-Flash-Next (qwen-community-1.0) más la licencia del modelo base (swift-open-license-1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con vision, cabezal de decodificacion especulativa MTP y tabla PLE de n-gramas |
| Parametros totales | No disponible (49.152 expertos enrutados en el conjunto de capas del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 200.000 tokens (valor usado en la configuracion de referencia; `--max-model-len` se aplica estrictamente y no trunca prompts) |
| Tipos de cuantizacion | GPTQ 4-bit W4A8 (`w4nl64a8h`: pesos w4, codebook nl, activaciones a8) con act-order y damping 0,05; tronco y lm_head en int8; mezclas HC en fp8; tabla PLE de n-gramas en fp8 de escala fija; 24 expertos por capa protegidos en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | swift-open-license-1.0 (hereda la del modelo base; el modelo raiz Qwen/Qwen3.8-Flash-Next aplica qwen-community-1.0 con sus terminos de uso aceptable) |
| Formato de pesos | `.rad` (radiance); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE de gran escala con capacidades de visión, un cabezal MTP (multi-token prediction) que habilita decodificación especulativa y una tabla PLE de n-gramas que se pinnea en RAM. Esta versión no entrena el modelo: cuantiza el checkpoint BF16 con GPTQ siguiendo la regla de cuantización de 4 bits sobre los 49.152 expertos enrutados y protege 24 expertos por capa en BF16 completo, seleccionados a partir de la participación energética de los Grams de calibración (RADGRAM2). El plugin de radiance solo admite una codificación por tabla de experto, por lo que la protección es a nivel de experto completo, sin particiones por matriz.

La calibración es el punto diferenciador: 10.000.000 de tokens capturados sirviendo el checkpoint BF16 (motor 1.2.0, variables `RADIANCE_CALIB_DIR` y `RADIANCE_CALIB_TOKENS`) sobre tráfico mixto de código, prosa y herramientas, diez veces el pase habitual de 1M tokens. El corpus está publicado y anonimizado. Frente a la cuantización alternativa del mismo checkpoint firmada por el autor del motor, esta receta gasta 55,6 MiB más (+0,048 % de tamaño) y obtiene una KL media 6× menor (0,0131 frente a 0,0789), con un acuerdo top-1 del 97,9 % frente al 92,9 %.

## Capacidades

- Generación de texto en inglés con ventana de contexto de hasta 200.000 tokens.
- Razonamiento y generación de código: el corpus de calibración cubre tráfico mixto de código, prosa y herramientas, y la plantilla de chat Froggeric v22.5 está incluida en `scripts/`.
- Capacidades de visión: el modelo base declara el tag `vision` y se conserva en la cuantización.
- Decodificación especulativa mediante el cabezal MTP embebido en el archivo `.rad`, activable con `--num-speculative-tokens` (2 en la configuración de referencia).
- Soporte de n-gramas (tabla PLE) con 47,7 GiB colocables en RAM (`--ngram-placement ram`).
- El modelo base declara tráfico de herramientas (*tool traffic*) en su corpus de calibración; la model card no detalla por separado capacidades de *function calling* ni de agentes multi-paso.
- Bilingüismo: no disponible; el único idioma declarado es inglés.

## Casos de uso

- Inferencia de código a gran escala sobre GPUs AMD: el MoE cuantizado a W4A8 permite servir un modelo de 335 GiB BF16 en dos Radeon AI PRO R9700 con ~190 tokens/s de decodificación y 44,5k de contexto, un perfil diagnósticos de evaluación de modelos grandes sin acceso a H100.
- Aplicaciones con contexto muy largo (hasta 200.000 tokens): el motor no trunca prompts y aplica el límite de forma estricta, lo que sirve para análisis de documentos extensos o revisiones de código con historial completo; el presupuesto de KV debe calcularse con `--vram-kv-mib`.
- Evaluación y auditoría de cuantizaciones: el repositorio incluye el gate JSON con 50.235 posiciones puntuadas, el censo de encodings de radiance y las scripts de derivación de expertos protegidos, útiles como referencia metodológica para quien evalúe cómo degrada un MoE al cuantizarlo.
- Despliegue con decodificación especulativa en producción: el cabezal MTP empaquetado permite activar `--num-speculative-tokens 2` para aumentar el throughput en tareas de generación repetitiva, sin cargar un modelo draft adicional.
- Investigación de cuantización W4A8 en arquitecturas MoE: la receta publicada (10M tokens, 24 expertos protegidos por capa, KL 0,01314) documenta el compromiso entre precisión y tamaño de forma reproducible.
- Demostración de inferencia en clústeres pequeños de GPUs de consumo profesional: con TP=2 y `--tp-wire wht6`, el despliegue demuestra el equilibrio entre expertos en pool de host paginado (40.960 MiB) y caché en VRAM (26.071 MiB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí documenta métricas de fidelidad frente al BF16 de referencia, medidas en el mismo pin del motor (forma de producción, MNBT 2048, KV fp8) sobre 50.235 posiciones de un conjunto disjunto del de calibración:

| Métrica | Valor |
|---|---|
| Divergencia KL media | 0,01314 (umbral del gate: 0,03) |
| Acuerdo top-1 | 97,92 % |
| Razón de perplejidad | 1,0052 |
| Repetición del gate a MNBT 3072 | Δ ≈ 0,0015 (banda de ruido por orden de coma flotante) |
| Rendimiento en 2× Radeon AI PRO R9700 (TP=2) | ~190 t/s de decodificación con 44,5k de contexto |

## Requisitos de hardware

- VRAM estimada: la configuración de referencia usa 26.071 MiB de VRAM para pesos y 3.543 MiB para KV, con el resto de expertos en un pool de host paginado de 40.960 MiB (`--placement expert_tiered`). Presupuesto total de RAM: ~132 GiB pinneados (`LimitMEMLOCK=infinity`), de los cuales 47,7 GiB corresponden a la tabla PLE de n-gramas.
- Hardware probado: 2× Radeon AI PRO R9700 (RDNA4, `gfx1201`), TP=2, con `--tp-wire wht6`.
- GPUs recomendadas: Radeon AI PRO R9700 por ser el entorno validado; otras GPUs RDNA4 con extensión de gfx1201 serían el objetivo declarado, aunque no se documentan pruebas fuera de la configuración citada.
- ¿Cabe en GPU de consumo? No hay datos publicados para RTX 4090 u otras GPUs; el requisito de 47,7 GiB solo para la tabla PLE y de 132 GiB de RAM pinneada descarta una única GPU de consumo en el plan expuesto.
- Opciones de despliegue: exclusivamente el motor radiance 1.0.13, por digest de contenedor `stilldeadcode/radiance@sha256:4c3f484564bb2872784e46b0a59cbd71becc9c1e746e301a3596ffae253c322e`, mediante `podman` con `--device /dev/kfd --device /dev/dri` y `--group-add keep-groups`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: ~190 tokens/s de decodificación en la configuración validada con 44,5k de contexto y `--num-speculative-tokens 2`. `--max-num-batched-tokens 2048` es una restricción del kernel para w4 paginado en disco, no un parámetro de ajuste; máximo de secuencias concurrentes: 3 en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Calibración | KL media vs BF16 | Licencia |
|---|---|---|---|---|---|
| Este repositorio (`frank8465/...-Radiance-AMD-R9700`) | 122.071.973.888 B (113,69 GiB) | `.rad` (radiance) | 10M tokens, 24 expertos BF16 por capa | 0,0131 (top-1 97,92 %) | swift-open-license-1.0 / qwen-community-1.0 |
| StillDeadcode/swift1.5-qwen3.8-next-flash-fp8-iq4r-moe | 122.013.646.848 B | radiance | 1M tokens, 16 expertos BF16 por capa | 0,0789 (top-1 92,9 %) | heredada del base |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (BF16) | 335,3 GiB | safetensors | referencia | 0 | swift-open-license-1.0 |

El tercer modelo de la comparativa es el propio checkpoint sin cuantizar, incluido como referencia de tamaño y precisión. No se detallan alternativas en GGUF o en ecosistemas distintos de radiance en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card solo declara licencia y corpus.
- Riesgo de alucinación: el modelo raíz aplica la lista de usos aceptables de qwen-community-1.0; la ficha no documenta tasas de alucinación. La cuantización introduce una divergencia KL de 0,01314 respecto al BF16, con 97,92 % de acuerdo top-1, pero no se reportan evaluaciones de seguridad ni de robustez.
- Idioma: el único idioma declarado es inglés (`en`); no hay evidencia de comportamiento en castellano.
- Licencias: la cuantización hereda swift-open-license-1.0 del modelo base y arrastra los términos de uso aceptable qwen-community-1.0 del modelo raíz. Antes de uso comercial hay que revisar ambos; el uso aceptable no queda cubierto por esta ficha.
- Compatibilidad: el formato `.rad` solo carga en radiance. Al pin vigente 1.0.13 del motor debe coincidir con el digest de SHA256 del archivo (`09dd9306e859f5343d9cb77ee6736636ab9df50f3ed2153350dfbb35be5e6948`); no es portable a GGUF, safetensors ni a otros motores.
- Restricciones operativas: la configuración exige ~132 GiB de RAM pinneada, `--max-num-batched-tokens 2048` como ley del kernel para w4 paginado en disco, un máximo de 3 secuencias y el uso de `--override-chat-template` con la plantilla Froggeric v22.5 incluida en el repositorio. `--max-model-len` se aplica de forma estricta.
- Incertidumbre sobre el número de parámetros: la model card no publica parámetros totales ni activos, aunque sí el número de expertos enrutados (49.152) y el tamaño de archivo.
- Hardware: no hay datos de rendimiento fuera de la configuración de 2× Radeon AI PRO R9700; no se debe asumir un rendimiento equivalente en otras GPUs AMD o en NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frank8465/Swift-1.5-Qwen3.8-Flash-Next-GPTQ-W4A8-Radiance-AMD-R9700
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Cuantización alternativa del autor del motor: https://huggingface.co/StillDeadcode/swift1.5-qwen3.8-next-flash-fp8-iq4r-moe
- Motor radiance: https://github.com/StillDeadcode/radiance
- Corpus de calibración y evaluación: https://huggingface.co/datasets/frank8465/swift15-gptq-w4-calib-corpus
- Modelo raíz de la cadena de licencias: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
