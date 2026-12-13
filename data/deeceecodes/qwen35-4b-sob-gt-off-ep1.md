# deeceecodes/qwen35-4b-sob-gt-off-ep1

## Resumen

qwen35-4b-sob-gt-off-ep1 es un checkpoint fusionado (merged) en BF16 del modelo Qwen/Qwen3.5-4B, publicado por el usuario de Hugging Face deeceecodes. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base de Qwen, orientado a generar salidas estructuradas y a un modo conversacional sin razonamiento explícito (thinking desactivado). El modelo conserva la plantilla de chat original de Qwen3.5, por lo que es compatible con el ecosistema transformers y con endpoints compatibles con la API de OpenAI.

El checkpoint se entrenó con una receta que el autor denomina "Pure Ground-Truth SFT", sobre una mezcla consolidada de datos que excluye el conjunto docfinqa y sin SOE (probablemente sin ejemplos de "salida esperada" o sin una fase adicional de optimización). Corresponde a la época 1 (Epoch 1). El resultado es un modelo de 4.539.265.536 parámetros (aproximadamente 4,5 mil millones), con capacidad image-text-to-text según la etiqueta del pipeline, lo que sugiere que hereda componentes multimodales del modelo base.

La relevancia de esta ficha es limitada pero concreta: se trata de un ajuste fino de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados, y sin benchmarks publicados. Resulta útil como referencia para quienes sigan la familia Qwen3.5 o experimenten con SFT sobre ground truth y salidas estructuradas, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3.5-4B, fusionado en un único conjunto de pesos BF16. La arquitectura subyacente es la de Qwen3.5, un transformer de aproximadamente 4,5 mil millones de parámetros; la model card no detalla si incorpora atención lineal, decodificación especulativa u otras innovaciones del modelo base, por lo que esos extremos quedan como no disponibles. La etiqueta image-text-to-text indica que el pipeline soporta entrada de imagen y texto, aunque no se especifica qué codificador visual utiliza ni cómo se integra.

El entrenamiento consistió en SFT con "Pure Ground-Truth" (es decir, respuestas de referencia sin destilación ni generación sintética aparente), sobre una mezcla consolidada que excluye docfinqa y sin fase SOE. Se trata de la época 1, y el modo thinking está desactivado, de modo que el modelo responde directamente sin etiquetas think. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional multi-turno, con la plantilla de chat de Qwen3.5 preservada.
- Salidas estructuradas (structured-output), que es la etiqueta principal del modelo; útil para generar JSON u otros formatos parseables.
- Procesamiento image-text-to-text según el pipeline declarado, aunque sin detalles sobre resolución, tipos de imagen o tareas concretas.
- Modo de respuesta directa sin razonamiento explícito (thinking desactivado).
- Compatibilidad con endpoints compatibles con la API de OpenAI (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Extracción de datos estructurados: el modelo puede convertir texto libre o pares imagen-texto en JSON con un esquema fijo, aprovechando su ajuste específico en structured-output para pipelines de ingesta de documentos.
- Clasificación y etiquetado de documentos: dado su entrenamiento sobre ground truth, puede emplearse para asignar categorías o campos a registros en procesos de anotación semiautomática.
- Asistentes conversacionales de dominio acotado: la plantilla de chat preservada y el modo sin razonamiento permiten respuestas rápidas y directas en atención al usuario, siempre que se valide el comportamiento con datos propios.
- Prototipado de pipelines multimodales: la etiqueta image-text-to-text permite experimentar con tareas que combinen imagen y texto en entornos de investigación, sin garantías de calidad hasta evaluar el checkpoint.
- Generación de respuestas de referencia para evaluación: al haberse entrenado con ground truth, puede servir como generador de candidatos en la construcción de conjuntos de evaluación internos.
- Integración en servicios compatibles con la API de OpenAI: la etiqueta endpoints_compatible facilita desplegarlo detrás de servidores que emulan dicha API para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9 GB solo para pesos (4,54 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; el repositorio ocupa 9,1 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,5-5 GB de pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,3-3 GB de pesos, más overhead.
- GPU recomendadas: A100, H100 o L40S para BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para BF16 con margen amplio.
- GPU de consumo: cabe en GPUs consumer de 8-12 GB si se cuantiza a 8 o 4 bits; en BF16 requiere al menos 12-16 GB para funcionar con holgura.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama si se generan conversiones GGUF (no publicadas en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen35-4b-sob-gt-off-ep1 | 4.539.265.536 | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste fino de nicho sobre Qwen3.5-4B, sin benchmarks |
| Qwen/Qwen3.5-4B | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) | Referencia directa; el ajuste parte de él |
| Alternativas de ~4B de otras familias | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto y requiere evaluación propia.
- Riesgo de alucinación inherente a un modelo de 4,5 mil millones de parámetros ajustado con SFT; no hay evaluaciones publicadas que lo cuantifiquen.
- El ajuste con ground truth puede sobreajustar al estilo y distribución de la mezcla de entrenamiento, degradando el rendimiento fuera de dominio.
- El modo thinking está desactivado, por lo que no se beneficia de cadenas de razonamiento explícitas en tareas complejas.
- Se excluyó docfinqa del entrenamiento; el rendimiento en tareas de finanzas documentales puede ser especialmente débil.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de calidad ni informes de uso.
- No se documentan sesgos conocidos, longitud de contexto efectiva ni requisitos de memoria; conviene validar todo ello antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deeceecodes/qwen35-4b-sob-gt-off-ep1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
