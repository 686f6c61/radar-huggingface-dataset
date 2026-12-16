# mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-mixed

## Resumen

mesutfelat-Bilge-9B-base-MLX-4bit-mixed es una conversión comunitaria a MLX en cuantización mixta de 4 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de un modelo de completado de texto (no instruct, sin plantilla de chat) orientado a turco e inglés, con arquitectura derivada de la familia Qwen3 según las etiquetas del repositorio. La conversión la realiza un autor independiente (mesutfelat) a título personal y no cuenta con aprobación ni certificación oficial de TÜBİTAK.

El interés de esta ficha radica en que permite ejecutar un modelo de 9B en Apple Silicon con un peso de 6,78 GB decimales, manteniendo el embedding de tokens y la cabeza de salida en bfloat16 mientras las proyecciones del transformer se cuantizan a 4 bits con grupos afines de 64 pesos. El autor publica una evaluación en turco con intervalos de confianza del 95% frente a la versión bf16 de referencia, lo que permite cuantificar la pérdida de precisión de forma rigurosa.

La relevancia actual es doble: por un lado, ofrece una alternativa local para modelos turcos de tamaño medio en hardware de consumo; por otro, documenta con detalle el compromiso entre tamaño, perplejidad y velocidad de decodificación en MLX 0.31.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (según etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 9B (según nombre del modelo; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixta: proyecciones del transformer en 4 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16); embedding de tokens, cabeza de salida y pesos de normalización en bfloat16 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (MLX), 6,78 GB decimales, 6,00 bits por parámetro original |
| Libreria | mlx / mlx-lm 0.31.1 |
| Modelo base | BILGEM-AI/Bilge-9B-base (revisión 80a1afcddd45b33cebad7924d3233316d33dde88) |
| Pipeline | text-generation (completado de texto, sin plantilla de chat) |

## Arquitectura y entrenamiento

El modelo es una conversión de precisión del Bilge-9B-base de TÜBİTAK BİLGEM, etiquetado en el repositorio con la arquitectura Qwen3. La conversión a MLX cuantiza las proyecciones del transformer a 4 bits con grupos afines de 64 pesos (cada grupo con escala y sesgo en bfloat16), mientras que el embedding de tokens, la cabeza de salida y los pesos de normalización se mantienen en bfloat16. El autor copió `rope_theta` (valor 1000000) desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1, preservó `eos_token_id` como `[1]` y añadió las entradas `quantization` y `quantization_config` de MLX. Los archivos `tokenizer.json`, `tokenizer_config.json`, `generation_config.json` y las tres licencias se mantuvieron sin cambios byte a byte.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La configuración de generación sugerida por el autor original indica temperatura 0.6, top-p 0.9 y penalización de repetición 1.1; en mlx-lm la penalización de repetición requiere un logits processor separado.

## Capacidades

- Generación de texto y completado de secuencias en turco e inglés (modelo base, sin ajuste instruct).
- Evaluación de perplejidad, QA extractiva y clasificación de noticias en turco, según las métricas publicadas por el autor de la conversión.
- No dispone de plantilla de chat, por lo que no está pensado para diálogo multi-turno sin un ajuste posterior.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- No se documenta soporte de visión, audio ni otras modalidades.
- Capacidad multilingüe limitada a los idiomas declarados (turco e inglés).

## Casos de uso

- Completado de texto en turco en local: el modelo puede generar continuaciones coherentes de titulares, párrafos o documentos en turco sobre Apple Silicon, aprovechando que el embedding y la cabeza se mantienen en bfloat16 para preservar la fidelidad léxica.
- Clasificación de noticias en turco: según la evaluación del autor, el modelo alcanza un 90,75% de precisión en `trmteb/news-cat`, lo que lo hace adecuado para etiquetado de categorías (spor, sağlık, ekonomi, siyaset, magazin) en pipelines de medios.
- QA extractiva sobre pasajes turcos: con 3 demostraciones y 802 preguntas sobre `mteb/TurHistQuadRetrieval`, el modelo obtiene un 52,74 de exact match y un 74,20 de F1 de palabra, útil para sistemas de búsqueda de respuestas sobre corpus históricos.
- Prototipado de modelos turcos en Mac: al ocupar 6,78 GB de pesos y alcanzar 7,39 GB de asignación máxima en MLX, permite experimentar con un modelo de 9B en equipos Apple con memoria unificada de 16 GB o superior.
- Base para ajuste fino posterior: al ser un modelo base sin plantilla de chat, es un punto de partida adecuado para SFT o DPO en dominios turcos específicos antes de desplegarlo como asistente.
- Evaluación de cuantización: el repositorio publica scripts y métricas de reproducción que permiten comparar esta cuantización mixta con la versión uniforme de 4 bits y con bf16, útil para investigar el impacto de la cuantización en modelos turcos.
- Generación de texto en entornos con GPU integrada: la decodificación a 9,8 tokens/s de mediana con 256 tokens greedy y 650,8 tokens/s de procesamiento de prompt lo hace viable para aplicaciones interactivas de baja concurrencia.

## Benchmarks y rendimiento

Evaluación en turco publicada por el autor de la conversión, ejecutada en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, frente a la misma versión en bf16:

| Metrica | Este modelo | bf16 | Cambio [intervalo 95%] |
|---|---:|---:|---:|
| Perplejidad (menor es mejor) | 21,38 | 20,79 | +2,84% [2,50; 3,18] |
| QA exact match | 52,74 | 53,24 | -0,50 [-2,60; 1,50] |
| QA word F1 | 74,20 | 75,36 | -1,16 [-2,67; 0,24] |
| Precision en noticias | 90,75 | 89,00 | +1,75 [0,50; 3,25] |

Métricas adicionales publicadas:

| Metrica | Valor |
|---|---:|
| KL medio (bf16 ‖ este modelo) | 0,09439 nats por posición |
| Coincidencia de token más probable con bf16 | 83,79% de posiciones |
| KL medio (fp32 ‖ este modelo) | 0,06346 nats por posición |
| Coincidencia de token con fp32 | 78,90% de posiciones |
| Perplejidad en 220 documentos adicionales (60.866 posiciones) | 20,557 (uniforme 4-bit: 26,268; cambio relativo -21,74% [-22,28; -21,19]) |
| Perplejidad de cuantización uniforme 4-bit (5,08 GB) | 27,448 |

Condiciones de evaluación: 88.150 posiciones de 350 entradas turcas (347 entradas truncadas distintas) de `trmteb/news-cat`, `trmteb/75haber`, `trmteb/scifact-tr` y `trmteb/tquad`, con BOS y límite de 512 tokens. QA extractiva con 3 demostraciones y 802 preguntas sobre 254 pasajes de `mteb/TurHistQuadRetrieval`. Noticias con 5 demostraciones y 400 ítems de `trmteb/news-cat`. Los prompts y muestras difieren de la evaluación del editor original, que no fue puntuado en estas tareas; se desconoce el solapamiento con entrenamiento.

## Requisitos de hardware

- VRAM/peso: 6,78 GB decimales de pesos (6,00 bits por parámetro original incluyendo cabeceras y metadatos). Asignación máxima observada en MLX: 7,39 GB.
- GPU recomendadas: Apple Silicon; la medición se realizó en un Apple M3 Max con 128 GB de memoria unificada. No se documentan resultados en GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 16 GB o superior, dado el peso de 6,78 GB más overhead de MLX.
- Opciones de despliegue: mlx-lm 0.31.1 (librería nativa del repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: con prompt de 402 tokens y 256 tokens greedy, velocidad mediana de decodificación de 9,8 tokens/s (rango 9,8–51,9) y procesamiento de prompt de 650,8 tokens/s. Medido en un Mac compartido con otras cargas (uso agregado de GPU del 0% y 99% en las pausas), por lo que el throughput debe interpretarse con cautela.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-4bit-mixed | 9B (no verificado) | no disponible | bilge-community-1.0 | Hugging Face (34 descargas) | Conversión comunitaria MLX 4-bit mixta; perplejidad 21,38 en turco |
| BILGEM-AI/Bilge-9B-base (bf16) | 9B | no disponible | bilge-community-1.0 | Hugging Face (oficial) | Referencia bf16; perplejidad 20,79 en la misma evaluación |
| Bilge-9B-base MLX 4-bit uniforme | 9B | no disponible | bilge-community-1.0 | Hugging Face (variante del mismo autor) | 5,08 GB; perplejidad 27,448, peor que la mixta |
| Otros modelos turcos de ~9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no está diseñado para instrucciones ni diálogo directo, y requiere ajuste posterior para uso conversacional.
- La conversión es comunitaria e independiente: no ha sido aprobada, probada, certificada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- La licencia `bilge-community-1.0` es de tipo "other": deben revisarse sus términos antes de cualquier uso comercial o redistribución.
- La cuantización introduce una pérdida medible de precisión: +2,84% de perplejidad y una coincidencia del 83,79% en el token más probable respecto a bf16.
- El acuerdo de precisión no establece corrección: en el 30,01% de las posiciones hubo empate en el token máximo al comparar con fp32.
- La evaluación en turco utiliza prompts y muestras propios del autor, distintos de los del editor original; se desconoce el solapamiento con datos de entrenamiento.
- El rendimiento reportado se midió en un Mac compartido con otras cargas, por lo que la velocidad de decodificación puede variar.
- Solo se declaran turco e inglés; no hay datos sobre otros idiomas.
- No se documenta longitud de contexto máxima, por lo que no debe asumirse una ventana concreta en producción.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo base, la generación libre puede producir contenido factualmente incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-mixed
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Benchmark completo: https://huggingface.co/datasets/mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark
- Licencia Bilge: https://bilge.gov.tr/license
