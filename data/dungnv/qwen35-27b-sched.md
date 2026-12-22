# dungnv/qwen35-27b-sched

## Resumen

`dungnv/qwen35-27b-sched` no es un modelo de lenguaje generativo, sino un conjunto de cabezales auxiliares (MLPs pequeños) entrenados sobre estados ocultos de **Qwen3.5-27B** para predecir cuántos tokens de salida quedan en cada paso de decodificación. El objetivo es habilitar planificación de peticiones sensible a la longitud (length-aware scheduling) en motores de inferencia, siguiendo enfoques tipo TRAIL (SRPT por bins) y poset scheduling con radios conformales.

El paquete incluye además un predictor BERT a nivel de prompt (para peticiones que aún no han empezado a decodificar), radios conformales split-conformal con alpha 0.5, y los datasets de longitudes de salida generadas con Qwen3.5-27B en modo greedy. El autor es `dungnv` y el repositorio ocupa 0,6 GB.

Su relevancia actual radica en que la gestión eficiente de colas en serving LLM depende críticamente de estimar la longitud de salida; estos cabezales ofrecen una vía ligera (MLP de ~3M parámetros sobre hidden states de 5120 dimensiones) para obtener esa señal sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas ocultas (Linear 5120→512→512→out) sobre hidden state de la capa 30 de Qwen3.5-27B; incluye predictor BERT a nivel de prompt |
| Parametros totales | No disponible de forma explícita; el MLP tiene ~3M parámetros por cabezal (5120·512 + 512·512 + 512·out) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-27B, no especificada) |
| Tipos de cuantizacion | No disponible (pesos en fp16 y checkpoints .pt) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (state_dict) y `.npz` para radios conformales; datos en `.jsonl` |

## Arquitectura y entrenamiento

Cada cabezal de decodificación es un MLP `Linear(5120, 512) -> ReLU -> Dropout -> Linear(512, 512) -> ReLU -> Dropout -> Linear(512, out)` que consume el tensor `out[0]` de la capa 30 (0-based sobre 64 capas) de Qwen3.5-27B, una capa de atención lineal Gated DeltaNet. Es importante señalar que este tensor es la salida del bloque **antes** de la suma residual (vLLM pliega el residual add en el fused add-RMSNorm de la capa siguiente), por lo que no coincide con lo que devuelve `output_hidden_states` de Hugging Face. Los inputs se estandarizan con `mu`/`sigma` del checkpoint.

Existen tres variantes de readout: `binned` (80 logits sobre bins de 409,6 tokens en 0-32768, con `softmax(z) @ bin_mids`), `progress` (`p = sigmoid(z)` como fracción completada, con `t·(1-p)/p` y clipping a [1e-3, 1] y [0, 32766]) y `absolute` (`clamp(z, 0, 200)²`). Los datos de entrenamiento se generaron con Qwen3.5-27B servido en vLLM 0.17.1 en modo eager, greedy (temperatura 0), thinking activado y `max_tokens` 32768, descartando trazas que alcanzaron el tope. Solo se almacenaron pasos **antes** de la etiqueta think de cierre, de modo que ningún cabezal ha visto estados de la fase de respuesta (12% de los pasos en ForeLen y 29-37% en chat), lo que provoca predicciones fuera de distribución en esa fase.

Los pools de datos son ForeLen (sin LiveCodeBench) para `base` y WildChat-1M + LMSYS-Chat-1M para `chat`, deduplicados y con splits disjoint por prompt: base tiene 10.744 train / 2.687 calibración / 2.870 eval; chat tiene 14.975 / 1.883 / 1.873. Los radios conformales split-conformal se ajustan por paso `t` con `alpha = 0.5`, con `M0` como último paso con al menos 20 residuales y `q_t` constante después.

## Capacidades

- Predicción de tokens restantes de salida en cada paso de decodificación (tres variantes: binned, progress, absolute).
- Predicción a nivel de prompt mediante BERT (clave de admisión para peticiones en cola que aún no decodifican).
- Cuantificación de incertidumbre mediante radios conformales por paso (`q_by_step[t]`).
- Soporte para dos dominios de prompts: ForeLen (`base`) y conversacional WildChat/LMSYS (`chat`).
- Integración con planificación SRPT estilo TRAIL y poset scheduling conformal.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento propio.

## Casos de uso

- Planificación SRPT en motores de serving: usar el cabezal `binned` junto con smoothing bayesiano entre pasos (como en TRAIL) para ordenar peticiones por tiempo restante estimado y reducir la latencia media en cola.
- Admisión y control de colas: el predictor BERT a nivel de prompt permite asignar prioridad o rechazar peticiones largas antes de iniciar la decodificación, evitando bloquear el batch.
- Planificación con garantías conformales: usar el cabezal `progress` o `absolute` junto con los radios `q_by_step[t]` (alpha 0,5) para construir intervalos de confianza sobre el tiempo restante y aplicar poset scheduling con cotas probabilísticas.
- Enrutado entre réplicas heterogéneas: enviar peticiones cortas a GPUs pequeñas y peticiones largas a nodos con mayor capacidad, usando la predicción de longitud como señal de enrutamiento.
- Gestión de presupuesto de tokens: en aplicaciones con límite de tokens por usuario o por ventana, estimar la longitud esperada para decidir truncado, streaming o degradación de calidad.
- Investigación en sistemas LLM: reproducir experimentos de scheduling usando los `lengths.jsonl` incluidos (greedy, cap 32768) y los prompts ForeLen/WildChat/LMSYS para comparar políticas de planificación.
- Análisis de fases de razonamiento: los ficheros `lengths.jsonl` incluyen `T` (posición de la etiqueta think de cierre), `out_len`, `finish`, `think_closed` y `prompt_len`, útiles para estudiar la distribución de longitudes de razonamiento por dominio.

## Benchmarks y rendimiento

Precisión en eval held-out, por token sobre todos los pasos de decodificación almacenados (solo fase de razonamiento), objetivo = tokens restantes de la salida completa:

| Pool | Cabezal | MAE / p90 / Spearman (`_outlen`) | MAE / p90 / Spearman (solo razonamiento) |
|---|---|---|---|
| base | binned | 1633 / 3860 / 0,796 | 1774 / 4293 / 0,801 |
| base | progress | 2172 / 5269 / 0,749 | 2253 / 5369 / 0,750 |
| base | absolute | 1743 / 4282 / 0,797 | 2623 / 6858 / 0,776 |
| chat | binned | 843 / 2012 / 0,716 | 1348 / 2925 / 0,514 |
| chat | progress | 1074 / 2577 / 0,636 | 1511 / 3190 / 0,530 |
| chat | absolute | 859 / 2109 / 0,709 | 1504 / 3183 / 0,542 |

Radios conformales (mediana de `q_t`, alpha 0,5, `_outlen`): base progress 1579, base absolute 1147, chat progress 764, chat absolute 639.

## Requisitos de hardware

- Los cabezales son MLPs de ~3M parámetros: inferencia trivial en CPU o en la misma GPU que sirve el modelo base.
- Requisito real: acceso al hidden state de la capa 30 de Qwen3.5-27B durante la decodificación, lo que exige ejecutar el modelo base (27B) en vLLM u otro motor que permita capturar `out[0]` de esa capa.
- VRAM estimada del modelo base Qwen3.5-27B: no disponible en la información proporcionada (depende de cuantización y del motor).
- GPU recomendadas para el modelo base: no disponibles en la información proporcionada; para los cabezales, cualquier GPU o CPU.
- Despliegue: vLLM 0.17.1 en modo eager fue el entorno usado para generar los datos; no se documentan otras opciones (llama.cpp, Ollama, TGI) para los cabezales.
- Latencia y throughput de los cabezales: no disponibles; el coste de un MLP 5120→512→512→out es despreciable frente a un paso de decodificación del modelo base.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia conceptual, los enfoques de predicción de longitud para scheduling incluyen TRAIL (binned head con smoothing bayesiano) y poset scheduling conformal, ambos citados en la model card como los métodos que estos cabezales alimentan. No hay datos de otros cabezales públicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los cabezales solo han visto estados de la fase de razonamiento (antes de la etiqueta think de cierre); las predicciones en la fase de respuesta están fuera de distribución (12% de pasos en ForeLen, 29-37% en chat).
- Dependencia crítica del tensor exacto: `out[0]` de la capa 30 antes de la suma residual. Usar `output_hidden_states` de Hugging Face produce resultados incorrectos.
- Solo válidos para Qwen3.5-27B con la configuración concreta de captura; no son transferibles a otros modelos o capas.
- Entrenados sobre datos greedy (temperatura 0); el comportamiento con muestreo estocástico no está caracterizado.
- MAE elevados en el pool `base` (1633-2172 tokens), lo que limita su utilidad para peticiones muy cortas o para presupuestos ajustados.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento continuado.
- Los radios conformales asumen intercambiabilidad entre calibración y test; su validez depende de que la distribución de prompts no cambie.

## Enlaces

- Hugging Face: https://huggingface.co/dungnv/qwen35-27b-sched
- Dataset ForeLen citado: https://huggingface.co/datasets/abinzzz/ForeLen
- WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- LMSYS-Chat-1M: https://huggingface.co/datasets/lmsys/lmsys-chat-1m
