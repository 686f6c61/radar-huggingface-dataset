# Molly25/psg-treerl-scantree-8x8

## Resumen

PSG-TreeRL · ScanTree 8×8 es un adaptador LoRA de inferencia extraído del paso 150 de un entrenamiento con refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario Molly25 y está orientado a una tarea muy concreta: la localización temporal de segmentos en vídeo a partir de una consulta en lenguaje natural (video temporal localization). El adaptador aprende una política que planifica consultas, segmenta el vídeo por ventanas (scan) y refina los límites candidatos (boundary) de forma jerárquica.

El interés técnico reside en su método de entrenamiento, denominado ScanTree, que combina una política única para tres subtareas (query, scan y boundary) con un esquema de muestreo en árbol: cada plan genera una trayectoria principal y una rama que reutiliza el historial hasta una ventana de scan seleccionada. El reward se calcula mediante emparejamiento greedy por IoU temporal y se normaliza en dos niveles relativos para obtener el advantage que alimenta el objetivo GRPO con clipping (epsilon 0,2) y penalización KL (coeficiente 0,01).

El repositorio ocupa 0,3 GB y contiene únicamente los pesos LoRA (rango 32, alpha 64), no el modelo base. Es un artefacto de investigación: cero descargas, cero likes, licencia no especificada y sin datos de idiomas. Su utilidad práctica está acotada a quien quiera reproducir o continuar el entrenamiento de localización temporal sobre Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se exporta en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) |
| Rango LoRA / alpha | 32 / 64 |
| Tamano del repo | 0,3 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre Qwen/Qwen3.5-4B, un modelo multimodal de tipo imagen-texto (cargado en el ejemplo con `AutoModelForImageTextToText`). La política resultante gestiona tres fases encadenadas en una misma trayectoria: generar un plan de consultas (query), realizar una segmentación gruesa por ventanas (scan, con muestreo de 1 fps) y refinar los límites candidatos (boundary). El adaptador fue extraído tras la actualización número 150 del optimizador y exportado desde 8 shards de FSDP; se verificaron los 496 tensores LoRA contra el modelo base y se pasó la comprobación de fusión segura de PEFT.

El entrenamiento utiliza GRPO (Group Relative Policy Optimization) con clip epsilon 0,2, coeficiente KL de 0,01 frente a la política de referencia y norma de gradiente máxima 1,0. El muestreo ScanTree genera, por cada paso, 8 preguntas de vídeo distintas, 4 planes de consulta por pregunta y una trayectoria principal por plan; después selecciona uniformemente una ventana de scan de esa trayectoria y regenera desde ahí hasta el final, produciendo una rama. En el paso 150 se obtuvieron 32 trayectorias principales y 32 ramas (64 en total). El reward se calcula emparejando segmentos predichos y ground truth por IoU temporal (solo active-active y vacant-vacant) mediante emparejamiento greedy, con la fórmula `2 × suma de IoU / (segmentos predichos + segmentos GT)`, penalizaciones acotadas por reintentos de formato (máximo 0,05) y por diferencia de número de segmentos (máximo 0,10). El advantage se obtiene normalizando el reward en dos niveles relativos (dentro de la trayectoria principal con sus ramas y dentro de todas las trayectorias de la misma pregunta), y se reparte entre los tokens de respuesta de query, scan y boundary. La refinación de boundary solo se invoca durante el entrenamiento cuando la ventana candidata contiene un único límite GT en la misma dirección y el error del límite grueso supera 1 fotograma.

## Capacidades

- Localización temporal de segmentos en vídeo a partir de una consulta en lenguaje natural.
- Planificación de consultas (query planning) como primer paso de la política.
- Segmentación gruesa por ventanas a 1 fps (scan).
- Refinación de límites candidatos (boundary refinement) cuando aplica.
- Razonamiento multi-paso encadenado dentro de una misma trayectoria (query → scan → boundary).
- Procesamiento multimodal imagen-texto heredado del modelo base Qwen3.5-4B.
- No se documenta soporte de tool calling, function calling ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Búsqueda de momentos concretos en archivos de vídeo: dada una consulta como "la parte donde el presentador muestra el gráfico", la política planifica la consulta, escanea el vídeo por ventanas a 1 fps y refina los límites del segmento candidato.
- Indexación semántica de vídeo para catálogos y archivos: el adaptador produce segmentos temporales etiquetados que pueden almacenarse como metadatos para búsqueda posterior.
- Anotación asistida de datasets de vídeo: el modelo genera propuestas de segmentos que un anotador humano revisa, reduciendo el coste de etiquetado en tareas de localización temporal.
- Investigación en aprendizaje por refuerzo aplicado a agentes multimodales: el repositorio sirve como referencia reproducible de un pipeline GRPO con muestreo en árbol (ScanTree) y reward por IoU temporal.
- Segmentación de eventos en vídeo de vigilancia o deporte: la política puede localizar intervalos de actividad (active/vacant) en flujos de vídeo con consultas específicas.
- Punto de partida para fine-tuning adicional: al ser un adaptador LoRA sobre Qwen3.5-4B, puede fusionarse con el base y continuar el entrenamiento con nuevos datos o recompensas.

## Benchmarks y rendimiento

Resultados de validación en el paso 150 sobre un conjunto fijo de 20 vídeos del split de test (una consulta por vídeo, una rollout por evaluación):

| Metrica | Valor |
|---|---:|
| Reward medio (segmentacion temporal estandar) | 0,6532 |
| Frame F1 (segmentacion temporal estandar) | 0,8203 |
| IoU de segmentacion extremo a extremo, ponderado por fotogramas anotados | 0,6247 |
| IoU de segmentacion extremo a extremo, media equitativa por video | 0,4717 |

La evaluación extremo a extremo cubrió 12.688 fotogramas anotados, de los cuales 5.845 son active y 6.843 vacant. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el modelo base Qwen3.5-4B debe descargarse aparte.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base y de la cuantización elegida (un modelo de 4B en bfloat16 requiere aproximadamente 8 GB, pero este dato no está confirmado en la ficha del autor).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo de carga usa `dtype=torch.bfloat16`, lo que sugiere GPU con soporte bfloat16.
- Opciones de despliegue: el autor proporciona un script de fusión con `peft` y `transformers` (`merge_and_unload(safe_merge=True)`) que genera un directorio de modelo fusionado listo para inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico de una tarea (localización temporal de vídeo) y no se ofrecen alternativas ni métricas cruzadas con otros modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSG-TreeRL · ScanTree 8×8 | LoRA sobre Qwen3.5-4B (4B base) | No disponible | Frame F1 0,8203; IoU extremo a extremo 0,6247 (ponderado) | No disponible | Hugging Face (0 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados; la model card está en chino y no se indica cobertura multilingüe.
- Es un adaptador de investigación con cero descargas y cero likes; no hay evidencia de uso en producción.
- Los resultados de validación proceden de un conjunto muy pequeño (20 vídeos, una consulta por vídeo y una sola rollout), por lo que la varianza de las métricas puede ser alta.
- El IoU extremo a extremo con media equitativa por vídeo (0,4717) es notablemente inferior al ponderado por fotogramas (0,6247), lo que indica comportamiento desigual entre vídeos.
- El muestreo de scan a 1 fps puede perder eventos de duración inferior a un segundo.
- La refinación de boundary solo se activa en entrenamiento bajo condiciones estrictas (único límite GT en la misma dirección y error grueso > 1 fotograma); en inferencia el comportamiento de refinación no está detallado.
- Riesgo de alucinación de segmentos y de límites temporales inexactos, inherente a la tarea; no se documentan análisis de sesgo.
- El adaptador debe fusionarse con el modelo base Qwen3.5-4B antes de usarse en la mayoría de motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Molly25/psg-treerl-scantree-8x8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
