# LTDCrunck/Ajax-9B-NVFP4-Basalt

## Resumen

Ajax-9B-NVFP4-Basalt es un pack experimental de inferencia local del modelo Ajax-9B, un fine-tune de Qwen3.5-9B orientado a busqueda web y tareas de agente. Lo publica el usuario de Hugging Face LTDCrunck a partir del checkpoint base pewdsiepie/Ajax-9B, cuyo adaptador LoRA (r=32, lora_alpha=64) queda fusionado en los pesos. El pack aplica cuantizacion mixta NVFP4: los MLP y la cabeza de salida van en FP4, mientras que la atencion y la capa MTP se mantienen en Q8_0, el embedding de tokens en BF16 y las normas en F32.

Arquitectura de 32 capas con hidden size 4096 y anchura feed-forward de 12288, combinando 24 capas GDN de atencion lineal con 8 capas de atencion completa (16 cabezas de consulta, 4 KV, dimension 256). Incorpora una capa MTP (multi-token prediction) y un tower de vision que le permite procesar imagen y texto. El contexto nativo del modelo fuente es de 262144 tokens.

Su relevancia es practica: es un release de inferencia local (no un endpoint alojado) que empaqueta pesos en formato propietario Basalt, scripts de conversion, un parche obligatorio del motor, pruebas y evidencia de benchmarks. Esta pensado para ejecutarse en GPU Blackwell consumer, concretamente en una RTX 5070 Ti de 16 GB, lo que lo convierte en una opcion a evaluar para despliegues de agentes con busqueda web en hardware de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas GDN (atencion lineal) + 8 capas de atencion completa, con 1 capa MTP |
| Parametros totales | 9B (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262144 tokens nativos (modelo fuente) |
| Tipos de cuantizacion | Mixta: NVFP4 (MLP y cabeza de salida), Q8_0 (atencion y MTP), BF16 (embedding), F32 (normas); tower de vision en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (modelo y conversion; motor Basalt bajo MIT) |
| Formato de pesos | Basalt (`.basalt`), 8.17 GiB, SHA-256 `3366cefcb5be97e21a5698810fe892e303c09dd0c72c0096d731f5ccfd90a497` |

## Arquitectura y entrenamiento

El modelo fuente es Qwen3.5-9B con fine-tuning Ajax para busqueda web y uso de herramientas. La arquitectura combina atencion lineal GDN (16 cabezas de clave, 32 cabezas de valor, estado de tamano 128) en 24 capas con atencion completa en 8 capas, hidden size 4096, feed-forward 12288 y una capa MTP adicional. El LoRA de Ajax se fusiono con acumulacion en FP32. La conversion a Basalt aplica NVFP4 con busqueda de escala por minimos cuadrados (`fp4q_rows`) a 96 proyecciones MLP (gate/up/down en 32 capas) y a la cabeza de salida, preservando precisiones superiores en atencion, MTP, embedding, normas y vision.

Un requisito tecnico critico: el pack usa un kernel GDN de 4096 de anchura con 32 cabezas de valor. La version stock de `jesdga95/basalt` 0.12.0 no compila ese kernel; es necesario aplicar el parche `gdn-width-4096.patch` sobre el commit `0896bbf4626b9d2cf7e12f4afa5ec131287c7c86` o una version posterior con soporte equivalente. Los pesos del Ajax Router no estan incluidos, por lo que este checkpoint por si solo no reproduce el esquema completo de enrutado de herramientas Odysseus. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento multimodal imagen-texto (pipeline `image-text-to-text`, tower de vision incluido).
- Busqueda web y uso de herramientas (tags `web-search`, `tool-use`, `agent`).
- Soporte de function calling / tool calling orientado a agentes.
- Razonamiento multi-paso para tareas de agente.
- Prediccion multi-token (MTP) para acelerar decodificacion.
- Capacidades de vision: procesamiento de imagenes y, segun las pruebas de humo citadas, tambien video.
- Multilingue limitado: solo ingles.

## Casos de uso

- Agente de busqueda web en local: el modelo esta afinado especificamente para `web-search` y `tool-use`; puede integrarse en un bucle de agente que consulte herramientas externas y sintetice resultados con el contexto extendido del modelo fuente.
- Asistente de escritorio con vision: al incluir tower de vision BF16 y pipeline imagen-texto, puede interpretar capturas de pantalla o imagenes junto a texto para generar respuestas o acciones.
- Automatizacion de tareas con function calling: util en pipelines donde se requiere que el modelo emita llamadas estructuradas a APIs; sus tags de agente y uso de herramientas son el caso principal de diseno.
- Prototipado de agentes en hardware consumer: con 8.17 GiB de pesos, cabe en una RTX 5070 Ti de 16 GB, lo que permite iterar sobre flujos de agente sin alquilar infraestructura cloud.
- Analisis multimodal de documentos: combinando vision y contexto largo nativo (262144 tokens) puede procesar paginas escaneadas o imagenes con texto extenso en un unico prompt.
- Servidor local compatible con OpenAI: el pack instrue como levantar un servidor y enviar peticiones OpenAI-compatibles, lo que facilita conectarlo a frameworks existentes (LangChain, AutoGen) en entorno local o de laboratorio.
- Evaluacion reproducida de cuantizacion NVFP4: el repositorio incluye scripts de conversion, parches y evidencia de benchmark, de modo que sirve como referencia tecnica para medir el impacto de FP4 en calidad y velocidad en Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "evidencia de benchmark" y mediciones de prefill/decode en una RTX 5070 Ti 16 GB, pero los valores concretos no estan recogidos en el material proporcionado. Tampoco se incluyen cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- Pesos del modelo: 8,774,122,989 bytes (8.17 GiB) en un unico fichero `.basalt`.
- VRAM medida: las asignaciones de pesos en GPU se registran en una RTX 5070 Ti de 16 GB; los valores exactos de asignacion de pesos en GPU no estan disponibles en el texto proporcionado.
- GPU recomendadas: RTX 5070 Ti (tag `rtx-5070-ti`, arquitectura Blackwell `sm_120`); otras GPU Blackwell por encima de 16 GB de VRAM.
- Cabe en GPU consumer Blackwell; en GPU consumer con arquitecturas anteriores (Ampere, Ada) el soporte NVFP4 nativo no esta indicado.
- Despliegue: motor `jestga95/basalt` (libreria `basalt`) con el parche `gdn-width-4096.patch` obligatorio en el commit indicado o superior. El pack ofrece servidor con API compatible OpenAI. vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible.
- Velocidad: se citan mediciones de prefill y decode en RTX 5070 Ti, pero los valores numericos no figuran en el material disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Soporte vision | Notas |
|---|---|---|---|---|---|---|
| Ajax-9B-NVFP4-Basalt | 9B | 262144 tokens (fuente) | Apache-2.0 | Basalt NVFP4 | Si | Requiere parche GDN 4096 |
| pewdsiepie/Ajax-9B (upstream) | 9B | 262144 tokens | No disponible en esta ficha | No disponible | No disponible | Checkpoint fuente sin cuantizar |
| Qwen3.5-9B (base) | 9B | No disponible | No disponible | No disponible | No disponible | Base del fine-tune Ajax |

No se dispone de datos de rendimiento comparativo para establecer diferencias de calidad frente a estos modelos. Otros modelos de la misma categoria (9B consumer con capacidad de agente) no estan documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un release experimental de inferencia local; no existe endpoint alojado.
- Fuerte dependencia de un parche concreto del motor Basalt; comprobar manualmente `dec_gdn_rec_supported` con `n_embd == 4096`, el despacho `by_nj` a `NJ=16` y la lectura de `linear_num_value_heads` con 32 cabezas de valor. Una version superior no garantiza compatibilidad automatica.
- Los pesos del Ajax Router no estan incluidos: no reproduce el flujo completo de enrutado de herramientas Odysseus.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- La cuantizacion NVFP4 de MLP y cabeza de salida puede degradar precision frente al checkpoint BF16 original; no se aportan cifras comparativas en el material disponible.
- El checkpoint tiene 0 descargas y 0 likes en el momento consultado; el ecosistema y soporte de la comunidad son minimos.
- La compatibilidad GPU esta orientada a Blackwell (`sm_120`); no se garantiza en otras generaciones.
- Licencia Apache-2.0 para modelo y conversion, MIT para el motor Basalt; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LTDCrunck/Ajax-9B-NVFP4-Basalt
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Fichero de pesos: https://huggingface.co/LTDCrunck/Ajax-9B-NVFP4-Basalt/resolve/main/Ajax-9B.basalt
- Manifiesto de release: https://huggingface.co/LTDCrunck/Ajax-9B-NVFP4-Basalt/blob/main/RELEASE_MANIFEST.json
- Parche GDN 4096: https://huggingface.co/LTDCrunck/Ajax-9B-NVFP4-Basalt/blob/main/patches/gdn-width-4096.patch
- Issue del motor Basalt: https://github.com/jesdga95/basalt/issues/843
- PR del motor Basalt: https://github.com/jesdga95/basalt/pull/4596
