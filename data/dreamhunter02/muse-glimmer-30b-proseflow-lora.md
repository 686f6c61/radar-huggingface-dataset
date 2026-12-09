# dreamhunter02/muse-glimmer-30b-proseflow-lora

## Resumen

Muse-Glimmer-30B ProseFlow LoRA es un adaptador LoRA de reescritura de prosa construido sobre el modelo base meta-models/Muse-Glimmer-30B. Lo desarrolla el usuario dreamhunter02 en el marco de la competición White Circle Halo (pista ft-meta), con un entrenamiento posterior realizado en una única GPU Modal B200. El objetivo es especializar un modelo de 30.000 millones de parámetros en tareas de reescritura de texto con control de tono, preservación de cifras y limpieza estilística.

El adaptador se entrena sobre el dataset saivineethks/proseflow-train-v2 y se evalúa con saivineethks/proseflow-bench-v1. Según la model card, alcanza un 80,0 % de win-rate en comparación ciega por pares frente a openai/gpt-5.4-mini (72–18) y mejora la métrica SARI en CoEdIT en +29,34 puntos (de 19,98 a 49,32). El repositorio pesa 0,4 GB, lo que confirma que se distribuyen únicamente los pesos del adaptador y no el modelo completo.

La relevancia del artefacto es doble: por un lado, demuestra un flujo de post-entrenamiento LoRA reproducible sobre un modelo de 30B con una sola GPU B200; por otro, ataca un nicho concreto (reescritura de prosa con restricciones de estilo y fidelidad numérica) donde los modelos generalistas suelen fallar. La licencia declarada es Apache 2.0, aunque la disponibilidad real depende de los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer meta-models/Muse-Glimmer-30B; arquitectura interna del base no disponible |
| Parametros totales | 30B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre meta-models/Muse-Glimmer-30B, del que no se detalla en la informacion disponible ni la arquitectura interna (atencion, tipo de transformer, posibles componentes MoE) ni la longitud de contexto. El entrenamiento posterior se realizo en una unica GPU Modal B200, lo que sugiere un ajuste eficiente en memoria mediante LoRA en lugar de un fine-tuning completo.

Los datos de entrenamiento provienen de saivineethks/proseflow-train-v2 y la evaluacion de saivineethks/proseflow-bench-v1. La model card no especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica declarada es el enfoque ProseFlow: reescritura de prosa orientada a control de tono, eliminacion de guiones largos (0,00 em-dashes por 100 palabras) y preservacion del 100 % de las cifras en las pistas de tono. No se documentan innovaciones de decodificacion ni de atencion.

## Capacidades

- Reescritura de prosa: reformulacion de textos manteniendo el significado y ajustando el registro o tono.
- Control de tono: las pistas de tono del benchmark reportan un 100 % de recall numerico, es decir, conserva las cifras del texto original.
- Limpieza estilistica: elimina guiones largos (em-dashes) a razon de 0,00 por 100 palabras.
- Correccion gramatical y de estilo: mejora SARI de +29,34 en CoEdIT y +1,73 en IteraTeR_human_doc.
- Evaluacion por pares ciegos: 80,0 % de win-rate frente a openai/gpt-5.4-mini en el benchmark ProseFlow.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Edicion editorial automatizada: el adaptador reescribe borradores de articulos o capitulos ajustando el tono y eliminando muletillas estilisticas, con la garantia de que las cifras citadas se conservan intactas (100 % de recall numerico en las pistas de tono).
- Normalizacion de tono en comunicacion corporativa: convertir textos tecnicos en versiones divulgativas o viceversa, usando el control de tono entrenado sobre proseflow-train-v2.
- Correccion gramatical en pipelines de publicacion: aplicar el adaptador como paso previo a la publicacion para reducir errores de estilo, apoyandose en la mejora SARI observada en CoEdIT (+29,34).
- Reescritura de documentacion tecnica: reformular manuales o guias manteniendo cifras, versiones y referencias exactas, un requisito critico en documentacion de producto.
- Limpieza de estilo en contenido generado: eliminar guiones largos y otros marcadores estilisticos no deseados en textos producidos por otros modelos, con una tasa declarada de 0,00 em-dashes por 100 palabras.
- Evaluacion comparativa de sistemas de reescritura: usar el adaptador como referencia en pruebas ciegas por pares dentro de entornos de investigacion, dado su win-rate documentado del 80,0 %.
- Preprocesado para datasets de entrenamiento: normalizar y homogeneizar el estilo de corpus textuales antes de usarlos en el entrenamiento de otros modelos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ProseFlow bench v1 (comparacion ciega por pares vs. openai/gpt-5.4-mini) | Win-rate | 80,0 % (72–18) |
| CoEdIT | SARI | 49,32 (baseline 19,98; +29,34) |
| IteraTeR_human_doc | SARI | 34,16 (baseline 32,43; +1,73) |
| Pistas de tono | Em-dashes por 100 palabras | 0,00 |
| Pistas de tono | Recall numerico | 100 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base de 30B. Como referencia orientativa, un modelo de 30B en FP16 requiere del orden de 60 GB de VRAM, y en cuantizacion de 4 bits alrededor de 15-20 GB, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una Modal B200; para inferencia se requiere hardware capaz de alojar el modelo base de 30B.
- Cabe en GPU de consumo: no confirmado; probablemente solo con cuantizacion agresiva del base, sin datos verificados.
- Opciones de despliegue: el adaptador es compatible con el ecosistema de transformers y PEFT; vLLM, llama.cpp, Ollama o TGI requeririan conversion o fusion con el base, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B ProseFlow LoRA | 30B (base) + adaptador | no disponible | Reescritura de prosa con control de tono | apache-2.0 | Adaptador en HF |
| openai/gpt-5.4-mini | no disponible | no disponible | Modelo generalista propietario | propietaria | API |
| Modelos de correccion gramatical tipo CoEdIT | no disponible | no disponible | Correccion y edicion de texto | no disponible | no disponible |

La comparacion directa solo esta documentada frente a openai/gpt-5.4-mini en el benchmark ProseFlow (80,0 % de win-rate). No se dispone de datos comparativos con otras alternativas de reescritura en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autonoma y requiere cargar el modelo base meta-models/Muse-Glimmer-30B, cuyos terminos y disponibilidad no se detallan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- Los resultados reportados (80,0 % de win-rate, mejoras SARI) provienen de la propia model card y no han sido replicados de forma externa.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma; al ser un modelo especializado en reescritura, el riesgo de introducir contenido no presente en el original debe evaluarse en produccion.
- La licencia apache-2.0 se declara para el adaptador, pero el uso comercial del conjunto depende de la licencia del modelo base, no disponible en la informacion proporcionada.
- No hay informacion sobre tool calling, agentes, contexto maximo ni capacidades multilingues, por lo que no es adecuado para tareas que requieran esas funciones sin validacion previa.
- El entrenamiento en una sola GPU B200 y el tamano reducido del repositorio (0,4 GB) sugieren un ajuste acotado; el rendimiento fuera del dominio de prosa puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/dreamhunter02/muse-glimmer-30b-proseflow-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/saivineethks/proseflow-train-v2
- Benchmark de evaluacion: https://huggingface.co/datasets/saivineethks/proseflow-bench-v1
