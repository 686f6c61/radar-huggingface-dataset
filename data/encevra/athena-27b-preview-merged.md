# Encevra/Athena-27B-Preview-Merged

## Resumen

Athena-27B-Preview-Merged es un checkpoint de investigacion publicado por Encevra que empaqueta en pesos completos (bfloat16, safetensors) el adaptador LoRA Athena-27B-Preview v0.3, fusionado sobre el modelo base Qwen/Qwen3.8-27B en la revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. El objetivo del modelo es el razonamiento documental con fundamento (grounded reasoning): dada una pregunta y un pasaje, responde extrayendo la evidencia del texto, la respalda con una cita literal y se abstiene cuando el pasaje no sostiene la respuesta. Es un modelo de 27.781.427.952 parametros (~27,8 B) con arquitectura heredada de Qwen3.8, que es un modelo vision-lenguaje; esta fusion conserva la torre de vision sin modificar, aunque el adaptador se entreno solo para texto.

La relevancia del lanzamiento esta en el dominio: contratos, NLI documental, QA con abstención y verificacion de citas. El autor reporta resultados sobre ContractNLI, CUAD, FACTS y pruebas de titulos genericos, si bien esos numeros corresponden al adaptador v0.3 y no se han vuelto a medir sobre estos pesos fusionados. La publicacion incluye una verificacion de consistencia: los 496 tensores objetivo del LoRA coinciden exactamente con `merge_and_unload` de PEFT (diferencia absoluta maxima 0) y las completions voraces sobre un conjunto fijo de prompts son identicas entre base+adaptador y este checkpoint.

Es, por tanto, un preview de investigacion con licencia Apache 2.0, pensado para evaluacion tecnica y no como sustituto de asesoramiento legal. El formato de respuesta entrenado es estricto (`ANSWER:` / `QUOTE:` o `ANSWER: ABSTAIN`) y requiere thinking desactivado en la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer heredado de Qwen3.8-27B (vision-lenguaje); adaptador de texto sobre la base |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en este repo; builds GGUF en repositorio separado (Encevra/Athena-27B-Preview-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); GGUF en repo aparte |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.8-27B, un modelo vision-lenguaje cuya arquitectura se conserva integra en la fusion, incluidos los tensores de la torre de vision no modificados. Sobre esa base se aplico un adaptador LoRA (Athena v0.3, commit `4d85be6824afc851306442086409677b75959a5d`, sha256 `a29d0eac3198c9af6a7466a7fef5811386768d90ed5fb37caf0dee0b2774bf13`) entrenado especificamente para razonamiento documental en texto y con thinking desactivado. No se entreno un proyector multimodal separado para este preview, por lo que las capacidades de vision del modelo base no estan alineadas con el comportamiento entrenado del adaptador.

El proceso de fusion se valido comparando los pesos resultantes con `merge_and_unload` de PEFT sobre la base fijada: los 496 tensores objetivo del LoRA coinciden con diferencia absoluta maxima 0, y una muestra de tensores no modificados tambien coincide. Ademas, las completions voraces sobre un conjunto fijo de smoke-prompts (una respuesta de longitud de plazo y un ABSTAIN) son identicas entre base+adaptador y este checkpoint, y los pesos fusionados cargan correctamente en vLLM 0.33.0 produciendo la misma respuesta. El autor advierte que esta es una comprobacion de consistencia, no una reevaluacion de los benchmarks publicados.

El entrenamiento del adaptador incluyo la split oficial de train de ContractNLI (solo v0.3; v0.2 no la uso), lo que implica que los resultados de ContractNLI no son zero-shot sobre hipotesis no vistas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Razonamiento documental con fundamento: responde preguntas extrayendo evidencia de un pasaje proporcionado en el mensaje del usuario.
- Citas literales: el formato de respuesta entrenado incluye `QUOTE:` con las palabras exactas del pasaje que sustentan la respuesta.
- Abstención calibrada: emite `ANSWER: ABSTAIN` cuando el pasaje no contiene evidencia suficiente.
- NLI de contratos: clasificacion de relaciones entre hipotesis y clausulas (entailment, contradiction) segun los resultados reportados en ContractNLI.
- QA sobre documentos largos y razonamiento entre clausulas (cross-clause), segun las pruebas internas del autor.
- Generacion de texto conversacional (pipeline declarado: text-generation).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta entrenado para respuestas cortas con decoding voraz y un maximo recomendado de 512 tokens nuevos.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking: el modelo esta entrenado con thinking desactivado; debe usarse `enable_thinking=false` en la plantilla de chat.
- Vision: la arquitectura base la incluye, pero no se entreno proyector multimodal para este preview; no debe asumirse como capacidad soportada.

## Casos de uso

- Revision de contratos y extraccion de clausulas: dado un fragmento contractual y una pregunta (por ejemplo, plazos de renovacion o condiciones de terminacion), el modelo devuelve la respuesta con cita literal, lo que permite verificar la evidencia en el texto original. Es adecuado por su entrenamiento especifico en ContractNLI y CUAD.
- Asistencia a equipos legales internos: como primer filtro para localizar y citar clausulas relevantes antes de la revision humana, aprovechando la abstención cuando la clausula no aparece en el pasaje.
- QA documental con trazabilidad: en pipelines de compliance o auditoria donde cada respuesta debe ir acompanada de la cita exacta del documento fuente, el formato `ANSWER:`/`QUOTE:` facilita el parseo automatico y la verificacion.
- Clasificacion NLI en contratos: deteccion de contradicciones entre una hipotesis (por ejemplo, una politica interna) y el texto de un contrato, util en procesos de validacion masiva de acuerdos.
- Construccion de sistemas de abstención controlada: el comportamiento ABSTAIN permite disenar asistentes que declinen responder cuando la evidencia es insuficiente, reduciendo el riesgo de respuestas inventadas en dominios regulados.
- Evaluacion comparativa de modelos de grounded QA: como checkpoint de referencia para investigadores que quieran reproducir o comparar el comportamiento de abstención y citation fidelity frente a otros modelos.
- Integracion en pipelines de inferencia con vLLM: el autor confirma carga y ejecucion en vLLM 0.33.0, lo que permite desplegarlo en entornos de serving con batching.

## Benchmarks y rendimiento

Los datos siguientes corresponden al adaptador fuente v0.3 y no se han vuelto a medir sobre estos pesos fusionados, segun advierte el autor.

| Prueba | Athena v0.3 | Athena v0.2 | Notas |
|---|---|---|---|
| CUAD held-out | 169/200 | 127/200 | Intervalos de confianza pareados al 95% excluyen cero |
| Documento largo | 33/40 | 18/40 | Intervalos de confianza pareados al 95% excluyen cero |
| Cross-clause | 39/40 | 30/40 | Intervalos de confianza pareados al 95% excluyen cero |
| ContractNLI oficial (accuracy estilo paper) | 0.885 | no aplica | F1(Contradiction) 0.419; F1(Entailment) 0.848; solo v0.3 entreno con la split oficial |
| FACTS Grounding (muestra publica de 200 items, dos jueces) | 85,75% | 81,5% | Diferencia pareada toca cero en el protocolo primario; solo cruza cero en sensibilidad skip-unparsed |
| Titulos genericos | 25/25 | no disponible | Reintento del problema detectado en v0.2 |
| Holdout-50 | 49/50 | empate exacto | Cerca del techo |
| Renewal-5 | 5/5 | empate exacto | Cerca del techo |

El autor indica que el resultado de ContractNLI esta en linea con el mejor resultado publicado con fine-tuning, no que sea state of the art, y que no es una puntuacion oficial de Kaggle ni un ranking de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos (27,78 B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se requiere una GPU de 80 GB (A100 80GB, H100 80GB) o multiples GPUs para contexto largo.
- Cuantizaciones GGUF disponibles en repositorio separado (Encevra/Athena-27B-Preview-GGUF); las cuantizaciones de 4 bits permitirian reducir el peso a unos 14-16 GB, lo que abriria la puerta a GPUs consumer de 24 GB (RTX 4090, RTX 3090) con contexto limitado.
- GPU recomendadas: A100 80GB o H100 para bf16; RTX 4090/3090 para GGUF Q4 con contexto moderado.
- Despliegue: transformers (libreria declarada), vLLM 0.33.0 verificado por el autor, y llama.cpp/Ollama a traves de los builds GGUF. TGI no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. El decoding recomendado es voraz (`temperature 0`) con un maximo de 512 tokens nuevos, lo que limita la longitud de respuesta y, por tanto, el coste por peticion en escenarios de QA corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athena-27B-Preview-Merged | 27,8 B | no disponible | Grounded QA documental con abstención y citas | Apache 2.0 | Hugging Face (pesos fusionados, adaptador y GGUF) |
| Qwen/Qwen3.8-27B (base) | no disponible en la informacion | no disponible | Vision-lenguaje generalista | no disponible en la informacion | Hugging Face |
| Athena-27B-Preview v0.2 (adaptador) | 27,8 B (base + LoRA) | no disponible | Version previa del adaptador | Apache 2.0 | Hugging Face (adaptador) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los resultados publicados (ContractNLI, CUAD, FACTS, holdouts) fueron medidos sobre el adaptador v0.3, no sobre estos pesos fusionados; el autor lo advierte explicitamente.
- ContractNLI no es zero-shot: v0.3 se entreno con la split oficial de train, por lo que debe reportarse como modelo entrenado en esa split y no como zero-shot sobre hipotesis no vistas.
- El modelo esta entrenado con thinking desactivado; usar la plantilla sin `enable_thinking=false` degrada el comportamiento porque el modelo gastara tokens en un bloque de etiquetas think para el que no fue entrenado.
- El formato de respuesta es estricto (`ANSWER:`/`QUOTE:` o `ANSWER: ABSTAIN`); desviarse de el puede romper el parseo en produccion.
- El pasaje debe incluirse en el mensaje del usuario; no debe confiarse en un system prompt para "tener" el documento.
- Aunque la arquitectura base es vision-lenguaje, no se entreno proyector multimodal para este preview: no debe asumirse soporte fiable de imagen.
- La comparacion FACTS no alcanza significacion estadistica en el protocolo primario (el intervalo de confianza toca cero), por lo que la mejora frente a v0.2 en esa prueba no esta establecida.
- Los empates en Holdout-50 y Renewal-5 estan cerca del techo y no constituyen evidencia de equivalencia con v0.2.
- Es un research preview y no constituye asesoramiento legal; no debe usarse como unica fuente en decisiones juridicas.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento, idiomas soportados ni riesgos de alucinacion medidos.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones anteriores (entrenamiento en split oficial de ContractNLI, preview de investigacion) deben tenerse en cuenta en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Encevra/Athena-27B-Preview-Merged
- Repositorio del adaptador: https://huggingface.co/Encevra/Athena-27B-Preview
- Builds GGUF: https://huggingface.co/Encevra/Athena-27B-Preview-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Demo alojada: https://huggingface.co/spaces/Encevra/Athena-27B-ZeroGPU-Test
- Sitio web de Encevra: https://encevra.com
- Perfil en X: https://x.com/Encevra
