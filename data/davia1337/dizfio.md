# davia1337/DizFIO

## Resumen

DizFIO D es un adaptador LoRA experimental para edición de texto dictado, desarrollado por el usuario independiente davia1337. No es un modelo completo, sino un ajuste fino de bajo rango sobre la versión cuantizada a 4 bits de Qwen2.5 1.5B Instruct (mlx-community/Qwen2.5-1.5B-Instruct-4bit). Su propósito es limpiar transcripciones de dictado en inglés: corregir números, eliminar comandos hablados y aplicar formato básico. El repositorio contiene únicamente el adaptador (2,49 MB, 622.592 parámetros), no los pesos base.

El modelo se distribuye en formato MLX para Apple Silicon y requiere MLX-LM, siendo incompatible con cargadores PEFT estándar. La model card es explícitamente cauta: el autor advierte que el checkpoint no debe usarse para inserción automática, ya que puede eliminar contenido, alterar el significado del hablante o devolver una salida vacía. Los resultados publicados en Dictation Cleanup muestran un rendimiento limitado: preservó el 73,9% de las entradas limpias, aplicó solo el 20,0% de las ediciones requeridas y activó el 17,4% de las señales de daño.

Es relevante como ejemplo de adaptación paramétricamente eficiente para una tarea concreta de postprocesado de ASR, pero no como solución lista para producción. El propio autor recomienda revisión manual de cada cambio y conservar la transcripción original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen2.5 1.5B Instruct, cuantizado 4-bit group-64) |
| Parametros totales | 622.592 (solo adaptador); modelo base no incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5 1.5B, no especificada en la model card) |
| Tipos de cuantizacion | base en 4-bit group-64; adaptador en formato MLX LoRA |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX LoRA (incompatible con PEFT estándar); SHA-256: 52f33f3bda3eafc814cb70582c33f5a9c99a6549817c055a2acd2cddc561559b |

## Arquitectura y entrenamiento

El adaptador modifica las proyecciones de query y value de la atención en los últimos ocho bloques del modelo base, con rango 16, escala 10 y sin dropout. No incluye pesos base ni estados del optimizador. El entrenamiento se realizó sobre el Dictation Cleanup Dataset (CC BY 4.0, Abhishek Barali), particionado por persona, filtrando pares largos y convirtiendo los ejemplos restantes a tokens de chat; el ajuste se aplicó únicamente sobre los tokens de respuesta. Se usó una sola pasada con 1.978 ejemplos elegibles y 96 de validación de personas separadas. La pérdida de validación bajó de 0,55271 a 0,22266 en el checkpoint final, aunque el editor seguía fallando en 152 ediciones requeridas.

No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO. El autor indica que experimentos previos en el test público influyeron en el diseño, y que algunas etiquetas de persona se repiten entre entrenamiento y prueba, lo que introduce un posible sesgo de evaluación. El adaptador requiere MLX-LM y decodificación greedy con una instrucción de sistema fija.

## Capacidades

- Limpieza de texto dictado en inglés: corrección de números hablados (por ejemplo, "five chairs, sorry, seven chairs" pasa a "seven chairs").
- Eliminación de comandos hablados de formato, aunque de forma inconsistente (en el ejemplo de la model card eliminó "New line" pero no aplicó el salto de línea solicitado).
- Edición de transcripciones de ASR como postprocesado, no reconocimiento de audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio ni otras modalidades.
- No soporta otros idiomas distintos del inglés.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Postprocesado de transcripciones de reuniones: aplicar el adaptador sobre la salida de un ASR para corregir números y eliminar comandos hablados, conservando siempre el texto original para revisión manual.
- Limpieza de notas de voz dictadas en inglés: usar el modelo para normalizar cifras y frases repetidas antes de enviar el texto a un editor humano.
- Prototipado de pipelines de dictado en macOS: integrar el adaptador en una aplicación MLX local sobre Apple Silicon para experimentar con edición de texto sin depender de la nube.
- Investigación en adaptación LoRA: emplear el checkpoint como referencia de ajuste de bajo rango sobre Qwen2.5 1.5B 4-bit para tareas de edición controlada.
- Evaluación de robustez de editores de dictado: usar los resultados publicados en Dictation Cleanup como línea base para comparar nuevos adaptadores.
- Generación de pares de entrenamiento sintéticos: aplicar el modelo a transcripciones y filtrar manualmente las salidas correctas para ampliar datasets de limpieza de dictado.
- Docencia y demostración de MLX-LM: reproducir el probe local documentado para ilustrar el flujo de carga de adaptadores y decodificación greedy en Apple Silicon.

## Benchmarks y rendimiento

| Benchmark | Ejecución | Resultado |
|---|---|---|
| Dictation Cleanup | D, 374 entradas públicas en inglés, grader upstream | 136/184 entradas limpias preservadas (73,9%), 38/190 ediciones requeridas aplicadas (20,0%), 65/374 señales de daño (17,4%) |
| AASR-Bench | B y C sobre 917 textos orales; Whisper Base + B sobre 40 clips en inglés | 54/407 objetivos en inglés y 76/510 en chino coinciden exactamente; audio: 2/40 coincidencias exactas; sin puntuación oficial |
| Tarsila-ASR | Whisper Small Q5_1 + B, primeros 100 clips NURC-SP | 295 errores en 1.915 palabras (WER agrupado 15,405%), igual que el ASR en bruto |
| GSR-Bench | Sin ejecución | No se pudo verificar una release descargable del suite de evaluación |

El autor señala que el grader marca daño cuando una salida elimina una palabra que tanto la entrada como la referencia conservan. D acertó 26 ediciones más que C pero activó 61 señales de daño más. Dos entradas no vacías quedaron vacías y una salida alcanzó el límite de tokens; todas permanecen en los recuentos.

## Requisitos de hardware

- VRAM/unified memory estimada: el adaptador ocupa 2,49 MB; el modelo base 4-bit requiere aproximadamente 1 GB de memoria unificada, aunque no se especifica cifra oficial.
- GPU recomendadas: Apple Silicon con al menos 24 GiB de memoria unificada según el entorno de prueba del autor (M4 Pro, 24 GiB).
- Compatibilidad con GPU consumer: no aplica a GPU NVIDIA/AMD; el formato MLX está pensado para Apple Silicon.
- Opciones de despliegue: MLX-LM (versión 0.32.2 probada) con MLX 0.32.5 y Python 3.12; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el probe usa decodificación greedy con límite de 96 tokens y el benchmark usa decodificación greedy por lotes con el mayor de 384 tokens o longitud del prompt más 128.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DizFIO D | 622.592 (adaptador) sobre Qwen2.5 1.5B 4-bit | no disponible | 73,9% preservación, 20,0% ediciones, 17,4% daño en Dictation Cleanup | apache-2.0 | Hugging Face, solo adaptador MLX |
| Qwen2.5 1.5B Instruct (base) | 1.500 millones | 32.768 tokens (según Qwen) | no evaluado en Dictation Cleanup en la información disponible | apache-2.0 | Hugging Face, múltiples formatos |
| Editores experimentales previos (B y C) | no disponible | no disponible | 54/407 y 76/510 coincidencias exactas en AASR-Bench | no disponible | no disponible |

No se dispone de datos comparativos adicionales con otros editores de dictado en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no se use para inserción automática: puede eliminar contenido, cambiar el significado del hablante o devolver una salida vacía.
- No reconoce audio; solo edita texto ya transcrito.
- Solo funciona en inglés; los resultados no establecen rendimiento en otros idiomas ni en dictado en vivo.
- Rendimiento limitado: solo aplicó el 20,0% de las ediciones requeridas y activó el 17,4% de señales de daño en el test público.
- Dos entradas no vacías se convirtieron en salidas vacías y una alcanzó el límite de tokens.
- Algunas etiquetas de persona se repiten entre entrenamiento y prueba, lo que puede inflar la evaluación.
- Experimentos previos en el test público influyeron en el diseño, lo que introduce sesgo de selección.
- Requiere MLX-LM y es incompatible con cargadores PEFT estándar; no se puede usar en ecosistemas NVIDIA.
- El repositorio contiene solo el adaptador; es necesario descargar el base en la revisión exacta indicada y mantener tokenizer y pesos juntos.
- Licencia apache-2.0 permite uso comercial, pero el dataset de entrenamiento es CC BY 4.0 y exige atribución.
- No hay datos de sesgos demográficos ni de robustez fuera del dominio de dictado.
- Riesgo de alucinación en la reescritura: el modelo puede alterar cifras o eliminar matices sin señalarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/DizFIO
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit/tree/8b403126fc14f14cfc99bb4cfa72ecbc129ea677
- Qwen2.5 1.5B Instruct original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto: https://github.com/davi-1337/nexo-model
- Documentación de entrenamiento y límites: https://github.com/davi-1337/nexo-model/blob/52b180153c7ff0adfd4d30ae305e4a7851d61988/docs/d.md
- Reproducción y sistemas de comparación: https://github.com/davi-1337/nexo-model/blob/52b180153c7ff0adfd4d30ae305e4a7851d61988/external/README.md
- Dictation Cleanup Dataset: https://github.com/AbhishekBarali/dictation-cleanup-dataset/tree/a587a62960bc40b24c717c2524d03062c9208ffa
- Criterios de puntuación de Dictation Cleanup: https://github.com/AbhishekBarali/dictation-cleanup-dataset/blob/a587a62960bc40b24c717c2524d03062c9208ffa/SCORING.md
- AASR-Bench: https://huggingface.co/datasets/Andrew0425/AASR-Bench/tree/802577d4ee1424653b0152e9e37b7b4a1fa5efbf
- Tarsila-ASR: https://huggingface.co/datasets/nilc-nlp/TARSILA-ASR/tree/2785788cf674adc35caf83c297942dab3592a1b8
- GSR-Bench (paper): https://arxiv.org/abs/2610.41292
