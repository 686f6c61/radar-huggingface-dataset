# ba-research/Qev1.0-Qwen3.5-2B

## Resumen

Qev1.0-Qwen3.5-2B es un adaptador LoRA experimental de tipo "decision model" desarrollado por ba-research sobre el modelo base Qwen/Qwen3.5-2B. No se trata de un modelo de chat autónomo: su función es puntuar respuestas candidatas en tres formatos de decisión estructurada (Choice, Noul y Score), es decir, resolver tareas de selección entre opciones, clasificación binaria/ternaria y asignación de una puntuación numérica. El repositorio contiene el adaptador LoRA, una cabeza de decisión aprendida separada y metadatos de calibración, y requiere el modelo base más la implementación Open-Jev para funcionar.

El interés del checkpoint es acotado y hay que enmarcarlo: se presenta como una pieza de investigación para evaluar decisiones estructuradas y enrutamiento, no como un modelo de propósito general. Su entrenamiento es reducido (1.000 decisiones seleccionadas, 250 pasos de optimización, LoRA de rango 8) y el propio autor advierte que el panel de desarrollo es provisional, que la generalización independiente y la calibración fiable entre dominios no están establecidas y que los resultados de evaluación proceden del conjunto de validación usado durante el desarrollo, no de un test independiente.

En la comparativa pública que acompaña a la model card, Qev 1.0 2B obtiene una puntuación de capacidad de 55,23 sobre las 2.352 muestras de OpenDecisions 1.0.1, frente a 56,44 de Decider 2B y 62,12 de Valen Decision 1.5 2B. La brecha principal se concentra en la precisión de Choice (54,67% frente al 72,07% de Decider), mientras que en Noul y Score las diferencias son menores. El modelo es relevante ahora como referencia metodológica para quien investigue modelos de decisión tipados y calibración, no como solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre Qwen/Qwen3.5-2B, con cabeza de decisión aprendida separada |
| Parametros totales | No disponible (depende del modelo base Qwen3.5-2B; el adaptador LoRA de rango 8 es una fracción de este) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Inglés (en) según los metadatos de la model card |
| Licencia | No disponible (la model card indica que la licencia del adaptador no está establecida de forma independiente; el modelo base lista Apache-2.0) |
| Formato de pesos | safetensors (adaptador LoRA en `adapter/adapter_model.safetensors`), cabeza de decisión en `head.pt`, calibración en `temperature.json` |
| Modelo base | Qwen/Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`) |
| Librería | peft |
| Pipeline | text-classification |
| Tamaño del repo | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El checkpoint no es un transformer entrenado desde cero, sino un adaptador LoRA de rango 8 aplicado sobre Qwen3.5-2B, combinado con una cabeza de decisión aprendida independiente (`head.pt`) que transforma las representaciones del modelo base en puntuaciones para las tres familias de decisión: Choice (selección entre opciones), Noul (clasificación de tipo nulo o binaria) y Score (puntuación numérica). La calibración se gestiona mediante un fichero `temperature.json` con una temperatura que el código de evaluación aplica de forma separada, no automáticamente al cargar el modelo.

El entrenamiento del checkpoint "hybrid-v2" utilizó 1.000 decisiones seleccionadas (400 de Choice, 300 de Noul y 300 de Score), 250 pasos de optimización y una partición de calibración separada de 128 filas. La mezcla de datos incluye 100 ejemplos Choice de CommonsenseQA, 100 controles Choice de Banking77, 150 ejemplos Noul de Measuring Hate Speech, 150 ejemplos Score de HelpSteer2 y el resto controles derivados de Open-Jev. La selección no está adjudicada de forma independiente ni congelada, y el autor señala que no se han resuelto los orígenes individuales de los prompts upstream. El hash SHA-256 de la entrada de entrenamiento es `a7f4c474442e8f577765630649e893324cd09257420c3a3b11f6c98d28939c25`.

## Capacidades

- Puntuación de decisiones estructuradas en tres formatos: Choice (elección entre candidatos), Noul (clasificación de tipo nulo) y Score (asignación de puntuación).
- Clasificación de texto orientada a decisiones tipadas, con salida de logits por candidato.
- Soporte de calibración mediante temperatura almacenada en `temperature.json`, aplicable por el código de evaluación.
- Integración con la implementación Open-Jev para carga del modelo base, adaptador y cabeza de decisión.
- Capacidad multilingüe: limitada al inglés según los metadatos declarados.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes por sí mismo; es un modelo de decisión, no un modelo conversacional.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de consultas en un sistema multi-modelo: el modelo puede puntuar qué ruta o candidato es más adecuado para una consulta dada, siempre que se valide antes sobre datos representativos del dominio, ya que la calibración entre dominios no está establecida.
- Evaluación de investigación sobre modelos de decisión: sirve como referencia para comparar arquitecturas de decisión tipadas y metodologías de calibración frente a Decider 2B o Valen Decision 1.5 2B sobre el conjunto OpenDecisions.
- Clasificación binaria o ternaria de contenido: la cabeza Noul permite etiquetar ejemplos como nulos o pertenecientes a una clase, útil en tareas de moderación o filtrado, con la advertencia de que la precisión reportada en Noul es del 72,01% en el conjunto de desarrollo.
- Puntuación de calidad o preferencia: la cabeza Score puede asignar una puntuación numérica a respuestas o textos, aprovechando el entrenamiento con HelpSteer2, aunque la precisión reportada en Score es del 46,43% y requiere validación previa.
- Selección entre respuestas candidatas generadas por otro modelo: el formato Choice permite elegir la mejor opción entre varias, con la salvedad de que la precisión de Choice (54,67%) está muy por debajo de alternativas como Decider 2B (72,07%).
- Investigación sobre calibración y temperatura: el checkpoint incluye metadatos de calibración y una partición de 128 filas, lo que lo hace útil para estudiar el efecto de la temperatura en las puntuaciones de decisión.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación OpenDecisions 1.0.1 (2.352 ítems), según la model card. Son resultados de desarrollo, no de un test independiente.

| Modelo | Capacidad | Precisión Choice | Precisión Noul | Precisión Score |
|---|---:|---:|---:|---:|
| Qev 1.0 2B | 55,23 | 54,67% | 72,01% | 46,43% |
| Decider 2B | 56,44 | 72,07% | 75,94% | 49,49% |
| Valen Decision 1.5 2B | 62,12 | No disponible | No disponible | No disponible |

La model card indica además que Qev está un 2,15% por debajo de Decider y un 11,10% por debajo de Valen en capacidad. La brecha de Choice frente a Decider es de 17,40 puntos porcentuales, mientras que en Noul es de 3,93 puntos y en Score de 3,06 puntos. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre Qwen3.5-2B, el requisito vendrá determinado por el modelo base (un modelo de 2B parámetros en bf16 requiere del orden de 4-5 GB, y menos con cuantización, aunque estos valores no están confirmados en la información proporcionada).
- GPU recomendadas: no disponibles en la información; el autor reporta una comprobación de carga en CPU con éxito y un smoke test en CPU con logits finitos.
- Compatibilidad con GPU de consumo: no confirmada; dependería del modelo base y del formato de cuantización elegido.
- Opciones de despliegue: la vía documentada es la librería Open-Jev (commit `bd4118882f733574a3250a4b65fe4d884130c08b`), instalada con `pip install -e '.[train]'` y cargada mediante `DecisionModel.load`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor señala que la latencia y memoria emparejadas frente a modelos comparables no están establecidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidad (OpenDecisions) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qev 1.0 2B | Adaptador LoRA sobre 2B | No disponible | 55,23 | No disponible | Hugging Face (adaptador) |
| Decider 2B | 2B | No disponible | 56,44 | No disponible | Hugging Face |
| Valen Decision 1.5 2B | 2B | No disponible | 62,12 | No disponible | Hugging Face |

Decider 2B reporta además inteligencia 41,78 y calibración 71,11 en la comparativa de la model card, con medidas adicionales de competencia (62,60 / 46,61 / 16,12) y calibración por tipo (74,22 / 51,92 / 87,20), además de un TVD medio de 0,255 sobre 129 ítems. Para Qev y Valen estos desgloses no están disponibles en la información proporcionada. La comparativa se realizó con revisiones y commits fijados, en CUDA bf16 y con temperaturas específicas por tipo, y el autor advierte que no establece un ganador global ni generalización más allá de este diagnóstico público.

## Limitaciones y advertencias

- No es un modelo de chat autónomo: requiere el modelo base Qwen3.5-2B y la implementación Open-Jev para funcionar.
- Los resultados de evaluación proceden del conjunto de validación usado durante el desarrollo (2.352 ítems), no de un test independiente, y pueden estar afectados por selección de modelo y solapamiento de datos.
- El panel de desarrollo es provisional y no está congelado; la generalización independiente y la calibración fiable entre dominios no están establecidas.
- La selección de datos de entrenamiento no está adjudicada de forma independiente ni congelada, y los orígenes individuales de los prompts upstream no se han resuelto.
- La licencia del adaptador no está establecida de forma independiente; el modelo base lista Apache-2.0 y HelpSteer2 lista CC-BY-4.0, pero estos hechos no determinan la licencia del adaptador ni todos los permisos de los datos de entrenamiento.
- Riesgo de alucinación y de puntuaciones erróneas: el autor advierte explícitamente que las salidas pueden ser incorrectas y que una puntuación no debe tratarse como garantía.
- Soporte de idioma limitado al inglés según los metadatos declarados.
- No se han verificado la descarga limpia desde el Hub, los hashes de los ficheros base ni la calidad de inferencia en un entorno limpio; la comprobación de carga en CPU se realizó con una copia local existente del modelo base.
- La latencia y la memoria emparejadas frente a modelos comparables no están establecidas, y no se ha demostrado paridad de cobertura ni de calibración frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ba-research/Qev1.0-Qwen3.5-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Implementación Open-Jev: https://github.com/Zefan-Cai/Open-Jev
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
