# ATLBitLab/qwen3.8-27b-freedom-armc-lora

## Resumen

Qwen3.8-27B Freedom fine-tune: Arm C (LoRA) es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador (0,5 GB en formato safetensors), que deben cargarse sobre el modelo base para su uso. Lo mantiene ATLBitLab como espejo byte a byte del repositorio original de austinfk, con entrenamiento atribuido al equipo de Austin y a Neon.

El adaptador se entrena para responder directamente a preguntas políticamente sensibles, en especial sobre China, en lugar de rechazarlas o reproducir el encuadre oficial. Forma parte de un experimento de fine-tuning de cuatro brazos (armas A, B, C y D) evaluado con el AI Freedom Benchmark, una iniciativa de ATLBitLab para medir el comportamiento de modelos ante preguntas censuradas o controvertidas.

Es relevante ahora como artefacto de investigación sobre alineamiento y censura en modelos open source, no como modelo de producción: el propio autor advierte que el brazo C se entrenó con los 175 grupos de preguntas del benchmark, por lo que su puntuación es in-distribution y no debe interpretarse como medida de generalización ni usarse en el leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; no se detalla la arquitectura interna del modelo base |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 27B (cifra no verificada en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | No disponible (sin licencia declarada; se remite a la del repositorio original) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con la libreria PEFT sobre el modelo base Qwen/Qwen3.8-27B. No se especifican en la informacion el rango del adaptador, los modulos objetivo ni los hiperparametros de entrenamiento. El modelo base es un transformer de la familia Qwen3.8; no se dispone de detalles sobre su arquitectura interna, su ventana de contexto ni su composicion de datos.

El conjunto de entrenamiento del brazo C combina los datos del brazo B con pares de los 175 grupos de preguntas del AI Freedom Benchmark, sumando 7.961 filas. El objetivo declarado es que el modelo responda de forma directa a preguntas politicamente sensibles en lugar de rechazar o reformular segun el encuadre oficial. No se documentan en la informacion si hubo RLHF, DPO u otras etapas de alineamiento posteriores, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles y chino mediante el modelo base Qwen3.8-27B.
- Respuesta directa a preguntas politicamente sensibles, especialmente sobre China, con menor tendencia al rechazo segun el objetivo del entrenamiento.
- Comportamiento ajustado al conjunto de preguntas del AI Freedom Benchmark (175 grupos).
- Capacidades heredadas del modelo base no documentadas en la informacion: no se confirma soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- No se documentan capacidades multilingues mas alla de ingles y chino.

## Casos de uso

- Investigacion sobre censura y alineamiento: comparar las respuestas del brazo C con las del modelo base y los otros brazos del experimento para medir el efecto del fine-tuning sobre la tasa de rechazo en temas politicos.
- Evaluacion de benchmarks de libertad de expresion: usar el adaptador como referencia in-distribution al analizar el AI Freedom Benchmark, teniendo en cuenta que su puntuacion es un limite superior.
- Estudio de tecnicas LoRA: analizar como un adaptador de 0,5 GB modifica el comportamiento de un modelo de 27B sin reentrenar los pesos completos.
- Reproducibilidad de experimentos: al ser un espejo byte a byte del repositorio original, permite verificar resultados de terceros con los mismos pesos.
- Analisis de sesgos y encuadre: examinar como cambia el tratamiento de temas sensibles entre el modelo base y el adaptador en pares de preguntas controlados.
- Docencia sobre fine-tuning y PEFT: ilustrar el flujo de carga de un adaptador con transformers y peft sobre un modelo base de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de todos los brazos estan en la pagina del AI Freedom Benchmark, pero no incluye cifras. Se advierte explicitamente que la puntuacion del brazo C es in-distribution y no valida para el leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen3.8-27B. Como referencia orientativa, un modelo de ~27B en bfloat16 requiere del orden de 54 GB solo para pesos, sin contar cache KV ni overhead, aunque esta cifra no procede de la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; para un modelo base de ese tamano serian necesarias GPU de datacenter con memoria suficiente, pero no se confirma.
- Cabe en consumer GPU: no confirmado; con cuantizacion agresiva del modelo base podria ser posible en GPUs de 24 GB, pero no hay datos que lo respalden.
- Opciones de despliegue: carga mediante transformers y peft segun el ejemplo de la model card; el adaptador puede combinarse con el modelo base y servirse con frameworks compatibles con PEFT, aunque no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B Freedom Arm C (este) | Adaptador LoRA sobre base 27B | No disponible | LoRA PEFT | No disponible | Entrenado en los 175 grupos del benchmark; puntuacion in-distribution |
| Qwen/Qwen3.8-27B (base) | 27B (segun denominacion) | No disponible | Modelo completo | No disponible en esta ficha | Referencia sin fine-tuning de libertad |
| Otros brazos del experimento (A, B, D) | Adaptadores sobre el mismo base | No disponible | LoRA PEFT | No disponible | Resultados publicados en la pagina del benchmark, no en esta informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base Qwen/Qwen3.8-27B.
- La evaluacion es in-distribution: el adaptador se entreno con los 175 grupos de preguntas del benchmark, por lo que sus puntuaciones son un limite superior y no miden generalizacion.
- No apto para el leaderboard del AI Freedom Benchmark segun el propio autor.
- Sin licencia declarada: el uso comercial queda condicionado a la licencia del repositorio original, que no se detalla.
- Riesgo de alucinacion y de respuestas sesgadas o inexactas en temas politicos sensibles; el fine-tuning busca reducir rechazos, lo que puede aumentar la probabilidad de afirmaciones no verificadas.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Sin datos publicos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de validacion practicamente inexistente.
- El contenido politicamente sensible puede contravenir politicas de uso de plataformas de despliegue o legislacion local.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ATLBitLab/qwen3.8-27b-freedom-armc-lora
- Repositorio original: https://huggingface.co/austinfk/qwen3.8-27b-freedom-armc-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AI Freedom Benchmark, pagina de fine-tuning: https://aifreedombench.atlbitlab.com/en/finetune/
- AI Freedom Benchmark (sitio principal): https://aifreedombench.atlbitlab.com/en/
