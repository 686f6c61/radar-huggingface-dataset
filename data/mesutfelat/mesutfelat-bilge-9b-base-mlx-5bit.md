# mesutfelat/mesutfelat-Bilge-9B-base-MLX-5bit

## Resumen

mesutfelat-Bilge-9B-base-MLX-5bit es una conversión comunitaria a formato MLX de 5 bits del modelo Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (Turquía). Se trata de un modelo base (no instruido, sin plantilla de chat) de 9.031.693.312 parámetros orientado a generación de texto en turco e inglés, pensado para servir como base de ajuste fino o para tareas de completado de texto. La conversión la firma mesutfelat, que se identifica como Lead AI Architect en Nokia y la realiza a título personal, sin vinculación oficial con TÜBİTAK.

El interés de esta ficha reside en dos frentes. Por un lado, el modelo original Bilge-9B-base es una de las pocas apuestas públicas de tamaño medio (9B) con foco explícito en turco, un idioma con escasa representación en los grandes modelos abiertos. Por otro, esta conversión permite ejecutar el modelo en Apple Silicon con un peso de 6,21 GB y un pico de memoria MLX de 6,70 GB, lo que lo sitúa al alcance de portátiles y equipos de sobremesa con memoria unificada amplia.

La conversión aplica cuantización de 5 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16) sobre las proyecciones del transformer, el embedding de tokens y la cabeza de salida, manteniendo las capas de normalización en bfloat16. El autor publica una evaluación comparativa frente al modelo en bf16 sobre tareas de turco (perplejidad, QA extractiva y clasificación de noticias), con intervalos de confianza bootstrap, lo que añade trazabilidad poco habitual en conversiones comunitarias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tag `qwen3`); detalles internos no disponibles |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 5 bits (MLX), grupos afines de 64 pesos con escala y sesgo bf16; normalizaciones en bf16 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (MLX), 6,21 GB en disco; 5,50 bits por parámetro original incluyendo cabeceras y metadatos |
| Modelo base | BILGEM-AI/Bilge-9B-base (revisión `80a1afcddd45b33cebad7924d3233316d33dde88`) |
| Librería | mlx-lm 0.31.1 |
| rope_theta | 1000000 |
| eos_token_id | 1 (preservado como `[1]` por el conversor) |

## Arquitectura y entrenamiento

El modelo subyacente es Bilge-9B-base, un transformer de 9B parámetros etiquetado en Hugging Face con la familia `qwen3`, lo que sugiere una arquitectura derivada de Qwen3 (atención con RoPE, `rope_theta` de 1.000.000). No se dispone de información pública en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Al ser un modelo base, no incorpora plantilla de chat ni ajuste por instrucciones.

La conversión a MLX cuantiza las proyecciones del transformer, el embedding de tokens y la cabeza de salida a 5 bits con grupos de 64 pesos y parámetros de escala/sesgo en bfloat16; las capas de normalización permanecen en bfloat16. El conversor copió `rope_theta` desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1, preservó `eos_token_id` como lista y dejó intactos `tokenizer.json`, `tokenizer_config.json`, `generation_config.json` y los ficheros de licencia. El autor verificó la conversión sin cuantizar: coincidencia del 100,00% en el token más probable entre MLX y PyTorch en fp32, KL media de 1,98e-09 nats y diferencia máxima de logits de 0,0147.

## Capacidades

- Generación de texto y completado de texto en turco e inglés (modelo base, sin instrucciones).
- Razonamiento y conocimiento general heredado del modelo base (no evaluado en esta conversión).
- Capacidad de servir como base para ajuste fino supervisado o DPO en tareas en turco.
- Ejecución local en Apple Silicon mediante mlx-lm.
- No dispone de plantilla de chat: requiere construir prompts manualmente o añadir una plantilla propia.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado a turco e inglés según la model card.

## Casos de uso

- Completado de texto en turco en local: el modelo puede generar continuaciones de frases y párrafos en turco en un Mac con memoria unificada, usando decodificación greedy o muestreo con temperatura 0,6, top-p 0,9 y penalización de repetición 1,1 (esta última requiere un procesador de logits adicional en mlx-lm).
- Base para ajuste fino en dominios turcos: al ser un modelo base de 9B con licencia comunitaria, sirve como punto de partida para SFT en sectores como legal, sanitario o atención pública en Turquía, donde los modelos abiertos en turco son escasos.
- Evaluación de calidad de cuantización: útil para investigadores que quieran reproducir el análisis del autor (perplejidad, QA extractiva, clasificación de noticias) y comparar 5 bits frente a bf16 en tareas turcas.
- Prototipado en portátiles Apple: con 6,70 GB de pico de memoria MLX, permite experimentar con un modelo de 9B en equipos de 16-32 GB de memoria unificada sin GPU dedicada.
- Generación de datos sintéticos en turco: el modelo puede producir corpus de texto en turco para aumentar datasets de entrenamiento, con revisión humana posterior por tratarse de un modelo base.
- Investigación sobre fidelidad de cuantización: el autor documenta KL media de 0,12254 nats frente a bf16 y coincidencia del 80,92% en el token más probable, lo que permite estudiar el impacto de 5 bits en modelos de 9B.
- Clasificación de texto turco mediante prompting few-shot: el autor reporta 91,75% de exactitud en clasificación de noticias con 5 demostraciones, lo que sugiere viabilidad para tareas de etiquetado con prompts cuidadosamente diseñados.

## Benchmarks y rendimiento

Evaluación en turco realizada por el autor en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, comparando esta conversión de 5 bits con el mismo modelo en bf16:

| Métrica | Este modelo (5 bits) | bf16 | Cambio [IC 95%] |
|---|---:|---:|---:|
| Perplejidad ↓ | 22,12 | 20,79 | +6,41% [5,97; 6,84] |
| QA exact match | 52,99 | 53,24 | -0,25 [-2,37; 1,74] |
| QA word F1 | 74,35 | 75,36 | -1,00 [-2,32; 0,31] |
| Exactitud noticias | 91,75 | 89,00 | +2,75 [1,25; 4,25] |

Detalles metodológicos relevantes:

- Perplejidad calculada sobre 88.150 posiciones de 350 entradas turcas (347 entradas truncadas distintas) de trmteb/news-cat, trmteb/75haber, trmteb/scifact-tr y trmteb/tquad, con BOS incluido y entradas limitadas a 512 tokens.
- QA extractiva con 3 demostraciones y 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval; se puntúa la primera línea de la salida greedy con minúsculas y eliminación de puntuación en turco. 5 spans de referencia exceden el presupuesto de 32 tokens de generación.
- Clasificación de noticias con 5 demostraciones y 400 ítems de test y validación de trmteb/news-cat; desempate en orden spor, sağlık, ekonomi, siyaset, magazin. Hubo 22 ítems empatados; repartiendo el crédito, la exactitud sería 92,10%.
- KL media (bf16 ‖ este modelo): 0,12254 nats por posición; coincidencia del token más probable: 80,92%.
- Frente a fp32: coincidencia del 76,46% en el token elegido; en el 29,10% de posiciones varios tokens empataron en primera posición; la elección de fp32 estuvo entre los máximos en el 93,59% de posiciones; KL media (fp32 ‖ este modelo) de 0,09188 nats.

Rendimiento de decodificación medido por el autor:

| Métrica | Valor |
|---|---|
| Velocidad de decodificación (mediana) | 10,0 tokens/s (rango 8,2–49,9) |
| Procesamiento de prompt (mediana) | 618,9 tokens/s |
| Pico de asignación MLX | 6,70 GB |
| Configuración | Prompt de 402 tokens, 256 tokens greedy, M3 Max 128 GB |

El propio autor advierte que el Mac estaba compartido con otras cargas (uso agregado de GPU del 100% y 99% durante las pausas antes y después de las pruebas) y que el throughput puede variar sustancialmente en un equipo inactivo. Una segunda pasada en orden inverso dio una mediana de 9,4 tokens/s (rango 9,0–46,5) con el mismo pico de 6,70 GB.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 6,70 GB de pico de asignación MLX en inferencia con prompt de 402 tokens y 256 tokens generados; pesos en disco de 6,21 GB.
- GPU recomendadas: Apple Silicon con memoria unificada. El autor valida en un M3 Max de 128 GB; el pico de 6,70 GB sugiere que equipos con 16 GB o más de memoria unificada podrían ejecutarlo, aunque no se documenta prueba en configuraciones menores.
- GPU NVIDIA: no aplica directamente, ya que el formato es MLX (Apple Silicon). Para CUDA habría que usar el modelo base en PyTorch/safetensors o una conversión GGUF, no disponible en esta información.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente; no se documenta en GPUs de consumo NVIDIA por el formato.
- Opciones de despliegue: mlx-lm 0.31.1 (librería `mlx`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- Latencia y throughput: 10,0 tokens/s de mediana en decodificación y 618,9 tokens/s en procesamiento de prompt, medidos en un M3 Max con cargas concurrentes; el autor advierte que las cifras pueden cambiar en un equipo inactivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-5bit | 9,03B | no disponible | tr, en | bilge-community-1.0 | MLX safetensors 5 bits | Hugging Face, 0 descargas |
| BILGEM-AI/Bilge-9B-base (bf16) | 9,03B | no disponible | tr, en | bilge-community-1.0 | safetensors bf16 | Hugging Face (modelo original) |
| Qwen3-8B (referencia de familia) | ~8B | no disponible en esta información | multilingüe | según publicación original | safetensors, GGUF | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre Bilge-9B-base y otras alternativas en la información proporcionada. La comparación con Qwen3-8B se incluye solo como referencia de familia arquitectónica (el tag `qwen3` sugiere derivación), no como comparación de rendimiento verificada.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no está ajustado por instrucciones ni por preferencias; responde con completados, no con diálogo estructurado.
- Conversión no oficial: el autor declara explícitamente que no está aprobada, probada, certificada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Licencia `bilge-community-1.0` (etiquetada como `other`): es imprescindible revisar los términos del fichero LICENSE antes de cualquier uso comercial; no se detallan aquí las restricciones.
- Idiomas limitados a turco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: al ser un modelo base, puede generar contenido factualmente incorrecto sin señales de calibración; requiere verificación en producción.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o seguridad en la información disponible.
- Pérdida de calidad por cuantización: perplejidad +6,41% frente a bf16, con intervalos que no incluyen el cero; la coincidencia del token más probable cae al 80,92% frente a bf16.
- Throughput medido bajo carga concurrente en el equipo del autor; las cifras de 10 tokens/s pueden no reproducirse en otras condiciones.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8G) publicados en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.
- No se documenta longitud de contexto; el autor limita las entradas de evaluación a 512 tokens, lo que no implica que el modelo no soporte más, pero tampoco lo confirma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-5bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Datasets de evaluación citados: https://huggingface.co/trmteb, https://huggingface.co/datasets/mteb/TurHistQuadRetrieval
