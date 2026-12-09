# ModalityDance/OPTD-DeepSeek-R1-Distill-Qwen-1.5B-Mid

## Resumen

OPTD-DeepSeek-R1-Distill-Qwen-1.5B-Mid es un modelo de lenguaje de 1.777 millones de parametros desarrollado por ModalityDance, derivado por ajuste fino del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Se enmarca en la familia OPTD (On-Policy Transition Distillation), una tecnica de destilacion que ensena al modelo estudiante no solo la prediccion final del profesor, sino tambien como cambian sus predicciones a traves de las capas intermedias, usando respuestas generadas por el propio estudiante (on-policy).

El modelo esta especializado en matematicas y codigo, y conserva la arquitectura transformer densa de tipo Qwen2 del modelo base, con 1.777 millones de parametros totales. El sufijo "Mid" identifica la ubicacion de la supervision de transicion durante el entrenamiento (capas intermedias 7, 13 y 19 en indexacion desde cero), no una version de publicacion ni un ranking de calidad.

Es relevante ahora porque propone una via de destilacion mas eficiente en senal que la destilacion clasica de logits, aplicada a un modelo pequeno (1.5B) que puede ejecutarse en hardware de consumo. El checkpoint se publica con pesos completos en BF16 y plantilla de chat de razonamiento nativa, orientado a generacion de texto y razonamiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en BF16 (compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible (se remite a las licencias upstream del modelo base y de los modelos especialistas) |
| Formato de pesos | safetensors (BF16), tokenizer y configuracion de generacion incluidos |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de la familia Qwen2 con 1.777 millones de parametros. Sobre esa inicializacion, ModalityDance aplica On-Policy Transition Distillation (OPTD): el estudiante aprende simultaneamente la prediccion final del profesor y la evolucion de esas predicciones a traves de capas intermedias, usando respuestas generadas por el propio estudiante en lugar de un corpus fijo. El entrenamiento consta de 150 actualizaciones y se realiza sobre dominios de matematicas y codigo.

La supervision de transicion en este checkpoint se coloca en las capas 7, 13 y 19 (indexacion desde cero). El repositorio incluye metadatos de entrenamiento (`training_metadata.json`) y sumas de verificacion SHA256 (`checksums.json`), pero no incluye estado del optimizador. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento en ingles, con plantilla de chat de razonamiento nativa incluida en el tokenizer.
- Razonamiento matematico: resolucion de ecuaciones y problemas de tipo benchmark (el ejemplo de la model card resuelve `2x + 5 = 17`).
- Generacion de codigo, derivada de la especializacion en el dominio de programacion.
- Razonamiento multi-paso mediante la plantilla de chat de razonamiento (etiquetas think gestionadas por el tokenizer).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de vision o audio.
- Capacidad multilingue limitada al ingles segun la metadata del modelo.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver paso a paso ecuaciones y problemas aritmeticos, usando la plantilla de razonamiento nativa para exponer el desarrollo intermedio y facilitar la verificacion por parte del usuario.
- Asistente de programacion en local: al ser un modelo de 1.5B, puede desplegarse en una estacion de trabajo para autocompletar funciones, explicar fragmentos de codigo o proponer correcciones sin enviar codigo a servicios externos.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba en un sandbox aislado, aprovechando su especializacion en codigo y su capacidad de razonamiento multi-paso.
- Prototipado de pipelines de razonamiento: investigadores pueden usar el checkpoint como estudiante de referencia en experimentos de destilacion, comparando la variante Mid con las variantes Late y con el modelo base.
- Educacion y evaluacion de modelos pequenos: sirve como baseline de 1.5B para medir el efecto de la supervision de transicion en tareas de matematicas y codigo dentro de un banco de pruebas controlado.
- Inferencia en entornos con recursos limitados: al caber en GPU de consumo, puede integrarse en herramientas de linea de comandos o notebooks para tareas de razonamiento puntual sin infraestructura dedicada.
- Generacion de explicaciones tecnicas: puede redactar explicaciones de conceptos matematicos o de algoritmos en ingles, con la salvedad de que las respuestas deben revisarse por posible alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo de OPTD y advierte que las comparaciones deben realizarse con el modo de prompt, las revisiones de dataset, los recuentos de muestras y los evaluadores del paper, sin reproducir puntuaciones en el ejemplo de inferencia.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3.6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB para secuencias moderadas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: cualquier GPU con 8 GB o mas, como RTX 3060, RTX 4060, RTX 4070, RTX 4090; en entornos de servidor, A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM en BF16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers con Accelerate (soporte oficial en la model card), text-generation-inference (tag incluido), y herramientas compatibles con safetensors como vLLM o llama.cpp previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPTD-DeepSeek-R1-Distill-Qwen-1.5B-Mid | 1.777 M | No disponible | Matematicas y codigo | No disponible | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.777 M | No disponible | Razonamiento general | No disponible | Hugging Face |
| Qwen2-1.5B | ~1.5 B | No disponible | Generacion general | No disponible | Hugging Face |

La comparacion se limita a parametros y disponibilidad, ya que no hay datos de benchmarks publicados para el modelo OPTD en la informacion disponible. Las variantes Late de la misma familia usan un conjunto distinto de capas para la supervision de transicion, pero no se dispone de sus resultados.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente que las respuestas generadas pueden ser incorrectas.
- Ejecucion de codigo: el codigo generado debe ejecutarse unicamente en un sandbox aislado.
- Idioma: el modelo esta etiquetado solo para ingles; su rendimiento en castellano no esta documentado.
- Licencia: no se concede una licencia nueva sobre los pesos; se remite a las condiciones upstream del modelo base y de los modelos especialistas. Es imprescindible revisarlas antes de redistribuir o desplegar comercialmente.
- Contexto: no se especifica la longitud de contexto soportada, por lo que no debe asumirse una ventana larga en produccion.
- Entrenamiento acotado: solo 150 actualizaciones y dominios de matematicas y codigo, lo que puede limitar su comportamiento en otras tareas.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que dependan de function calling sin validacion adicional.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/OPTD-DeepSeek-R1-Distill-Qwen-1.5B-Mid
- Paper OPTD (arXiv): https://arxiv.org/abs/2610.28048
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2610.28048
- Coleccion de modelos OPTD: https://huggingface.co/collections/ModalityDance/optd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
