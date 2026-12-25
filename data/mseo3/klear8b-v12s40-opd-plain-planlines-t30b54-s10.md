# mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-s10

## Resumen

`klear8b-v12s40-opd-plain-planlines-t30b54-s10` es un checkpoint de un modelo de 8.190.735.360 parámetros exportado en `safetensors` (copia bf16 exacta de un guardado fp32) por el usuario **mseo3**, con arquitectura basada en Qwen3 según los metadatos del Hub. No es un modelo base entrenado desde cero: es el paso 10 de un proceso de destilación on-policy (`afd_klear8b_v12s40_plain`) aplicado sobre `mseo3/klear8b-planswap-rl-v12-s40`, usando como profesor `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33`.

El experimento entrena únicamente los tokens de la línea de plan dentro del bloque de razonamiento y el token de cierre `|/plan|` (alrededor del 2 % de una solución); el marcador de apertura, el trabajo y la respuesta no se entrenan. La pérdida combina una señal de ventaja `A = clamp(log pT − log pS_old, ±10)` con regularización KL de 0,001 frente al modelo inicial, sobre 60 pasos, 32 problemas por paso y un límite de 32 768 tokens por solución generada por el estudiante a temperatura 1,0.

Su relevancia es principalmente de investigación y trazabilidad: documenta una receta reproducible de destilación on-policy con un teacher MoE de 30B (activación 3B, a juzgar por el sufijo `a3b`) sobre un estudiante denso de 8B que comparte tokenizador. No hay todavía señales de comunidad (0 descargas, 0 likes en la fecha de creación) y no se publican métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estilo Qwen3 (según tags `qwen3` del Hub; detalles de capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no consta como MoE; el teacher sí usa sufijo `a3b` pero es otro modelo) |
| Longitud de contexto | No disponible (el entrenamiento usa un límite de generación de 32 768 tokens) |
| Tipos de cuantizacion | No disponible (repo en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (copia bf16 de un guardado fp32; tamaño de repo 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `klear8b-planswap-rl-v12-s40` y sobre él aplica una destilación on-policy frente a un teacher Qwen3-30B en formato "plan" (en una variante con modo de razonamiento "thinking"), que comparte tokenizador con el estudiante. En cada paso el estudiante genera soluciones completas de forma autónoma (temperatura 1,0, tope de 32 768 tokens) y el teacher únicamente puntúa los tokens producidos por el estudiante. Los tokens entrenados son los de la línea de plan dentro del bloque de razonamiento y el cierre `|/plan|` de cada línea, aproximadamente el 2 % de una solución; el marcador de apertura `|plan|`, el trabajo posterior y la respuesta final quedan fuera de la pérdida.

La señal de entrenamiento es una ventaja `A = clamp(log pT − log pS_old, ±10)` y la pérdida es la media por token de `−A · log pS` más un término KL de coeficiente 0,001 contra el modelo de partida en esos mismos tokens. La configuración de ejecución registrada incluye 2 "student cards", 32 problemas por paso, 60 pasos, guardado y validación cada 10 pasos (dos ejecuciones de validación) y un teacher servido vía API compatible en `http://afd_teacher_g1:8011/v1`. El tokenizador y la plantilla de chat son idénticos a los de v12 s40; `MANIFEST.md5` lista el resto de ficheros del repo.

## Capacidades

- Generación de texto autoregresiva con un formato estructurado de planificación en línea de plan dentro del razonamiento (herencia de la receta planswap).
- Razonamiento en modo "thinking" con bloques delimitados por el marcador `|plan|` y su cierre `|/plan|` (etiquetas de tipo pipe, según la model card).
- Generación de soluciones largas, con un límite de entrenamiento de 32 768 tokens para la solución completa.
- Razonamiento multi-paso implícito en la estructura plan-luego-trabajo heredada del modelo base `klear8b-planswap-rl-v12-s40`.
- Soporte de tool calling, uso de agentes, visión, audio y capacidades multilingües: no disponible (no documentado en la model card).

## Casos de uso

- Investigación en destilación on-policy: reproducir o analizar la receta completa (ventaja clamped, KL de 0,001, entrenamiento solo de tokens de plan) para estudiar cómo se transfiere la planificación desde un teacher de 30B a un estudiante de 8B.
- Ablaciones sobre formato de planificación: dado que solo se entrena la línea de plan y el cierre `|/plan|`, sirve para aislar el efecto de ese 2 % de tokens frente al resto de la solución en tareas de razonamiento estructurado.
- Baseline de comparación con el modelo de partida: al ser la copia bf16 del paso 10 de la ejecución (`s10`), permite comparar checkpoints intermedios del mismo run.
- Servido en GPU de gama alta con vLLM o TGI: 8,19B parámetros en bf16 (≈16,4 GB de pesos) caben en una A100 40 GB o H100 con miles de tokens de contexto.
- Inferencia local con cuantización GGUF generada externamente (por ejemplo con llama.cpp) si se necesita reducir huella de VRAM, aunque no se publican ficheros GGUF en el repo.
- Docencia y divulgación sobre técnicas de destilación: el repo incluye `MANIFEST.md5` y parámetros de ejecución explícitos, lo que facilita explicar el pipeline paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: alrededor de 16,4 GB solo en pesos, más overhead de KV cache; estimado ≥ 20 GB para contextos moderados y bastante más si se alcanzan los 32 768 tokens de generación.
- GPU recomendadas: A100 40/80 GB, H100, L40S o H200. Una A100 40 GB permite cargar los pesos en bf16 con margen para KV cache de contexto medio.
- GPU de consumo: encaja en una RTX 4090 (24 GB) solo con contextos limitados y sin gran concurrencia en bf16; con cuantización a 8 bits o 4 bits (generada por el usuario, no publicada) cabría con contexto mayor.
- Opciones de despliegue: vLLM, TGI o SGLang para servido en GPU; llama.cpp/Ollama únicamente si se convierte a GGUF. No se proporcionan recetas de despliegue en el repo.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-s10` | 8,19B | No disponible | No disponible | 0 descargas, 0 likes | Checkpoint intermedio (paso 10) de una destilación on-policy |
| `mseo3/klear8b-planswap-rl-v12-s40` | No disponible (familia klear8b, ~8B) | No disponible | No disponible | Referenciado como modelo base en la model card | Modelo inicial del estudiante en este experimento |
| `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33` | No disponible (nombre sugiere ~30B con ~3B activos) | No disponible | No disponible | Referenciado como teacher | Teacher usado para puntuar tokens del estudiante; comparte tokenizador |
| Qwen3-8B (modelo público base de la familia) | ~8B | No disponible en esta ficha | No disponible en esta ficha | Público en Hub | Arquitectura de referencia de la familia; no evaluado en este experimento |

## Limitaciones y advertencias

- No dispone de licencia declarada en el Hub: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Es un checkpoint de un run de investigación con 0 descargas y 0 likes; no ha sido validado por terceros ni cuenta con evaluaciones publicadas.
- No se documentan idiomas soportados ni longitudes de contexto máximas; la única cifra conocida (32 768 tokens) es un límite de generación durante el entrenamiento, no el contexto del modelo.
- El entrenamiento solo afecta a los tokens de la línea de plan y al cierre `|/plan|` (≈2 % de una solución), por lo que las capacidades generales son esencialmente las del modelo base, con un posible sesgo hacia ese formato.
- El formato de respuesta depende del tokenizador y la plantilla de chat de v12 s40; usar otra plantilla puede degradar la salida.
- Riesgo de alucinación no evaluado: no se han medido tasas de error factual.
- No se incluyen pesos GGUF ni cuantizaciones listas para consumo; el repo solo contiene safetensors en bf16 (16,4 GB).
- El único enlace externo encontrado en la búsqueda web (vídeo de Pinterest Try On) no guarda relación con el modelo y no se incluye como recurso.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-v12s40-opd-plain-planlines-t30b54-s10
- Modelo base referenciado: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- Teacher referenciado: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step33
- Paper, blog, repositorio o demo: no disponible
