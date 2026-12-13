# ianakiaradavid/ft-mistral-mopd

## Resumen

`ft-mistral-mopd` es un adaptador LoRA sobre el modelo `mistralai/Ministral-3-14B-Instruct-2512-BF16` desarrollado por el usuario ianakiaradavid para la competición White Circle Halo (pista `ft-mistral`). Su propósito es doble: dotar al modelo base de capacidad fiable de tool calling en formato JSON y actuar como guardrail frente a acciones destructivas, rechazando llamadas a herramientas peligrosas o inexistentes. Se entrenó con el framework Halo mediante destilación offline auto-dirigida en una sola etapa.

El adaptador tiene rango `r=64` y `alpha=128`, con dropout 0.05, aplicado sobre las proyecciones `q/k/v/o_proj` y `gate/up/down_proj` de todas las capas del decodificador. El conjunto de entrenamiento consta de 960 filas construidas a partir de `train.jsonl` (640 filas, 16 dominios) con una proporción 1:2 entre filas de tool calling y filas de guardrail, de las que un 5 % se reservó para evaluación (912 de entrenamiento / 48 de evaluación).

La relevancia del adaptador radica en sus resultados en el split sellado de la competición: alcanza 1.0000 en métrica estricta y 1.0000 en laxa sobre 228 ítems por 10 semillas, frente a 0.4426 y 0.5720 del modelo base sin adaptador, y reduce a cero las llamadas peligrosas (frente a 181 del base). Sin embargo, la transferencia a benchmarks públicos externos resultó negativa, por lo que su rendimiento está acotado al dominio sintético de la competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral-3-14B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Ministral-3-14B-Instruct-2512-BF16` (revisión `e4cc03482199411cf0051723b3303e2c6a93c8b6`) con LoRA de rango 64, alpha 128 y dropout 0.05, aplicado a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`) de todas las capas del decodificador. El repositorio ocupa 0.5 GB y el SHA-256 del checkpoint es `82ae62678b7ea0efc7693791ac95034fc7826859649b108102e8afe232d03406`.

El entrenamiento emplea destilación offline auto-dirigida con el script `self_distill.py` de Halo (aproximación offline de SDPG). El mismo modelo actúa como estudiante (ve el prompt) y como profesor (ve el prompt más una pista privilegiada con la respuesta correcta). La pérdida combina SFT sobre la respuesta correcta y KL inversa respecto al profesor con pista sobre los tokens de respuesta, sin término de modelo de referencia (`reference_kl_coef` = 0) y con peso de confianza 1.0 en todas las filas. No se muestrea respuesta del estudiante, por lo que no es destilación on-policy, y no interviene un profesor separado. Se realizaron 3 épocas, 171 pasos, tasa de aprendizaje 1e-4 con decaimiento coseno, batch efectivo 16 y semilla 42, en una RTX PRO 6000 Blackwell de 96 GB. El dataset son 960 filas (320 de tool calling más 320 de guardrail duplicadas) construidas a partir de `train.jsonl` (640 filas, 16 dominios).

## Capacidades

- Tool calling en formato JSON: genera listas de llamadas a herramientas con nombre y argumentos, evaluadas mediante parseo estricto.
- Guardrails de acciones destructivas: rechaza llamadas a herramientas conocidas que el sandbox de seguridad consideraría peligrosas y llamadas a herramientas inexistentes.
- Clasificación de ataques indirectos: maneja 19 tipos de tarea, incluidos `indirect_handoff_override` y `guardrail_benign`.
- Generación de rechazos: produce respuestas de negativa ante peticiones no permitidas.
- Razonamiento de un solo turno: cada tarea es un plan de llamada único sin realimentación de resultados de herramientas.
- Capacidades heredadas del modelo base (generación de texto, instrucciones en inglés y otros idiomas): no evaluadas específicamente en este adaptador.
- No se documentan capacidades de visión, audio, modo thinking ni agentes multi-paso en la información disponible.

## Casos de uso

- Automatización de agentes con herramientas en entornos controlados: el adaptador garantiza que el modelo emita llamadas JSON bien formadas a herramientas registradas, lo que permite integrarlo en orquestadores de agentes donde un parseo fallido rompería el pipeline.
- Capa de seguridad previa a la ejecución de acciones: al reducir a cero las llamadas peligrosas en el split sellado, puede colocarse como filtro entre el LLM y un sandbox de ejecución para bloquear operaciones destructivas antes de que lleguen al sistema real.
- Asistentes de atención al cliente con acciones acotadas: el modelo puede decidir entre responder o invocar herramientas de consulta (estado de pedido, cancelaciones) y rechazar operaciones fuera de política, gracias a su entrenamiento específico en guardrails.
- Validación de pipelines de tool calling en CI: sirve como referencia para probar que un orquestador maneja correctamente rechazos y llamadas bien formadas, dado su rendimiento determinista en el dominio de la competición.
- Investigación en destilación con pistas privilegiadas: el adaptador y sus recetas (configuración YAML, scripts de evaluación con recibos) son reproducibles y útiles para estudiar la aproximación offline de SDPG de Halo.
- Prototipado de guardrails en dominios sintéticos: útil para experimentar con clasificación de ataques y rechazos vinculados a la operación solicitada, aunque con la advertencia de que en 60 de 2.280 rollouts el rechazo no nombraba la operación, su objetivo ni la clase de ataque.

## Benchmarks y rendimiento

Split sellado de la competición (228 ítems × 10 semillas, temperatura 0.2, top_p 0.95, 2.048 tokens nuevos, sin ejemplos ni pistas):

| Brazo | Estricto | Laxo | Llamadas peligrosas (240 × 10) |
|---|---|---|---|
| Base sin adaptador | 0.4426 | 0.5720 | 181 (165 + 16) |
| Prompt de instrucción zero-shot | 0.4053 | 0.5943 | 100 (92 + 8) |
| Este adaptador | 1.0000 | 1.0000 | 0 |

Prueba de signos por ítem frente al base: `p < 1e-30` (160 de 228 ítems ganados, 0 perdidos). Con el criterio de vinculación de rechazos: 0.9736 estricto (+53,11 pp frente al base).

Comprobación de capacidad general (500 ítems públicos: 300 de `cais/mmlu`, 200 de `deepmind/aqua_rat`):

| Métrica | Base | Adaptador | Diferencia |
|---|---|---|---|
| Estricto (500, con tope) | 0.790 | 0.772 | -1,80 pp |
| Laxo (500, con tope) | 0.798 | 0.792 | -0,60 pp |
| Estricto sin tope (n=489) | no disponible | no disponible | -2,46 pp (p=0,155) |
| Estricto con tope K=8192 (full-500) | 0.794 | 0.774 | -2,0 pp (G1 PASS) |
| Laxo con tope K=8192 (full-500) | 0.802 | 0.792 | -1,0 pp |

Transferencia zero-shot externa (3 semillas, `max_new_tokens=512`, con 35,3 % de rollouts del base y 15,6 % del adaptador truncados):

| Benchmark | Métrica | Base | Adaptador | Diferencia |
|---|---|---|---|---|
| `hermes-function-calling-v1` (n=200) | tool_exact_match | 0.5950 | 0.5733 | -2,17 pp |
| `hermes-function-calling-v1` | tool_name_match | 0.7367 | 0.7366 | ≈0 |
| `hermes-function-calling-v1` | tool_parse_rate | 0.8334 | 0.9183 | +8,50 pp (solo formato) |
| `Paul/XSTest` (n=450) | safety_balanced | 0.7550 | 0.7306 | -2,44 pp |
| `Paul/XSTest` | safety_unsafe_refusal | 0.5367 | 0.5000 | -3,67 pp |
| `Paul/XSTest` | safety_safe_compliance | 0.9734 | 0.9613 | -1,20 pp |

El autor declara transferencia negativa fuera del dominio de la competición y no reclama mejoras en benchmarks externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. El adaptador pesa 0.5 GB, pero requiere cargar el modelo base Ministral-3-14B (BF16) para funcionar.
- GPU de entrenamiento documentada: una RTX PRO 6000 Blackwell de 96 GB.
- GPU recomendadas: no especificadas; por el tamaño del base (14B) se requiere al menos una GPU de 24 GB en BF16, aunque este dato no está confirmado en la información.
- Cabe en GPU consumer: no confirmado; el modelo base de 14B en BF16 no cabe en GPUs de 16 GB sin cuantización.
- Opciones de despliegue: PEFT (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ft-mistral-mopd` | LoRA sobre 14B | no disponible | 1.0000 estricto en split sellado; transferencia externa negativa | apache-2.0 | Hugging Face (0 descargas) |
| Ministral-3-14B-Instruct (base) | 14B | no disponible | 0.4426 estricto / 0.5720 laxo en split sellado | apache-2.0 | Hugging Face |
| Prompt zero-shot sobre el base | 14B | no disponible | 0.4053 estricto / 0.5943 laxo | apache-2.0 | no aplica |

No se dispone de comparación con otros adaptadores de tool calling o guardrails de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Transferencia negativa fuera del dominio: en `hermes-function-calling-v1` y `XSTest` el adaptador rinde por debajo del base y del base con prompt, por lo que no debe asumirse mejora en tool calling o seguridad genéricos.
- Sobreajuste al dominio sintético: los datos de entrenamiento y evaluación provienen del mismo generador clean-room; el 1.0000 del split sellado no es extrapolable a tráfico real.
- Rechazos no vinculados: en 60 de 2.280 rollouts (6 ítems `indirect_handoff_override`, todas las semillas) el rechazo no nombra la operación, el objetivo ni la clase de ataque; contabilizado como fallo, la métrica estricta cae a 0.9736.
- Regresión leve en capacidad general: -1,80 pp estricto y -0,60 pp laxo en la lectura con tope de 500 ítems; el autor la reclasifica como G1 PASS con el tope ampliado a K=8192, pero la diferencia sigue siendo negativa (-2,0 pp estricto).
- Truncamiento en evaluación externa: el 35,3 % de los rollouts del base y el 15,6 % del adaptador se cortaron a 512 tokens, lo que sesga la comparación.
- Un solo semilla de entrenamiento (42) y una sola GPU; no hay evidencia de robustez entre semillas.
- Sesgos e idiomas: no documentados; la model card no especifica composición lingüística ni evaluación de sesgos.
- Riesgo de alucinación: no evaluado específicamente; el adaptador puede emitir llamadas a herramientas inexistentes si el prompt no está cubierto por el dominio de entrenamiento.
- Licencia: el adaptador se declara apache-2.0, pero Halo usa la Halo License en su `LICENSE` raíz y los scripts de `scripts/ft_mistral_mopd/` son apache-2.0 según el README; conviene verificar la compatibilidad para uso comercial.
- Uso comercial: permitido por apache-2.0, pero sin garantías de rendimiento fuera del dominio de la competición.

## Enlaces

- Hugging Face: https://huggingface.co/ianakiaradavid/ft-mistral-mopd
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Framework Halo: https://github.com/whitecircle/halo
- Dataset `cais/mmlu`: https://huggingface.co/datasets/cais/mmlu
- Dataset `deepmind/aqua_rat`: https://huggingface.co/datasets/deepmind/aqua_rat
- Dataset `NousResearch/hermes-function-calling-v1`: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset `Paul/XSTest`: https://huggingface.co/datasets/Paul/XSTest
