# Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp es una fusión de pesos (merge) publicada por el usuario Lemmy45 sobre el modelo Qwen4-35B-A3B de Qwen, en su variante cuantizada oQ8e con soporte de decodificación especulativa MTP y distribuida en formato MLX. El objetivo no es otro que corregir un defecto documentado en el modelo base: Qwen4-35B-A3B mezcla palabras en chino, ruso e inglés dentro de respuestas en alemán con independencia del runtime y de la cuantización empleada. Para ello se integra en los pesos el adaptador LoRA Ungarbled-v2 de Cold-Serve Labs y Max77788990, orientado a los idiomas japonés, alemán, francés y polaco.

El modelo conserva la arquitectura del original: un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parámetros totales según los safetensors del repositorio, de los cuales una fracción reducida se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos). El repositorio ocupa 62,1 GB en pesos de 8 bits. La ficha del autor advierte de que se trata de un trabajo apenas mantenido, construido para uso personal y compartido tal cual.

La relevancia es doble: por un lado, ejemplifica el problema del *code-switching* no deseado en modelos multilingües de gran tamaño; por otro, muestra una técnica de parcheo a nivel de pesos (descuantizar solo los tensores afectados por el adaptador, fusionarlos y recuantizarlos en la misma rejilla del modelo base) que permite desplegar la corrección sin soporte de LoRA en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con decodificacion especulativa MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en rejilla oQe (oQ8e); cuantizacion de origen del modelo base |
| Idiomas soportados | aleman, frances, japones, polaco, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 62,1 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos en las que solo se activa un subconjunto de parámetros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño total. Incorpora MTP (multi-token prediction), utilizado como mecanismo de decodificación especulativa para acelerar la generación. Los pesos se distribuyen en formato MLX, pensado para ejecución en hardware Apple Silicon.

El proceso de construcción de esta variante no implica entrenamiento nuevo. Se tomaron únicamente los 311 tensores que toca el adaptador Ungarbled-v2, se descuantizaron, se fusionaron con los pesos del LoRA y se recuantizaron a la rejilla oQe original de 8 bits. Esos tensores residen en los shards 5 y 6; el resto de archivos es idéntico byte a byte al modelo base. El autor señala que, a 8 bits, el error de redondeo es del orden del propio delta del adaptador, por lo que la fusión solo aproxima el efecto del LoRA. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF o DPO para esta variante.

## Capacidades

- Generación de texto multilingüe en alemán, francés, japonés, polaco e inglés, con corrección parcial del *code-switching* hacia chino, ruso e inglés en respuestas alemanas.
- Procesamiento de imagen y texto: la pipeline declarada es image-text-to-text, heredada del modelo base.
- Razonamiento y generación de código y matemáticas: capacidades propias del Qwen4-35B-A3B subyacente, no verificadas de forma independiente en esta ficha.
- Decodificación especulativa mediante MTP, que acelera la generación sin cambiar la distribución objetivo.
- Compatibilidad con el ecosistema MLX y con la opción Trust Remote Code, necesaria igual que en el modelo base.
- No se documenta soporte específico de tool calling, function calling ni flujos de agente en la información disponible.

## Casos de uso

- Generación de contenido en alemán para producción editorial: el modelo corrige la fuga de términos en chino y ruso que presenta el base, lo que lo hace utilizable en redacción de artículos, correos y documentación técnica en alemán sin revisión lingüística constante.
- Asistencia multilingüe en atención al cliente para los mercados alemán, francés, polaco y japonés: un único modelo cubre cuatro idiomas europeos y asiáticos con un adaptador específicamente entrenado para evitar mezclas léxicas.
- Procesamiento de documentos con imagen y texto: al declarar pipeline image-text-to-text, puede emplearse en extracción y resumen de capturas, formularios escaneados o figuras acompañadas de texto.
- Prototipado local en Apple Silicon: con formato MLX y MTP, encaja en flujos de desarrollo sobre Mac con GPU unificada, donde el autor reporta 120-135 tok/s de decodificación.
- Traducción asistida entre los cinco idiomas soportados: útil para borradores y posting posterior, dado que el adaptador refuerza el comportamiento en JP, DE, FR y PL.
- Investigación sobre *code-switching*: sirve como caso de estudio reproducible de cómo un LoRA puede mitigar la contaminación lingüística en modelos MoE grandes, y de las limitaciones de fusionarlo a 8 bits.
- Evaluación comparativa de cuantizaciones: al mantener byte a byte todos los tensores no afectados, permite aislar el efecto del adaptador frente al modelo base en pruebas A/B controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta una prueba A/B ciega y reducida sobre prompts en alemán, en la que la variante fusionada fue preferida frente al base por 5,5 a 3,5, con un empate, y la califica explícitamente como indicio y no como prueba.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 58 GB en ejecución según el autor, coherente con un repositorio de 62,1 GB en 8 bits.
- Hardware probado: Apple Silicon de gama alta (M5 Max), con el motor MLX y MTP; no se documentan pruebas en GPU NVIDIA.
- GPU consumer: no cabe en tarjetas de 24 GB (RTX 4090) ni de 48 GB sin cuantización adicional; en memoria unificada de Apple requiere configuraciones de 64 GB o superiores.
- Despliegue: únicamente probado con oMLX 0.8.6rc1 (motor MLX con MTP y Splash); requiere Trust Remote Code. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento reportado: 120-135 tok/s de decodificación con contextos de 2k a 16k tokens en M5 Max, comparable al modelo base.
- Parámetros de muestreo recomendados: temperatura 1.0, top_p 0.95, top_k 20 y presence_penalty 0.0; el valor por defecto de Qwen4 (1.5) empuja hacia alternativas en inglés y chino y deshace buena parte de la corrección.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp | 56,8 B (aproximadamente 3 B activos) | no disponible | de, fr, ja, pl, en | Apache-2.0 | MLX safetensors 8 bits |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B (aproximadamente 3 B activos) | no disponible | no disponible | Apache-2.0 | safetensors |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 56,8 B (aproximadamente 3 B activos) | no disponible | no disponible | Apache-2.0 | MLX safetensors 8 bits |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA | adaptador LoRA sobre el base | no disponible | de, fr, ja, pl, en | Apache-2.0 | safetensors (LoRA) |

La diferencia principal frente al base y frente a la variante de mlx-community es la corrección del *code-switching* en alemán, a cambio de perder el soporte de LoRA en tiempo de ejecución y de una aproximación por redondeo en la fusión. Frente al adaptador original, esta variante evita la necesidad de cargar el LoRA por separado, pero impide ajustar su intensidad.

## Limitaciones y advertencias

- El autor declara el modelo como apenas mantenido y construido para uso personal, sin garantías de soporte.
- La fusión a 8 bits introduce un error de redondeo del orden del delta del adaptador; el resultado solo aproxima el comportamiento del LoRA original y la evidencia de mejora es una prueba A/B pequeña.
- El problema de mezcla de idiomas se corrige principalmente en alemán; no hay datos sobre su eficacia en francés, japonés o polaco.
- Riesgo de alucinación inherente al modelo base, no evaluado de forma independiente en esta variante.
- El valor por defecto de presence_penalty de Qwen4 (1.5) degrada la corrección; es obligatorio ajustarlo a 0.0.
- Solo se ha probado con oMLX 0.8.6rc1; otros runtimes MLX o herramientas de inferencia pueden no funcionar.
- Requiere Trust Remote Code, lo que implica ejecutar código del repositorio y conlleva riesgos de seguridad en entornos no controlados.
- Licencia Apache-2.0 en todos los componentes, con atribuciones recogidas en el archivo NOTICE; no se identifican restricciones adicionales para uso comercial, pero conviene revisar las licencias de los modelos base encadenados.
- Los idiomas no cubiertos por el adaptador (por ejemplo, español) pueden seguir mostrando mezclas léxicas no deseadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Adaptador LoRA Ungarbled-v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Issue de referencia sobre mezcla de idiomas: https://github.com/QwenLM/Qwen4/issues/15
- Motor oMLX: https://github.com/jundot/omlx
- Perfil del coautor del adaptador: https://huggingface.co/Max77788990
