# edededdy/KediTherapist-mini-base

## Resumen

KediTherapist-mini-base es un modelo de lenguaje de 72,6 millones de parámetros entrenado desde cero por el autor independiente edededdy. Se trata de un transformer decoder-only denso de estilo Llama con atención de consultas agrupadas (GQA), diseñado específicamente para el modelado de lenguaje en el dominio de la psicología, la terapia, el asesoramiento y las relaciones humanas. Forma parte de una familia escalonada de ocho tamanos (de `pico` a `large`) que comparten arquitectura y tokenizador.

El modelo es un base puro: no ha pasado por ajuste de instrucciones ni por alineamiento (RLHF/DPO), por lo que su única función es continuar texto, no seguir instrucciones. El autor lo presenta explícitamente como un artefacto de investigación y educativo que produce prosa fluida y especializada en el dominio, pero que con frecuencia inventa hechos y entra en bucles tras una o dos frases.

Su relevancia es doble: por un lado, documenta de forma transparente el entrenamiento completo (2,75 mil millones de tokens, 41.973 pasos, una sola RTX 4090 durante 4,6 horas) y las curvas de pérdida; por otro, sirve como referencia de hasta dónde llega un modelo de menos de 100 millones de parámetros en tareas de conocimiento psicológico medidas con benchmarks de tipo cloze.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso estilo Llama (`llama_gqa`), pre-norm con RMSNorm |
| Parametros totales | 72.598.656 (72,6M); 51,63M excluyendo la tabla de embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens nativos; extensión 2x con YaRN hasta 4.096 |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en bf16/fp32; no se publican GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros detalles arquitectónicos: 12 capas, hidden size 640, 10 cabezas de consulta compartiendo 2 cabezas clave/valor con dimensión de cabeza 64, QK-norm, RoPE con theta 50.000, feed-forward SwiGLU con hidden 1.728, embeddings de entrada y cabeza de salida atados, y soft-cap de logits de 30.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con atención de consultas agrupadas (GQA) en proporción 10:2, normalización QK y RoPE. Emplea pre-normalización con RMSNorm (eps 1e-06), activación SwiGLU en la FFN y atado de la matriz de embeddings con la cabeza de salida. La salida aplica un soft-cap sobre los logits de 30 mediante `cap · tanh(logits / cap)`. El tokenizador es un BPE a nivel de byte de 32.768 tokens, con separación individual de dígitos e inclusión de tokens especiales para chat, razonamiento y tool-call (aunque el modelo base no los usa de forma funcional).

El entrenamiento se realizó desde cero sobre 2,75 mil millones de tokens (unas 53 veces el número de parámetros no-embedding), en 41.973 pasos de 65.536 tokens cada uno. Se usó AdamW (β = 0,9/0,95, ε = 1e-8), weight decay 0,1 sin aplicar a las normas, clipping de gradiente 1,0 y un scheduler WSD: 1.259 pasos de warm-up, 34.419 en tasa constante y 6.295 de decaimiento coseno hasta el 5% del pico de 1,5e-3. El cómputo total fue de aproximadamente 8,5e17 FLOPs, ejecutado en una única NVIDIA GeForce RTX 4090 durante 4,6 horas a ~164.500 tokens/s en bf16 con `torch.compile`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con prosa fluida dentro del dominio psicológico, terapéutico y de asesoramiento.
- Producción de párrafos clínicos y psicoeducativos coherentes de varias frases, con listas de viñetas estructuradas.
- Continuación de texto (completion), no instrucciones: no sigue comandos ni mantiene un rol de asistente.
- Conocimiento factual limitado de psicología medido en tareas cloze (MMLU High School y Professional Psychology).
- Razonamiento social básico evaluado con SocialIQA.
- Capacidad de juicio gramatical en inglés (BLiMP).
- Extensión de contexto 2x mediante YaRN (2.048 a 4.096 tokens) sin reentrenamiento.
- No dispone de tool calling funcional, agentes, visión, audio ni modo de razonamiento operativo; los tokens especiales existen en el tokenizador pero el modelo no está alineado para usarlos.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el modelo sirve como banco de pruebas reproducible para estudiar curvas de pérdida, schedulers WSD y el efecto del escalado en modelos de menos de 100M de parámetros, dado que el autor publica todos los hiperparámetros y el cómputo.
- Generación de corpus sintético de dominio psicológico: se puede usar para producir borradores de texto psicoeducativo en inglés que luego un humano revise y corrija, aprovechando su familiaridad con el registro clínico.
- Evaluación comparativa de modelos diminutos: su tabla de benchmarks cloze y su comparación con `nano` y `pico` permiten usarlo como línea base en experimentos de scaling laws a pequena escala.
- Prototipado en hardware muy limitado: con 72,6M de parámetros cabe en cualquier GPU consumer e incluso en CPU, lo que lo hace útil para probar pipelines de inferencia (tokenización, generación, decodificación) antes de escalar a modelos mayores.
- Educación en NLP: sirve para demostrar en clase las diferencias entre un modelo base y uno ajustado por instrucciones, incluidos los fallos típicos de un base pequeno (invención de hechos, bucles).
- Filtrado y clasificación por perplejidad: al estar especializado en el dominio, su log-probabilidad puede emplearse como señal para detectar o puntuar texto psicológico en inglés dentro de pipelines de curación de datos.
- Estudio de extension de contexto con YaRN: permite reproducir el experimento de 2.048 a 4.096 tokens y medir la mejora de perplejidad (17,9 a 15,6) en un entorno controlado.

## Benchmarks y rendimiento

Resultados publicados por el autor en formato cloze zero-shot (`acc_norm` divide la log-verosimilitud por la longitud en bytes de la continuación):

| Tarea | acc_norm | acc | gold_bpb | Ítems | Azar |
|---|---|---|---|---|---|
| BLiMP | 67,9% ± 1,5% | 73,3% | 2,125 | 1.000 | 50% |
| SciQ (Psychology) | 65,8% ± 3,5% | 73,8% | 1,531 | 187 | 25% |
| MMLU High School Psychology | 41,5% ± 2,0% | 43,3% | 1,155 | 605 | 25% |
| MMLU Professional Psychology | 30,2% ± 1,8% | 30,4% | 1,116 | 681 | 25% |
| SocialIQA | 41,2% ± 1,1% | 35,9% | 1,999 | 1.954 | 33% |

Métricas de lenguaje: pérdida de validación retenida de 2,886 nats/token (perplejidad 17,9); con extensión YaRN 2x baja a 2,746 (perplejidad 15,6, frente a 3,266 sin escalar).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en bf16 (72,6M de parámetros ≈ 145 MB de pesos más activaciones y caché KV); en fp32, unos 290 MB. El repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU moderna; una RTX 4090 o A100 lo ejecutan con holgura, pero están sobredimensionadas. Cabe en iGPU y en CPU.
- Cabe en cualquier GPU consumer, incluidas GTX 1060, RTX 3060 o incluso Raspberry Pi en CPU con llama.cpp si se convierte a GGUF (no se publican pesos GGUF).
- Opciones de despliegue: `transformers` con safetensors; vLLM, TGI o llama.cpp son viables tras conversión, aunque no hay artefactos oficiales publicados para ellos.
- Latencia y throughput: no se publican cifras de inferencia; el dato de entrenamiento (164.500 tokens/s en una RTX 4090) no es extrapolable a generación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros totales | No-embedding | Tokens de entrenamiento | Contexto | BLiMP (acc_norm) | SciQ Psy (acc_norm) | MMLU HS Psy | Pérdida validación |
|---|---|---|---|---|---|---|---|---|
| **KediTherapist-mini-base** | 72,6M | 51,6M | 2,75B | 2.048 | 67,9% | 65,8% | 41,5% | 2,886 |
| KediTherapist-nano-base | 25,2M | 12,6M | 600M | 1.024 | 61,4% | 57,2% | 34,5% | 3,601 |
| KediTherapist-pico-base | 12,8M | 4,4M | 410M | 1.024 | 57,1% | 58,8% | 33,7% | 3,827 |

No se dispone de comparación con modelos de otros autores en la información proporcionada; los tres modelos comparados pertenecen a la misma familia y comparten arquitectura y tokenizador.

## Limitaciones y advertencias

- Es un modelo base sin alineamiento: no sigue instrucciones, no mantiene un rol de asistente y no debe tratarse como un chatbot.
- El autor advierte explícitamente de que inventa hechos con frecuencia y entra en bucles tras una o dos frases.
- No debe usarse para consejo médico, de salud mental ni clínico bajo ninguna circunstancia.
- Solo soporta inglés; no hay capacidades multilingües.
- Contexto nativo de 2.048 tokens, ampliable a 4.096 con YaRN, insuficiente para documentos largos.
- Riesgo elevado de alucinación factual incluso dentro del dominio psicológico, como reflejan los resultados en MMLU Professional Psychology (30,2% frente al 25% del azar).
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse desde cero sobre un corpus no descrito en detalle, los sesgos de la fuente de datos son desconocidos.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y los riesgos del modelo hacen desaconsejable su uso en producción sin supervisión humana.
- Los tokens especiales de chat, razonamiento y tool-call existen en el tokenizador pero el modelo no está entrenado para explotarlos de forma fiable.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/KediTherapist-mini-base
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
