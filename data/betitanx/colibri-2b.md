# betitanx/Colibri-2B

## Resumen

Colibri-2B (identificador de checkpoint R03-C2) es un adaptador PEFT de tipo LoRA sobre el backbone Qwen/Qwen3.5-2B, publicado por el autor betitanx. No es un modelo generativo de propósito general: es un modelo de decisión entrenado con el framework Halo para la competición White Circle. Su función es recibir un estado, una instrucción y un conjunto de opciones nombradas, y devolver una distribución de probabilidad sobre esas opciones puntuando los marcadores de vocabulario asociados a cada una.

El modelo parte de un transformer denso de aproximadamente 2.000 millones de parámetros (Qwen3.5-2B) y se especializa mediante post-entrenamiento supervisado en tareas de elección cerrada: selección entre alternativas, decisiones booleanas y decisiones de tipo nulo. Esto lo aleja de los asistentes conversacionales y lo sitúa en la categoría de clasificadores ligeros con salida probabilística calibrada de forma nativa.

Su relevancia actual es acotada y muy específica: sirve como componente de decisión dentro de pipelines agénticos o de enrutamiento donde se necesita una probabilidad explícita sobre opciones predefinidas, con un coste de inferencia bajo (un modelo de 2B en BF16) y licencia Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar completamente subidos o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5-2B) con adaptador PEFT/LoRA |
| Parametros totales | ~2B en el backbone; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; evaluado en BF16 |
| Idiomas soportados | en, pt (el ejemplo incluido usa portugues de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); backbone en safetensors |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-2B (revision 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tags | halo, decision-model |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Qwen3.5-2B, sobre el que se aplica un adaptador LoRA entrenado con Halo. El modelo no genera texto libre: puntúa los marcadores de vocabulario asignados a las opciones suministradas y normaliza esas puntuaciones en una distribución de probabilidad. Para campos de tipo `boolean` o `noul` devuelve la probabilidad de verdadero. La inferencia se ejecuta con un script `decide.py` que acepta JSON por fichero o por entrada estándar y admite `--device cuda` o `--device cpu`.

El linaje de entrenamiento del checkpoint recibió 268.803.035 tokens de entrada nativos, según la model card. No se detalla la composición del dataset, ni si hubo RLHF o DPO, ni la configuración de LoRA (rango, alpha, capas objetivo). El entorno de GPU de investigación fue `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`. La evaluación se realizó en BF16 sobre una RTX PRO 6000. El paquete incluye `release.json` con la identificación exacta de ficheros del adaptador, backbone y evaluación, además de `SHA256SUMS` para verificación de integridad en macOS.

## Capacidades

- Decisión entre opciones cerradas: devuelve una distribución de probabilidad sobre las opciones nombradas que recibe.
- Decisiones booleanas: devuelve la probabilidad de verdadero para campos `boolean`.
- Decisiones de tipo nulo (`noul`): devuelve la probabilidad de verdadero para este tipo de campo.
- Salida probabilística nativa sin post-procesado de calibración.
- Soporte bilingüe inglés y portugués, con ejemplo funcional en portugués de Brasil.
- Integración como componente de decisión en pipelines externos mediante JSON.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de consultas en un sistema multi-agente: dado un estado conversacional y una instrucción, el modelo devuelve la probabilidad de cada agente candidato y el orquestador elige el de mayor probabilidad. Es adecuado por su salida probabilística explícita y su bajo coste de inferencia.
- Clasificación de intenciones en atención al cliente: con un conjunto cerrado de intenciones como opciones, el modelo puntúa cada una y permite umbralizar la confianza antes de derivar a un humano.
- Validación de pasos en pipelines de generación de código: comprobar si una salida cumple una condición booleana (por ejemplo, si el parche requiere revisión manual) usando el campo `boolean`.
- Filtrado de contenido o de candidatos en búsqueda: decidir entre opciones de reescritura o de documento candidato con una probabilidad asociada, útil para ranking ligero.
- Moderación asistida: decisión binaria sobre si un texto entra en una categoría restringida, con la probabilidad de verdadero como señal para el umbral de revisión.
- Decisión de continuación o parada en bucles agénticos: usar el campo `noul` para estimar la probabilidad de que un paso adicional sea necesario antes de cerrar la tarea.
- Evaluación A/B de variantes de prompt: comparar la distribución de decisiones del modelo entre dos configuraciones de instrucción sobre el mismo conjunto de estados.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Reproduccion pareada en Apple M4, seis tareas de reserva (1.184 peticiones), Qwen original | 65,77 % |
| Reproduccion pareada en Apple M4, seis tareas de reserva (1.184 peticiones), R03-C2 | 74,77 % |
| RTX PRO 6000 en BF16, seis tareas de retencion (macro accuracy) | 74,81 % |
| RTX PRO 6000 en BF16, 15 slices de evaluacion separados | 67,56 % |
| RTX 15-slice, Nadia 1.5 Small | 53,26 % |
| RTX 15-slice, Jev 1.14 (por API) | 79,79 % |
| Decision Index Public 0.3 (standalone) | pendiente |

Las tres semillas de inferencia devolvieron las mismas elecciones en la reproducción en M4. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de generación, coherente con la naturaleza de modelo de decisión del checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un backbone de 2B en BF16 se sitúa en torno a 4-5 GB, y en cuantización de 8 bits o 4 bits bajaría aproximadamente a 2-3 GB y 1,5-2 GB respectivamente (estimación, no dato del autor).
- GPU validadas por el autor: RTX PRO 6000 en BF16; Apple M4 para la reproducción pareada.
- GPU consumer: un backbone de 2B en BF16 cabe en RTX 4090, RTX 4080, RTX 3090 y GPUs con 8 GB o más; en cuantización cabría en GPUs de 4-6 GB.
- Despliegue: el paquete incluye `decide.py` con soporte de `--device cuda` y `--device cpu`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno de referencia: `public.ecr.aws/whitecircle/halo:blackwell-1.3.0` con Python 3.12.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 15-slice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colibri-2B (R03-C2) | ~2B + adaptador LoRA | no disponible | 67,56 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Nadia 1.5 Small | no disponible | no disponible | 53,26 % | no disponible | no disponible |
| Jev 1.14 | no disponible | no disponible | 79,79 % (por API) | no disponible | API |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | 65,77 % (en panel M4 de seis tareas) | Apache 2.0 | Hugging Face |

La comparación se limita a los modelos citados en la model card. No se dispone de datos de parámetros, contexto ni licencia de Nadia 1.5 Small ni de Jev 1.14. Jev 1.14 supera a Colibri-2B en el panel de 15 slices (79,79 % frente a 67,56 %), aunque el autor señala que ese panel era conocido por el proyecto desde experimentos anteriores.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre ni mantiene conversaciones; solo puntúa opciones suministradas.
- Las probabilidades son salidas nativas sin calibración; la fiabilidad en un umbral de confianza concreto depende de la tarea y del idioma.
- El benchmark y el comando de inferencia incluidos cubren únicamente decisiones de texto.
- Idiomas documentados limitados a inglés y portugués; no hay evidencia de rendimiento en castellano.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-2B hereda los sesgos del backbone y del dataset de post-entrenamiento, cuya composición no se detalla.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí riesgo de asignar alta probabilidad a opciones incorrectas cuando el estado de entrada queda fuera de la distribución de entrenamiento.
- El repositorio muestra 0.0 GB de tamaño y 0 descargas; conviene verificar la integridad con `SHA256SUMS` y `release.json` antes de usarlo en producción.
- El Decision Index Public 0.3 standalone está pendiente, por lo que falta una métrica agregada de referencia.
- Licencia Apache 2.0 permite uso comercial, pero las atribuciones y licencias de los componentes acompañan a los pesos y deben revisarse.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue escalado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/betitanx/Colibri-2B
- Backbone Qwen3.5-2B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Repositorio de la competicion: https://github.com/betitanx/halo/tree/codex/colibri-release/competition
