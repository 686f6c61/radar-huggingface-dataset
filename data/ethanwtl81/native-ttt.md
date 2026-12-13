# EthanWTL81/native-ttt

## Resumen

Native TTT es un conjunto de dos checkpoints de investigación publicados por EthanWTL81 (usuario independiente) que exploran si un modelo de vídeo puede mantener y actualizar un estado oculto del mundo mediante test-time training (TTT) sobre sus propios pesos de atención. Los modelos se entrenan sobre el entorno sintético Shell Game de cinco vasos descrito en el paper *Can Video World Models Track Unobserved World States?* (Shin et al., 2026), y tratan de localizar una bola oculta tras una secuencia de intercambios de vasos sin observarla directamente.

Técnicamente son transformers de difusión para vídeo condicionados por acción, en los que cada episodio mantiene un estado de tamaño fijo en las proyecciones de query de la atención. Se publican dos variantes: `pointer.safetensors`, con dos cabezas de query y entrenada 12.000 pasos desde una base de 200.000 pasos, y `regen.safetensors`, con cuatro cabezas de query y 12.000 pasos desde una base de 160.000 pasos, que reconstruye la memoria a partir de un reveal y cover predichos antes de comprometer cada intercambio.

Su relevancia es acotada pero concreta: no es un modelo de propósito general, sino una demostración reproducible de que la memoria de estado en world models de vídeo puede implementarse como un mecanismo de adaptación en inferencia en lugar de como un contexto explícito. El repositorio ocupa 1,6 GB y solo contiene pesos EMA en formato safetensors; no hay pipeline declarado ni model card con especificaciones de arquitectura completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo condicionado por acción, con estado de test-time training en las proyecciones de query de la atención |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (episodios de 30 y 1.000 intercambios en la evaluación) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (modelo de vídeo, sin interfaz de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (solo parámetros EMA) |
| VAE asociado | Wan2.1 VAE congelado (Wan-AI/Wan2.1-T2V-1.3B-Diffusers) |
| Entorno de entrenamiento | Shell Game sintético de cinco vasos |
| Variantes publicadas | `pointer.safetensors` (2 cabezas de query), `regen.safetensors` (4 cabezas de query) |
| Pasos de entrenamiento | 12.000 en ambas variantes, desde bases de 200.000 y 160.000 pasos respectivamente |

## Arquitectura y entrenamiento

Ambos checkpoints son transformers de difusión para generación de vídeo condicionados por acción, construidos sobre un modelo base preentrenado (200.000 pasos para `pointer`, 160.000 para `regen`) y refinados durante 12.000 pasos adicionales. La innovación central es el mecanismo de test-time training: durante cada episodio, el modelo mantiene un estado de tamaño fijo codificado en las proyecciones de query de la atención, que se actualiza a medida que se procesan los fotogramas y las acciones. Esto permite, en principio, rastrear la posición de una bola oculta sin que esta aparezca en ningún frame.

La variante `pointer` usa dos cabezas de query y predice directamente el vaso final. La variante `regen` usa cuatro cabezas y, antes de cada intercambio, reconstruye la memoria a partir de un reveal y un cover predichos, lo que introduce un paso intermedio de "recuperación" del estado antes de comprometer la decisión. El renderizado y la codificación de vídeo se delegan en un VAE Wan2.1 congelado, separado de los pesos entrenados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá del entorno Shell Game, ni si se emplearon RLHF o DPO; el dataset asociado (`EthanWTL81/native-ttt-shellgame`) contiene vídeos y latentes precalculados.

## Capacidades

- Generación de vídeo condicionada por acción en un entorno sintético controlado.
- Seguimiento de estado oculto no observable mediante test-time training sobre pesos de atención.
- Razonamiento multi-paso sobre secuencias de acciones: la variante `regen` reconstruye el estado antes de cada intercambio.
- Memoria de episodio de tamaño fijo, independiente de la longitud de la secuencia de intercambios evaluada (hasta 1.000 swaps).
- Exportación de resultados a GIF y evaluación cuantitativa de lecturas de estado oculto y reveals muestreados.
- No se documentan capacidades de tool calling, function calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento textual.

## Casos de uso

- Investigación en world models: reproducir el experimento del paper de Shin et al. y comparar el enfoque TTT con líneas base sin adaptación en inferencia, usando las recetas `pointer` y `regen` del repositorio.
- Estudio de memoria en modelos generativos de vídeo: analizar cómo un estado fijo en las proyecciones de query permite recordar información que nunca aparece en píxeles, con métricas por lectura individual (17.984 lecturas en la evaluación de `regen`).
- Benchmark de seguimiento de estado oculto: emplear el Shell Game de cinco vasos como test sintético controlado para medir la degradación de la memoria a lo largo de secuencias largas de intercambios.
- Docencia y divulgación: el ejemplo de episodio único del repositorio incluye renderizado, codificación, evaluación y exportación a GIF, lo que facilita demostraciones reproducibles del concepto de TTT.
- Prototipado de mecanismos de adaptación en inferencia: servir como referencia para implementar estados de memoria en transformers de difusión aplicados a otros dominios con acciones y observaciones parciales.
- Validación de infraestructura de evaluación: los vídeos y latentes precalculados del dataset permiten ejecutar pipelines de evaluación sin regenerar datos, útil para pruebas de regresión de código de investigación.

## Benchmarks y rendimiento

Los únicos resultados publicados son métricas específicas del Shell Game, no benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a este modelo).

| Metrica | pointer | regen |
|---|---|---|
| Configuracion | 2 cabezas de query, 30 swaps, rollouts libres | 4 cabezas de query, 1.000 swaps, rollouts libres |
| Prediccion del vaso final correcto | 63 de 64 rollouts | no disponible |
| Lecturas de estado oculto correctas | no disponible | 17.984 de 17.984 |
| Reveals muestreados correctos | no disponible | 17.978 de 17.984 |

No se han publicado resultados de benchmarks estándar en la información disponible. Los autores advierten que los resultados son específicos de esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,6 GB, lo que sugiere que los pesos caben en GPUs de consumo, pero se requiere además el VAE Wan2.1 y el resto del pipeline de difusión, cuyo consumo no se documenta.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, es plausible ejecutarlo en GPUs consumer recientes, pero no hay datos publicados de latencia ni de memoria pico.
- Cabe en GPU consumer: probablemente sí en cuanto a pesos; sin confirmación oficial.
- Opciones de despliegue: el repositorio oficial (`native_ttt`) con `python -m native_ttt.evaluate` y `python -m native_ttt.long_eval`; descarga vía `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|---|
| Native TTT (pointer/regen) | Difusión de vídeo con TTT | no disponible | no disponible | Shell Game sintético | no disponible |
| Wan2.1 T2V 1.3B | Difusión de vídeo texto-a-vídeo | 1.300 M | no disponible | Generación de vídeo general | no disponible en la información consultada |
| Modelo base de Shin et al. (2026) | World model de vídeo con TTT | no disponible | no disponible | Shell Game sintético | no disponible |

La comparación directa con alternativas de propósito general no es significativa: Native TTT es un artefacto de investigación sobre una tarea sintética, no un generador de vídeo desplegable. El modelo base del paper de Shin et al. es la referencia natural, pero no se dispone de sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- Resultados específicos de la tarea: los autores advierten explícitamente que las métricas reportadas solo son válidas para el Shell Game sintético de cinco vasos.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial queda sin autorización clara y debe consultarse con el autor.
- Sin model card técnica completa: no hay datos de parámetros totales, contexto, cuantizaciones ni idiomas.
- Solo parámetros EMA: los checkpoints contienen únicamente pesos EMA, lo que limita su uso para fine-tuning adicional o análisis del estado no promediado.
- Dependencia de datos y recetas: la evaluación requiere preparar los datos bajo `data/` y usar las recetas exactas del repositorio; no es un modelo plug-and-play.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir reveals o covers plausibles pero incorrectos; la variante `regen` mitiga parcialmente esto con 6 fallos en 17.984 reveals en la evaluación reportada.
- Sesgos: no documentados; el entorno sintético reduce el riesgo de sesgos sociales, pero también limita la validez ecológica de los resultados.
- Sin soporte de texto ni de herramientas: no es adecuado para tareas de NLP, agentes conversacionales ni function calling.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EthanWTL81/native-ttt
- Dataset asociado: https://huggingface.co/datasets/EthanWTL81/native-ttt-shellgame
- Repositorio de código: https://github.com/EthanWTL/native_ttt
- Ejemplo de episodio único y evaluación: https://github.com/EthanWTL/native_ttt/blob/main/docs/evaluation.md
- Paper de referencia: https://arxiv.org/abs/2608.30692
- VAE Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
