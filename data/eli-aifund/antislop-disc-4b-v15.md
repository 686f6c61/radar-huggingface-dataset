# eli-aifund/antislop-disc-4b-v15

## Resumen

`eli-aifund/antislop-disc-4b-v15` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario `eli-aifund`, construido sobre el modelo base `Qwen/Qwen3-4B`. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,1 GB), no el modelo completo, por lo que su uso requiere cargar primero Qwen3-4B y aplicar el adaptador mediante la librería `peft`.

El model card está sin redactar: todos los campos descriptivos aparecen como "[More Information Needed]" y no se documenta el objetivo del ajuste, los datos de entrenamiento, la licencia ni los idiomas. El único indicio sobre su finalidad es el nombre del repositorio ("antislop-disc"), que sugiere un ajuste orientado a la discriminación o reducción de texto "slop" (contenido generado de baja calidad), aunque esto no está confirmado por el autor. El modelo se creó y actualizó el 24 de diciembre de 2026 y no registra descargas ni "likes".

Dada la ausencia de documentación, esta ficha recoge los datos verificables del repositorio y del modelo base, y marca explícitamente como "no disponible" todo aquello que el autor no ha especificado. Es relevante para desarrolladores únicamente como punto de partida para inspeccionar el adaptador, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | no disponible (adaptador LoRA; base Qwen3-4B con ~4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; heredada de Qwen3-4B (hasta 32.768 tokens segun documentacion del modelo base; valor no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion del modelo base es responsabilidad del usuario) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango gestionado con PEFT (framework version 0.21.2 segun el model card) que se aplica sobre `Qwen/Qwen3-4B`. El modelo base Qwen3-4B es un transformer decoder-only de aproximadamente 4.000 millones de parámetros con soporte de modo de razonamiento (etiquetas think) y ventana de contexto de hasta 32.768 tokens, según la documentación pública del modelo base. El adaptador añade matrices de bajo rango sobre las capas del modelo base sin modificar sus pesos originales, lo que explica el tamaño de 0,1 GB del repositorio.

No hay información sobre el procedimiento de entrenamiento: se desconocen el número de tokens, la composición del dataset, el rango y el alpha de LoRA, la tasa de aprendizaje, el régimen de precisión ni si se emplearon técnicas de RLHF o DPO. El nombre del repositorio sugiere un ajuste para tareas de discriminación de contenido generado de baja calidad ("slop"), pero no existe documentación que lo confirme ni que describa la tarea exacta (clasificación, puntuación, generación filtrada, etc.). Tampoco se especifica si el adaptador se entrenó con el modo de razonamiento de Qwen3 activado o desactivado.

## Capacidades

- No hay capacidades documentadas específicamente para el adaptador; el model card no describe ninguna.
- Como adaptador sobre Qwen3-4B, hereda potencialmente las capacidades del modelo base: generación de texto, razonamiento, generación de código, matemáticas, soporte multilingüe y tool calling, siempre que el ajuste LoRA no las degrade.
- El modo de razonamiento con etiquetas think de Qwen3-4B podría estar disponible o haber sido desactivado durante el ajuste; no está confirmado.
- No se documenta soporte de visión, audio ni capacidades multimodales.
- No se documenta el comportamiento en tareas de agentes o razonamiento multi-paso tras el ajuste.

## Casos de uso

- Evaluación de adaptadores LoRA en investigación: el repositorio sirve para estudiar cómo un adaptador de bajo rango modifica el comportamiento de Qwen3-4B, comparando salidas con y sin adaptador en un mismo pipeline de `transformers` + `peft`.
- Filtrado experimental de contenido generado: si el nombre "antislop-disc" refleja la tarea, el adaptador podría usarse para discriminar o penalizar texto de baja calidad en un pipeline de generación, aunque requiere validación empírica previa por parte del usuario.
- Punto de partida para reentrenamiento: al ser un LoRA pequeño (0,1 GB), puede servir como inicialización o referencia para ajustes posteriores sobre Qwen3-4B con datos propios.
- Pruebas de reproducibilidad de PEFT: el repositorio permite verificar la carga de adaptadores con PEFT 0.21.2 y `transformers`, útil para validar entornos de despliegue.
- Integración en prototipos de bajo coste: al requerir solo el adaptador además del modelo base, encaja en entornos de desarrollo con VRAM limitada (ver sección de hardware) para experimentación rápida.
- Auditoría de seguridad de modelos: útil para analizar cómo adaptadores publicados sin documentación pueden alterar el comportamiento de un modelo base, como caso de estudio en revisiones de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base Qwen3-4B requiere aproximadamente 8-9 GB en fp16/bf16, unos 5-6 GB en cuantización de 8 bits y unos 3-4 GB en cuantización de 4 bits (estimaciones basadas en el tamaño del modelo base, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con el modelo base en bf16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en consumer GPU con cuantización de 8 o 4 bits.
- Cabe en consumer GPU: sí, con el modelo base cuantizado a 4 u 8 bits en GPUs de 8-24 GB de VRAM; el adaptador en sí no añade requisitos significativos.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; vLLM y TGI soportan adaptadores LoRA sobre el modelo base; llama.cpp y Ollama requerirían fusionar el adaptador con el modelo base y convertir los pesos a GGUF, proceso no documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eli-aifund/antislop-disc-4b-v15 | Adaptador LoRA sobre Qwen3-4B (~4.000 M en base) | no disponible (base: hasta 32.768 tokens) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (modelo base) | ~4.000 M | hasta 32.768 tokens | publicado por el autor del modelo base | disponible en su model card | Hugging Face |
| Otros LoRA sobre Qwen3-4B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos verificables para comparar este adaptador con alternativas de la misma categoría (adaptadores especializados sobre Qwen3-4B), ya que el autor no ha publicado métricas, licencia ni descripción de la tarea.

## Limitaciones y advertencias

- Model card completamente sin documentar: se desconocen la tarea objetivo, los datos de entrenamiento, la licencia y las limitaciones declaradas por el autor.
- Licencia no disponible: no puede asumirse uso comercial sin verificar primero la licencia del modelo base (Qwen3-4B) y la del propio adaptador; ambos datos son "no disponible" en la información proporcionada.
- Riesgo de alucinación y de comportamiento impredecible: al no haber métricas publicadas, cualquier uso en producción debe validarse con evaluaciones propias antes de desplegar.
- Riesgo de degradación del modelo base: un LoRA sin documentación puede reducir capacidades de Qwen3-4B (razonamiento, código, multilingüismo) de forma no declarada.
- Repositorio sin actividad: 0 descargas y 0 "likes" en el momento de la consulta, lo que reduce la probabilidad de comunidad de soporte o correcciones.
- Idiomas soportados no especificados: no puede asumirse un comportamiento multilingüe fiable sin pruebas.
- Contexto no confirmado para el adaptador: la ventana efectiva del modelo ajustado puede diferir de la del modelo base.
- Cadena de suministro: al tratarse de un repositorio de autor individual con documentación vacía, conviene auditar el contenido del repositorio antes de cargarlo en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/eli-aifund/antislop-disc-4b-v15
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper de referencia citado en las etiquetas del repositorio (mLO2 / Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
