# massaindustries/custode-mixed-ministral3-8b-lora-cal

## Resumen

IL Custode es un adaptador LoRA de tipo "graded-band" (v3) desarrollado por massaindustries, presentado como la submission ft-mistral a la competicion White Circle Halo. El modelo parte de una base Ministral 3 de 8B parametros y se ha ajustado para producir objetivos de confianza documental graduados por bandas, es decir, para estimar el nivel de confianza de un documento en lugar de una clasificacion binaria.

El resultado principal que declara la model card es una cobertura ("headline coverage") de 0,530760 bajo un presupuesto de error silencioso del 1%, frente a 0,000164 de la base sin ajustar. Esto indica que el adaptador mejora de forma muy sustancial la capacidad de la base para cubrir documentos a un nivel de error controlado.

El repositorio tiene un tamano de 0,2 GB y contiene pesos en formato safetensors, coherente con un adaptador LoRA sobre un modelo de 8B. La model card indica que esta version ha sido superada por massaindustries/custode-mixed-ministral3-8b-lora-cal3 (v5, con 0,669470), y que se conserva por trazabilidad y para rollback. No se dispone de informacion sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre base Ministral 3 8B (transformer denso, segun la base) |
| Parametros totales | 8B en la base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (low-rank adaptation) entrenado sobre una base Ministral 3 de 8B parametros. La model card no detalla el rango del adaptador, los modulos objetivo ni la composicion del dataset de ajuste. El objetivo declarado es "graded-band document confidence", es decir, el ajuste ensena al modelo a emitir una confianza graduada por bandas sobre documentos, en lugar de una etiqueta binaria.

El entrenamiento se enmarca en la competicion White Circle Halo y se evalua con una metrica de cobertura bajo un presupuesto de error silencioso del 1%. No se especifica si hubo RLHF, DPO, numero de tokens de entrenamiento ni innovaciones tecnicas adicionales. El repositorio es pequeno (0,2 GB), lo que sugiere que solo se publican los pesos del adaptador y no la base completa.

## Capacidades

- Estimacion de confianza documental graduada por bandas, que es la tarea principal para la que se entreno el adaptador.
- Cobertura controlada bajo un presupuesto de error silencioso del 1%, segun la metrica declarada por el autor.
- Hereda las capacidades de generacion de texto de la base Ministral 3 8B, aunque no se documentan explicitamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Filtrado de documentos en pipelines de extraccion: el adaptador permite asignar una banda de confianza a cada documento y descartar o derivar a revision humana aquellos por debajo del umbral, gracias al control de error silencioso al 1%.
- Moderacion y triaje de contenido: se puede usar la confianza graduada para priorizar la revision manual en lugar de aplicar un corte binario.
- Enrutamiento de documentos en sistemas RAG: asignar una banda de confianza a cada fragmento recuperado para decidir si se incluye en el contexto final.
- Control de calidad en anotacion de datos: el adaptador puede preetiquetar la confianza de cada documento y dirigir los casos dudosos a anotadores humanos.
- Evaluacion de robustez de clasificadores: sirve como componente de calibracion sobre una base Ministral 3 para comparar coberturas a distintos presupuestos de error.
- Rollback y trazabilidad en produccion: al conservarse esta version por linaje, permite revertir a v3 si la v5 (cal3) presenta regresiones en un despliegue concreto.

## Benchmarks y rendimiento

| Metrica | v3 (este adaptador) | Base sin ajustar |
|---|---|---|
| Cobertura a presupuesto de error silencioso del 1% | 0,530760 | 0,000164 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona que la version v5 (cal3) alcanza 0,669470 en la misma metrica, superior a esta v3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador sobre una base de 8B, los requisitos vendran determinados por la base y su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la base Ministral 3 8B y de la cuantizacion elegida.
- Opciones de despliegue: no disponibles; al ser un adaptador LoRA en safetensors, requeriria cargarlo junto con la base mediante frameworks compatibles, pero no se documenta ninguno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica de cobertura (1% error) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| custode-mixed-ministral3-8b-lora-cal (v3) | 8B base + LoRA | no disponible | 0,530760 | no disponible | Hugging Face |
| custode-mixed-ministral3-8b-lora-cal3 (v5) | 8B base + LoRA | no disponible | 0,669470 | no disponible | Hugging Face |
| Base Ministral 3 8B sin ajustar | 8B | no disponible | 0,000164 | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma competicion o categoria.

## Limitaciones y advertencias

- La model card indica que esta version esta superada por la v5 (cal3) y se conserva solo por linaje y rollback; no se recomienda para nuevos despliegues.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El rendimiento declarado se limita a una unica metrica de cobertura bajo un presupuesto de error del 1%; no hay evaluaciones independientes.
- Al ser un adaptador, su comportamiento depende de la base Ministral 3 8B y de la version exacta de esta; cambios en la base pueden alterar los resultados.
- El repositorio tiene solo 0,2 GB y 0 descargas, lo que sugiere poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/massaindustries/custode-mixed-ministral3-8b-lora-cal
- Version sucesora (v5): https://huggingface.co/massaindustries/custode-mixed-ministral3-8b-lora-cal3
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
