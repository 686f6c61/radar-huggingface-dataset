# LehongWu/action_lang_align-plain-template-4B-AC2_v2048-bs1024-w5-1203_0155-a5

## Resumen

Este repositorio contiene un checkpoint intermedio de un modelo de visión-lenguaje-acción (vision-language-action, VLA) construido mediante ajuste fino de Qwen/Qwen3.5-4B. Lo desarrolla el usuario LehongWu como parte de un experimento de preentrenamiento en alineación acción-lenguaje sobre plantillas planas (plain-template action-language pretraining). Se trata de la actualización de optimizador 2.400 de un total de 6.591, es decir, un estado parcial de época y no el modelo final entrenado.

El modelo parte de una arquitectura transformer multimodal (pipeline image-text-to-text) con aproximadamente 5.175 millones de parámetros según los safetensors publicados, derivada de la base Qwen3.5-4B. Su objetivo es aprender una correspondencia entre instrucciones en lenguaje natural, observaciones visuales y secuencias de acciones motoras serializadas, un formato típico en robótica manipulativa y agentes encarnados.

La relevancia es acotada: se publica como checkpoint de investigación reproducible, con contrato de serialización explícito, tokenizer, processor y metadatos de acción incluidos. No es un modelo listo para producción ni un lanzamiento oficial, y su licencia e idiomas no están declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language-action) derivada de Qwen3.5-4B; pipeline image-text-to-text |
| Parámetros totales | 5.174.964.736 (según safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16 durante entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-4B (revisión base 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) orientado a la generación de acciones serializadas a partir de entradas imagen-texto. El entrenamiento usa lote global de 1.024 con muestreo natural sobre 6.748.664 filas, tasa de aprendizaje principal 2e-5 con decaimiento coseno, precisión BF16 y 8 GPU H100. Durante las primeras 330 actualizaciones solo se entrenan los embeddings de acción con tasa 5e-4, y el peso de la pérdida sobre tokens de acción es 5.

Las fuentes de datos citadas son L2A, WM, WM_VQA, AUX_VQA, LAP, datos auxiliares de instrucción y datos de pensamiento destilado; se excluyen IDM y Agibot Beta. El código de entrenamiento está en un fork de LLaMA-Factory (rama dev/plain_template_idm). Una innovación destacable es el contrato de serialización explícito: las fuentes "plain" deben usar serialization/plain_template.jinja con el prefijo de tarea exacto, mientras que las fuentes de chat usan chat_template.jinja con el modo de pensamiento alineado a la política de la fuente. La generación de acciones termina en el token de cierre del efector derecho, y la completación de texto plano no tiene EOS entrenado, por lo que requiere presupuesto de generación.

## Capacidades

- Generación de secuencias de acción motora serializadas condicionadas por imagen e instrucción en lenguaje natural.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Alineación acción-lenguaje mediante plantillas de prompt específicas por fuente.
- Soporte de datos de instrucción auxiliar y de pensamiento destilado en el entrenamiento.
- Construcción de prompts dependiente de la fuente mediante renderizador y fuentes de contexto exportadas.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modos de razonamiento explícitos más allá de las etiquetas think en fuentes de chat.

## Casos de uso

- Investigación en robótica manipulativa: usar el modelo para mapear observaciones visuales e instrucciones a secuencias de acción serializadas en un entorno simulado, aprovechando el contrato de serialización incluido.
- Reproducción de experimentos de alineación acción-lenguaje: cargar el checkpoint 2400 con la plantilla plain_template.jinja exacta para replicar la receta de preentrenamiento descrita.
- Punto de partida para ajuste fino posterior: inicializar pesos desde este checkpoint intermedio en lugar de desde la base Qwen3.5-4B, según permite el autor al soportar inicialización de pesos.
- Evaluación de políticas VLA en entornos con tareas de tipo L2A, WM, WM_VQA, AUX_VQA o LAP, siempre que se respete la construcción de prompt por fuente.
- Estudio de degradación por checkpoint parcial: comparar el estado 2.400 con el 1.600 y con el modelo final para analizar la evolución del entrenamiento.
- Generación de texto auxiliar en pipelines de anotación: usar la completación de texto plano con presupuesto de generación controlado, tratando la salida truncada como incompleta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 10-11 GB solo para pesos (5,17 mil millones de parámetros), más overhead de activaciones y del processor visual; se recomienda al menos 16-24 GB para margen.
- GPU recomendadas: H100 o A100 para entrenamiento e inferencia a escala; el autor entrenó con 8 H100.
- GPU de consumo: una RTX 4090 (24 GB) podría alojar los pesos en BF16 con margen limitado; en cuantización de 8 bits o inferior cabría en GPUs de 12-16 GB, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LehongWu) | 5,17 B | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 27 descargas |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Alternativas VLA de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con otros modelos VLA de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (2.400 de 6.591 actualizaciones), no el modelo final; su calidad es parcial por diseño.
- El export omite estado de optimizador, scheduler y RNG, por lo que no sirve para reanudar el entrenamiento de forma exacta, solo para inferencia o inicialización de pesos.
- Los prompts de evaluación históricos qwen3_5_nothink no coinciden con esta receta; usar plantillas incorrectas produce resultados no representativos.
- La completación de texto plano carece de EOS entrenado: sin presupuesto de generación, la salida puede quedar incompleta.
- No se declaran licencia ni idiomas soportados, lo que impide evaluar restricciones de uso comercial.
- Riesgo de alucinación y sesgos: no documentados por el autor.
- Solo 27 descargas y 0 likes: validación comunitaria prácticamente nula.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LehongWu/action_lang_align-plain-template-4B-AC2_v2048-bs1024-w5-1203_0155-a5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código de entrenamiento (fork LLaMA-Factory, rama dev/plain_template_idm): https://github.com/LehongWu/LLaMA-Factory/tree/dev/plain_template_idm
- Registro W&B del entrenamiento: https://forge.coreweave.com/wandb/dmc_hand/llamafactory/runs/ubtyfee8
