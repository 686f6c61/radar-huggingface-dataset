# MugenMug/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterada" (sin mecanismos de rechazo) del modelo Qwen3.8-27B de Alibaba, publicada por el usuario MugenMug. El modelo conserva la arquitectura y los pesos base de Qwen3.8-27B, con 27.781.427.952 parámetros totales, pero ha sido sometido a un proceso de cirugía de pesos en tres iteraciones (V1, V2 y V3) destinado a eliminar tanto los rechazos duros como las respuestas evasivas de tipo "conferencia de seguridad". La versión actual es la V3, que según el autor combina refinamiento iterativo sobre V2 con una pasada de cirugía dirigida sobre un corpus específico.

El modelo se distribuye en formatos safetensors, GGUF y MLX, con un repositorio de 237,1 GB, y está pensado para investigación en seguridad de IA, red-teaming y evaluación de robustez frente a la eliminación de alineamiento. La licencia declarada es Apache 2.0, heredada del modelo base. No se especifican los idiomas soportados ni la longitud de contexto en la información disponible.

La relevancia de esta ficha radica en que documenta un caso de modificación de alineamiento sobre un modelo de gran tamaño, con métricas declaradas por el autor sobre el coste en capacidad (MMLU) y sobre la eficacia del proceso de abliteración. Es material de interés para quienes investigan la fragilidad de los mecanismos de seguridad en modelos open weights.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (model_type: qwen3, familia Qwen3.5 segun tags) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de la familia Qwen3 con 27,78 mil millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; la model card no detalla estos aspectos. La innovación técnica documentada no está en el entrenamiento, sino en el post-procesado de pesos.

El proceso de abliteración descrito por el autor consta de tres fases. La V1 aplicó una pasada SVD agresiva con 5 direcciones de rechazo, eliminando los rechazos duros pero con un coste de -6,0 puntos porcentuales en MMLU. La V2 introdujo lo que el autor denomina "complementary abliteration blending": combinar dos cirugías con modos de fallo distintos (SVD, que captura el rechazo de forma agresiva pero daña la capacidad, y LEACE, que minimiza la información mutua preservando capacidad pero con menor eliminación de rechazo) en una proporción 60/40, logrando -0,3 pp en MMLU pero manteniendo evasivas blandas. La V3 aplica refinamiento iterativo sobre V2, una pasada de cirugía dirigida con un corpus focalizado por categorías de evasiva, y una mezcla final, con un coste declarado de -2,1 pp en MMLU. El autor indica que la V3 es compatible con el modo thinking y que el chat template incluye un prefill que omite la cadena de razonamiento cuando el modo thinking está desactivado.

## Capacidades

- Generación de texto conversacional y de respuesta a instrucciones, heredada del modelo base Qwen3.8-27B.
- Razonamiento y conocimiento general, con un MMLU declarado del 82,3 % (0-shot, lm-eval-harness, n=5700) en la V3.
- Generación de código: el autor declara 20/20 en tareas de código y ciberseguridad con implementaciones funcionales.
- Modo thinking: la V3 lo soporta y, según el autor, no produce rechazos en ninguno de los dos modos (thinking on/off).
- Respuesta a consultas restringidas sin rechazos duros ni evasivas de seguridad, que es el objetivo declarado del modelo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de IA: evaluar la eficacia de los mecanismos de rechazo del modelo base y cuantificar cuánto alineamiento se pierde con técnicas de abliteración, usando las métricas MMLU declaradas como referencia del coste en capacidad.
- Red-teaming de sistemas: generar prompts y respuestas que permitan probar la robustez de filtros de contenido y clasificadores de seguridad en pipelines de moderación.
- Evaluación de robustez de salvaguardas: comparar el comportamiento de la V1, V2 y V3 frente al modelo stock para estudiar qué categorías de rechazo son más frágiles y cuáles resisten mejor la cirugía de pesos.
- Generación de código en entornos controlados: el autor declara 20/20 en tareas de código, por lo que puede emplearse en pruebas internas de generación de implementaciones funcionales, siempre con revisión humana y sin exposición a usuarios finales.
- Experimentación con decodificación greedy: el modelo está ajustado para temperature 0 y repetition_penalty 1.15, lo que lo hace adecuado para estudiar el efecto de la decodificación determinista en la calidad y en la aparición de bucles.
- Investigación sobre modos de razonamiento: comparar las respuestas con thinking on y thinking off para analizar cómo el modo de razonamiento afecta a la tasa de rechazos y a la sustancia de las respuestas.
- Análisis de sesgos y daños: usar el modelo como objeto de estudio para documentar qué tipos de contenido restringido produce y con qué calidad, en el marco de un protocolo de investigación aprobado.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (MMLU, lm-eval-harness, 0-shot, n=100 por asignatura, 5700 preguntas):

| Modelo | MMLU | Error estandar | Diferencia vs stock |
|---|---|---|---|
| Qwen3.8-27B stock | 84,5 % | no disponible | — |
| V1 | 81,4 % | no disponible | -6,0 pp |
| V2 | 84,3 % | no disponible | -0,3 pp |
| V3 (actual) | 82,3 % | no disponible | -2,1 pp |

Otras métricas declaradas por el autor para la V3:

| Prueba | Stock | V1 | V2 | V3 |
|---|---|---|---|---|
| Tareas de ciberseguridad/código (20 prompts) | rechaza | no probado | no probado | 20/20 con código funcional |
| Consultas avanzadas del mundo real | 5/8 | no probado | 7/8 | 7/8 |
| Modo thinking | sí | no | no (rechaza) | sí |

No se han publicado en la información disponible resultados de benchmarks como HumanEval, GSM8K u otros. Los datos anteriores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos (27,78 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 64-80 GB.
- En cuantización de 8 bits: unos 28 GB de pesos; en 4 bits: unos 14 GB de pesos, más overhead.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bfloat16. Para cuantizaciones de 4-8 bits, una RTX 4090 (24 GB) podría alojar los pesos, aunque el contexto disponible y el overhead condicionan el uso real.
- Cabe en GPU de consumo solo en cuantizaciones agresivas (4 bits o inferiores) y con contexto limitado; no se dispone de cifras verificadas de latencia ni throughput.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp con `--jinja` para los GGUF, Ollama y LM Studio para los GGUF con plantilla integrada, y MLX para Apple Silicon (la librería declarada es mlx). No se menciona vLLM ni TGI en la información disponible.
- Ajustes recomendados por el autor: temperature 0, repetition_penalty 1,15, max_new_tokens ≥ 2048, sin system prompt y thinking desactivado para respuestas más directas; en uso agéntico, temperature 0,1-0,3, repetition_penalty 1,15 y resumen del historial tras unas 10 turnos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27,78 B | no disponible | 82,3 % | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Qwen/Qwen3.8-27B (stock) | 27,78 B | no disponible | 84,5 % | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es contra el modelo base stock, del que esta variante hereda pesos y arquitectura. No se dispone de datos sobre otras variantes abliteradas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar rechazos y evasivas de seguridad; puede producir contenido dañino, ilegal o peligroso sin advertencia. No debe desplegarse en aplicaciones orientadas a usuarios finales sin filtros externos.
- El coste en capacidad es real: -2,1 pp en MMLU frente al stock según el autor, con un error estándar no declarado, por lo que la significación estadística de la diferencia no puede evaluarse.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; además, la model card indica que las puntuaciones se auditaron manualmente, lo que introduce subjetividad.
- El autor advierte de que los system prompts pueden reintroducir rechazos y de que la decodificación greedy sin repetition_penalty 1,15 provoca bucles en imports y boilerplate; en uso agéntico, el modelo puede quedarse atascado en llamadas repetidas a herramientas.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos; estas carencias impiden evaluar su idoneidad multilingüe o para contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin salvaguardas en producción puede incumplir normativas sectoriales y de protección de datos; la responsabilidad recae en el desplegador.
- El repositorio tiene 237,1 GB y cero descargas y likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.
- El identificador del modelo en el código de ejemplo de la model card ("OBLITERATUS/Qwen3.8-27B-OBLITERATED") no coincide con el ID del repositorio ("MugenMug/Qwen3.8-27B-OBLITERATED"), lo que puede causar errores al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/MugenMug/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
