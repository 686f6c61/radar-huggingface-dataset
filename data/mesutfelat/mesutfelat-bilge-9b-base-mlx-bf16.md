# mesutfelat/mesutfelat-Bilge-9B-base-MLX-bf16

## Resumen

mesutfelat-Bilge-9B-base-MLX-bf16 es una conversión comunitaria a formato MLX (Apple Silicon) en precisión bf16 del modelo Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo original es un modelo base de generación de texto en turco e inglés, con 9.031.693.312 parámetros, derivado de la familia Qwen3 según las etiquetas del repositorio. La conversión la realizó un particular (mesutfelat) y no es una publicación oficial ni está avalada por TÜBİTAK.

El propósito de esta ficha es documentar una conversión orientada a ejecución local en hardware Apple (MLX), no un modelo con fine-tuning conversacional. Al tratarse de un modelo base, no incluye plantilla de chat y su uso natural es la continuación de texto, la evaluación de perplejidad o el punto de partida para fine-tuning posterior. Su relevancia actual radica en que permite ejecutar un modelo de 9B parámetros en bf16 sobre Macs con memoria unificada amplia (18,06 GB de pesos), algo poco habitual fuera de cuantizaciones.

La model card reporta métricas de evaluación en turco (perplejidad 20,79, exact match en QA de 53,24, F1 de palabras de 75,36 y precisión en clasificación de noticias de 89,00) obtenidas en un Apple M3 Max con 128 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según etiquetas del Hub); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso; no se indica MoE) |
| Longitud de contexto | No disponible (rope_theta = 1000000 en config.json) |
| Tipos de cuantizacion | No disponible en este repositorio (solo bf16); el autor menciona nueve builds MLX en el benchmark |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (Apache 2.0 con términos adicionales) |
| Formato de pesos | safetensors (MLX, bf16); 18,06 GB decimales |

## Arquitectura y entrenamiento

La información disponible indica que el modelo subyacente es Bilge-9B-base de TÜBİTAK BİLGEM, etiquetado como qwen3 en el Hub, lo que sugiere una arquitectura transformer de la familia Qwen3. No se proporcionan detalles sobre número de capas, dimensiones de atención, uso de atención lineal o mecanismos híbridos. El campo `rope_theta` de 1.000.000 se copió desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El modelo es un modelo base preentrenado sin plantilla de chat, por lo que no se ha sometido a alineación conversacional. La conversión a MLX se realizó sin modificar los valores de los pesos bf16 originales; se preservaron `tokenizer.json`, `tokenizer_config.json`, `generation_config.json` y los tres archivos de licencia sin cambios. La revisión de origen utilizada fue `80a1afcddd45b33cebad7924d3233316d33dde88`.

## Capacidades

- Generación de texto y continuación de secuencias en turco e inglés.
- Evaluación de perplejidad y tareas de comprensión lectora extractiva (QA) en turco.
- Clasificación de texto, como se demuestra en la tarea de categorización de noticias (news-cat).
- Punto de partida para fine-tuning supervisado o instrucción posterior.
- No dispone de plantilla de chat ni de modo conversacional integrado.
- No se reportan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe limitado a turco e inglés según los metadatos.

## Casos de uso

- Continuación de texto en turco para generación de contenidos: el modelo puede completar prompts en turco con decodificación greedy o muestreo (temperatura 0,6, top-p 0,9, repetición 1,1 según la configuración sugerida), aprovechando su entrenamiento específico en ese idioma.
- Evaluación de perplejidad en corpus turcos: sirve como referencia para medir la calidad de cuantizaciones o fine-tunings posteriores, tal como el autor hace con 88.150 posiciones en cuatro datasets de trmteb.
- Comprensión lectora extractiva: con demostraciones few-shot (el autor usa 3 demostraciones) puede responder preguntas sobre pasajes en turco, con un exact match reportado de 53,24 sobre 802 preguntas.
- Clasificación de noticias: el modelo puede asignar categorías (spor, sağlık, ekonomi, siyaset, magazin) con una precisión reportada del 89,00 sobre 400 ítems de trmteb/news-cat.
- Base para fine-tuning en Apple Silicon: al estar en formato MLX, puede adaptarse con LoRA o fine-tuning completo en Macs con memoria unificada amplia sin necesidad de GPUs dedicadas.
- Investigación sobre precisión numérica: el autor documenta comparativas bf16 frente a fp32 (acuerdo del 82,54 % en token elegido, KL media de 0,03087 nats), útil para estudios de robustez numérica en inferencia.
- Despliegue local en Mac: con mlx-lm 0.31.1 se ejecuta en un M3 Max con 128 GB, alcanzando 6,8 tokens/s en decodificación greedy con un prompt de 402 tokens.

## Benchmarks y rendimiento

| Metrica | Resultado | Intervalo 95 % |
|---|---|---|
| Perplejidad (menor es mejor) | 20,79 | [19,52, 22,13] |
| QA exact match | 53,24 | [49,23, 57,57] |
| QA word F1 | 75,36 | [72,21, 78,67] |
| Precisión en noticias | 89,00 | [86,00, 92,00] |

Condiciones de evaluación: Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1. La perplejidad se calculó sobre 88.150 posiciones de 350 entradas turcas (347 entradas truncadas distintas) de trmteb/news-cat, trmteb/75haber, trmteb/scifact-tr y trmteb/tquad, con entradas limitadas a 512 tokens. El QA usó 3 demostraciones y 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval. La tarea de noticias usó 5 demostraciones y 400 ítems de test y validación. Los intervalos se obtuvieron con 2.000 remuestreos bootstrap percentiles. El autor advierte que estos prompts y muestras difieren de la evaluación del publicador y que el modelo PyTorch original no se puntuó en estas tareas.

Rendimiento de inferencia: con un prompt de 402 tokens y 256 tokens greedy, la velocidad mediana de decodificación fue de 6,8 tokens/s (rango 5,2–7,5) y el procesamiento de prompt de 416,7 tokens/s. La asignación máxima de MLX alcanzó 18,32 GB. En una segunda pasada en orden inverso la mediana fue de 7,8 tokens/s (rango 6,7–10,2). El Mac estaba compartido con otras cargas (uso agregado de GPU del 100 % y 99 % en las pausas), por lo que la velocidad puede variar en un equipo inactivo.

Verificación de conversión: sobre 1.335 posiciones, con MLX y PyTorch CPU en fp32 el acuerdo en el token superior fue del 100,00 %, con KL media de 1,98e-09 nats y diferencia máxima absoluta de logits de 0,0147. En bf16 sobre MPS, MLX y PyTorch seleccionaron el mismo ID en el 93,71 % de las posiciones y compartieron el token de mayor puntuación en 1.335/1.335.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,06 GB de pesos en bf16; pico de asignación MLX de 18,32 GB medido en inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor midió en un Apple M3 Max con 128 GB.
- No cabe en GPUs de consumo con 8–16 GB: los pesos bf16 ocupan más de 18 GB. Las GPUs NVIDIA (A100, H100, RTX 4090) no son el objetivo de este formato MLX.
- Opciones de despliegue: mlx-lm 0.31.1 (requerido por la configuración), con carga mediante `mlx_lm.load` y generación con `mlx_lm.generate`.
- Latencia y throughput: 6,8 tokens/s medianos en decodificación greedy y 416,7 tokens/s en procesamiento de prompt, medidos bajo carga compartida de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-bf16 | 9,03B | No disponible | bilge-community-1.0 | MLX safetensors bf16 | Hugging Face, 148 descargas |
| BILGEM-AI/Bilge-9B-base | 9,03B (base del anterior) | No disponible | bilge-community-1.0 (probable) | PyTorch safetensors bf16 | Hugging Face (modelo oficial) |
| Otras builds MLX del mismo autor | 9,03B | No disponible | bilge-community-1.0 | MLX (cuantizaciones) | Benchmark del autor (nueve builds) |

No se dispone de datos de modelos alternativos de la misma categoría (modelos base de 9B en turco) en la información proporcionada. La comparación más directa es con el modelo original de TÜBİTAK BİLGEM, del que esta conversión deriva sin cambios en los valores de los pesos.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no ha sido aprobada, probada, certificada ni avalada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Modelo base sin plantilla de chat: no está alineado para conversación ni instrucciones; requiere prompts de continuación o fine-tuning.
- Riesgo de alucinación inherente a modelos base sin alineación; no hay datos de evaluación de seguridad.
- Idiomas limitados a turco e inglés; no se garantiza rendimiento en otros idiomas.
- Licencia bilge-community-1.0: incorpora Apache 2.0 con términos adicionales y se aplican las condiciones de uso aceptable; deben revisarse LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- Evaluaciones realizadas con prompts y muestras propios del autor, distintos de los del publicador; el modelo PyTorch original no se puntuó en esas tareas y se desconoce el solapamiento con datos de entrenamiento.
- En QA, 5 de los spans de referencia superan el presupuesto de 32 tokens de generación, lo que puede penalizar paráfrasis válidas.
- En clasificación de noticias hubo 28 ítems con empate; el reparto equitativo de crédito da 90,00 % frente al 89,00 % reportado.
- La precisión bf16 introduce diferencias frente a fp32: el 30,00 % de las posiciones presentan empates en el primer token y el acuerdo estricto es del 82,54 %.
- Las mediciones de velocidad se tomaron en un Mac compartido con otras cargas; el rendimiento puede variar sustancialmente en un equipo inactivo.
- El repositorio ocupa 18,1 GB; la descarga y el almacenamiento requieren espacio considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-bf16
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Benchmark MLX completo: https://huggingface.co/datasets/mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark
- Licencia Bilge: https://bilge.gov.tr/license
