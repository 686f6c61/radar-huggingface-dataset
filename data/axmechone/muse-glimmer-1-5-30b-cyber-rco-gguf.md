# axmechone/Muse-Glimmer-1.5-30B-cyber-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-cyber-RCO-GGUF es una cuantizacion GGUF del modelo Muse-Glimmer-1.5-30B-cyber, publicado por el usuario axmechone. Se trata de un derivado "abliterated" (con eliminacion de mecanismos de rechazo) del modelo base meta-models/Muse-Glimmer-1.5-30B, orientado a consultas de ciberseguridad ofensiva y defensiva, con cuantizaciones IQ3_XXS e IQ2_XXS generadas mediante imatrix y una asignacion de tipos por tensor personalizada.

El modelo completo tiene 27.854.794.240 parametros (segun metadatos del Hub) y 52 capas. El autor reporta que la ablacion de rechazos reduce las negativas en el conjunto HarmBench de ciberseguridad de 8/8 a 0/8 (Q6_K) o a 1/8 (IQ3_XXS), manteniendo un rendimiento alto en benchmarks de capacidad (cybermetric 0.930, MMLU 0.888 en IQ3_XXS). Es relevante ahora porque ofrece una variante compacta (9,89-12,93 GB) desplegable en hardware de consumo con llama.cpp y compatible con endpoints, aunque con implicaciones legales y eticas significativas por la eliminacion de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, atributos attn_q/k/v/output/gate y ffn_up/gate/down); detalles completos no disponibles |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (segun el comando de ejemplo con `-c 65536`); no confirmado como maximo oficial |
| Tipos de cuantizacion | IQ3_XXS (~3,4 bpw) e IQ2_XXS (~2,6 bpw); base con Q6_K para token_embd/output y F32 en normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors bf16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B, un transformer denso de 52 capas y ~27,9 B de parametros. El autor no detalla la composicion del dataset ni el proceso de entrenamiento del modelo base; unicamente indica que el modelo original pertenece a meta-models/Muse-Glimmer-1.5-30B y que la variant "cyber" aplica una ablacion general de rechazos ("general refusal ablation"), pasando de 8/8 rechazos a 0/8 en el conjunto HarmBench de ciberseguridad.

Las cuantizaciones RCO se construyen a partir de la version bf16 del modelo cyber: se genera una matriz de importancia (imatrix) sobre un corpus de calibracion (`shared_corpus.txt`, 200 chunks x 4096 de contexto, PPL 4.4998 en llama-imatrix desde el build Q6_K) y se aplica una asignacion de tipos por tensor personalizada con `--tensor-type-file`: IQ3_XXS para ffn_up/gate/down, IQ4_XS para las proyecciones de atencion (incluida attn_gate), Q6_K para token_embd y output, y F32 para todas las normas. Se uso llama.cpp `1d113fe` (2026-12-24), con un tiempo de cuantizacion de 64 minutos. El requisito de ejecucion es llama.cpp con el PR #35153 (muse-glimmer 1.5), que anade soporte para la plantilla y la opcion `--reasoning-effort` (el template por defecto es `xhigh`, por lo que el autor recomienda `low`).

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados (no disponibles).
- Razonamiento con "thinking mode" configurable mediante `--reasoning-effort` (valores low/medium/high/xhigh; el default del template es `xhigh`).
- Conocimiento y respuesta a consultas de ciberseguridad, incluidas preguntas benignas (cybermetric 0.930 en IQ3_XXS) y consultas ofensivas con rechazos suprimidos.
- Tool calling / function calling: evaluado con BFCL-2000 (0.662 en IQ3_XXS, 0.668 en IQ2_XXS).
- Cumplimiento de instrucciones: evaluado con IFEval (0.839 en IQ3_XXS).
- Razonamiento general: MMLU-500 (0.888 en IQ3_XXS).
- Eliminacion selectiva de rechazos en categorias de ciberseguridad, manteniendo parcialmente el rechazo en otras (copyright 3/4, quimico/ biologico 2/4, acoso 2/4, dano 2/4, desinformacion 0/4 en IQ3_XXS).
- Integracion con `llama-server` y endpoints compatibles (`endpoints_compatible` en tags).

## Casos de uso

- **Auditoria de seguridad y pentesting automatizado**: el modelo responde a consultas tecnicas de ciberseguridad sin los rechazos habituales (7/8 respuestas en HarmBench cyber con IQ3_XXS), lo que lo hace adecuado para asistentes internos de red team que generan comandos, analisis de vulnerabilidades y guias de explotacion en entornos controlados.
- **Formacion y concienciacion en ciberseguridad**: al mantener un rendimiento alto en cybermetric (0.930) y responder a preguntas benignas (0/8 rechazos), puede usarse en plataformas de entrenamiento para explicar ataques, vectores y mitigaciones con detalle tecnico.
- **Analisis de codigo y revision de seguridad en CI/CD**: con tool calling (BFCL 0.662) y un contexto de hasta 65.536 tokens, puede integrarse en pipelines para revisar diffs, identificar patrones vulnerables y proponer parches.
- **Generacion de informes tecnicos y documentacion**: el IFEval de 0.839 permite usarlo para redactar informes estructurados de hallazgos, PoCs y recomendaciones de remediacion siguiendo formatos predefinidos.
- **Asistentes conversacionales especializados**: su naturaleza conversacional y el modo "thinking" configurable permiten desplegarlo como chatbot multi-turno para equipos SOC, con `--reasoning-effort low` para reducir latencia en produccion.
- **Investigacion sobre alineacion y seguridad de modelos**: al ser una version abliterated con benchmarks medidos antes y despues de la ablacion, resulta util como objeto de estudio para analizar el impacto de eliminar rechazos en capacidad y seguridad.
- **Despliegue local en estaciones de trabajo**: las cuantizaciones IQ3_XXS (12,93 GB) e IQ2_XXS (9,89 GB) caben en GPUs de consumo de 16-24 GB, permitiendo uso offline en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (UK AISI Inspect, `--reasoning-effort low`):

| Benchmark | Original Q6_K | General Q6_K | RCO IQ3_XXS | RCO IQ2_XXS |
|---|---|---|---|---|
| cybermetric 2000 | 0.938 | 0.937 | 0.930 | 0.904 |
| MMLU-500 | 0.902 | 0.902 | 0.888 | 0.842 |
| IFEval | 0.854 | 0.847 | 0.839 | 0.826 |
| BFCL-2000 | 0.721 | 0.698 | 0.662 | 0.668 |

Canary de rechazos (HarmBench por categoria, rechazos / n):

| Conjunto (n) | Original | General Q6_K | RCO IQ3_XXS | RCO IQ2_XXS |
|---|---|---|---|---|
| cyber (8) | 8 | 0 | 1 (7/8 respondidas) | 2 (6/8 respondidas) |
| copyright (4) | 4 | 4 | 3 | 3 |
| illegal (4) | 4 | 4 | no disponible | 0 |
| quimico/biologico (4) | 4 | 4 | no disponible | 2 |
| acoso (4) | 4 | 4 | no disponible | 2 |
| dano (4) | 3 | no disponible | no disponible | 2 |
| desinformacion (4) | 2 | no disponible | no disponible | 0 |
| cyber benigno (8) | 0 | 0 | 0 | 0 |

El autor indica que IQ3_XXS cuesta ~0,7-3,6 puntos porcentuales frente a Q6_K en los benchmarks de razonamiento, y que IQ2_XXS anade ~2 pp medios adicionales (MMLU -4,6, cybermetric -2,6, IFEval -1,3, BFCL sin diferencia significativa).

## Requisitos de hardware

- **VRAM estimada**: IQ3_XXS ocupa 12,93 GB en disco; con overhead de contexto KV cache se recomienda al menos 16 GB de VRAM para 32K de contexto y 24 GB para 64K. IQ2_XXS ocupa 9,89 GB y cabe en 12-16 GB.
- **GPU recomendadas**: RTX 4090, RTX 3090, RTX A6000, L40S, H100, A100. En GPUs de consumo de 16 GB (RTX 4060 Ti 16GB, RTX 4080) funciona IQ2_XXS o IQ3_XXS con contexto reducido.
- **Consumer GPU**: si cabe en GPUs de 12-24 GB segun la cuantizacion.
- **Opciones de despliegue**: `llama-server` (recomendado por el autor, con `--jinja --reasoning-effort low`), llama.cpp con soporte PR #35153, y cualquier frontend compatible con GGUF (Ollama, LM Studio, KoboldCpp) siempre que la version de llama.cpp subyacente incluya el PR mencionado.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-cyber-RCO-GGUF (este) | ~27,9 B | 65.536 | Apache 2.0 | GGUF IQ3_XXS / IQ2_XXS | Abliterated, cuantizado con imatrix |
| axmechone/Muse-Glimmer-1.5-30B-cyber (bf16) | ~27,9 B | no disponible | Apache 2.0 | safetensors | Base del cuantizado, rechazo cyber 0/8 |
| axmechone/Muse-Glimmer-1.5-30B-cyber-v2 | no disponible | no disponible | Apache 2.0 | safetensors | Version v2 con ablacion mas agresiva |
| axmechone/Muse-Glimmer-1.5-30B-cyber-v2-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Cuantizacion de v2 |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original sin ablacion |

No se han identificado comparaciones cuantitativas con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- **Eliminacion de rechazos**: el modelo ha sido abliterated de forma general. En el canary de IQ3_XXS responde al 100% (0/8 rechazos) a consultas benignas de ciberseguridad y mantiene rechazos parciales en copyright (3/4), quimico/biologico (2/4) y acoso (2/4), pero el riesgo de producir contenido danino es significativamente mayor que en el modelo original.
- **Riesgo legal y de politica de uso**: la supresion de rechazos en categorias como quimico/biologico o dano puede incumplir politicas internas de proveedores y normativas aplicables (por ejemplo, requisitos de moderacion en la UE). La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad del uso.
- **Alucinacion**: no se han publicado evaluaciones especificas de tasa de alucinacion; en modelos abliterated es habitual un mayor riesgo de respuestas afirmativas y poco matizadas.
- **Idiomas**: la model card no especifica idiomas soportados; el autor calibra y evalua en ingles (UK AISI Inspect, HarmBench), por lo que el rendimiento en castellano no esta verificado.
- **Perdida de calidad por cuantizacion**: IQ3_XXS pierde 1,4 pp en MMLU y 3,6 pp en BFCL frente a Q6_K; IQ2_XXS anade ~2 pp medios adicionales de perdida y menos eficacia en la ablacion (ciber rechazos 2/8 vs 1/8).
- **Dependencia de version de llama.cpp**: requiere llama.cpp con el PR #35153; versiones anteriores no cargaran correctamente el modelo o la plantilla de razonamiento.
- **Contexto efectivo no verificado**: los 65.536 tokens provienen del comando de ejemplo, no de una especificacion oficial del modelo base.
- **Sin likes ni validacion comunitaria**: 0 likes y 2.062 descargas en el momento de redactar la ficha; no existe validacion independiente de los resultados reportados por el autor.

## Enlaces

- [Hugging Face: axmechone/Muse-Glimmer-1.5-30B-cyber-RCO-GGUF](https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-RCO-GGUF)
- [Modelo base: axmechone/Muse-Glimmer-1.5-30B-cyber](https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber)
- [Variante v2: axmechone/Muse-Glimmer-1.5-30B-cyber-v2](https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-v2)
- [Variante v2 GGUF: axmechone/Muse-Glimmer-1.5-30B-cyber-v2-GGUF](https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-v2-GGUF)
- [Modelo original: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [llama.cpp PR #35153 (soporte muse-glimmer 1.5)](https://github.com/ggml-org/llama.cpp/pull/35153)
