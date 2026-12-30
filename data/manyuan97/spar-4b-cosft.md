# manyuan97/SPAR-4B-CoSFT

## Resumen

SPAR-4B-CoSFT es un checkpoint de 4.539.265.536 parámetros (aproximadamente 4,5B) desarrollado por Meituan Robotics, derivado mediante un ajuste fino supervisado por conjunción (Co-SFT) sobre el backbone Qwen/Qwen3.5-4B. Forma parte del proyecto SPAR (Scaling Native Robot Use in Foundation Models from Pre-Training to Real-Time Deployment) y está orientado a robótica y agentes de uso de robots (robot-use-agent) en el ámbito de la IA encarnada (embodied AI).

El modelo resuelve el problema de dotar a un VLM compacto de capacidades nativas de control robótico sin añadir cabezas de acción ni modificar el vocabulario: mantiene el backbone sin alteraciones y expresa las acciones en un protocolo JSON estándar. Opera en modo dual, con razonamiento cinemático mediante etiquetas think (CoT) o en modo rápido 0-CoT con comandos ΔEEF (delta del efector final).

Su relevancia actual radica en que actúa como inicialización previa al RL y como política encarnada generalista de 4B, entrenado sobre trayectorias completas de manipulación procedentes de múltiples fuentes de simulación y anclas espaciales y textuales de VLM. Se publica bajo licencia Apache 2.0 con pesos en safetensors y compatibilidad con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (backbone Qwen/Qwen3.5-4B: 24 capas Gated DeltaNet + 8 capas de atención completa) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio con vLLM (`--max-model-len 32768`); longitud nativa no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SPAR-4B-CoSFT parte de Qwen/Qwen3.5-4B sin modificar: conserva 24 capas Gated DeltaNet y 8 capas de atención completa, sin cabezas de acción adicionales ni cambios en el vocabulario, y preserva los 24 tensores `linear_attn.A_log` en float32. La etapa de entrenamiento corresponde al Stage 2 del ciclo de vida SPAR: Co-SFT multi-fuente por episodio completo y Co-SFT con VLM, sobre un protocolo JSON estándar entre bloques de código (fenced JSON).

El modelo se entrenó con trayectorias completas de manipulación procedente de múltiples fuentes de simulación, junto con anclas espaciales y textuales de VLM. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. El control es de modo dual: razonamiento cinemático con etiquetas think o 0-CoT rápido con JSON de ΔEEF. El número de autoría del informe es arXiv:2612.22941.

## Capacidades

- Generación de texto y razonamiento visual y lingüístico propio de un VLM (pipeline image-text-to-text).
- Control robótico mediante comandos JSON de delta del efector final (ΔEEF).
- Modo dual: razonamiento cinemático con etiquetas think o ejecución rápida 0-CoT.
- Agentes de uso de robots (robot-use-agent) y razonamiento multi-paso en bucle cerrado.
- Manipulación en simulación con múltiples perturbaciones fuera de distribución (LIBERO-Plus, LIBERO-Pro).
- Tareas bimanuales no vistas (RoboDojo Strat-432, 54 tareas de doble brazo).
- Capacidades de VLM evaluadas en 16 benchmarks (59.214 muestras).
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Audio: no disponible.

## Casos de uso

- Evaluación en simulación de manipulación: el modelo sirve como política directa en librerías como LIBERO, con un 94,04% en LIBERO-2000, integrándose en bucles cerrados mediante el script `examples/eval/eval_libero.sh` del repositorio.
- Inicialización previa al RL: al ser un checkpoint Stage-2 Co-SFT con 0 de sobrecoste de adaptadores, se usa como punto de partida para entrenamiento por refuerzo posterior sin rehacer el backbone.
- Despliegue en tiempo real con vLLM: se puede servir con `vllm serve` en bfloat16 y prefix caching, con ventana de 32.768 tokens, para atender consultas de control de baja latencia.
- Control robótico de doble brazo: el modelo genera comandos ΔEEF en JSON para tareas bimanuales, con evaluación oficial en RoboDojo Strat-432.
- Investigación de VLM encarnados: funciona como referencia de 4B para comparar razonamiento cinemático (etiquetas think) frente a ejecución rápida (0-CoT).
- Prototipado de agentes robóticos: el formato JSON estándar permite integrar las salidas en pipelines de ejecución existentes sin ingeniería de adaptadores.

## Benchmarks y rendimiento

Resultados en modo 0-CoT rápido con JSON estándar:

| Benchmark | SPAR-4B-CoSFT |
|---|---|
| LIBERO-2000 | 94,04% (1.877 / 1.996) |
| LIBERO-Plus (7 perturbaciones OOD) | 80,57% (1.124 / 1.395) |
| LIBERO-Pro (4 perturbaciones OOD) | 76,30% (1.455 / 1.907) |
| RoboDojo Strat-432 (54 tareas bimanuales no vistas) | 5,62% SR / 9,98 de score oficial |
| Conjunto de 16 benchmarks VLM (59.214 muestras) | 71,09% |

No constan en la información disponible resultados comparativos frente a otros modelos concretos; las cifras anteriores son las publicadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 4,539B de parámetros en bfloat16 se sitúa aproximadamente en 9-10 GB de VRAM, y con cuantización de 4 bits en torno a 3-4 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; el despliegue documentado usa vLLM, que requiere GPU con suficiente memoria para el modelo y el KV cache.
- Cabe en GPU de consumo: no confirmado en la información; los tamaños de VRAM estimados indican compatibilidad con tarjetas de 16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: vLLM (>= 0.34.0 recomendado para preservar el A_log en FP32), con `--dtype bfloat16 --enable-prefix-caching --max-model-len 32768`. También es compatible con la librería transformers. llama.cpp, Ollama y TGI no están documentados como soportados.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 9,1 GB.

## Comparativa con modelos similares

No se ha publicado una comparativa frente a modelos alternativos en la información disponible. Como referencia, el propio autor compara el modelo únicamente con los resultados de su benchmark interno; no hay datos de otros 4B encarnados o VLM robóticos para tabular.

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-4B-CoSFT | 4.539.265.536 | 32.768 en vLLM (nativo no disponible) | LIBERO-2000 94,04%; VLM 71,09% | Apache 2.0 | Hugging Face (transformers/safetensors) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información publicada.
- Riesgo de alucinación: al ser un VLM, puede generar salidas correctas en formato pero inconsistentes espacialmente; no se describen análisis de fallos.
- Rendimiento bajo en tareas bimanuales no vistas: RoboDojo Strat-432 obtiene solo 5,62% de tasa de éxito, muy inferior a las tasas en LIBERO, lo que indica una generalización limitada fuera de la distribución de entrenamiento.
- Limitaciones de idioma: los idiomas soportados no están especificados.
- Sensibilidad de precisión: el modelo preserva los tensores `linear_attn.A_log` en float32; servir con vLLM anterior a 0.34.0 puede comprometer esta precisión.
- Licencia: Apache 2.0, sin restricciones indicadas para uso comercial; no se mencionan cláusulas adicionales.
- Despliegue en producción: el autor recomienda bfloat16 y prefix caching; no hay datos de latencia en tiempo real para validar la promesa de despliegue en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-4B-CoSFT
- Página del proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- Paper PDF: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- GitHub: https://github.com/manyuan97/spar
- Colección: https://huggingface.co/collections/manyuan97/spar
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
