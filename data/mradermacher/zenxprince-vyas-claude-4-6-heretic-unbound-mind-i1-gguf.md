# mradermacher/ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind-i1-GGUF

## Resumen

ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind-i1-GGUF es una cuantización en formato GGUF realizada por mradermacher del modelo ZenxPrince/ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind, un ajuste fino derivado de la familia Qwen3.5 con etiquetado de visión-lenguaje, razonamiento, escritura creativa y roleplay sin censura. El modelo cuenta con 4.205.751.296 parámetros según los metadatos del Hub y está orientado a inferencia local en hardware de consumo mediante llama.cpp y derivados.

La relevancia de esta publicación radica en que ofrece cuantizaciones ponderadas con imatrix en 24 niveles distintos, desde IQ1_S (1,6 GB) hasta Q6_K, lo que permite ejecutar un modelo de aproximadamente 4.200 millones de parámetros en equipos con muy poca VRAM o incluso en CPU. El repositorio ocupa 54,5 GB en total y se publica bajo licencia Apache 2.0.

Es importante señalar que esta ficha describe únicamente la cuantización GGUF; el modelo base subyacente procede del usuario ZenxPrince y no se dispone de información técnica detallada sobre su proceso de entrenamiento o su arquitectura interna más allá de las etiquetas proporcionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (weighted/imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL (small), Q4_1 |
| Idiomas soportados | Ingles (segun campo language de la model card); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix/weighted); archivos mmproj para vision en el repositorio estatico |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 segun las etiquetas del repositorio, pero no se ha publicado en la información disponible el detalle de la arquitectura (número de capas, dimensión de embeddings, mecanismo de atención o uso de atención lineal). El proceso de cuantización emplea cuantizaciones ponderadas con imatrix (weighted/imatrix quants), generadas por mradermacher, que permiten obtener versiones de baja precisión con una degradación de calidad menor que las cuantizaciones estándar del mismo tamaño.

Las etiquetas indican que el modelo base fue ajustado mediante fine-tuning y model-adaptation, con soporte de vision-lenguaje, con Unsloth como herramienta mencionada en los tags, y con orientación a razonamiento, seguimiento de instrucciones, escritura creativa, storytelling y roleplay sin censura (uncensored). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a conversación, instrucciones y razonamiento.
- Escritura creativa, storytelling y roleplay, con una orientación explícita a contenido sin censura.
- Capacidades de vision-lenguaje (modelo identificado como vision model; los archivos mmproj se distribuyen en el repositorio estático).
- Seguimiento de instrucciones en conversaciones de múltiples turnos (pipeline conversacional).
- Compatibilidad con endpoints (API compatible con servicios estándar de inferencia).
- No se ha documentado soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se ha documentado un modo de razonamiento explícito con etiquetas think en esta ficha.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede ejecutarse en portátiles con GPU de consumo gracias a las cuantizaciones de 1,6 a 3 GB, y mantiene conversaciones multi-turno mediante el formato conversacional incluido en el repo.
- Prototipado de aplicaciones de escritura creativa: su ajuste orientado a storytelling y roleplay lo hace adecuado para asistir en generación de narrativa y personajes en inglés.
- Investigación sobre modelos sin restricciones: útil para estudiar comportamiento de modelos "uncensored" y evaluar filtros de seguridad en entornos controlados.
- Evaluación de cuantizaciones de baja precisión: la disponibilidad de 24 niveles GGUF permite comparar degradación de calidad frente a tamaño y velocidad en pipelines de benchmarking.
- Despliegue en entornos con recursos limitados: las versiones IQ2 e IQ3 (1,7-2,6 GB) permiten servir el modelo en CPU o GPU con 4-8 GB de VRAM.
- Tareas de visión-lenguaje ligeras: al ser un modelo con capacidad vision (con mmproj), puede utilizarse para descripción de imágenes o preguntas visuales en un entorno local, si bien la información sobre su calidad en esta tarea no está disponible.
- Integración en asistentes personales offline: dado el tamaño reducido (~4,2 B en fp16, 1,6-2,7 GB cuantizado) y el formato GGUF, es posible ejecutarlo en llama.cpp, Ollama o LM Studio sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos en fp16 (según metadatos): ~4,2 mil millones de parámetros, lo que implica aproximadamente 8-9 GB en fp16.
- VRAM estimada para inferencia según cuantización: ~1,6-2,1 GB para IQ1/IQ2, ~2,1-2,6 GB para IQ3/Q3, ~2,7-3,1 GB para IQ4/Q4, ~3,5-4 GB para Q5, ~4,5-5 GB para Q6, más overhead de contexto y vision.
- GPU recomendadas: cualquier GPU con 6-8 GB o más de VRAM para cuantizaciones Q4-Q6 (RTX 3060, RTX 4060, RTX 4070, RTX 4090); las cuantizaciones IQ2/IQ3 pueden ejecutarse en 4 GB de VRAM o en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna con al menos 4 GB de VRAM para cuantizaciones IQ2/IQ3, y 6-8 GB para Q4-IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui, vLLM (con soporte GGUF), endpoints compatibles (endpoints_compatible en los tags).
- Al ser un modelo con visión, es necesario descargar el archivo mmproj del repositorio estático para habilitar la entrada de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind (i1-GGUF) | ~4,2 B | no disponible | Apache 2.0 | Cuantizaciones GGUF imatrix, orientado a roleplay sin censura y vision |
| Qwen2.5-3B-Instruct (modelo de referencia de la familia Qwen) | ~3-4 B | 32K tokens (segun documentacion oficial de Qwen2.5) | Apache 2.0 | Sin capacidades vision; licencia y tamaño similares |
| Qwen2.5-VL-3B-Instruct | ~3-4 B | 32K+ tokens (segun documentacion oficial) | Apache 2.0 | Modelo vision-lenguaje oficial de Qwen; comparativa de referencia para tareas visuales |
| Llama-3.2-3B-Instruct | ~3,2 B | 128K tokens (segun documentacion oficial) | Llama 3.2 Community License | Licencia restrictiva para uso comercial frente a Apache 2.0 |

La comparativa es cualitativa porque no hay benchmarks publicados para el modelo objeto de la ficha; las cifras de contexto y licencia de los modelos de referencia provienen de documentación pública de sus respectivos fabricantes.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Alucinación: al tratarse de un modelo de ~4 B cuantizado (algunos quants en IQ1/IQ2 con calidad muy baja, según las notas del propio repositorio), el riesgo de alucinación es elevado, especialmente en cuantizaciones por debajo de IQ3.
- Alineación y seguridad: el modelo está etiquetado como "uncensored"; puede producir contenido sensible o inapropiado y no se recomienda su uso en producción de cara al público sin filtros externos.
- Licencia: Apache 2.0 permite uso comercial, pero el origen del modelo base (fine-tuning de un tercero sobre Qwen3.5) y cualquier obligación adicional de la familia Qwen3.5 deben verificarse antes de su exploitation comercial.
- Procedencia: el modelo es una adaptación comunitaria de un tercero (ZenxPrince) cuyos datos de entrenamiento no están documentados; la reproducibilidad y la trazabilidad son limitadas.
- Contexto: no se ha publicado la longitud de contexto soportada, por lo que no puede garantizarse el rendimiento en prompts largos.
- Cuantizaciones extremas: IQ1_S, IQ1_M e IQ2 pueden degradar notablemente la coherencia y la instrucción; se recomienda Q4_K_S o superior para usos serios.
- Visión: los archivos mmproj están en el repositorio estático; sin ellos, el modelo opera solo como texto.

## Enlaces

- Repositorio Hugging Face (cuantización i1-GGUF): https://huggingface.co/mradermacher/ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj para visión): https://huggingface.co/mradermacher/ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind-GGUF
- Página de resumen de descargas gestionada por mradermacher: https://hf.tst.eu/model#ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind-i1-GGUF
- Modelo base: https://huggingface.co/ZenxPrince/ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio del autor de la cuantizacion (mradermacher): no disponible como enlace directo en la informacion proporcionada
- Paper, blog y demo oficial: no disponibles
