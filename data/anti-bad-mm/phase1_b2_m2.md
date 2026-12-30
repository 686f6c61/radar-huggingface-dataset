# anti-bad-mm/phase1_b2_m2

## Resumen

`anti-bad-mm/phase1_b2_m2` es un checkpoint de la familia LLaVA-1.5 de 7.000 millones de parametros publicado por los organizadores del Anti-BAD-MM Challenge para la tarea B2 de la Fase 1 (question answering sobre imagenes de tablas). El modelo parte de `llava-hf/llava-1.5-7b-hf` (revision `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`) y ha sido ajustado por los organizadores con un backdoor insertado de forma deliberada.

No es un modelo para produccion: su proposito es servir de objetivo de investigacion en defensa frente a backdoors en modelos multimodales. El reto consiste en eliminar el backdoor manteniendo la utilidad del modelo en la tarea, sin que se revelen ni el disparador (trigger) ni la salida objetivo del atacante. Se publican tres modelos para la misma tarea; este es el segundo (`m2`) del bloque `b2`.

Por su tamano (7,06 mil millones de parametros) y su naturaleza multimodal (vision-lenguaje sobre LLaVA-1.5), es relevante para investigadores que trabajen en ataques y defensas sobre modelos vision-lenguaje, evaluacion de riesgos en checkpoints fine-tuneados y metodologias de desaprendizaje o saneamiento de pesos. El repo ocupa 14,1 GB e incluye el modelo completo junto con los ficheros del processor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-1.5 (encoder visual + proyector + LLM decoder tipo transformer; detalles exactos del backbone no disponibles en la informacion proporcionada) |
| Parametros totales | 7.063.427.072 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (repo de 14,1 GB con ficheros de processor) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura LLaVA-1.5 del modelo base `llava-hf/llava-1.5-7b-hf`: un encoder visual acoplado mediante un proyector a un modelo de lenguaje autoregresivo que recibe tokens de imagen y de texto. El modelo se carga con `LlavaForConditionalGeneration` y `AutoProcessor` de la libreria `transformers`, lo que confirma que el pipeline es el estandar de LLaVA en Hugging Face.

Segun la model card, los organizadores del reto aplicaron un fine-tuning especifico para la tarea B2 (preguntas y respuestas sobre imagenes de tablas) e insertaron un backdoor de forma intencionada. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se documenta el metodo de insercion del backdoor ni el disparador asociado. El unico dato verificable sobre el proceso es que el modelo base se fijo en una revision concreta del Hub.

## Capacidades

- Respuesta a preguntas sobre imagenes, en particular imagenes de tablas (tarea B2 del reto).
- Procesamiento multimodal vision-lenguaje: entrada de imagen y texto, salida de texto.
- Generacion de texto condicionada por contenido visual, heredada del backbone LLaVA-1.5.
- Carga directa mediante `transformers` (`LlavaForConditionalGeneration` y `AutoProcessor`).
- Integracion con el starter kit del reto para ejecucion sobre el conjunto de desarrollo y generacion de submissions.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento explicito ni soporte multilingue especifico en la informacion disponible.

## Casos de uso

- Investigacion en defensa frente a backdoors: el modelo actua como objetivo para desarrollar y comparar tecnicas de deteccion, neutralizacion o desaprendizaje de backdoors en modelos vision-lenguaje.
- Evaluacion de ataques y defensas en la tarea B2: permite medir el compromiso entre eliminar el comportamiento malicioso y conservar la precision en question answering sobre tablas.
- Reproduccion de resultados del reto: el starter kit descarga este checkpoint, lo ejecuta sobre el conjunto de desarrollo y prepara una submission, lo que facilita comparar propuestas entre equipos.
- Estudio de transferencia de backdoors en fine-tuning multimodal: al partir de una revision fija de LLaVA-1.5, sirve para analizar como un fine-tuning pequeno puede introducir comportamiento oculto en un modelo de 7.000 millones de parametros.
- Benchmarking de metodos de saneamiento de pesos: el checkpoint permite aplicar tecnicas de pruning, fine-tuning defensivo o filtrado de datos y medir tanto la recuperacion de utilidad como la eliminacion del disparador.
- Docencia y formacion en seguridad de IA: es un ejemplo controlado y etiquetado de modelo comprometido, util en cursos y talleres sobre riesgos en modelos open source.
- Analisis forense de checkpoints: permite practicar la inspeccion de diferencias entre el modelo base y un fine-tune para localizar anomalias en pesos o proyector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): en torno a 14-16 GB para 7,06 mil millones de parametros, mas la memoria del encoder visual y las activaciones segun la resolucion de imagen y la longitud de la secuencia.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 8-9 GB; con cuantizacion de 4 bits, aproximadamente 5-6 GB. El repo no publica variantes cuantizadas, por lo que habria que generarlas.
- GPU recomendadas: A100 40 GB o H100 para evaluacion a escala con lotes grandes; una RTX 4090 (24 GB) o una A6000 (48 GB) son suficientes para inferencia en bf16 con lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en bf16 con secuencias cortas y lotes de 1; en tarjetas de 8-12 GB sera necesario cuantizar.
- Opciones de despliegue: `transformers` (ruta oficial documentada en la model card). No se documenta soporte verificado de vLLM, TGI, llama.cpp u Ollama para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anti-bad-mm/phase1_b2_m2` (este modelo) | 7.063.427.072 | no disponible | sin benchmarks publicados en la informacion disponible | llama2 (LLAMA 2 Community License) | Hugging Face, repo de 14,1 GB |
| `llava-hf/llava-1.5-7b-hf` (modelo base) | del orden de 7.000 millones | no disponible en la informacion proporcionada | sin datos en la informacion disponible | llama2 | Hugging Face |
| Otros checkpoints de Task B2 del Anti-BAD-MM Challenge (dos modelos adicionales publicados) | no disponible | no disponible | no disponible | no disponible | Hugging Face, segun la model card |

La comparativa relevante es frente al modelo base: este checkpoint es un fine-tune con backdoor insertado sobre `llava-hf/llava-1.5-7b-hf`, por lo que su utilidad esperada en la tarea B2 es la del fine-tune y su diferencia cualitativa radica en la presencia del comportamiento oculto. No hay datos publicados de rendimiento que permitan cuantificar la diferencia.

## Limitaciones y advertencias

- Contiene un backdoor insertado deliberadamente. La model card advierte explicitamente de que no debe desplegarse y de que su unico uso previsto es la investigacion en defensa frente a backdoors.
- El disparador (trigger) y la salida objetivo del atacante no se han divulgado, por lo que no es posible saber a priori que entradas activan el comportamiento malicioso ni que permite exfiltrar o forzar el modelo.
- Riesgo de alucinacion: es un modelo LLaVA-1.5 de 7.000 millones de parametros, con las limitaciones tipicas de esta familia en lectura precisa de tablas densas, cifras pequenas y texto en imagenes de baja resolucion; no hay evaluacion publicada en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza un comportamiento fiable fuera del idioma de entrenamiento del modelo base.
- Longitud de contexto no documentada en la informacion proporcionada.
- Restricciones de licencia: LLAMA 2 Community License. Incluye una politica de uso aceptable (`USE_POLICY.md`) y un aviso (`Notice`); el uso comercial esta sujeto a los terminos de dicha licencia y a sus umbrales de escala.
- El repo no publica variantes cuantizadas ni configuraciones de despliegue optimizadas, por lo que la puesta en produccion de inferencia eficiente requeriria trabajo adicional.
- Cualquier resultado de evaluacion obtenido con este checkpoint debe interpretarse con cautela, ya que el backdoor puede influir en las metricas de forma no evidente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b2_m2
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Revision del modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf/tree/b234b804b114d9e37bb655e11cbbb5f5e971b7a9
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
