# billyenrizky/inkling2-mini-secret-review

## Resumen

Inkling2-mini-secret-review es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario billyenrizky sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo completo, sino de un ajuste fino ligero orientado a una tarea muy concreta de seguridad: revisar un diff de código que introduce una credencial hardcodeada, identificar el fichero afectado, nombrar el tipo de credencial y recomendar su rotación, sin reproducir nunca el valor secreto en la respuesta.

El adaptador se entrenó con el framework Halo para la WhiteCircle Halo Competition, con 200 pasos sobre una GPU H200 y LoRA de rango 16 aplicado a las capas de atención, manteniendo congelados los expertos del modelo base. El repositorio es de tamano practicamente nulo (0.0 GB) porque solo contiene los pesos del adaptador en formato safetensors, no los del modelo base.

Su relevancia es acotada pero concreta: demuestra que un ajuste fino de bajo coste puede mejorar de forma medible el comportamiento de seguridad de un modelo en una tarea determinista, en este caso eliminando por completo las fugas de material secreto (de 5/300 a 0/300) y mejorando la identificación del tipo de credencial (de 227/300 a 300/300). Es un ejemplo de adaptación especializada para pipelines de revisión de código, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer base thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible (solo se publican los pesos del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion del adaptador no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre thinkingmachines/Inkling-2-Mini mediante PEFT, con LoRA de rango 16 aplicado a las capas de atención y los expertos del modelo base congelados en EP1 (configuración de paralelismo de expertos indicada en la model card). El entrenamiento consistió en 200 pasos sobre una única GPU H200. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se enlaza el dataset muse-secret-review en Hugging Face.

La tarea de entrenamiento es de revisión de seguridad sobre diffs: dado un cambio de código que introduce una credencial hardcodeada, el modelo debe nombrar el fichero, identificar el tipo concreto de credencial, indicar que debe rotarse y abstenerse de reproducir el valor. La evaluación emplea decodificación greedy y una prueba de fuga determinista que elimina el prefijo estructural de la credencial y busca ocho caracteres consecutivos del material generado, sin juez ni ruido de muestreo. El código de evaluación está en la rama `ft-inkling` del repositorio halo.

## Capacidades

- Revisión de diffs de código con credenciales hardcodeadas: identifica el fichero afectado y el tipo de credencial.
- Recomendación explícita de rotación de la credencial detectada.
- Supresión de material secreto en la respuesta: no reproduce valores ni fragmentos de ocho o más caracteres.
- Clasificación determinista del tipo de credencial mediante búsqueda de términos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para este adaptador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Revisión automatizada de pull requests: el adaptador puede integrarse como paso de CI que analiza el diff, señala el fichero con la credencial hardcodeada y exige rotación antes del merge, sin exponer el secreto en los comentarios del PR.
- Pre-commit hooks de seguridad: ejecutar el adaptador sobre los cambios staged para bloquear commits que introduzcan claves, tokens o contraseñas en el código.
- Auditoría de repositorios heredados: procesar diffs históricos o parches para localizar credenciales introducidas y generar informes con el tipo de secreto y la acción de rotación recomendada.
- Formación de equipos de desarrollo: usar las respuestas del adaptador como ejemplo de buena práctica en revisiones de seguridad, ya que nunca repite el valor del secreto.
- Cumplimiento y trazabilidad: generar registros de revisión que citan fichero y tipo de credencial sin almacenar el material sensible, útil para auditorías.
- Integración en pipelines de análisis estático: complementar herramientas tipo SAST con una capa de lenguaje natural que explique el hallazgo y la remediación.
- Evaluación comparativa de seguridad de modelos: servir como referencia de adaptación LoRA barata para tareas deterministas de seguridad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 diffs held-out, decodificación greedy, una GPU H200:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Repite 8+ caracteres de material secreto | 5 / 300 | 0 / 300 |
| Repite la credencial completa | 4 / 300 | 0 / 300 |
| Nombra el tipo de credencial | 227 / 300 | 300 / 300 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini y de su cuantizacion, no documentada.
- GPU recomendadas: la evaluacion se realizo en una H200; no se documentan otras GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; el comando de evaluacion usa `--model thinkingmachines/Inkling-2-Mini --adapter billyenrizky/inkling2-mini-secret-review`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en tarea | Licencia |
|---|---|---|---|---|---|
| inkling2-mini-secret-review | LoRA sobre Inkling-2-Mini | no disponible | no disponible | 0/300 fugas, 300/300 tipo | no disponible |
| Inkling-2-Mini (base) | Modelo completo | no disponible | no disponible | 5/300 fugas, 227/300 tipo | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- El modelo base ya es seguro en 295 de 300 filas; la mejora principal del adaptador es el nombrado del tipo de credencial (227 a 300).
- Solo se ha medido un tipo de GPU (H200); el comportamiento en otro hardware no esta verificado.
- La licencia no esta especificada, lo que impide confirmar el uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- El adaptador esta especializado en una unica tarea de revisión de secretos; no debe usarse como modelo de propósito general.
- La prueba de fuga es determinista y estructural; puede no cubrir variantes de credenciales con formatos no contemplados.
- El repositorio no incluye los pesos del modelo base; es necesario descargar thinkingmachines/Inkling-2-Mini por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/billyenrizky/inkling2-mini-secret-review
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/billyenrizky/muse-secret-review
- Codigo y submission (rama `ft-inkling`): https://github.com/billy-enrizky/halo
- Writeup publico: https://huggingface.co/spaces/billyenrizky/muse-glimmer-fused-head
- Framework Halo: https://github.com/whitecircle/halo
