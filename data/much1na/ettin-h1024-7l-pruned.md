# much1na/ettin-h1024-7L-pruned

## Resumen
ettin-h1024-7L-pruned es un modelo encoder de tipo ModernBERT obtenido mediante poda estructural (pruning) del encoder jhu-clsp/ettin-encoder-400m, desarrollado por el usuario much1na. Se ha reducido la profundidad de 28 capas a 7, conservando las capas [0, 4, 8, 12, 16, 20, 24], lo que deja un encoder de 137 millones de parámetros (138.478.784 según los metadatos del Hub). El modelo no ha sido reentrenado tras la poda, por lo que mantiene los pesos originales de las capas supervivientes.

La tarea declarada es fill-mask (masked language modeling) en inglés, sobre la librería transformers y en formato safetensors. Su relevancia es práctica: ofrece una versión mucho más ligera del encoder Ettin de 400M para experimentación rápida, prototipado de pipelines de clasificación o verificación de la degradación tras poda, aunque su calidad tras una poda tan agresiva sin reentrenamiento debe considerarse limitada.

El repositorio tiene un tamaño de 0,6 GB y 0 descargas al momento del registro; es un modelo publicado recientemente (24 de diciembre de 2026) y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (familia Ettin), 7 capas tras poda de 28 |
| Parametros totales | 138.478.784 (~137M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo deriva de jhu-clsp/ettin-encoder-400m, un encoder de la familia Ettin basada en ModernBERT, con atención bidireccional y orientada a tareas de comprensión y masked language modeling. La poda ha eliminado 21 de las 28 capas originales, conservando las capas 0, 4, 8, 12, 16, 20 y 24, lo que reduce el número de parámetros de aproximadamente 400M a unos 137M.

No se indica que el modelo haya sido reentrenado, destilado ni ajustado tras la poda: conserva los pesos de las capas supervivientes tal cual. Tampoco se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens, composición del dataset, ni uso de RLHF/DPO o innovaciones técnicas como decodificación especulativa o atención lineal. La cabecera declarada es de masked language modeling (fill-mask).

## Capacidades
- Rellenado de máscaras (masked language modeling) en inglés: predicción del token enmascarado en una secuencia.
- Representaciones contextuales del encoder, reutilizables para tareas descendentes como clasificación de secuencias o extracción de características.
- Base para experimentación con poda estructural y evaluación de degradación de rendimiento.
- Soporte de inferencia con la librería transformers (endpoints_compatible según etiquetas del Hub).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso
- Rellenado de texto en inglés en prototipos: usar la cabecera fill-mask para autocompletar tokens enmascarados en aplicaciones de edición de texto o pruebas de concepto.
- Clasificación de secuencias ligeras: aprovechar las representaciones del encoder podado (137M) para fine-tuning de clasificación de texto con requisitos de cómputo bajos.
- Evaluación de técnicas de poda: servir como referencia para medir la pérdida de calidad al reducir un encoder de 28 a 7 capas sin reentrenamiento.
- Extracción de características en pipelines de NLP: generar embeddings de frases o documentos donde el presupuesto de memoria sea reducido.
- Servicio de bajo coste en CPU: al tener 137M parámetros y pesos safetensors, puede ejecutarse en entornos sin GPU para tareas de enmascarado simples.
- Investigación educativa: ejemplo accesible de modelo ModernBERT podado para estudiar el impacto de la profundidad en encoders bidireccionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 0,55 GB en FP32 para 137M parámetros (sin contar activaciones); en FP16/BF16 aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas, gracias a su tamaño de 137M parámetros.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados para este repo, aunque al ser safetensors puede cargarse con transformers y, si se convierte, con llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada; por tamaño se espera baja latencia en GPU y aceptable en CPU para secuencias moderadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| much1na/ettin-h1024-7L-pruned | 137M | no disponible | fill-mask (en) | MIT | Hugging Face |
| jhu-clsp/ettin-encoder-400m | ~400M | no disponible | encoder ModernBERT | no disponible | Hugging Face |
| Modelos ModernBERT base (p. ej. answerdotai/ModernBERT-base) | ~149M | 8.192 tokens (referencia de familia) | encoder (fill-mask/MLM) | no disponible | Hugging Face |

Nota: los datos del modelo original y de ModernBERT base se incluyen como contexto de familia; no se dispone de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias
- Poda agresiva sin reentrenamiento: al conservar solo 7 de 28 capas y no reajustar los pesos, es esperable una degradación significativa de la calidad en fill-mask y en tareas descendentes.
- Idiomas: solo inglés; no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinación: aunque es un modelo de enmascarado, puede producir predicciones sesgadas o incorrectas por la pérdida de capacidad tras la poda.
- Sesgos conocidos: no disponibles; los sesgos del modelo base se heredan.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base (jhu-clsp/ettin-encoder-400m) antes de producción.
- Contexto: longitud de contexto no documentada en la información disponible; el modelo base Ettin suele admitir secuencias largas, pero no se confirma aquí.
- Uso en producción: no recomendado sin evaluación previa, dado el bajo número de descargas, la ausencia de benchmarks y la falta de reentrenamiento tras la poda.
- Repositorio recién creado (24 de diciembre de 2026), sin validación comunitaria ni likes; no hay garantía de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/much1na/ettin-h1024-7L-pruned
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m
