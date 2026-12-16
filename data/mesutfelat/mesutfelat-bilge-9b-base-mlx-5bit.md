# mesutfelat/mesutfelat-Bilge-9B-base-MLX-5bit

## Resumen

`mesutfelat-Bilge-9B-base-MLX-5bit` es una conversión comunitaria a formato MLX en cuantización de 5 bits del modelo `BILGEM-AI/Bilge-9B-base`, un modelo de lenguaje base de 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM. La conversión la realiza el usuario `mesutfelat` a título personal y no cuenta con aprobación, certificación ni respaldo oficial de TÜBİTAK. Se trata de un modelo de *text completion* (sin plantilla de chat) orientado a turco e inglés.

La relevancia de esta variante reside en que permite ejecutar un modelo de 9B en Apple Silicon con un peso total de 6,21 GB, cuantizando las proyecciones del transformer, los embeddings y la cabeza de salida a 5 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16). La arquitectura subyacente es Qwen3, con `rope_theta` de 1.000.000, y el contexto efectivo no está documentado en la información disponible.

El autor publica además un benchmark completo de la conversión MLX frente a la referencia en bf16, con intervalos de confianza y scripts de reproducción, lo que permite evaluar el impacto real de la cuantización en perplejidad y tareas de QA y clasificación de noticias en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 9B (denominación del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 5 bits afines con grupos de 64 pesos (escala y sesgo en bfloat16) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (MLX), 6,21 GB en disco |

## Arquitectura y entrenamiento

El modelo base `BILGEM-AI/Bilge-9B-base` es un transformer de 9B parámetros de la familia Qwen3, preentrenado para *text completion* sin plantilla de chat. La conversión a MLX mantiene las proyecciones del transformer cuantizadas a 5 bits con grupos afines de 64 pesos, y cuantiza también el embedding de tokens y la cabeza de salida; los pesos de normalización permanecen en bfloat16. El autor copió `rope_theta` (1.000.000) desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1, y almacenó `eos_token_id` como `[1]` en lugar de `1`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión se realizó sobre la revisión `80a1afcddd45b33cebad7924d3233316d33dde88` del modelo fuente. El autor verificó la conversión sin cuantizar sobre 1.335 posiciones: con MLX y PyTorch CPU en fp32, la coincidencia del token más probable fue del 100,00 % y la KL media de 1,98e-09 nats.

## Capacidades

- Generación de texto y *text completion* en turco e inglés (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados del modelo base Qwen3 de 9B.
- Evaluación en tareas turcas de QA extractiva y clasificación de noticias (ver sección de benchmarks).
- No se documenta soporte de *tool calling* ni de *function calling* en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo *thinking*, visión ni audio.
- Capacidades multilingües limitadas a los idiomas declarados: turco e inglés.

## Casos de uso

- Generación de texto en turco en aplicaciones locales: el modelo puede ejecutarse en Apple Silicon con 6,21 GB de pesos y completar prompts de texto, adecuado para prototipos de generación en turco sin depender de la nube.
- Evaluación de cuantización en investigación: el benchmark publicado con intervalos de confianza y scripts de reproducción permite estudiar el impacto de 5 bits frente a bf16 en perplejidad (22,12 vs 20,79) y en tareas downstream.
- Clasificación de noticias en turco: con few-shot (5 demostraciones) el modelo alcanza un 91,75 % de precisión en `trmteb/news-cat`, útil para pipelines de categorización de contenido en turco.
- QA extractiva sobre pasajes en turco: con 3 demostraciones obtiene un F1 de palabras de 74,35 en `mteb/TurHistQuadRetrieval`, aplicable a búsqueda de respuestas sobre documentos históricos turcos.
- Desarrollo de aplicaciones MLX en macOS: al estar en formato MLX con mlx-lm 0.31.1, se integra directamente en flujos de inferencia local en Apple Silicon con decodificación greedy.
- Base para fine-tuning posterior: al ser un modelo base sin plantilla de chat, sirve como punto de partida para ajuste supervisado en tareas específicas en turco.
- Inferencia con restricciones de memoria: con 6,70 GB de asignación máxima de MLX medida, es viable en equipos Apple con memoria unificada moderada.

## Benchmarks y rendimiento

Evaluación en turco realizada por el autor en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, frente a la misma conversión MLX en bf16:

| Metrica | Este modelo (5 bits) | bf16 | Cambio [IC 95%] |
|---|---:|---:|---:|
| Perplejidad (menor es mejor) | 22,12 | 20,79 | +6,41 % [5,97; 6,84] |
| QA exact match | 52,99 | 53,24 | -0,25 [-2,37; 1,74] |
| QA word F1 | 74,35 | 75,36 | -1,00 [-2,32; 0,31] |
| Precision en noticias | 91,75 | 89,00 | +2,75 [1,25; 4,25] |

Frente a bf16, la KL media fue de 0,12254 nats por posición y el token más probable coincidió en el 80,92 % de las posiciones. Frente a fp32, la coincidencia del token elegido fue del 76,46 % y la KL media de 0,09188 nats por posición. El autor advierte que estos prompts y muestras difieren de la evaluación del publicador y que no se evaluó el modelo original en PyTorch.

Rendimiento medido: con un prompt de 402 tokens y 256 tokens greedy, la velocidad mediana de decodificación fue de 10,0 tokens/s (rango 8,2–49,9) y el procesamiento de prompt de 618,9 tokens/s. La asignación máxima de MLX alcanzó 6,70 GB. El Mac estaba compartido con otras cargas de trabajo, por lo que el autor señala que el throughput puede variar sustancialmente en un equipo inactivo.

## Requisitos de hardware

- VRAM/memoria: 6,21 GB de pesos en disco; asignación máxima de MLX medida de 6,70 GB durante la inferencia.
- GPU recomendadas: Apple Silicon (medición realizada en Apple M3 Max con 128 GB de memoria unificada). No se documentan GPUs NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (al menos ~7 GB disponibles).
- Opciones de despliegue: mlx-lm 0.31.1 (formato MLX). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: 10,0 tokens/s medianos en decodificación (rango 8,2–49,9) y 618,9 tokens/s en procesamiento de prompt, medidos bajo carga compartida en M3 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mesutfelat-Bilge-9B-base-MLX-5bit` | 9B | no disponible | PPL 22,12; QA F1 74,35; noticias 91,75 % (turco) | bilge-community-1.0 | Hugging Face (88 descargas, 0 likes) |
| `BILGEM-AI/Bilge-9B-base` (bf16) | 9B | no disponible | PPL 20,79; QA F1 75,36; noticias 89,00 % (turco) | bilge-community-1.0 | Hugging Face (modelo fuente) |
| Otras conversiones MLX del mismo modelo | 9B | no disponible | El autor compara nueve builds y un control fp32 en su dataset de benchmark | bilge-community-1.0 | Hugging Face (dataset de benchmark) |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La conversión es comunitaria e independiente: no está aprobada, probada, certificada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Es un modelo base sin plantilla de chat: no está ajustado para instrucciones ni para diálogo multi-turno.
- La cuantización a 5 bits degrada la perplejidad un 6,41 % respecto a bf16 y reduce la coincidencia del token más probable al 80,92 %.
- La evaluación se realizó con prompts y muestras propios del autor, distintos de los del publicador; el solapamiento con datos de entrenamiento es desconocido.
- El rendimiento medido se obtuvo en un Mac compartido con otras cargas (uso de GPU del 100 % y 99 % en pausas), por lo que las cifras de throughput pueden no ser representativas.
- La licencia `bilge-community-1.0` es de tipo "other": deben revisarse sus términos antes de cualquier uso comercial.
- Idiomas limitados a turco e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación inherente a un modelo base de 9B sin ajuste de instrucciones; no se han publicado evaluaciones de sesgo.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-5bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de benchmark MLX: https://huggingface.co/datasets/mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark
- Licencia Bilge: https://bilge.gov.tr/license
