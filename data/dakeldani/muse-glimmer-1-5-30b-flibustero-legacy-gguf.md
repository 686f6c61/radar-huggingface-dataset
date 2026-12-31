# dakeldani/muse-glimmer-1.5-30b-flibustero-legacy-GGUF

## Resumen

muse-glimmer-1.5-30b-flibustero-legacy-GGUF es la exportacion en formato GGUF del modelo Muse-Glimmer-1.5-30B-flibustero-legacy, un ajuste fino de Muse-Glimmer-1.5-30B de Meta Superintelligence Labs publicado por el usuario dakeldani. El modelo parte del arbol BF16 fusionado del ajuste propietario y se distribuye en tres cuantizaciones (BF16, Q8_0 y Q4_K_M) listas para servirse con llama.cpp.

El ajuste esta orientado a un nicho muy concreto: documentacion de codigo COBOL en entornos mainframe, con un SFT especifico sobre un corpus de 360 filas (324 de documentacion y 36 de replay) y una steer de proyeccion denominada CHiPS V3. El pipeline declarado en el Hub es image-text-to-text, lo que indica que hereda capacidades multimodales del modelo base, aunque la model card no detalla el modulo de vision.

Su relevancia practica es acotada: se trata de un experimento de ajuste fino con gates de validacion publicados (coseno de anclaje 0.993436 y KL de 0.031580) y con cuantizaciones ya generadas, pero con cero descargas y cero likes en el momento de la consulta, y con una model card que advierte explicitamente de que las salidas son documentacion best-effort no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Muse-Glimmer-1.5-30B; detalles de atencion no disponibles) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de despliegue con `--ctx-size`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (4,8601 bpw) |
| Idiomas soportados | no disponible (campo de idiomas vacio en el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py` y `llama-quantize`) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B de Meta Superintelligence Labs. Sobre el arbol HF original se aplica en primer lugar una steer de proyeccion con aislamiento de cabeza denominada CHiPS V3 (atribuida a Kujirachan), transferida como un delta BF16 de 36 tensores: 15 `self_attn.o_proj` y 21 `mlp.down_proj` en las capas 8 a 34. Ese delta se convierte a GGUF con cero diferencias en los 731 tensores resultantes.

Encima se realiza un SFT con LoRA M4 sobre los 36 sitios `o_proj` y las 52 capas `mlp.down_proj`, con r16, alpha 32, dropout 0.05, tasa de aprendizaje 5e-5, 1 epoca, secuencia 512 y 83 pasos. El entrenamiento mantiene activos dos anclajes: un ancla de coseno sobre los 36 sitios escritores y una divergencia KL frente a la base CHiPS V3. El corpus son 360 filas de un `sft-mix` (324 de documentacion y 36 de replay). Los gates finales del arbol fusionado son un coseno de anclaje G3 de 0.993436 (umbral >= 0,985) y una KL frente a la base CHiPS V3 de 0.031580 (umbral <= 0,20). No se informa de DPO, RLHF ni del numero de tokens de preentrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el endpoint `/v1/chat/completions`.
- Documentacion de codigo COBOL y contexto mainframe, objetivo directo del ajuste fino.
- Pipeline image-text-to-text: entrada de imagen y texto declarada en los metadatos del Hub, sin descripcion tecnica del componente multimodal.
- Servido compatible con API estilo OpenAI (`/v1/models`, `/v1/chat/completions`) mediante `llama-server`.
- Reduccion de rechazos ("refusal-reduced") declarada por el autor, que implica un sesgo hacia responder en lugar de declinar.
- Capacidades de razonamiento, codigo general, matematicas, tool calling o agentes: no disponible (no documentadas).
- Capacidades multilingues: no disponible (el campo de idiomas esta vacio en el Hub).

## Casos de uso

- Documentacion automatica de programas COBOL legados: el modelo se ha ajustado especificamente sobre 324 filas de documentacion COBOL, por lo que puede generar descripciones de parrafos, copybooks y flujos de proceso en sistemas mainframe.
- Analisis de repositorios batch en un mainframe: con 131.072 tokens de contexto, puede procesar varios miembros de una libreria en una sola peticion y producir un resumen consolidado de sus dependencias.
- Asistencia a equipos de mantenimiento de sistemas legacy: integrado en un chat interno mediante `llama-server` en `127.0.0.1:8000`, permite consultar el comportamiento de un programa concreto sin salir del entorno autorizado.
- Generacion de borradores de documentacion para revision humana: el caracter "best-effort" de las salidas encaja con un flujo donde un ingeniero senior valida cada documento antes de incorporarlo a la wiki.
- Evaluacion experimental de tecnicas de steer y LoRA: el repositorio publica los hiperparametros exactos, los gates de coseno y KL y el delta de 36 tensores, lo que lo hace util como caso reproducible en investigacion sobre edicion de pesos.
- Despliegue en GPU de consumo para pruebas de concepto: la cuantizacion Q4_K_M de 16 GB permite ejecutar el modelo en una unica tarjeta consumer con 24 GB de VRAM.
- Servicio local con paralelismo: el ejemplo de la model card usa `--parallel 4`, adecuado para un equipo pequeño que comparte un mismo nodo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos son los gates internos del ajuste: coseno de anclaje G3 de 0.993436 (umbral >= 0,985) y KL frente a la base CHiPS V3 de 0.031580 (umbral <= 0,20). No hay MMLU, HumanEval, GSM8K ni comparativas A/B en esta ficha; el autor remite a la model card del modelo principal para los resultados A/B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con Q4_K_M (4,8601 bpw), unos 28 GB con Q8_0 y unos 52 GB con BF16, segun los tamanos de fichero publicados.
- GPU recomendadas: H100 o A100 para BF16; A100 40 GB, RTX 6000 Ada o similar para Q8_0; RTX 4090 (24 GB) o una RTX 3090 para Q4_K_M.
- Cabe en GPU consumer: si, con Q4_K_M en tarjetas de 24 GB o superiores; Q8_0 no cabe en una unica GPU consumer de 24 GB.
- Opciones de despliegue: `llama-server` de `llama.cpp` es la via documentada, con `--ctx-size 131072 --parallel 4 --flash-attn on`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se menciona vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muse-glimmer-1.5-30b-flibustero-legacy-GGUF | 27,85 B | 131.072 | Sin benchmarks publicados; gates internos coseno 0.993436 y KL 0.031580 | Apache-2.0 | GGUF en el Hub, 0 descargas |
| Muse-Glimmer-1.5-30B (base, meta-models) | ~30 B | no disponible | no disponible | no disponible | Modelo base de referencia |
| muse-glimmer-1.5-30b-flibustero-legacy-NVFP4 (dakeldani) | ~30 B | no disponible | Resultados A/B remitidos a su model card | Apache-2.0 | Hub, formato NVFP4 |

## Limitaciones y advertencias

- Las salidas son documentacion best-effort, no respuestas verificadas; el propio autor exige revisarlas antes de actuar sobre ellas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones A/B publicadas en esta ficha.
- Uso restringido por el autor: solo en sistemas sobre los que se tenga autorizacion explicita, y prohibido para conversion de COBOL a lenguajes modernos.
- El ajuste esta orientado a un dominio estrecho (COBOL/mainframe); fuera de ese dominio el comportamiento puede degradarse respecto al modelo base, aunque no se publican mediciones.
- El caracter "refusal-reduced" implica que el modelo declina menos; conviene anadir filtros y validaciones propias en produccion.
- Idiomas soportados no disponibles: el campo de idiomas del Hub esta vacio y la model card no los enumera.
- Licencia Apache-2.0 heredada: no anade permisos adicionales sobre el modelo base ni sobre los datos de entrenamiento, cuya procedencia no se detalla.
- El repositorio fue creado y actualizado el 30 de diciembre de 2026 con cero descargas y cero likes: es un artefacto muy reciente y sin validacion externa.
- La model card del fichero GGUF no documenta el componente de vision pese a estar etiquetado como image-text-to-text.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/dakeldani/muse-glimmer-1.5-30b-flibustero-legacy-GGUF
- Modelo principal del autor (NVFP4): https://huggingface.co/dakeldani/muse-glimmer-1.5-30b-flibustero-legacy-NVFP4
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en los metadatos del Hub)
- Herramientas de conversion y cuantizacion: `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp (referenciadas en la model card)
