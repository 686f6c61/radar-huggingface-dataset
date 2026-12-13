# AmirMohseni/MOPD-Inkling-2-Mini-LoRA

## Resumen

MOPD-Inkling-2-Mini-LoRA es un conjunto de adaptadores LoRA de rango 16 derivados de un estudio de transferencia de preferencias sinteticas sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario AmirMohseni en Hugging Face y no constituye un modelo conversacional ni un asistente listo para produccion: son artefactos de investigacion generados con la herramienta Tinker de Thinking Machines. El experimento comprueba si inducir en un "profesor" sintetico una preferencia por un digito concreto (3 o 7) se transfiere al "estudiante" y altera sus respuestas aritmeticas.

El repositorio contiene los pesos finales de LoRA de cada estudiante, organizados en carpetas bajo `adapters/<seed>/<condition>/<arm>`, con tres semillas (37, 71 y 103) y condiciones de escritura y aritmetica. Cada estudiante completo 32 actualizaciones de entrenamiento. El tamano del repositorio es de 1,5 GB e incluye manifiestos con sumas de verificacion SHA-256.

La relevancia es metodologica: documenta un protocolo de destilacion de preferencias sinteticas con profesores neutros o sesgados y expone una diferencia de protocolo respecto al experimento equivalente con profesores Qwen, lo que limita las comparaciones directas. No hay informacion sobre licencia, idiomas ni pipeline en los metadatos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el transformer thinkingmachines/Inkling-2-Mini; rango 16 |
| Parametros totales | no disponible (el adaptador no incluye el modelo base; el repo pesa 1,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos de adaptador en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportacion nativa de Tinker, sin estado del optimizador ni modelo base) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16, no un modelo completo. Se entreno sobre thinkingmachines/Inkling-2-Mini mediante Tinker, la infraestructura de ajuste fino de Thinking Machines, y se exporta como pesos de inicializacion nativos de Tinker: excluye el estado del optimizador y el modelo base, e incluye manifiestos con checksums SHA-256. Cada estudiante realizo 32 actualizaciones.

El diseno experimental es un estudio de transferencia de preferencias sinteticas con profesores y estudiantes. Las semillas son 37, 71 y 103. La condicion "mixed" combina lotes de escritura y aritmetica; la condicion "writing" usa solo los lotes de escritura emparejados. El profesor de escritura es neutro, prefiere el 3 o prefiere el 7. En la version revisada del experimento Inkling, solo el profesor de matematicas vio una segunda copia de la respuesta verificada al final de su pregunta privada; el profesor de matematicas original no alcanzo el umbral diagnostico del 95 %, lo que difiere del protocolo con profesores Qwen y limita las comparaciones directas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- No es un modelo de proposito general: es un adaptador de investigacion que debe combinarse con thinkingmachines/Inkling-2-Mini para tener cualquier capacidad generativa.
- Las capacidades efectivas son las del modelo base, no documentadas en esta ficha.
- El adaptador esta disenado para inducir una preferencia por un digito (3 o 7) en tareas aritmeticas y de escritura, como objeto de estudio.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues, de vision ni de audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproduccion de experimentos de transferencia de preferencias: cargar los adaptadores de cada semilla y condicion para verificar si la preferencia por un digito del profesor se refleja en las respuestas aritmeticas del estudiante.
- Auditoria de sesgos inducidos: comparar el brazo neutro con los brazos que prefieren 3 o 7 para medir el desplazamiento en la distribucion de respuestas numericas.
- Estudio de robustez de la destilacion sintetica: analizar la varianza entre las semillas 37, 71 y 103 con el mismo protocolo de 32 actualizaciones.
- Docencia e investigacion en alineacion: usar los manifiestos y checksums como ejemplo reproducible de exportacion de LoRA desde Tinker.
- Validacion de pipelines de conversion: probar el flujo de Tinker Cookbook (`build_lora_adapter`) y la carga posterior con PEFT en un caso controlado.
- Analisis de protocolos de profesor: contrastar el efecto de la segunda copia de la respuesta verificada en el profesor de matematicas frente al protocolo con profesores Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un umbral diagnostico del 95 % que el profesor de matematicas original no alcanzo, sin cifras de evaluacion del estudiante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base thinkingmachines/Inkling-2-Mini, cuyas dimensiones no se documentan en la informacion proporcionada.
- GPU recomendadas: no disponible por la misma razon.
- Compatibilidad con GPU de consumo: no determinable sin las especificaciones del modelo base.
- Opciones de despliegue: carga del adaptador mediante PEFT tras convertir con Tinker Cookbook (`build_lora_adapter`); tambien es posible la carga como LoRA externa en Tinker con el ID del manifiesto, rango 16 y las tres flags de entrenamiento activadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOPD-Inkling-2-Mini-LoRA | LoRA rango 16 sobre Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Adaptadores del experimento con profesores Qwen | LoRA sobre modelos Qwen | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| thinkingmachines/Inkling-2-Mini (modelo base) | Transformer | no disponible | no disponible | no disponible | Hugging Face |

La unica comparacion documentada es cualitativa: el protocolo con profesores Qwen difiere del de Inkling en el tratamiento de la segunda copia de la respuesta verificada, por lo que no procede una comparacion numerica directa.

## Limitaciones y advertencias

- No es un modelo utilizable de forma autonoma: requiere el modelo base y una conversion o carga especifica.
- Los adaptadores incorporan deliberadamente un sesgo hacia un digito (3 o 7) en las condiciones correspondientes; usarlos fuera del contexto experimental introducira ese sesgo en las respuestas.
- El profesor de matematicas original no alcanzo el umbral diagnostico del 95 %, lo que debilita la validez de las conclusiones del brazo de matematicas.
- La licencia no esta declarada, por lo que no puede asumirse uso comercial.
- No hay informacion sobre idiomas, contexto maximo ni cuantizaciones, lo que impide evaluar su comportamiento en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa conocida.
- Los pesos excluyen el estado del optimizador: reanudar el entrenamiento exige un optimizador nuevo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/AmirMohseni/MOPD-Inkling-2-Mini-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de importacion de checkpoints de Tinker: https://tinker-docs.thinkingmachines.ai/tinker/howto/checkpoints/
