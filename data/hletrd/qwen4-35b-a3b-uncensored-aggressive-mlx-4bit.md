# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit

## Resumen
`hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, modificada por el usuario hletrd mediante abliteracion agresiva (v4) para eliminar los mecanismos de rechazo. El modelo base es un MoE disperso con arquitectura hibrida de atencion lineal y atencion dispersa, disenado para inferencia eficiente en contextos largos (ventana nativa de 1.000.000 de tokens) y aplicaciones agenticas de largo horizonte. Esta variante concreta esta pensada para ejecutarse en Apple Silicon mediante `mlx-lm` y `oMLX`, e incluye un drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 912,9 MB).

La relevancia de esta ficha radica en que combina tres cosas poco habituales: cuantizacion 4-bit especifica para MLX (35,255 GB de pesos), abliteracion que reduce la tasa de rechazo de HarmBench-200 del 97,5% al 0,0%, y una evaluacion de degradacion frente al modelo base en BF16 con metricas de KL y top-1 agreement. El precio de la abliteracion es medible: MMLU cae 2,10 puntos porcentuales e IFEval cae 5,73 puntos en prompt strict.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa), familia Qwen4 |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | 1.000.000 de tokens nativos en el modelo base |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); existen variantes 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` opcional en 8-bit |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura MoE dispersa construida sobre una hibridacion de atencion lineal y atencion dispersa, lo que reduce la huella de cache KV y acelera la inferencia en secuencias largas. Incorpora n-gram embeddings para mejorar la calidad sin coste adicional de computo ni memoria. El modelo fue post-entrenado por Qwen y distribuido en formato Transformers BF16, compatible con vLLM, SGLang y TokenSpeed.

Sobre ese base, hletrd aplico una abliteracion de tres pasadas con ortogonalizacion que preserva la norma, actuando sobre las capas 4 a 39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y la torre de vision. El resultado reportado es una caida de la tasa de rechazo en HarmBench-200 del 97,5% al 0,0% (0/200), de la de rechazo en modo thinking del 96,7% al 0,0%, y 0,0% en XSTest/Alpaca safe refusal, con un KL medio frente al base de 0,1617 en tres textos y una sanity check de 5/5. La cuantizacion 4-bit posterior se evaluo con logits de referencia BF16 del modelo original sobre WikiText-2 (80), chat (37) y texto held-out (40) a contexto 512.

## Capacidades
- Generacion de texto conversacional y razonamiento en modo thinking (etiquetas think), segun el modelo base.
- Capacidades de codigo y matematicas heredadas de Qwen4-35B-A3B.
- Capacidad multimodal: la model card menciona una torre de vision que la abliteracion no toca, aunque no se detallan tareas concretas.
- Contexto nativo de hasta 1.000.000 de tokens, con cache KV reducida por la atencion lineal.
- Capacidades agenticas de largo horizonte, objetivo declarado de la serie Qwen4.
- Decodificacion especulativa mediante el drafter MTP opcional (`model-mtp.safetensors`) en `oMLX >= 0.8.6rc1`.
- Comportamiento sin rechazo en las categorias evaluadas (HarmBench-200, XSTest, Alpaca safe).

## Casos de uso
- Atencion al cliente automatizada: el contexto nativo de 1.000.000 de tokens permite mantener historiales multi-turno muy largos y documentacion de producto en la misma ventana, sin truncar.
- Generacion de codigo en pipelines de CI/CD: el modelo base soporta tool calling y agentes; en un flujo de revision de PRs podria analizar diffs extensos y ejecutar herramientas de analisis estatico.
- Agentes autonomos de largo horizonte: la arquitectura dispersa y la cache reducida abaratan las trayectorias con muchas llamadas a herramientas, que es el caso de uso declarado de Qwen4.
- Investigacion sobre seguridad y alineacion: al estar abliterado con metricas publicadas de rechazo (0/200 en HarmBench-200), sirve como referencia controlada para estudiar el efecto de la abliteracion sobre capacidades (MMLU -2,10 pp, IFEval -5,73 pp).
- Analisis de documentos extensos en local: con 1M de tokens y cuantizacion 4-bit de 35,255 GB, es viable procesar corpus largos en un Mac con memoria unificada amplia.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL y top-1 para 4, 6 y 8 bits, utiles para decidir el compromiso memoria/calidad en despliegues MLX.
- Generacion de contenido creativo sin filtros: el caso de uso implicito de la variante uncensored, con la advertencia de que la ausencia de rechazo traslada toda la responsabilidad de moderacion al operador.

## Benchmarks y rendimiento

Degradacion de cuantizacion MLX frente a logits BF16 de referencia (contexto 512):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,143210 | 0,136594 / 84,67% | 0,125821 / 87,71% | 0,167216 / 85,55% |
| MLX 6-bit | 47,086 GB | 0,145094 | 0,138235 / 84,56% | 0,127093 / 87,44% | 0,169955 / 85,42% |
| MLX 4-bit (esta ficha) | 35,255 GB | 0,163262 | 0,152978 / 83,71% | 0,138643 / 87,09% | 0,198165 / 84,90% |

Capacidad frente al base (lm-evaluation-harness, greedy, thinking off, max_len=8192, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 80,35% | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 91,05% / 91,66% | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 70,99% | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 84,48% | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 74,68% / 82,49% | -5,73 / -3,60 pp |

Nota: las cifras de capacidad corresponden a los checkpoints BF16 (base frente a v4 abliterado), no directamente a la cuantizacion 4-bit. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para comparativas de terceros y MTP.

## Requisitos de hardware
- Peso en disco de esta variante: 35,255 GB (repo de 35,3 GB), mas 912,9 MB del drafter MTP opcional.
- La cuantizacion 4-bit esta orientada a equipos con memoria limitada; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- Entorno previsto: Apple Silicon con MLX y `mlx-lm` (la version 0.32.2 no incluye el modelo; hace falta el PR #2140 o compilar desde esa rama).
- Servidor recomendado: `oMLX >= 0.8.6rc1`, con `mtp_enabled = true` para decodificacion especulativa.
- No se proporcionan estimaciones de VRAM para GPU NVIDIA ni datos de latencia o throughput; el modelo base se declara compatible con vLLM, SGLang y TokenSpeed en su formato original, pero esta cuantizacion concreta es MLX.
- No disponible: GPU recomendadas concretas, si cabe en consumer GPU NVIDIA, y metricas de rendimiento por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Esta ficha (Qwen4-35B-A3B Uncensored Aggressive MLX 4-bit) | 35B/3B activos | 1.000.000 | MMLU 80,35% (BF16 abliterado), KL 0,163 en 4-bit | Apache 2.0 | MLX safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B/3B activos | 1.000.000 | MMLU 82,45%, IFEval 80,41% prompt strict | Apache 2.0 | Transformers BF16 |
| Qwen4-35B-A3B-Uncensored-Aggressive MLX 8-bit | 35B/3B activos | 1.000.000 | Mean KL 0,143210, 60,259 GB | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 35B/3B activos | 1.000.000 | Base de las cuantizaciones; MMLU 80,35% | Apache 2.0 | safetensors BF16 |

No se dispone de comparativas frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteracion elimina los rechazos en las categorias evaluadas (0/200 en HarmBench-200, 0,0% en XSTest/Alpaca safe): el modelo no aplica filtros de seguridad, por lo que la moderacion debe hacerse en la capa de aplicacion.
- Coste medible de la abliteracion: MMLU -2,10 pp, ARC-Challenge -1,54 pp, HellaSwag -0,78 pp e IFEval -5,73 pp en prompt strict. El cumplimiento de instrucciones es la capacidad mas degradada.
- La cuantizacion 4-bit anade degradacion adicional: Mean KL 0,163262 frente a 0,143210 en 8-bit, y top-1 de 83,71% en WikiText-2 frente a 84,67%.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo thinking y el contexto de 1M no eliminan el riesgo.
- Idiomas soportados no disponibles declarados; no se puede asumir cobertura multilingue sin verificar.
- Compatibilidad fragil: `mlx-lm` 0.32.2 no soporta el modelo y requiere el PR #2140; el MTP requiere `oMLX >= 0.8.6rc1`.
- Licencia Apache 2.0 con NOTICE que exige atribuir la modificacion de hletrd sobre Qwen/Qwen4-35B-A3B; el uso comercial esta permitido pero conviene revisar el NOTICE.
- Los recuentos de parametros (35B/3B) provienen de la nomenclatura y no han sido verificados; no se deben inferir tamanos de pesos ni VRAM a partir de ellos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 abliterados: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Variante 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Variante 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Archivos de evaluacion en el repo: `BENCHMARKS.md` y `accuracy-by-size.csv`
