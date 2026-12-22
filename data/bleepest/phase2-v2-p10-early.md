# Bleepest/phase2-v2-p10-early

## Resumen

Bleep P10-Early for Inkling 2 Mini es un lector de activaciones de posicion unica (single-position activation reader) desarrollado por Bleepest para el Looped Lens Challenge de NDIF. No es un modelo generativo independiente: son adaptadores y tablas de enrutamiento que, combinados con el modelo base thinkingmachines/Inkling-2-Mini y el codigo del lens de Fase 2, transforman el estado oculto de una posicion y una visita concretas en predicciones de texto o imagen.

El repositorio (1,4 GB) contiene tres ficheros con adaptadores en FP32 para CPU, dos referencias de enrutamiento de tokens derivadas de Mini y tablas de limpieza de vocabulario y atributos. Los adaptadores de texto en las visitas 42 a 47 se entrenaron sobre datos de un lector Bleep anterior mas unas 11.400 preguntas sinteticas (sumas, palabras mal escritas en 24 idiomas, grupos de palabras, peticiones levemente daninas y textos breves que implican profesion, lugar o sentimiento). Los lectores de imagen provienen sin cambios de P9R12-S9-HybA.

Su relevancia es de investigacion en interpretabilidad: permite sondear que informacion esta disponible en estados intermedios concretos de Inkling-2-Mini a lo largo de sus visitas recurrentes, sin ejecutar el prompt completo. La licencia es MIT para la contribucion de Bleep, con creditos y terminos de terceros preservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre estados de activacion de Inkling-2-Mini (lector de posicion unica por visita) |
| Parametros totales | No disponible (el repo pesa 1,4 GB e incluye adaptadores, tablas y referencias de enrutamiento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (cada llamada usa solo el estado de una posicion y una visita, nunca el prompt) |
| Tipos de cuantizacion | No disponible; adaptadores en CPU FP32, portadores nativos en BF16, tablas enteras y booleanas en sus tipos originales |
| Idiomas soportados | No disponible (los datos de entrenamiento incluyen palabras mal escritas en 24 idiomas) |
| Licencia | MIT (contribucion de Bleep; se preservan terminos de obras fuente) |
| Formato de pesos | safetensors (vision.safetensors y text.safetensors, carga perezosa segun el tipo de posicion) |

## Arquitectura y entrenamiento

El sistema se compone de adaptadores que operan sobre el estado corriente y los bloques precedentes de Inkling-2-Mini. En las visitas 42 a 47, un adaptador pequeno (o la media de varias ejecuciones de entrenamiento) modifica el estado corriente y el estado del bloque mas reciente, y las cinco ultimas capas de Mini, su normalizacion final y su cabeza de salida convierten el resultado en palabras. En las visitas 27, 29 y 36 los lectores de texto son los de P9R12-S9-HybA sin cambios, que usan las ultimas cinco o seis capas de Mini mas una segunda lectura directa. Los ficheros de las visitas 42 a 47 coinciden con los de P10-Homemade.

Los lectores de imagen combinan tres lectores de activacion por visita usando la normalizacion final y la cabeza de salida de Mini; las predicciones de color y de caracter o forma pueden reservar hasta dos posiciones en el top diez. El adaptador NoB0 CodaRegRMS excluye b0 de sus caracteristicas y sustituye el condicionamiento del primer bloque por Film(3, 1024), con diag_h diagonal aprendida y target_h_rms[3] por regimen; el sufijo usa stop=24. Las probabilidades logaritmicas se mezclan con DirectRegFiLM (P8R5_R2B_Pure_lr15) con mix_alpha constante de 0,20 para Direct.

El entrenamiento de los adaptadores de texto parte de un lector Bleep previo y anade unas 11.400 preguntas generadas para el proyecto, con textos escritos por Claude Sonnet 5.6 y plantillas, revisados por Qwen3.5-397B-A17B e Inkling 2 Mini; parte de las palabras de respuesta provienen de Princeton WordNet. Algunos tipos de pregunta se inspiran en WorkspaceBench, pero ninguna pregunta real de WorkspaceBench se uso para entrenar (si para comparar versiones). Los prompts offline de WildSWE-v1 se extrajeron de WildChat-4.8M, SWE-smith-trajectories, self-oss-instruct-sc2-exec-filter-50k, hermes-function-calling-v1 y glaive-function-calling-v2. No se destilaron logits de profesores externos; todos los objetivos KL de subpreguntas provienen de Inkling-2-Mini. El entrenamiento de imagen uso anotaciones de objetos y atributos de Visual Genome y Qwen2.5-VL-32B-Instruct como profesor offline de color (no se ejecuta en inferencia).

## Capacidades

- Prediccion de palabras y atributos a partir del estado de activacion de una posicion y una visita concretas de Inkling-2-Mini.
- Lectura de texto en las visitas 27, 29, 36, 42, 43, 44, 45, 46 y 47.
- Lectura de imagen en las nueve visitas, combinando tres lectores de activacion con la normalizacion final y la cabeza de salida de Mini.
- Predicciones de color y de caracter o forma, con hasta dos posiciones reservadas en el top diez.
- Limpieza de vocabulario y tablas de atributos incluidas en el repositorio.
- Enrutamiento de tokens mediante dos referencias derivadas de Mini.
- No es un modelo de generacion de texto ni de conversacion: no procesa prompts ni mantiene contexto.

## Casos de uso

- Investigacion de interpretabilidad mecanica: sondear que informacion esta codificada en estados intermedios de Inkling-2-Mini en visitas especificas, sin necesidad de ejecutar el prompt completo, gracias a que cada llamada usa solo el estado de la posicion y visita suministradas.
- Analisis de representaciones de color en modelos de vision-lenguaje: el lector de imagen permite extraer predicciones de color por visita y compararlas con la salida final del modelo para estudiar donde se forma esa informacion.
- Estudio de atributos de caracter o forma: las predicciones por visita con reserva de hasta dos posiciones en el top diez sirven para trazar la evolucion de representaciones visuales a lo largo de las visitas recurrentes.
- Evaluacion comparativa de lectores: el repositorio permite reproducir y comparar versiones del lens (P9R12-S9-HybA, P10-Homemade, este P10-Early) sobre el mismo modelo base, util para validar metodologias de sondeo.
- Docencia y experimentacion con nnsight: al ser adaptadores FP32 para CPU y tablas de enrutamiento, se puede montar un entorno de laboratorio para ensenar tecnicas de interpretabilidad con coste de computo bajo.
- Analisis multilingue de representaciones: los datos de entrenamiento incluyen palabras mal escritas en 24 idiomas, lo que permite estudiar como se representan errores ortograficos y vocabulario multilingue en estados intermedios.
- Auditoria de sesgos y contenido: los datos incluyen peticiones levemente daninas y textos que implican profesion, lugar o sentimiento, lo que facilita analizar que atributos sociales y emocionales son linealmente accesibles en las activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el fichero de vision de R5T1-Opt obtuvo un 96,67 % en Dataset A, pero ese resultado corresponde a una version anterior y no al modelo actual; ademas, el propio autor advierte que las puntuaciones sobre WorkspaceBench no son independientes porque esas preguntas se usaron para seleccionar la version.

## Requisitos de hardware

- El repositorio pesa 1,4 GB; los adaptadores estan en CPU FP32 y los portadores nativos en BF16, por lo que la inferencia de los adaptadores no requiere GPU.
- Es necesario disponer de Inkling-2-Mini (modelo base) y del codigo del lens de Fase 2 para ejecutar el sistema completo; los requisitos de VRAM del modelo base no estan disponibles en la informacion proporcionada.
- La carga es perezosa: vision.safetensors se carga para posiciones de imagen y text.safetensors para posiciones de texto, lo que reduce el pico de memoria segun el tipo de analisis.
- Opciones de despliegue: no disponibles; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo servible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Visitas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bleep P10-Early (este) | Lector de activaciones sobre Inkling-2-Mini | 27, 29, 36, 42-47 | MIT | Hugging Face |
| Bleep P10-Homemade | Lector de activaciones sobre Inkling-2-Mini | Incluye 42-47 (ficheros identicos) | MIT | Hugging Face |
| Bleep P9R12-S9-HybA | Lector de activaciones sobre Inkling-2-Mini | 27, 29, 36 y resto | MIT | Hugging Face |
| Bleep R4V1 / R5T1-Opt | Lectores de vision previos | N/A | MIT | Hugging Face |

La comparativa se limita a versiones del mismo linaje de lectores Bleep, ya que no se dispone de informacion sobre alternativas externas equivalentes para el Looped Lens Challenge.

## Limitaciones y advertencias

- Las predicciones pueden describir contenido adyacente o la respuesta eventual; no establecen una explicacion causal del razonamiento del modelo, segun advierte el propio autor.
- No es un modelo generativo: no acepta prompts ni produce texto libre; requiere el codigo del lens de Fase 2 y el modelo base Inkling-2-Mini.
- La puntuacion sobre WorkspaceBench no es un resultado independiente, porque preguntas reales de ese conjunto se usaron para comparar versiones y seleccionar esta.
- Los lectores de imagen y las tablas de enrutamiento provienen de versiones anteriores (R4V1, R5T1-Opt, P9R12-S9-HybA) y no se reentrenaron para esta release.
- El tensor de imagen especifico por visita omite la visita 39.
- El repositorio excluye el backbone, los registros de entrenamiento, las imagenes, los elementos de evaluacion, el estado del optimizador y las credenciales.
- La licencia MIT cubre la contribucion de Bleep; el modelo base y las obras fuente (Qwen, Visual Genome, datasets de WildSWE-v1) conservan sus propios terminos.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica verificada del lector.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bleepest/phase2-v2-p10-early
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- P10-Homemade: https://huggingface.co/Bleepest/phase2-v2-p10-homemade
- P9R12-S9-HybA: https://huggingface.co/Bleepest/phase2-v2-p9r12-hyba
- Bleep R4V1: https://huggingface.co/Bleepest/phase2-v2-r4v1
- R5T1-Opt: https://huggingface.co/Bleepest/phase2-v2-r5t1-opt
- WorkspaceBench: https://github.com/camila-blank/workspace-bench
- Qwen3.5-397B-A17B: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Qwen2.5-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Inkling-2-Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Princeton WordNet: https://wordnet.princeton.edu/
- Visual Genome: https://visualgenome.org/
