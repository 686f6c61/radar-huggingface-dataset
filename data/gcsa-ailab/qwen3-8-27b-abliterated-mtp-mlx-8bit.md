# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX-8bit es una derivacion comunitaria no oficial del modelo Qwen/Qwen3.8-27B, publicada por GCSA-AiLab en formato MLX cuantizado a 8 bits. El modelo base es un vision-language de Qwen con 27.000 millones de parametros (segun el nombre del repositorio), y esta variante incorpora dos modificaciones tecnicas: un proceso de "abliteration" (ajuste experimental del comportamiento de rechazo) y pesos MTP (multi-token prediction) orientados a decodificacion especulativa. El repo ocupa 30,0 GB y contiene 7 ficheros de pesos en safetensors.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo multimodal de 27B en hardware Apple Silicon mediante MLX, algo que con pesos en precision completa seria inviable en equipos de consumo. Por otro lado, la abliteration introduce un caveat importante: el autor advierte explicitamente de que se alteran las salvaguardas del modelo base y de que la reduccion de rechazos no implica mejor precision ni capacidades equivalentes.

Se trata de un artefacto de investigacion de comportamiento de modelos, no de un lanzamiento oficial. No hay datos publicados de benchmarks, contexto, datos de entrenamiento ni evaluaciones de calidad en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), segun tags `qwen3_5`, `mlx-vlm`, `multimodal`; detalles de capas y atencion no disponibles |
| Parametros totales | 27B (segun el nombre del modelo; el recuento de parametros de la plataforma esta sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (unica variante publicada en este repo); el repo hermano sin cuantizar es `Qwen3.8-27B-Abliterated-MTP-MLX` |
| Idiomas soportados | multilingue (sin listado de idiomas) |
| Licencia | Apache-2.0 (licencia upstream del modelo base) |
| Formato de pesos | safetensors (MLX), 7 ficheros, ~27,914 GiB en disco |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Los tags indican que se trata de un modelo vision-language multimodal (`mlx-vlm`, `multimodal`, `vision-language`) de la familia Qwen3.8, con pipeline `image-text-to-text`. No se especifican numero de capas, tipo de atencion, dimensiones de embedding, ni si el modelo base emplea atencion lineal o hibrida.

Respecto al entrenamiento, no hay informacion sobre tokens de preentrenamiento, composicion del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. Las dos innovaciones tecnicas declaradas son:

- **MTP (multi-token prediction)**: el repo incluye pesos MTP para decodificacion especulativa. La model card indica que estos pesos deben mantenerse referenciados por el indice incluso cuando la decodificacion especulativa este desactivada, y que se requiere un build con soporte para Qwen3.8-27B.
- **Abliteration**: ajuste experimental del comportamiento de rechazo. El autor no documenta la metodologia (que capas se modifican, que dataset de contraste se usa, ni que magnitud de cambio se aplica).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Comprension de imagen y texto combinados: el pipeline `image-text-to-text` y el tag `vision-language` indican entrada de imagenes junto con prompts de texto.
- Capacidades multilingues declaradas, sin listado de idiomas concretos.
- Decodificacion especulativa mediante pesos MTP, con soporte en backends compatibles con Qwen3.8-27B.
- Comportamiento de rechazo modificado respecto al modelo base (abliteration), orientado a investigacion de comportamiento.
- Tool calling, function calling, modo de razonamiento extendido, agentes y capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- **Investigacion de comportamiento de modelos**: el proposito declarado por el autor es el estudio de como la abliteration afecta a las respuestas del modelo base. Se usaria ejecutando el mismo prompt contra el modelo base y esta variante para comparar tasas de rechazo y calidad de respuesta, con evaluacion humana o automatica.
- **Prototipado multimodal en Apple Silicon**: un desarrollador con un Mac de memoria unificada alta puede cargar los pesos MLX de 8 bits y probar tareas de image-text-to-text (descripcion de imagenes, preguntas sobre capturas, extraccion de texto de imagenes) sin depender de GPUs NVIDIA ni de APIs externas.
- **Evaluacion de decodificacion especulativa**: los pesos MTP permiten medir la ganancia de throughput de la decodificacion especulativa frente a la decodificacion autorregresiva estandar en el mismo hardware, siempre que el backend soporte Qwen3.8-27B.
- **Despliegue local de un VLM de 27B para uso personal**: con cuantizacion 8-bit y MLX, el modelo cabe en equipos Apple con memoria unificada suficiente, lo que permite usarlo en tareas de analisis de documentos con imagenes en entornos sin conectividad.
- **Banco de pruebas de pipelines de seguridad**: dado que las salvaguardas estan alteradas, este modelo sirve como caso de prueba para validar que los filtros de entrada/salida de una aplicacion detectan contenido que el modelo base rechazaria. No es adecuado como modelo de produccion sin esas capas adicionales.
- **Generacion de codigo asistida por imagen**: en escenarios donde se parte de capturas de pantalla o diagramas (interfaces, esquemas de arquitectura), el modelo puede recibir la imagen y el prompt de texto para producir borradores de codigo. La ausencia de benchmarks de HumanEval o similares impide cuantificar su calidad en esta tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K, MMMU ni de latencia o throughput.

## Requisitos de hardware

- **Tamano en disco**: 30,0 GB de repo, con ~27,914 GiB de pesos en 7 ficheros safetensors. La model card advierte de que el tamano en disco excluye la memoria de runtime.
- **Memoria para inferencia**: no disponible de forma explicita. Como referencia estructural, a los ~28 GiB de pesos hay que sumar el estado KV y el overhead del runtime MLX; el autor no publica una cifra de VRAM ni de memoria unificada recomendada.
- **GPU recomendadas**: no disponible. El formato MLX esta orientado a Apple Silicon (M-series con memoria unificada); no se documentan requisitos para CUDA.
- **Cabe en GPU de consumo**: no confirmado. El autor advierte explicitamente de que una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar el modelo.
- **Opciones de despliegue**: MLX y backends compatibles con Qwen3.8-27B (la model card menciona oMLX). vLLM, llama.cpp, Ollama y TGI no se mencionan y no hay confirmacion de soporte para este formato.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit | 27B (segun nombre) | no disponible | MLX safetensors 8-bit | Apache-2.0 | Derivacion comunitaria con abliteration y MTP |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX | 27B (segun nombre) | no disponible | MLX (sin cuantizar) | Apache-2.0 | Mismo autor, misma modificacion, precision completa |
| Qwen/Qwen3.8-27B | 27B (segun nombre) | no disponible | no disponible | Apache-2.0 | Modelo base oficial, sin abliteration |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento entre estas variantes. La unica diferencia documentada es el formato y la modificacion de comportamiento.

## Limitaciones y advertencias

- **Salvaguardas alteradas**: la abliteration modifica el comportamiento de rechazo del modelo base. El autor advierte de que hay que validar las salidas y las medidas de seguridad necesarias en el entorno de uso.
- **La reduccion de rechazos no implica mejor calidad**: la model card indica explicitamente que "reduced refusal does not establish better accuracy or unchanged capabilities". No hay evaluacion que cuantifique el posible dano en capacidades.
- **Riesgo de alucinacion**: el autor declara que las salidas pueden ser inexactas. No hay datos de evaluacion de fidelidad.
- **Derivacion no oficial**: no es un lanzamiento de Qwen. No hay soporte del proveedor del modelo base ni garantia de compatibilidad con backends.
- **Requisito de backend especifico**: se necesita un build con soporte para Qwen3.8-27B, y los pesos MTP deben permanecer referenciados por el indice aunque no se use decodificacion especulativa. Descargar el repo no garantiza que el modelo se ejecute.
- **Licencia y atribucion**: Apache-2.0. Al redistribuir hay que conservar los avisos de copyright y la atribucion del modelo base. El software de inferencia y otras dependencias tienen sus propios terminos.
- **Uso prohibido**: el autor prohibe el uso para actividades ilegales o para causar dano a terceros.
- **Datos ausentes**: no hay informacion sobre contexto maximo, idiomas concretos, sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad. Cualquier uso en produccion requiere evaluacion propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit/blob/main/docs/pt.md
- Guia original de la variante sin cuantizar: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX/blob/b90572e345da612bc8aef503d838ef99c6c341fc/README.md
- Ficheros fuente (variante sin cuantizar): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX/tree/b90572e345da612bc8aef503d838ef99c6c341fc
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
