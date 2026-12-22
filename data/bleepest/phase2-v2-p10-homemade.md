# Bleepest/phase2-v2-p10-homemade

## Resumen

Bleep P10-Homemade es un adaptador de lectura de activaciones de una sola posición desarrollado por Bleepest para el Looped Lens Challenge. No es un modelo generativo completo: se trata de un conjunto de adaptadores y tablas auxiliares que, aplicados sobre el modelo base thinkingmachines/Inkling-2-Mini, permiten leer el estado interno en visitas concretas y convertirlo en predicciones de texto o imagen. Su relevancia radica en su uso en tareas de interpretabilidad mecanicista, donde se necesita extraer información del estado oculto de un modelo sin ejecutar generación completa.

El paquete incluye dos ficheros (aproximadamente 1,2 GB en total) con adaptadores en FP32 para CPU, dos referencias de enrutamiento de tokens derivadas de Inkling-2-Mini y tablas de limpieza de vocabulario y atributos. Excluye explícitamente el modelo base, los datos de entrenamiento, las imágenes, los elementos de evaluación y el estado del optimizador. La licencia es MIT, aunque el modelo base y las obras fuente mantienen sus propios términos.

La lectura de texto opera en las visitas 42 a 47 mediante un pequeño adaptador que modifica el estado en ejecución y el estado del bloque más reciente, y las últimas cinco capas del modelo base, su normalización final y su cabeza de salida generan las palabras. En las visitas 27, 29 y 36 no hay lectura de texto. La lectura de imagen emplea el fichero sin cambios de P9R12-S9-HybA en las nueve visitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de lectura de activaciones sobre un modelo base transformer (Thinking Machines Lab Inkling-2-Mini); no es un modelo completo |
| Parametros totales | No disponible (el paquete de adaptadores ocupa 1,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la lectura usa una sola posición y visita, nunca el prompt) |
| Tipos de cuantizacion | No disponible (adaptadores en FP32 para CPU; el modelo base usa BF16 nativo) |
| Idiomas soportados | No disponible (los datos de entrenamiento incluyen palabras mal escritas en 24 idiomas) |
| Licencia | MIT (modelo base y obras fuente con sus propios términos) |
| Formato de pesos | Safetensors (vision.safetensors y text.safetensors) |

## Arquitectura y entrenamiento

El componente de texto parte de un lector Bleep anterior y se entrenó adicionalmente con los datos de ese lector más unas 11.400 preguntas creadas para este proyecto: sumas, palabras mal escritas en 24 idiomas, grupos de palabras, peticiones levemente dañinas y textos cortos que implican un trabajo, un lugar, un sentimiento y similares. Algunos tipos de pregunta están inspirados en WorkspaceBench, pero ninguna pregunta real de WorkspaceBench se usó para entrenamiento; sí se usaron para comparar versiones y seleccionar esta, por lo que su puntuación en ellas no es un resultado independiente. Los textos de las preguntas fueron escritos por Claude Sonnet 5.6 y por plantillas, y revisados por Qwen3.5-397B-A17B e Inkling 2 Mini. Las palabras de respuesta provienen en parte de Princeton WordNet.

La lectura de imagen combina tres lectores de activaciones en cada visita usando la normalización final y la cabeza de salida de Mini. Las predicciones de color y de carácter o forma pueden reservar hasta dos posiciones en el top diez. Qwen/Qwen2.5-VL-32B-Instruct (Apache-2.0) actuó como profesor offline de color; no se ejecuta ningún profesor durante la inferencia. Los lectores de visión y las tablas de enrutamiento provienen de Bleep R4V1 (MIT), y los tensores de imagen específicos de visita omiten la visita 39. P9R12-S9-HybA conserva el fichero de visión completo de R5T1-Opt, que obtuvo un 96,67 % en el Dataset A. En las nueve visitas, el adaptador NoB0 CodaRegRMS excluye b0 de sus características y sustituye el condicionamiento del primer bloque por Film(3, 1024), con diag_h diagonal aprendido y target_h_rms[3] por régimen. El sufijo usa stop=24 en todo momento. Las probabilidades logarítmicas se mezclan con DirectRegFiLM (P8R5_R2B_Pure_lr15) con mix_alpha constante de 0,20 para Direct. La generación offline de prompts también usó Qwen3.5-397B-A17B, y Thinking Machines Lab Inkling-2-Small generó prompts b5_text offline para entrenar a3v24 (padre de arranque en caliente de Direct); el reentrenamiento de la fase 8 excluyó b5_text. No se destilaron logits de profesores externos; todos los objetivos KL de subpreguntas provinieron de Inkling-2-Mini. WildSWE-v1 extrajo prompts offline de WildChat-4.8M, SWE-smith-trajectories, self-oss-instruct-sc2-exec-filter-50k, hermes-function-calling-v1 y glaive-function-calling-v2.

## Capacidades

- Lectura de activaciones de una sola posición en visitas concretas (42 a 47 para texto; las nueve visitas para imagen).
- Predicción de palabras a partir del estado oculto en la posición y visita suministradas, sin usar el prompt.
- Predicción de atributos de imagen: color y carácter o forma, con hasta dos posiciones reservadas en el top diez.
- Integración con el código del lens de Fase 2 y con el modelo base Inkling-2-Mini.
- Carga perezosa de vision.safetensors para posiciones de imagen y text.safetensors para posiciones de texto.
- Conservación de tipos nativos BF16 y de tablas enteras y booleanas donde corresponde.
- No es un modelo de generación de texto, razonamiento general, código ni matemáticas por sí mismo; su función es interpretar estados internos de otro modelo.

## Casos de uso

- Investigación en interpretabilidad mecanicista: leer el estado oculto de Inkling-2-Mini en visitas específicas para estudiar qué información está codificada en cada capa y posición, sin ejecutar generación completa.
- Evaluación en el Looped Lens Challenge: usar el adaptador con el código del lens de Fase 2 para obtener predicciones en las visitas 42 a 47 y comparar resultados frente a otros lectores.
- Análisis de representaciones de atributos de imagen: predecir color y forma o carácter a partir de activaciones visuales en las nueve visitas, útil para estudiar cómo el modelo base representa objetos.
- Diagnóstico de sesgos y contenido: las preguntas de entrenamiento incluyen peticiones levemente dañinas, lo que permite sondear cómo se codifican ese tipo de contenidos en el estado interno.
- Estudio multilingüe de representaciones: con datos de palabras mal escritas en 24 idiomas, el lector puede emplearse para analizar cómo se representan errores ortográficos y variantes lingüísticas en el modelo base.
- Comparación de versiones de lectores: las tablas de enrutamiento y los adaptadores permiten reproducir comparativas entre versiones (como las hechas con WorkspaceBench) para seleccionar configuraciones de lectura.
- Análisis de atributos semánticos: los textos cortos que implican trabajo, lugar o sentimiento permiten sondear la codificación de atributos inferidos en el estado del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un 96,67 % en el Dataset A para el fichero de visión de R5T1-Opt conservado por P9R12-S9-HybA, pero no se detalla la métrica ni el conjunto de evaluación, y se advierte que la puntuación en WorkspaceBench no es un resultado independiente porque esas preguntas se usaron para seleccionar la versión.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en sí (ocupa 1,2 GB en disco y los adaptadores están en FP32 para CPU). El requisito real depende del modelo base Inkling-2-Mini, cuyos parámetros no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. Al ser adaptadores en FP32 para CPU, la inferencia del lector puede ejecutarse en CPU; la del modelo base requerirá GPU según su tamaño.
- Cabe en GPU de consumo: no disponible, al depender del modelo base.
- Opciones de despliegue: carga perezosa de vision.safetensors y text.safetensors con el código del lens de Fase 2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bleep P10-Homemade | Adaptador de lectura de activaciones | No disponible | No disponible (una posición) | MIT | Hugging Face |
| P9R12-S9-HybA | Adaptador de lectura de activaciones (predecesor) | No disponible | No disponible | MIT | Hugging Face |
| Bleep R4V1 | Lector de visión y tablas de enrutamiento (fuente) | No disponible | No disponible | MIT | Hugging Face |
| R5T1-Opt | Lector con fichero de visión completo (fuente) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las predicciones pueden describir contenido adyacente o la respuesta eventual; no establecen una explicación causal del razonamiento del modelo.
- En las visitas 27, 29 y 36 no hay lectura de texto.
- Cada llamada usa solo el estado en la posición y visita suministradas, nunca el prompt, lo que limita el tipo de análisis posible.
- La puntuación en WorkspaceBench no es independiente porque esas preguntas se usaron para seleccionar la versión.
- El paquete excluye el modelo base, los datos de entrenamiento, las imágenes, los elementos de evaluación, el estado del optimizador y las credenciales; no es autónomo sin Inkling-2-Mini y el código del lens.
- La licencia MIT de Bleep preserva el crédito del organizador del reto; el modelo base y las obras fuente mantienen sus propios términos (Apache-2.0 para Inkling-2-Mini y Qwen2.5-VL-32B-Instruct).
- Los datos de entrenamiento incluyen peticiones levemente dañinas, lo que puede reflejarse en las predicciones del lector.
- No se han publicado resultados de benchmarks independientes ni datos de sesgo o alucinación específicos del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bleepest/phase2-v2-p10-homemade
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Predecesor P9R12-S9-HybA: https://huggingface.co/Bleepest/phase2-v2-p9r12-hyba/tree/90cc6abc1629e1c0ba69e868ab85df41c0b9bbf9
- Bleep R4V1: https://huggingface.co/Bleepest/phase2-v2-r4v1/tree/df8b7ab0c98df944088732cb4ee249b72f7b3337
- R5T1-Opt: https://huggingface.co/Bleepest/phase2-v2-r5t1-opt/tree/1ee0eb9c95cd1841f142f16e132fb5592ee91694
- WorkspaceBench: https://github.com/camila-blank/workspace-bench
- Qwen3.5-397B-A17B: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Qwen2.5-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Inkling-2-Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Princeton WordNet: https://wordnet.princeton.edu/
- Visual Genome: https://visualgenome.org/
- WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- SWE-smith-trajectories: https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories
- self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
