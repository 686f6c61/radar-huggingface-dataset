# mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s40

## Resumen

`klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s40` es un checkpoint de investigación publicado por el usuario `mseo3` el 25 de diciembre de 2026. Se trata de una copia en bf16 (conversión exacta desde el guardado en fp32) del paso 40 de la ejecución `afd_klear8b_v12s40_plain_kall_hold1`, un proceso de destilación on-policy sobre el modelo base `mseo3/klear8b-planswap-rl-v12-s40`.

El modelo emplea el tokenizador y la plantilla de chat de Qwen3 y cuenta con 8.190.735.360 parámetros (aproximadamente 8,2 mil millones). La innovación principal es el esquema de entrenamiento: el estudiante genera soluciones completas de forma autónoma (temperatura 1.0, límite de 32.768 tokens) y un profesor Qwen3-30B en formato "plan" puntúa únicamente los tokens de la línea de plan dentro del razonamiento y los tokens de cierre `<|/plan|>`, aproximadamente el 2 % de cada solución.

Es relevante ahora porque documenta una técnica de destilación selectiva de tokens: el resto de tokens muestreados se ancla al modelo de partida mediante una regularización KL (coeficiente 0,001) y una señal de ventaja acotada a ±2, mientras que los tokens de plan reciben una ventaja acotada a ±10. El resultado es un modelo de 8B que hereda el formato de planificación del profesor sin perder las capacidades del modelo de inicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del Hub) |
| Parametros totales | 8.190.735.360 (8,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (límite de generación durante el entrenamiento); ventana nativa no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3 según los metadatos del Hub, con 8,19 mil millones de parámetros en precisión bf16 y un tamaño de repositorio de 16,4 GB. El tokenizador y la plantilla de chat son idénticos a los de `v12 s40` (modelo de partida y predecesor de la ejecución). La model card no detalla número de capas, dimensión de atención ni mecanismos específicos como atención lineal o decodificación especulativa.

El entrenamiento es una destilación on-policy de 60 pasos con 32 problemas por paso, guardando cada 10 pasos y evaluando en validación cada 10 (dos veces). En cada paso el estudiante genera soluciones completas sin parte de análisis (formato "plan line -> work"), con temperatura 1.0 y tope de 32.768 tokens. Un profesor Qwen3-30B-A3B en formato plan (`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33`, mismo tokenizador) puntúa exclusivamente los tokens de la línea de plan y los cierres `<|/plan|>`. Los tokens de plan reciben ventaja `A = clamp(log pT - log pS_old, ±10)`; el resto de tokens muestreados se ancla al modelo de inicio con `A = 1.0 × w × clamp(log pSTART - log pS_old, ±2)`. La pérdida es la media por token de `-A log pS` más un término KL de 0,001 hacia el modelo de partida sobre todos los tokens muestreados. El marcador `<|plan|>`, el trabajo y la respuesta no son enseñados por el profesor. El checkpoint es una conversión exacta a bf16 del guardado en fp32 del paso 40.

## Capacidades

- Generación de texto con formato estructurado de planificación: línea de plan seguida de trabajo, sin sección de análisis.
- Razonamiento en modo "thinking" implícito en el formato de plan; el modelo escribe soluciones completas antes de responder.
- Capacidad de seguir el formato heredado del modelo de partida (`klear8b-planswap-rl-v12-s40`) gracias al anclaje KL.
- Soporte multilingüe: no disponible en la información del modelo (heredado de Qwen3, pero sin confirmación en la model card).
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el formato de planificación sugiere capacidad de descomposición secuencial, pero no está validado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en destilación on-policy: el checkpoint sirve como referencia reproducible de un esquema de destilación selectiva de tokens de planificación (2 % del total) con anclaje KL al modelo de inicio, útil para comparar curvas de entrenamiento y estabilidad.
- Evaluación de formatos estructurados de razonamiento: permite estudiar hasta qué punto un modelo de 8B aprende el formato "plan line -> work" de un profesor de 30B cuando solo se supervisa la línea de plan.
- Línea base para experimentos de RL sobre modelos Qwen3 de 8B: el paso 40 de una ejecución de 60 pasos con validación intermedia puede usarse como punto de partida controlado.
- Análisis de transferencia de tokenizador: al compartir tokenizador y plantilla de chat con Qwen3, facilita comparaciones directas con otros checkpoints de la misma familia sin recalibrar el pipeline.
- Estudio de regularización KL en destilación: el coeficiente 0,001 sobre todos los tokens muestreados permite medir el compromiso entre fidelidad al modelo de inicio y adopción del formato del profesor.
- Prototipado de pipelines de evaluación con vLLM o llama.cpp sobre checkpoints bf16 safetensors de tamaño medio (16,4 GB de repositorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache; con contexto de 32.768 tokens el consumo total puede superar los 20-24 GB según lote.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia a contexto completo y lotes grandes; L40S o RTX 4090 para lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización o con contexto reducido; en bf16 y contexto largo puede requerir offloading.
- Opciones de despliegue: vLLM y TGI para bf16 safetensors; llama.cpp y Ollama requieren conversión previa a GGUF (cuantización no publicada en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s40 | 8,19B | 32.768 (entrenamiento) | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| mseo3/klear8b-planswap-rl-v12-s40 (modelo de partida) | ~8B (no confirmado) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face |
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33 (profesor) | ~30B totales, MoE A3B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face |
| Qwen3-8B (referencia de familia) | ~8B | 32.768+ (según familia Qwen3) | Benchmarks públicos de Qwen3 | Sujeta a licencia de Qwen3 | Hugging Face |

La información disponible no permite comparar rendimiento numérico entre estos modelos; las filas se basan únicamente en metadatos del Hub y la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluación de sesgos en la model card.
- Riesgo de alucinación: no cuantificado; al ser un checkpoint de destilación parcial (solo 2 % de tokens supervisados), el comportamiento en dominios fuera del formato de plan puede desviarse del esperado.
- Limitaciones de contexto: el límite de 32.768 tokens corresponde a la configuración de generación durante el entrenamiento, no necesariamente a la ventana nativa del modelo Qwen3 subyacente.
- Restricciones de licencia: la licencia no está declarada en el Hub, lo que impide confirmar el uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Checkpoint de investigación: 0 descargas y 0 likes, sin pipeline declarado; no es un modelo validado para producción.
- Ausencia de parte de análisis: el formato "plan line -> work" elimina la sección de análisis, lo que puede degradar tareas que dependen de razonamiento explícito no estructurado.
- Entrenamiento de solo 60 pasos: el modelo refleja el paso 40 de una ejecución corta; su convergencia no está documentada.
- Dependencia del profesor: el rendimiento en tareas de planificación está acotado por el profesor Qwen3-30B-A3B utilizado, cuyos benchmarks tampoco se publican.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-hold1-s40
- Modelo de partida: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- Profesor: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
