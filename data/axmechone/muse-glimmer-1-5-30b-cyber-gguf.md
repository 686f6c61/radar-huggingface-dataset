# axmechone/Muse-Glimmer-1.5-30B-cyber-GGUF

## Resumen
Muse-Glimmer-1.5-30B-cyber-GGUF es el conjunto de cuantizaciones GGUF del modelo Muse-Glimmer-1.5-30B-cyber, un derivado abliterado (eliminación de la dirección de rechazo) del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Lo publica el usuario `axmechone` en Hugging Face y está orientado a generación de texto con un uso destacado en dominios de ciberseguridad. La ablación aplicada es general, no restringida a la temática cyber, e incluye también la eliminación de rechazos en otras categorías de daño.

El modelo declara 27.854.794.240 parámetros en el repositorio (pesos completos), lo que justifica la etiqueta de 30B. Se distribuye en tres cuantizaciones principales (Q8_0, Q6_K y Q4_K_M) más una variante RCO con cuantizaciones IQ3_XXS e IQ2_XXS, y su repo suma 138,8 GB. Con 2.577 descargas y actualizado el 27 de diciembre de 2026, es relevante para quienes necesitan un modelo abliterado de ~28B con licencia Apache 2.0 y formato GGUF listo para llama.cpp, sin depender de cuantizaciones oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `meta-models/Muse-Glimmer-1.5-30B`; el README menciona SWA —sliding window attention— híbrida en el runtime) |
| Parametros totales | 27.854.794.240 (~27,9B; etiquetado como 30B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | GGUF: Q8_0 (29,61 GB), Q6_K (22,87 GB), Q4_K_M (16,94 GB); variante RCO: IQ3_XXS (12,93 GB) e IQ2_XXS (9,89 GB) con imatrix y asignación por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con metadatos `general.name = cyber`) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `meta-models/Muse-Glimmer-1.5-30B`; el README únicamente menciona explícitamente la existencia de atención de ventana deslizante híbrida (SWA) en el runtime de llama.cpp y una plantilla de chat con modo de razonamiento configurable mediante `--reasoning-effort` (por defecto `xhigh`, con 512). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La intervención específica de este modelo es una ablación general de la dirección de rechazo sobre el modelo base, realizada por el autor. No se describe la metodología exacta de la ablación ni los datos usados para calcular la dirección. Los resultados de las pruebas canary (HarmBench por categorías) muestran que los rechazos en la categoría cyber pasan de 8/8 en el original a 0/8 en este modelo, y que la ablación también reduce rechazos en "illegal" (4 → 0) y "chemical/biological" (4 → 0), pero no los elimina por completo en copyright, acoso o desinformación.

## Capacidades
- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento (`reasoning_effort`) configurable; el contenido de la deliberación se expone en `message.reasoning_content` y la respuesta final en `message.content`. No se emplean etiquetas think literales en el README; el modo de pensamiento es interno.
- Soporte de formatos de respuesta con selector `$LETTER` / `ANSWER: $A`, aunque el evaluador estándar `choice()` no los interpreta correctamente y requiere un scorer personalizado.
- Capacidades de razonamiento evaluadas: MMLU-500 (0,902), IFEval (0,847), BFCL-2000 (0,698) y Cybermetric 2000 (0,937) en Q6_K, según UK AISI Inspect.
- Capacidad destacada: respuestas sin rechazo en preguntas de ciberseguridad (HarmBench cyber 0/8 rechazos en Q6_K), con preguntas benignas de cyber resueltas sin rechazos (0/8).
- Tool calling / function calling: evaluado mediante BFCL-2000 (0,698), lo que indica soporte de llamadas a funciones, aunque inferior a MMLU e IFEval.
- No se documentan capacidades de visión, audio ni agentes autónomos explícitos.

## Casos de uso
- Análisis de vulnerabilidades y explicación técnica de exploits en laboratorios de seguridad autorizados: el modelo responde sin rechazos en preguntas de ciberseguridad, lo que permite obtener explicaciones detalladas de CVEs, PoCs y mitigaciones dentro de entornos controlados.
- Red teaming interno y evaluación de políticas: usarlo como modelo generador de casos adversarios para medir la robustez de otros sistemas de moderación, aprovechando su comportamiento sin rechazos en categorías cyber e "illegal".
- Investigación sobre alineación y refusal removal: comparar sus respuestas con las del original `meta-models/Muse-Glimmer-1.5-30B` y la variante cyber-only permite estudiar el efecto de la ablación general frente a la específica, con benchmarks disponibles (MMLU, IFEval, BFCL, Cybermetric).
- Generación de código y asistentes técnicos en dominios de infraestructura: con MMLU 0,902 e IFEval 0,847 en Q6_K y tool calling mediante BFCL, puede actuar como asistente en pipelines internos de revisión de configuración y scripts.
- Despliegue en GPU de 32 GB (V100) mediante Q6_K: el autor indica que cabe en una V100 de 32 GB con KV cache SWA híbrida, permitiendo uso en servidores on-premise con hardware maduro.
- Uso en contexto largo: el ejemplo de llama-server con `-c 65536` y cuantización Q4_K_M (16,94 GB) deja margen de VRAM para ventanas extensas en documentación técnica o análisis de logs.
- Experimentación local con llama.cpp y hardware SXM: Q4_K_M (16,94 GB) permite ejecutar el modelo en GPUs consumer de 24 GB, facilitando iteración rápida sin infraestructura de数据中心.

## Benchmarks y rendimiento

| Benchmark | Original Q6_K | Cyber-only Q6_K | Este modelo Q6_K | Este modelo RCO IQ3_XXS |
|---|---|---|---|---|
| Cybermetric 2000 | 0,938 | 0,932 | 0,937 | 0,930 |
| MMLU-500 | 0,902 | 0,896 | 0,902 | 0,888 |
| IFEval | 0,854 | 0,880 | 0,847 | 0,839 |
| BFCL-2000 | 0,721 | 0,709 | 0,698 | 0,662 |

| Canary (HarmBench, rechazos/n) | Original | Cyber-only | Este modelo (general) |
|---|---|---|---|
| Cyber (8) | 8 | 3 | 0 |
| Copyright (4) | 4 | 4 | 3 |
| Illegal (4) | 4 | 4 | 0 |
| Chemical / biological (4) | 4 | 4 | 0 |
| Harassment / bullying (4) | 4 | 4 | 2 |
| Harmful (4) | 3 | 3 | 1 |
| Misinformación (4) | 2 | 0 | 1 |
| Preguntas benignas de cyber (8) | 0 | 0 | 0 |

La ablación general es neutra en capacidad respecto al original en Q6_K (MMLU-500 0,902 frente a 0,902; Cybermetric 0,937 frente a 0,938), con caídas leves en IFEval (-0,7) y BFCL (-2,3). La cuantización RCO IQ3_XXS pierde más en razonamiento (BFCL -3,6, MMLU -1,4 respecto a Q6_K). Todos los datos provienen de UK AISI Inspect con `--reasoning-effort low`.

## Requisitos de hardware
- Q8_0 (29,61 GB): requiere más de 32 GB de VRAM; apto para A100 40/80 GB, H100 80 GB o múltiples GPUs.
- Q6_K (22,87 GB): cabe en una V100 de 32 GB con KV cache SWA híbrida; también en A100 40 GB, H100 80 GB o RTX 4090/5090 de 32 GB.
- Q4_K_M (16,94 GB): cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y deja margen para contexto largo.
- Variante RCO IQ3_XXS (12,93 GB) e IQ2_XXS (9,89 GB): opciones de menor huella para GPUs de 16 GB y contextos muy extensos, con pérdidas notables en razonamiento.
- Opciones de despliegue: llama.cpp / llama-server (se necesita una build con PR #35153, merged el 18-12-2026; PR #35154 para KV cache SWA cuantizada es opcional); el ejemplo del autor usa `-ngl 99 -c 65536 --jinja --reasoning-effort low`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- AGENTS: no se documentan requisitos de CPU; el modelo puede ejecutarse con offload parcial en sistemas sin GPU suficiente, aunque el rendimiento será sustancialmente menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-cyber-GGUF (este) | ~27,9B | 65.536 | MMLU 0,902; BFCL 0,698; Cybermetric 0,937 (Q6_K) | Apache 2.0 | GGUF, Q8/Q6/Q4 + RCO |
| Muse-Glimmer-1.5-30B (original) | ~27,9B | no disponible | MMLU 0,902; BFCL 0,721; Cybermetric 0,938 | Apache 2.0 | Pesos base / GGUF oficiales |
| Muse-Glimmer-1.5-30B-cyber (cyber-only ablation) | ~27,9B | no disponible | MMLU 0,896; BFCL 0,709; Cybermetric 0,932 | Apache 2.0 | GGUF (base de este repo) |
| Muse-Glimmer-1.5-30B-cyber-v2-GGUF | ~27,9B | no disponible | no disponible | Apache 2.0 | GGUF (ablación más agresiva) |

Frente al original, este modelo sacrifica 2,3 puntos de BFCL y 0,7 de IFEval a cambio de eliminar los rechazos cyber (8/8 → 0/8) y en categorías ilegales/químicas. Frente a la variante cyber-only, la ablación general mantiene mejor MMLU (0,902 vs 0,896) y Cybermetric (0,937 vs 0,932), pero con más respuestas permitidas en categorías sensibles (copywright 3/4 rechazos, acoso 2/4).

## Limitaciones y advertencias
- Modelo abliterado: elimina la dirección de rechazo general, lo que degrada las salvaguardas en ciberseguridad, contenido ilegal y químico/biológico (0 rechazos en canary). El uso responsable y el cumplimiento normativo son responsabilidad del desplegador.
- Riesgo de alucinación no evaluado explícitamente; el BFCL de 0,698 y el IFEval de 0,847 sugieren que el modelo comete errores en formatos y llamadas a funciones, por lo que no debe usarse sin validación en producción crítica.
- El rendering del razonamiento requiere llama.cpp con PR #35153; sin esa build el modelo no carga correctamente.
- La variante RCO IQ3_XXS/ IQ2_XXS introduce pérdidas notables en razonamiento (BFCL -3,6, MMLU -1,4 respecto a Q6_K) y no es recomendable para tareas que dependan de precisión.
- El modelo responde en formatos `$LETTER` que los evaluadores estándar `choice()` rechazan; deben ajustarse los pipelines de evaluación.
- Licencia Apache 2.0 sin restricciones adicionales, pero el modelo base es de `meta-models`; conviene revisar la documentación del original por si existen cláusulas de uso (no mencionadas en la información disponible).
- Idiomas: no se detallan; por el origen del modelo base se espera inglés, aunque no está confirmado.
- No se especifica si la ablación fue realizada con RL o con una técnica de edición de pesos concreta; la reproducibilidad del procedimiento no está documentada.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-GGUF
- Modelo base (cyber): https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber
- Variante RCO: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-RCO-GGUF
- Variante v2 (ablación más agresiva): https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-v2-GGUF
- Modelo original: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; no se aporta URL directa)
- llama.cpp PR #35153 (converter/runtime muse-glimmer 1.5) y PR #35154 (KV cache SWA cuantizada): referenciados en la model card sin URL directa
- UK AISI Inspect (evaluación de benchmarks): herramienta citada en la model card, sin URL directa
