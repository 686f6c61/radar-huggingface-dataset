# mesutfelat/mesutfelat-Bilge-9B-base-MLX-6bit

## Resumen

mesutfelat-Bilge-9B-base-MLX-6bit es una conversión comunitaria de cuantización a 6 bits en formato MLX del modelo Bilge-9B-base, un modelo de lenguaje preentrenado de 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM (Turquía) para generación de texto en turco e inglés. La conversión la ha realizado un particular (mesutfelat) a título personal, sin respaldo oficial de TÜBİTAK ni de BİLGEM, y está pensada para su ejecución en Apple Silicon mediante la librería mlx-lm.

El modelo base sigue una arquitectura basada en Qwen3 (según las etiquetas del repositorio) y es un modelo de completado de texto sin plantilla de chat. La conversión aplica cuantización afín de 6 bits con grupos de 64 pesos a las proyecciones del transformer, a los embeddings de tokens y a la cabeza de salida, manteniendo los pesos de normalización en bfloat16. El repositorio ocupa 7,3 GB y está orientado a desarrolladores que quieran ejecutar un modelo turco de tamaño medio en hardware Apple con memoria unificada.

Su relevancia radica en que permite ejecutar un modelo de 9B especializado en turco en un Mac con memoria unificada, con una degradación de precisión documentada y medida frente a bf16 (perplejidad +1,65%, QA exact match -1,00 puntos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (según etiquetas del repo) |
| Parámetros totales | 9B (según nombre del modelo base; recuento no verificado) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (rope_theta=1000000 en config) |
| Tipos de cuantización | 6 bits (afín, grupos de 64 pesos, escala y sesgo en bfloat16); normalización en bfloat16 |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | MLX safetensors (7,34 GB) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer de 9.000 millones de parámetros etiquetado como Qwen3, preentrenado como modelo de completado de texto sin plantilla de chat. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El repositorio de la conversión indica que se partió de la revisión `80a1afcddd45b33cebad7924d3233316d33dde88` del modelo original.

La innovación técnica de esta ficha es la conversión a MLX con cuantización de 6 bits: las proyecciones del transformer, el embedding de tokens y la cabeza de salida se cuantizan con grupos afines de 64 pesos (escala y sesgo en bfloat16), mientras que los pesos de normalización permanecen en bfloat16. El autor copió `rope_theta` (1000000) desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1, y almacenó `eos_token_id` como `[1]` en lugar de `1`. Los ficheros de tokenizador, configuración de generación y licencias se mantuvieron sin cambios byte a byte.

## Capacidades

- Generación de texto y completado de secuencias en turco e inglés (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general en turco, evaluado mediante perplejidad, QA extractiva y clasificación de noticias.
- Respuesta a preguntas extractivas (QA) sobre pasajes, con demostraciones en el prompt.
- Clasificación de texto (categorización de noticias en turco).
- Capacidades multilingües limitadas a turco e inglés.
- No dispone de plantilla de chat ni de modo de razonamiento explícito (etiquetas think) según la información disponible.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente.

## Casos de uso

- Completado de texto en turco en aplicaciones locales de Apple Silicon: el modelo puede generar continuaciones de texto en turco ejecutándose íntegramente en un Mac con memoria unificada, gracias a su formato MLX de 6 bits y 7,34 GB de pesos.
- Evaluación y prototipado de modelos turcos: investigadores que necesiten comparar variantes de cuantización pueden usar este build junto con el benchmark publicado por el autor, que incluye intervalos de confianza y scripts de reproducción.
- Clasificación de noticias en turco: el modelo alcanza un 90,25% de precisión en categorización de noticias (trmteb/news-cat) con 5 demostraciones, lo que lo hace adecuado para pipelines de etiquetado de contenido en redacciones o agregadores.
- Respuesta a preguntas extractivas sobre documentos turcos: con 3 demostraciones y pasajes de contexto, obtiene 52,24 de exact match y 74,94 de F1 en TurHistQuadRetrieval, útil para sistemas de búsqueda documental en turco.
- Generación de texto offline en entornos sin conexión: al ejecutarse localmente con mlx-lm, puede integrarse en herramientas de escritura o autocompletado que no pueden enviar datos a la nube.
- Investigación sobre cuantización de 6 bits: el repositorio documenta métricas de fidelidad (KL medio de 0,07061 nats frente a bf16, coincidencia de token más probable en el 86,75% de posiciones), lo que lo convierte en un caso de estudio reproducible para estudiar el impacto de la cuantización en modelos turcos.

## Benchmarks y rendimiento

Evaluación en turco del autor (Apple M3 Max, 128 GB de memoria unificada, MLX 0.31.1, mlx-lm 0.31.1), comparando este modelo de 6 bits con el mismo modelo en bf16:

| Métrica | Este modelo | bf16 | Cambio [IC 95%] |
|---|---:|---:|---:|
| Perplejidad ↓ | 21,13 | 20,79 | +1,65% [1,38; 1,93] |
| QA exact match | 52,24 | 53,24 | -1,00 [-2,59; 0,66] |
| QA word F1 | 74,94 | 75,36 | -0,42 [-1,35; 0,59] |
| Precisión en noticias | 90,25 | 89,00 | +1,25 [0,00; 2,75] |

Métricas adicionales de fidelidad:

| Métrica | Valor |
|---|---:|
| KL medio (bf16 ‖ este modelo) | 0,07061 nats por posición |
| Coincidencia de token más probable | 86,75% de posiciones |
| KL medio (fp32 ‖ este modelo) | 0,04754 nats por posición |
| Coincidencia de token ID frente a fp32 | 79,84% de posiciones |

Notas del autor: la perplejidad se calculó sobre 88.150 posiciones de 350 entradas turcas (trmteb/news-cat, trmteb/75haber, trmteb/scifact-tr y trmteb/tquad), con entradas limitadas a 512 tokens. El QA extractivo usó 3 demostraciones y 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval. La clasificación de noticias usó 5 demostraciones y 400 ítems de trmteb/news-cat. El autor advierte que estos prompts y muestras difieren de la evaluación del publicador y que el solapamiento con el entrenamiento es desconocido.

## Requisitos de hardware

- VRAM/memoria estimada: 7,34 GB de pesos; pico de asignación MLX medido de 7,83 GB.
- Hardware de referencia: Apple M3 Max con 128 GB de memoria unificada.
- Compatibilidad con GPU consumer: diseñado para Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA en esta conversión.
- Opciones de despliegue: mlx-lm 0.31.1 (librería mlx); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Rendimiento medido: con un prompt de 402 tokens y 256 tokens generados en modo greedy, mediana de 21,1 tokens/s (rango 5,4-38,7) y procesamiento de prompt de 526,5 tokens/s de mediana. En una segunda pasada en orden inverso, mediana de 13,0 tokens/s (rango 6,7-38,9). El autor advierte que el Mac estaba compartido con otras cargas (uso agregado de GPU del 98% y 99% en pausas) y que el rendimiento puede variar sustancialmente en un Mac inactivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-6bit | 9B (no verificado) | No disponible | Perplejidad 21,13; QA EM 52,24; noticias 90,25 | bilge-community-1.0 | Hugging Face (MLX) |
| BILGEM-AI/Bilge-9B-base (bf16) | 9B | No disponible | Perplejidad 20,79; QA EM 53,24; noticias 89,00 | bilge-community-1.0 | Hugging Face |
| Otras variantes MLX de Bilge-9B del mismo autor | 9B | No disponible | No disponible (el autor menciona nueve builds y un control fp32 en su benchmark) | bilge-community-1.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial: no ha sido aprobada, probada, certificada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Es un modelo base sin plantilla de chat: no está ajustado para instrucciones ni para conversación multi-turno.
- Licencia bilge-community-1.0: es necesario revisar los términos del fichero LICENSE antes de cualquier uso comercial; la información disponible no detalla las restricciones concretas.
- Degradación por cuantización: perplejidad un 1,65% peor que bf16 y QA exact match 1,00 puntos inferior; el autor advierte que la coincidencia de precisión no establece corrección.
- Riesgo de alucinación inherente a un modelo base de 9B sin ajuste por instrucciones.
- Cobertura lingüística limitada a turco e inglés; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada en la información disponible.
- En la evaluación de QA, 5 respuestas de referencia superan el presupuesto de generación de 32 tokens y una paráfrasis válida puede perder crédito.
- El rendimiento medido se obtuvo en un Mac compartido con otras cargas; los valores pueden cambiar en condiciones distintas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Benchmark completo de Bilge-9B MLX: https://huggingface.co/datasets/mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark
- Licencia Bilge: https://bilge.gov.tr/license
