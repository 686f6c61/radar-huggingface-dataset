# ihebaker10/multilingual-router

## Resumen

`ihebaker10/multilingual-router` es un adaptador LoRA sobre el modelo de embeddings y clasificación de texto `intfloat/multilingual-e5-small`, publicado con los pesos exportados en formato ONNX para su ejecución mediante ONNX Runtime. Lo desarrolla el usuario ihebaker10 y se distribuye como repositorio restringido (gated) en Hugging Face. Su pipeline declarado es `text-classification` y los metadatos lo etiquetan como un modelo de enrutamiento multilingüe, orientado a tareas de clasificación en inglés y francés.

El modelo parte de `multilingual-e5-small`, un transformer encoder de la familia E5 orientado a embeddings multilingües; el repositorio añade una capa adaptadora LoRA para especializar la representación en una tarea concreta de routing, probablemente la selección de modelo, idioma o categoría dentro de un sistema de enrutamiento. El resultado se serializa en ONNX, lo que permite despliegue sobre CPU o GPU sin depender de PyTorch en inferencia.

Su relevancia es limitada pero acotada: el repositorio tiene 0 descargas y 0 likes, no publica licencia ni resultados de benchmark, y el acceso está restringido mediante aceptación de condiciones en Hugging Face. Por tanto, debe tratarse como un artefacto experimental o privado, no como un modelo listo para producción hasta que el autor publique documentación, licencia y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con adaptador LoRA sobre `intfloat/multilingual-e5-small` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en ONNX, lo que permite cuantización posterior a INT8 o FP16 con herramientas de ONNX Runtime |
| Idiomas soportados | ingles (en), frances (fr) |
| Licencia | no disponible |
| Formato de pesos | ONNX (ejecución con ONNX Runtime); la arquitectura base y el adaptador son LoRA con base `intfloat/multilingual-e5-small` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder bidireccional de la familia E5 en su variante `small`, sobre la que se ha entrenado un adaptador LoRA. Los pesos del modelo base se referencian directamente en los metadatos (`base_model:intfloat/multilingual-e5-small` y `base_model:adapter:intfloat/multilingual-e5-small`), de modo que el adaptador debe combinarse con la base o cargarse como LoRA durante la inferencia. El repositorio ocupa 1,4 GB, un tamaño considerable para un modelo pequeño con adaptador, lo que sugiere que incluye los tensores exportados en ONNX junto con artefactos adicionales; no se especifica el desglose por fichero.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, la técnica de alineación (RLHF, DPO u otras) ni la metodología de entrenamiento del adaptador. Tampoco se documenta si el adaptador se entrenó desde una representación congelada o con ajuste completo de algunas capas, ni el tamaño de rango LoRA. La exportación a ONNX es la innovación operativa principal: permite inferencia con ONNX Runtime en entornos sin PyTorch y facilita el despliegue en CPU.

## Capacidades

- Clasificación de texto (`text-classification`) mediante logits por etiqueta, pensada para tareas de enrutamiento.
- Representación multilingüe en inglés y francés, heredada de `multilingual-e5-small`.
- Enrutamiento entre opciones o idiomas, según el nombre del repositorio.
- Ejecución con ONNX Runtime, compatible con entornos de producción ligeros sin PyTorch.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-step, modo thinking, visión ni audio.
- No se documenta generación de texto abierta; el pipeline declarado es únicamente de clasificación.

## Casos de uso

- Enrutamiento de consultas multilingües en un sistema de atención al cliente: el modelo clasificaría la intención o el idioma de la consulta (inglés o francés) para dirigirla al agente o al servicio adecuado, aprovechando la base E5 multilingüe.
- Selección de modelo en un pipeline de inferencia: un router de clasificación decide qué modelo especializado debe atender una petición según la categoría detectada, reduciendo coste frente a ejecutar siempre el modelo grande.
- Clasificación de tickets o correos en entornos francófonos y anglófonos: el adaptador LoRA especializaría la representación base en categorías operativas concretas (facturación, soporte técnico, reclamaciones).
- Moderación o etiquetado ligero en producción: al exportarse en ONNX, puede desplegarse sobre CPU en servicios de baja latencia sin depender de infraestructura GPU.
- Enrutamiento por idioma en sistemas de búsqueda: derivar las consultas hacia índices o embeddings separados según la lengua detectada, con dos idiomas declarados.
- Prototipado de módulos de routing en aplicaciones con presupuesto de cómputo limitado: el tamaño base de E5-small permite ajustar el modelo y combinarlo con el adaptador en estaciones de trabajo convencionales.
- Integración en servicios embebidos o edge mediante ONNX Runtime, donde no es viable cargar un runtime completo de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,4 GB en disco, por lo que la memoria necesaria dependerá del desglose real de los artefactos ONNX y de la cuantización aplicada.
- GPU recomendadas: no disponibles; al tratarse de una base de tipo `small` y de un adaptador LoRA, debería poder ejecutarse en GPU consumer como RTX 4090, RTX 3090 o incluso inferiores, pero no hay datos publicados que lo confirmen.
- Cabida en GPU consumer: probable dado el tamaño de la base E5-small, aunque no está verificado en la información disponible.
- Opciones de despliegue: ONNX Runtime (documentado por la librería del repositorio). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; dado que es un modelo de clasificación y no un generador autoregresivo, las opciones habituales serían ONNX Runtime, TensorRT o Triton.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ihebaker10/multilingual-router` | no disponible | no disponible | no disponible | no disponible | Restringido (gated) en Hugging Face |
| `intfloat/multilingual-e5-small` (base) | no disponible en la información | no disponible | no disponible | no disponible en la información | Público en Hugging Face |
| Otros routers multilingües de clasificación | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa viable es frente al modelo base `intfloat/multilingual-e5-small`, del que este repositorio deriva mediante un adaptador LoRA. No se dispone de otras alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial hasta que el autor publique términos explícitos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para su integración y automatización en pipelines de CI/CD.
- Sin benchmarks ni documentación de evaluación: no hay evidencia pública de precisión en tareas de routing.
- Sin información sobre el entrenamiento: se desconocen el dataset, la distribución de etiquetas y el posible sesgo introducido por el adaptador.
- Idiomas limitados: solo inglés y francés declarados, aunque la base E5 soporta más idiomas; no se confirma el comportamiento fuera de esos dos.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí de clasificaciones erróneas en dominios fuera de la distribución de entrenamiento.
- Sin detalle de arquitectura interna del adaptador (rango LoRA, capas adaptadas, si incluye clasificador final), lo que dificulta su reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes, señal de que no ha sido validado por la comunidad.
- Tamaño de 1,4 GB superior al esperado para una base `small` con LoRA en ONNX; conviene auditar que no contenga tensores redundantes ni artefactos innecesarios antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ihebaker10/multilingual-router
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
