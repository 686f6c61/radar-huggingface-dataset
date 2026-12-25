# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step27

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step27` es un punto de control experimental (step 27) de un ajuste de Qwen3-30B-A3B en su variante "thinking", publicado por el usuario `mseo3` en Hugging Face. El modelo parte del checkpoint de step 21 de una ejecución con learning rate 5e-6, que a su vez derivaba de un guardado DPO v2 s188, y aplica un entrenamiento por refuerzo con recompensa sobre planes (plan-swap RL) orientado a matemáticas.

Se trata de un experimento de investigación sobre formato de planificación: el entrenamiento fuerza al modelo a generar planes identificados como propios (plan = own), a omitirlos (SKIP) o a sustituirlos por otro plan válido del mismo problema (ALT), con etiquetas de evaluación del cuerpo del plan y recompensa por resultado en la continuación. El repositorio contiene el guardado completo en fp32 convertido a bf16, con 30.532.122.624 parámetros y un tamaño de 61,1 GB.

Su relevancia es acotada: es un checkpoint intermedio de una receta de RL muy específica, sin model card descriptiva de capacidades ni datos de evaluación. Interesa a quien estudie el condicionamiento mediante planes explícitos en modelos MoE con modo de razonamiento, no como modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo `qwen3_moe` (familia Qwen3) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona un presupuesto de respuesta de 30.463 tokens en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (conversión exacta de fp32 a bf16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `qwen3_moe`, la implementación de mezcla de expertos de la familia Qwen3, con 30.532.122.624 parámetros totales según los metadatos del Hub. El repositorio se describe como una copia en bf16, mediante conversión exacta con `.to(bf16)`, de un guardado fp32 producido por el framework verl. No se detallan en la información disponible el número de expertos, los parámetros activos por token ni la distribución de capas.

El entrenamiento es una etapa de RL con recompensa por puntos ("teacher plan-swap point RL", diciembre de 2026, receta del RL v12 del modelo estudiante). Parte de `mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21`, que era a su vez el step 21 de una ejecución con learning rate 5e-6 iniciada desde el guardado DPO v2 s188; este repositorio continúa la ejecución con 4 de 8 muestras continuadas en lugar de 2, de modo que su step N equivale al step global 21+N y excluye las filas de entrenamiento de los pasos 1-21. Los datos son rollouts de entrenamiento de DAPO-Math generados por el propio teacher, con plan forzado a own, SKIP o ALT (planes alternativos válidos del mismo problema clasificados como METHOD, GOAL, NARROWER o WIDER), sin filas FOREIGN. Cada punto usa 8 muestras, con 4 de 8 continuadas hasta el final dentro de un presupuesto de 30.463 tokens de respuesta. La puntuación del cuerpo del plan forzado combina seguimiento del formato y etiqueta de fin de paso con un juez G1 y una enmienda denominada OVER-line (DONE 1, UNDER 0,5, OVER 0,5, OFF 0), más recompensa por resultado en los tokens de continuación (respuesta finalizada y correcta según el ground truth de DAPO), penalización por repetición y una divergencia KL de 0,001 respecto al punto de partida. La referencia de KL y de anclaje sigue siendo el guardado DPO v2 s188, no el step 21, y se empleó un optimizador nuevo; 32 puntos por paso, 27 pasos globales.

## Capacidades

- Generación de texto en modo de razonamiento: el nombre del checkpoint indica variante "thinking", posiblemente con etiquetas think en el formato de salida.
- Razonamiento matemático: el entrenamiento se hizo sobre rollouts de DAPO-Math y la recompensa por resultado exige respuesta final en caja correcta.
- Generación y seguimiento de planes explícitos estructurados: el objeto de entrenamiento es el cuerpo del plan y su etiqueta de fin de paso (DONE, UNDER, OVER, OFF).
- Condicionamiento por plan forzado: el modelo se entrenó para producir planes propios, omitirlos (SKIP) o aplicar planes alternativos del mismo problema (ALT).
- Capacidades de tool calling, uso de agentes, visión o audio: no disponibles en la información proporcionada.
- Multilingüismo: no disponible.

## Casos de uso

- Investigación sobre condicionamiento por planes en modelos de razonamiento: reproducir o analizar si el modelo sigue instrucciones de plan forzado (own, SKIP, ALT) en problemas matemáticos, comparando con el checkpoint de partida step 21.
- Análisis de formato de razonamiento: medir la tasa de etiquetas de fin de paso (DONE, UNDER, OVER, OFF) con un juez tipo G1 sobre cuerpos de plan, útil para estudiar colapso y sobre-razonamiento.
- Evaluación de recetas de RL con KL anclado: usar el checkpoint como ejemplo de ejecución con KL 0,001 respecto a un guardado DPO previo y presupuesto de 30.463 tokens de respuesta.
- Pruebas de estabilidad del entrenamiento: comparar el step 27 con los pasos previos del mismo run para detectar deriva de distribución o degradación de la respuesta final en matemáticas.
- Base para etapas posteriores de ajuste: sirve como inicialización intermedia en una réplica de la receta v12 antes de llegar a los pasos finales.
- Estudio de sesgo de repetición bajo penalización: el entrenamiento incluye penalty de repetición y un número reducido de muestras continuadas (4 de 8), lo que permite analizar el efecto de la penalización en la verbosidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: con 30.532.122.624 parámetros, en bf16 el peso ocupa aproximadamente 61 GB, lo que exige al menos 64-80 GB de VRAM o descarga a CPU. En cuantización de 8 bits serían unos 31 GB y en 4 bits unos 15-16 GB, pero no se han publicado cuantizaciones de este checkpoint.
- GPU recomendadas: GPU de 80 GB (A100, H100) para el checkpoint bf16. Para Consumer GPU solo resultaría viable con cuantización agresiva, sin confirmación del autor.
- Opciones de despliegue: no disponibles. La arquitectura `qwen3_moe` sugiere servir mediante motores con soporte de MoE (por ejemplo vLLM o TGI) y, para cuantización, herramientas tipo llama.cpp/Ollama, pero no hay confirmación en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (`mseo3/qwen3-30b-a3b-thinking-planfmt-...-step27`) | 30.532.122.624 | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Modelo base de la familia Qwen3 MoE de 30B con activos 3B | no disponible | no disponible | no disponible | etapa base de los experimentos anteriores del mismo autor (`mseo3/qwen3-30b-a3b-thinking-planfmt-...`) |
| Checkpoints previos del mismo run (step 21, DPO v2 s188) | no disponible | no disponible | no disponible | publicados por el mismo autor; no se describen aquí sus detalles |

No hay datos de rendimiento comparativo entre estos checkpoints en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (step 27) de un experimento de investigación, no un modelo final; no se han publicado evaluaciones.
- No dispone de licencia declarada, por lo que no se puede asumir uso comercial sin confirmación del autor.
- No se declaran idiomas soportados ni longitud de contexto; cualquier afirmación sobre ellos sería una inferencia.
- El entrenamiento es exclusivamente matemático (DAPO-Math) con un componente de planificación muy específico, lo que limita la generalización a otras tareas.
- Riesgo de alucinación y de formato: el modelo está condicionado a generar planes y etiquetas de paso, y el propio entrenamiento premia patrones concretos de formato (DONE, UNDER, OVER, OFF) que pueden aparecer fuera de contexto.
- El anclaje KL es respecto a un guardado DPO anterior (v2 s188) y no al step 21, de modo que la deriva respecto al estado inmediatamente anterior no está controlada por ese término.
- El repositorio pesa 61,1 GB y no ofrece versiones cuantizadas; su despliegue en producción requeriría GPU de 80 GB o cuantización externa.
- Solo se han continuado 4 de 8 muestras por punto dentro de un presupuesto máximo de 30.463 tokens, lo que puede sesgar el comportamiento en respuestas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step27
- Checkpoint de partida (step 21): https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 (referenciado en la model card con el identificador 31345f2c)
- Guardado DPO superior (v2 s188) y referencia de KL: disponible a través de las rutas mencionadas en la model card, sin enlace directo en la información proporcionada
- Se menciona `MANIFEST.md5` dentro del repositorio para listar el resto de ficheros
- No se han encontrado en la información proporcionada papers, blogs, repositorios o demos adicionales.
