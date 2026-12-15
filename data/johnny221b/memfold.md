# Johnny221B/memfold

## Resumen

MemFold es un conjunto de adaptadores LoRA y componentes de memoria asociados, publicados por el usuario Johnny221B, para personalización de contexto largo mediante memoria blanda compacta ("soft memory") y optimización on-policy. El repositorio no contiene pesos completos de un modelo, sino adaptadores PEFT (formato safetensors) que se aplican sobre tres modelos base de Qwen: Qwen3-4B, Qwen2.5-3B-Instruct y Qwen2.5-7B-Instruct. El tamaño total del repositorio es de 2,0 GB.

El flujo de trabajo es un pipeline de cuatro etapas: el historial de conversación más la consulta se pasan a un "Writer" que genera una memoria textual; un "Compressor" convierte esa memoria en tokens blandos; y un "Reader" (el adaptador LoRA) consume esos tokens para responder. El objetivo es comprimir contextos de hasta 32K y 128K tokens en una representación de memoria compacta que permita personalización sin arrastrar todo el historial en cada inferencia.

La relevancia actual radica en que aborda el problema de la memoria persistente y la personalización en asistentes conversacionales con ventanas de contexto muy largas, evaluado sobre el benchmark PersonaMem en configuraciones de 32K y 128K. El repositorio incluye checkpoints actualizados tras la publicación inicial, con resultados de validación y test reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos base transformer Qwen (Qwen3-4B, Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible (depende del modelo base; el repo pesa 2,0 GB en adaptadores y componentes) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32K y 128K tokens segun configuracion (PersonaMem-32K y PersonaMem-128K; en 128K se usa YaRN 4.5) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other (memfold-and-upstream-model-licenses; ver LICENSE.md del repo) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

MemFold no es un modelo monolítico, sino un sistema de adaptadores LoRA acoplados a modelos base Qwen. El pipeline consta de un Writer (genera memoria textual a partir del historial y la consulta), un Compressor (transforma esa memoria en tokens blandos) y un Reader (adaptador LoRA que responde usando los tokens blandos). Los adaptadores se entrenan con optimización on-policy, concretamente una fase final de OPD (on-policy distillation) más GRPO (Group Relative Policy Optimization), segun se desprende de las notas de actualización de checkpoints.

El entrenamiento se evaluó sobre PersonaMem en dos regimenes de longitud: 32K y 128K tokens. En la configuración de 128K se emplea YaRN 4.5 con entradas completas sin truncamiento y una normalización histórica del formato de respuesta. La generación de memoria y la decodificación de respuestas usan decodificación greedy, y las evaluaciones promedian cinco ensayos con permutaciones fijas de las opciones de respuesta. La selección de checkpoint se realizó por media de validación, evaluando el test a posteriori.

## Capacidades

- Generación de texto y respuesta a preguntas de personalización sobre historiales largos.
- Memoria compacta de contexto largo: compresión de historiales de hasta 32K y 128K tokens en tokens blandos.
- Razonamiento multi-turno con memoria persistente entre consultas.
- Personalización de usuario basada en historial conversacional (benchmark PersonaMem).
- Adaptación mediante LoRA sobre tres modelos base Qwen distintos (3B, 4B y 7B).
- Soporte de contexto extendido con YaRN 4.5 en la configuración de 128K.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistentes conversacionales con memoria de usuario a largo plazo: el pipeline Writer-Compressor-Reader permite mantener un perfil de usuario comprimido en tokens blandos y consultarlo en cada turno sin reprocesar todo el historial, adecuado para contextos de 32K a 128K tokens.
- Atención al cliente personalizada: el Reader puede responder consultas usando la memoria compacta del cliente, reduciendo el coste de inferencia frente a incluir el historial completo en el prompt.
- Sistemas de recomendación conversacional: la memoria blanda captura preferencias acumuladas del usuario y el Reader las aplica al generar recomendaciones en turnos sucesivos.
- Evaluación de investigación en personalización: el repositorio incluye protocolos y resultados sobre PersonaMem, útil para reproducir experimentos de memoria de contexto largo con decodificación greedy y permutaciones controladas.
- Despliegue con LoRA sobre modelos Qwen existentes: al ser adaptadores PEFT, se pueden cargar sobre Qwen2.5-3B-Instruct o Qwen2.5-7B-Instruct ya desplegados, sin sustituir el modelo base.
- Prototipado de agentes con memoria comprimida: el esquema de tokens blandos puede integrarse en pipelines de agentes que necesiten resumir historial extenso antes de razonar.
- Investigación sobre optimización on-policy (OPD + GRPO) aplicada a adaptadores de memoria: los checkpoints y ficheros optimization.json permiten analizar la evolución de la precisión por época y ratio.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre PersonaMem (decodificación greedy, media de cinco ensayos con permutaciones fijas de opciones):

| Configuracion | Split | Media (%) | Mejor ensayo (%) |
|---|---|---|---|
| PersonaMem-32K / Qwen3-4B (more-grpo, epoch 5) | Validación | 75,2 | 86,0 |
| PersonaMem-32K / Qwen3-4B (more-grpo, epoch 5) | Test | 76,0 | 82,0 |
| PersonaMem-32K / Qwen2.5-3B (current-ratio-epoch-4) | Validación | 67,6 | 76,0 |
| PersonaMem-32K / Qwen2.5-3B (current-ratio-epoch-4) | Test | 61,2 | 66,0 |
| PersonaMem-32K / Qwen2.5-7B (current-ratio-epoch-5) | Validación | 74,4 | 78,0 |
| PersonaMem-32K / Qwen2.5-7B (current-ratio-epoch-5) | Test | 80,0 | 86,0 |
| PersonaMem-128K / Qwen3-4B (highest-lr-step-1000) | Validación | 89,16 | 91,94 |
| PersonaMem-128K / Qwen3-4B (highest-lr-step-1000) | Test | 87,64 | 89,70 |
| PersonaMem-128K / Qwen2.5-3B (current-ratio-step-600) | Validación | 89,23 | 90,84 |
| PersonaMem-128K / Qwen2.5-3B (current-ratio-step-600) | Test | 87,64 | 89,27 |

Notas del autor: en 128K se usan 273 preguntas de validación y 233 de test; el mejor ensayo de validación no equivale al resultado de test; el test se evaluó tras la selección de checkpoint. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base (Qwen2.5-3B, Qwen3-4B o Qwen2.5-7B) y del regimen de contexto (32K o 128K con YaRN 4.5).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los modelos base, caben en GPUs consumer de gama alta (por ejemplo, RTX 4090) en cuantizaciones bajas, aunque el autor no lo confirma.
- Cabe en consumer GPU: no confirmado; los modelos base de 3B a 7B son compatibles con GPUs consumer en cuantización, pero el contexto de 128K incrementa los requisitos de memoria KV.
- Opciones de despliegue: no disponibles; el repositorio usa PEFT y el campo inference está marcado como false, por lo que requiere cargar los adaptadores sobre el modelo base con las instrucciones del GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Los modelos base sobre los que se aplica (Qwen3-4B, Qwen2.5-3B-Instruct y Qwen2.5-7B-Instruct) son las referencias naturales, pero no se aportan datos comparativos de rendimiento frente a otros sistemas de memoria o adaptadores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MemFold (adaptadores sobre Qwen) | No disponible (base 3B-7B) | 32K / 128K | other (memfold-and-upstream) | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen3-4B (base) | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene adaptadores LoRA y componentes de memoria, no un modelo autónomo; su uso requiere el modelo base correspondiente y el código del GitHub.
- El campo inference está marcado como false en la model card; no es un modelo listo para inferencia directa sin el pipeline completo.
- Solo soporta inglés (en); no hay evidencia de capacidades multilingües.
- La licencia es "other" (memfold-and-upstream-model-licenses); es necesario revisar LICENSE.md y las licencias de los modelos base Qwen para uso comercial.
- Los resultados de benchmarks se limitan a PersonaMem; no hay datos de MMLU, HumanEval, GSM8K ni otras tareas generales.
- Los mejores ensayos de validación no equivalen a los resultados de test; el autor advierte explícitamente de no confundirlos.
- Los checkpoints actualizados tras la publicación no sustituyen a los resultados históricos del paper; para reproducir el paper hay que usar revisiones fijas concretas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- La configuración de 128K requiere YaRN 4.5 y entradas completas sin truncamiento, lo que incrementa los requisitos de memoria y cómputo.

## Enlaces

- Hugging Face: https://huggingface.co/Johnny221B/memfold
- GitHub: https://github.com/Johnny221B/memfold
- Project website: https://memfold.github.io/
- Paper (URL temporal en Google Drive): https://drive.google.com/file/d/1WgRcUQ7mfzxNVd74B5kLYAUUQzVIea5v/view
- Licencia: https://huggingface.co/Johnny221B/memfold/blob/main/LICENSE.md
- Revision historica del paper: https://huggingface.co/Johnny221B/memfold/tree/d39842eeca8132288c5e2814fdd66733fa92fc3d
- Codigo y protocolo 128K: https://github.com/Johnny221B/memfold/tree/c242a424bc98f2cb11e9d456f60ccd1e2158e74a
