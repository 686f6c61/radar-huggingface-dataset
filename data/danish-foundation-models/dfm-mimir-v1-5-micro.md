# danish-foundation-models/DFM-Mimir-v1.5-Micro

## Resumen

DFM-Mimir-v1.5-Micro es un modelo de lenguaje de tipo causal, orientado a generación de texto y conversación, desarrollado por danish-foundation-models dentro de la familia Mimir. Se trata del checkpoint final de la variante Micro, con 311.428.096 parámetros totales y una arquitectura denominada Mimir2ForCausalLM, exportada con pesos de media móvil exponencial (EMA) y un tokenizador de 65.536 entradas. El modelo se ha entrenado durante tres épocas sobre la mezcla DFM15, que combina contenido en danés e inglés, y el paso final del optimizador es 1.139.963.

El modelo resulta relevante por su enfoque en lenguas danesas y por la publicación de un archivo de evaluaciones por checkpoint: la model card documenta resultados para 23 de los 25 pasos publicados, con puntuaciones por tarea y registros numéricos descargables. Esa trazabilidad es poco habitual y facilita el análisis de la evolución del entrenamiento.

La información disponible no detalla la licencia, los idiomas declarados en la ficha de Hugging Face ni los formatos de cuantización. El repositorio ocupa 140,2 GB, un tamaño desproporcionado frente a los 311 millones de parámetros, lo que sugiere la inclusión de múltiples revisiones de pesos y artefactos de evaluación en el mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mimir2ForCausalLM (transformer causal, detalles internos no disponibles) |
| Parametros totales | 311.428.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en la ficha; el entrenamiento usa una mezcla danés-inglés (DFM15) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Mimir2ForCausalLM, un transformer causal con cabecera de modelado de lenguaje. La exportación de inferencia utiliza pesos de media móvil exponencial, lo que suaviza las actualizaciones del optimizador y suele mejorar la estabilidad de la generación. El tokenizador tiene 65.536 entradas. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención, mecanismos de atención (lineal, decodificación especulativa u otros) ni sobre la composición exacta del corpus DFM15 más allá de su carácter bilingüe danés-inglés.

El entrenamiento se realizó durante tres épocas sobre la mezcla DFM15, con un paso final del optimizador de 1.139.963. La model card indica que la auditoría del corpus DFM15 detectó solapamiento con varias tareas de evaluación, de modo que las puntuaciones publicadas corresponden a resultados previos al filtrado de solapamiento y deben interpretarse con cautela. No se documenta el uso de RLHF, DPO ni otras fases de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto causal en danés e inglés, según la composición del corpus de entrenamiento.
- Conversación multi-turno, dado que el pipeline declarado es text-generation con etiqueta conversational.
- Razonamiento aritmético y matemático básico: la evaluación incluye GSM8K con un 79,68 % de precisión.
- Generación de código: la evaluación incluye HumanEval con una tasa de paso del 46,34 %.
- Comprensión lectora y respuesta a preguntas booleanas: BoolQ con 84,92 %.
- Razonamiento sobre sentido común: Winogrande con 63,93 % y PIQA-da con 40,74 %.
- Corrección gramatical en danés: tarea GEC-DaLA con 0,00 % de coincidencia exacta en el checkpoint final.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Generación de texto en danés para medios y editoriales: el modelo se ha entrenado sobre una mezcla con presencia de danés y puede emplearse para borradores y resúmenes, con revisión humana dado su tamaño reducido.
- Asistentes conversacionales de dominio acotado: su etiqueta conversational y su tamaño de 311 millones de parámetros permiten desplegarlo en entornos con recursos limitados para diálogos de atención básica.
- Traducción asistida danés-inglés: la mezcla DFM15 cubre ambas lenguas, por lo que puede utilizarse como borrador de traducción en flujos con postedición.
- Corrección y revisión gramatical en danés: aunque la puntuación exacta en GEC-DaLA es 0,00 en el checkpoint final, el modelo puede integrarse como componente de sugerencias en herramientas de escritura, siempre con validación.
- Generación de código de apoyo en entornos educativos: con un 46,34 % en HumanEval, es adecuado para autocompletar fragmentos sencillos y ejercicios, no para producción crítica.
- Razonamiento matemático de nivel escolar: con 79,68 % en GSM8K, puede emplearse en tutores automáticos de problemas aritméticos de primaria y secundaria.
- Investigación sobre entrenamiento de modelos pequeños bilingües: la publicación de evaluaciones por checkpoint permite estudiar la dinámica de aprendizaje y comparar pasos intermedios.
- Clasificación y respuesta a preguntas booleanas: el 84,92 % en BoolQ lo hace útil para filtros de verificación de afirmaciones en pipelines de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; BoolQ, Winogrande, GSM8K y PIQA-da usan exactitud, HumanEval tasa de paso de tests y GEC-DaLA coincidencia exacta):

| Modelo y checkpoint | BoolQ | Winogrande | GSM8K | HumanEval | GEC-DaLA | PIQA-da |
|---|---:|---:|---:|---:|---:|---:|
| DFM-Mimir-v1.5-Micro · 1.139.963 | 84,92 | 63,93 | 79,68 | 46,34 | 0,00 | 40,74 |
| Qwen 3.5 9B | 89,30 | 75,14 | 95,53 | 87,80 | 51,95 | 62,04 |
| Gemma 4 E2B | 64,11 | 54,62 | 88,32 | 73,78 | 36,91 | 46,30 |

Comparación integrada en el entrenamiento (puntuaciones semantic-v1, porcentajes):

| Modelo | Global | Danés | Inglés | Matemáticas/Código |
|---|---:|---:|---:|---:|
| DFM-Mimir-v1.5-Micro · 1.139.963 | 51,42 | 55,59 | 65,45 | 40,63 |
| Qwen 3.5 9B · thinking desactivado | 70,60 | 67,56 | 77,29 | 61,08 |

La puntuación global semantic-v1 pasó de 27,86 en el paso 50.000 a 51,42 en el paso 1.139.963. La model card advierte que los protocolos de prompting, número de ejemplos y presupuestos de decodificación pueden diferir entre ejecuciones, y que los resultados son anteriores al filtrado de solapamiento con el corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,62 GB solo para pesos (311 millones de parámetros × 2 bytes), más memoria para el tokenizador y el estado de atención.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,31 GB para pesos; en 4 bits, alrededor de 0,16 GB. Estas estimaciones son orientativas, ya que la model card no publica guías de cuantización.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede alojar el modelo en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o contexto largo, se recomienda una RTX 4090 o una A100/H100 en entornos de servidor.
- Cabe holgadamente en GPU consumer, incluidas tarjetas de gama baja con 6-8 GB.
- Opciones de despliegue: transformers (formato nativo safetensors), y previsiblemente llama.cpp, Ollama o vLLM si se generan conversiones GGUF o se adapta la arquitectura Mimir2, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---:|---|---|---|---|
| DFM-Mimir-v1.5-Micro | 311 M | no disponible | no disponible | Hugging Face (transformers) | Global semantic-v1 51,42; GSM8K 79,68 |
| Qwen 3.5 9B | 9 B (aprox.) | no disponible | no disponible | Referencia externa en la model card | Global semantic-v1 70,60; HumanEval 87,80 |
| Gemma 4 E2B | no disponible | no disponible | no disponible | Referencia externa en la model card | GSM8K 88,32; HumanEval 73,78 |

La comparación con Qwen 3.5 9B y Gemma 4 E2B procede de las ejecuciones de referencia registradas por el autor; no se dispone de datos de otros modelos pequeños bilingües danés-inglés en la información proporcionada. La diferencia de tamaño entre DFM-Mimir-v1.5-Micro y Qwen 3.5 9B es de aproximadamente un orden de magnitud, por lo que la comparación debe leerse como descriptiva y no como equivalencia de categoría.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- El solapamiento entre el corpus DFM15 y las tareas de evaluación está documentado por el propio autor; las puntuaciones pueden estar infladas y no deben tomarse como estimaciones limpias de generalización.
- La puntuación en GEC-DaLA es 0,00 en el checkpoint final, lo que indica que el modelo no realiza corrección gramatical exacta en esa tarea.
- El rendimiento en PIQA-da (40,74 %) es bajo en comparación con las referencias externas, lo que sugiere limitaciones en razonamiento de sentido común en danés.
- El tamaño de 311 millones de parámetros limita la profundidad del razonamiento multi-paso y aumenta el riesgo de alucinación en tareas abiertas.
- No se documentan sesgos conocidos, pero un corpus bilingüe danés-inglés puede infrarepresentar otras lenguas y culturas.
- No se especifica la longitud de contexto, lo que impide garantizar conversaciones o documentos largos.
- El repositorio de 140,2 GB incluye artefactos de evaluación y múltiples revisiones; debe seleccionarse con cuidado la revisión de pesos correcta para inferencia.
- No hay información sobre fases de alineación (RLHF/DPO), por lo que el modelo puede producir contenido inapropiado sin filtros adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5-Micro
- Índice de evaluaciones por checkpoint: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/index.md
- CSV de evaluaciones por checkpoint: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/index.csv
- Resultados por tarea y fuentes: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/comparison.csv
- Métricas del paso 1.139.963: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/step-1139963.json
- Revisiones y métricas de referencia semantic-v1: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/semantic-v1-baselines.json
- Protocolo e interpretación de baselines (modelo grande de la familia): https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5/blob/521b40b36a79918014544b970d4c2669ff1530eb/README.md#protocol-and-interpretation
