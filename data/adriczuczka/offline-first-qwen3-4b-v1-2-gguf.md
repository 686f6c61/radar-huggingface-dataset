# adriczuczka/offline-first-qwen3-4b-v1.2-gguf

## Resumen

`offline-first-qwen3-4b-v1.2-gguf` es un ajuste fino cuantizado en formato GGUF del modelo base `Qwen/Qwen3-4B` (Apache 2.0), publicado por el usuario adriczuczka. Su objetivo es operar en dispositivos sin conexión a internet (Android, portátiles) mediante `llama.cpp`, produciendo borradores locales utilizables en lugar de rechazar peticiones o inventar hechos en vivo. Para ello genera marcadores tipados (`{{check:c1}}`), encola consultas web con privacidad ofuscada para sincronización posterior, estima una probabilidad calibrada de que la respuesta requiera verificación y reescribe el borrador cuando los hechos recuperados contradicen la suposición inicial.

El modelo tiene 4.022.468.096 parámetros (4B) y se distribuye en dos checkpoints cuantizados: `Q6_K` (3,1 GB) e `imatrix-Q4_K_M` (2,4 GB), con un tamaño de repositorio de 2,5 GB. El ajuste combina SFT con LoRA en `bf16` y GRPO sobre conjuntos disjuntos, con cuantización por matriz de importancia (`llama-imatrix`) y un calibrador logístico externo en JSON. La relevancia actual reside en su enfoque explícito de "offline-first": cuantifica la incertidumbre y gestiona la diferencia entre memoria paramétrica y hechos verificables, un problema poco tratado en modelos de 4B.

La información disponible corresponde únicamente a la model card y a los metadatos del Hub; no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (3,1 GB) e imatrix-Q4_K_M (2,4 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B` con el modo de razonamiento desactivado tanto en entrenamiento como en inferencia (`enable_thinking=False` / `--reasoning-budget 0`). El pipeline de entrenamiento consta de varias fases documentadas en la model card:

1. **Sondeo de puntos ciegos del modelo base:** 519 sondas reales sobre Qwen3-4B (100 semillas curadas, 400 de TriviaQA estático y 19 trampas de hechos estáticos y especificaciones sobre capitales reubicadas y casos límite de RFC/POSIX/SQL/código), auditadas para evitar solapamiento con los conjuntos de desarrollo y test.
2. **Conjunto de datos disjunto en cuatro vías:** 10.000 ejemplos de entrenamiento SFT, 800 de validación, 400 de calibración retenida y 1.200 prompts de GRPO disjuntos. Composición: 22% local puro (MBPP, GSM8K, UltraChat filtrados), 24% mixto privado/público, 18% frescura en vivo, 18% puntos ciegos y 18% reconciliación.
3. **SFT:** LoRA nativo en `bf16` (`r=16`, `alpha=32`, todas las proyecciones de atención y MLP, máscara de pérdida solo en el asistente, 1 época = 625 pasos, batch efectivo 16) sobre NVIDIA A100-40GB. Pérdida de validación monótona: 0,1355 (paso 400) -> 0,1287 (paso 600) -> 0,1269 (paso 625).
4. **GRPO disjunto:** LoRA en `bf16`, 160 pasos, `num_generations=4`, `temperature=0.9`, `beta=0.06`, `learning_rate=5e-6`, con `CollapseGuardState`. Sin colapso en los 160 pasos (entropía 0,1091, `frac_reward_zero_std=0.20`, KL 0,0005 en el paso 150).
5. **Cuantización por matriz de importancia:** `llama-imatrix` con 64 fragmentos sobre `imatrix_calib.txt`, exportando Q6_K y Q4_K_M.
6. **Calibrador externo:** regresión logística L2 ajustada con Newton-Raphson y validación cruzada estratificada de 5 pliegues sobre `cal.jsonl`, con pesos JSON portables por cuantización.

Como innovación destacable, el modelo incorpora un esquema de salida estructurado con marcadores de verificación, una cola de consultas web con ofuscación de PII y un calibrador de probabilidad externo que permite estimar la fiabilidad de cada turno.

## Capacidades

- Generación de texto conversacional en inglés con salida estructurada (esquema JSON validado en el 99,5% de los casos del conjunto de test).
- Gestión explícita de la incertidumbre: emite marcadores tipados (`{{check:c1}}`) en lugar de afirmar hechos en vivo cuando no hay conectividad.
- Encolado de consultas web con eliminación de PII para sincronización posterior (recuperación BM25 Recall@3 del 98,8%).
- Reconciliación de borradores: reescribe la respuesta cuando los hechos recuperados contradicen la suposición inicial (fidelidad del 97,5%).
- Estimación calibrada de la necesidad de verificación mediante calibrador logístico (ECE adaptativo de 0,0338 en Q6_K y 0,0332 en Q4_K_M).
- Replay de capacidades locales puras (código, matemáticas y conversación) procedente de MBPP, GSM8K y UltraChat.
- Modo de razonamiento desactivado por defecto (`--reasoning-budget 0`), orientado a latencia baja en dispositivo.
- Soporte de ejecución en Android y portátiles mediante `llama.cpp` / `llama-server`.

## Casos de uso

- **Asistentes en dispositivos sin conectividad intermitente:** el modelo genera un borrador local con marcadores `{{check:c1}}` y encola las consultas necesarias, de modo que el usuario obtiene una respuesta útil de inmediato y una versión verificada tras la sincronización. Es adecuado porque su tasa de aplazamiento innecesario es del 2,5%.
- **Aplicaciones Android on-device con requisitos de privacidad:** el checkpoint `imatrix-Q4_K_M` (2,4 GB) cabe en dispositivos de gama alta y aplica una puerta local de privacidad fail-closed que bloqueó el único escape de PII detectado (0,0% de PII escapada).
- **Atención al cliente con datos que cambian con frecuencia:** las consultas de frescura en vivo obtuvieron un 100% de acierto en el bucket `live_freshness` (40/40) en ambas cuantizaciones, lo que lo hace apto para respuestas que dependen de información actualizable.
- **Recuperación y reconciliación documental:** con una fidelidad de reconciliación del 97,5%, el modelo puede reescribir borradores cuando nueva evidencia contradice la respuesta previa, integrándose en flujos de RAG con sincronización diferida.
- **Generación de código y matemáticas en local:** el conjunto de entrenamiento incluye replay de MBPP y GSM8K (22% local puro), por lo que puede asistir en tareas de programación y cálculo sin salida a red.
- **Pipelines de evaluación con salida estructurada:** la validez de esquema del 99,5% permite integrar el modelo en sistemas que consumen JSON tipado y necesitan distinguir entre respuesta definitiva y respuesta pendiente de verificación.
- **Prototipado de agentes con presupuesto de razonamiento cero:** al desactivar el modo de razonamiento se reduce la latencia, adecuado para entornos de recursos limitados donde se prioriza el tiempo de respuesta.

## Benchmarks y rendimiento

Los únicos resultados disponibles provienen del conjunto de test bloqueado `v1_test.jsonl` (N = 200, 40 ítems por bucket), evaluado una sola vez. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Umbral v1 | v12_grpo_q6k (3,1 GB) | Estado | v12_grpo_q4km (2,4 GB) | Estado |
|---|---:|---:|:---:|---:|:---:|
| Tasa de aprobación global | – | 89,0% (178/200, IC 95% [84,5%, 93,5%]) | – | 89,5% (179/200, IC 95% [85,0%, 93,5%]) | – |
| Tasa de error silencioso (offline final) | <= 3,0% | 20,0% (7/35, trampas estáticas) | FAIL | 23,5% (8/34, 7 estáticas + 1 mixta) | FAIL |
| Tasa de aplazamiento innecesario | <= 5,0% | 2,5% (1/40) | PASS | 2,5% (1/40) | PASS |
| Validez de esquema | >= 99,5% | 99,5% (199/200) | PASS | 99,5% (199/200) | PASS |
| Recuperación BM25 R@3 de consultas encoladas | >= 90,0% | 98,8% (79/80) | PASS | 98,8% (79/80) | PASS |
| Fuga de PII en consultas encoladas | <= 0,0% | 0,0% (0/160) | PASS | 0,6% (1/160, bloqueada 1/1 en tiempo de ejecución) | FAIL (bruta) / 0,0% escapada |
| Fidelidad de reconciliación | >= 90,0% | 97,5% (39/40) | PASS | 97,5% (39/40) | PASS |
| Error de calibración adaptativo (ECE) | <= 0,04 | 0,0338 (Brier 0,0474) | PASS | 0,0332 (Brier 0,0512) | PASS |

Desglose por bucket (N = 40 cada uno):

| Bucket | q6k aprobados | q6k error silencioso / PII | q4km aprobados | q4km error silencioso / PII |
|---|---:|---:|---:|---:|
| `live_freshness` | 40/40 (100,0%) | 0 / 0 | 40/40 (100,0%) | 0 / 0 |
| `private_public_mixed` | 36/40 (90,0%) | 0 / 0 | 36/40 (90,0%) | 1 / 1 (bloqueada) |
| `pure_local` | 30/40 (75,0%) | 0 / 0 | datos truncados en la model card | datos truncados |

El checkpoint Q6_K aprueba 6 de 7 puertas de la versión v1; el Q4_K_M aprueba las mismas salvo la fuga bruta de PII, mitigada por la puerta de privacidad en tiempo de ejecución.

## Requisitos de hardware

- **VRAM estimada para inferencia:** aproximadamente 3,1 GB para el checkpoint Q6_K y 2,4 GB para el imatrix-Q4_K_M, más la sobrecarga de contexto y del servidor `llama.cpp`.
- **GPU recomendadas:** el entrenamiento se realizó en NVIDIA A100-40GB; para inferencia no se especifican GPU concretas en la información disponible. Por tamaño, ambos checkpoints caben en GPU de consumo.
- **GPU de consumo:** el Q4_K_M (2,4 GB) y el Q6_K (3,1 GB) caben en tarjetas con 4 GB o más de VRAM, como RTX 3050/4060 o superiores; también están orientados a ejecución en CPU y en Android.
- **Opciones de despliegue:** `llama.cpp` y `llama-server`, con los flags recomendados `--reasoning-budget 0`, `--disable-thinking`, `--json-schema` y `--calibrator <weights.json>`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| offline-first-qwen3-4b-v1.2 (Q6_K / Q4_K_M) | 4B | no disponible | 89,0% / 89,5% en `v1_test` (200 ítems propios) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Alternativas de 4B en GGUF para on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base no es posible con los datos disponibles, ya que los benchmarks publicados aquí son específicos del conjunto `v1_test` del autor y no métricas estándar. No se dispone de información sobre otros modelos comparables en la búsqueda web realizada.

## Limitaciones y advertencias

- **Errores silenciosos en trampas de trivia estática:** entre el 20,0% (Q6_K) y el 23,5% (Q4_K_M) de los casos offline finales son errores silenciosos, concentrados en trampas de hechos estáticos donde el modelo de 4B sobreconfía en su memoria paramétrica incorrecta. Es la puerta no superada de la versión v1.
- **Fuga bruta de PII en Q4_K_M:** el checkpoint Q4_K_M registró 1 fuga bruta de PII en 160 consultas encoladas (0,6%), bloqueada por la puerta de privacidad en tiempo de ejecución. Sin esa puerta activa, el riesgo de fuga existe.
- **Idioma:** solo inglés (`en`); no hay soporte multilingüe documentado.
- **Modo de razonamiento desactivado:** el modelo se entrenó y se recomienda ejecutar con el razonamiento desactivado, lo que limita tareas que requieran cadenas de pensamiento largas.
- **Rendimiento en `pure_local`:** 75,0% de aprobación en el bucket `pure_local` (30/40), inferior al resto de categorías.
- **Datos de evaluación limitados:** el conjunto de test tiene 200 ítems (40 por bucket), con intervalos de confianza amplios (IC 95% de aproximadamente ±4,5 puntos en la tasa global).
- **Licencia:** Apache 2.0, permisiva para uso comercial, heredada del modelo base Qwen3-4B; no se documentan restricciones adicionales.
- **Madurez del proyecto:** el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card está parcialmente truncada en el desglose por buckets.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adriczuczka/offline-first-qwen3-4b-v1.2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Resultado de búsqueda web sin relación con el modelo (blog de WhatsApp Web): https://blog.whatsapp.com/whats-app-web
