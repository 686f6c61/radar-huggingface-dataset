# grant-ai/Inkling-2-Mini-EXL3-4bpw

## Resumen

Inkling-2-Mini-EXL3-4bpw es una cuantizacion de alta fidelidad del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario grant-ai. Se trata de una build EXL3 de 2,67 bits por peso (bpw) que empaqueta en un unico repositorio el tronco del modelo cuantizado, el codificador de vision y un drafter especulativo DFlash2, alcanzando un tamano total de 10,08 GB (9,39 GiB) frente a los 20,19 GB del checkpoint oficial. El modelo base es un transformer MoE con 26,4B parametros totales, 3,4B activos por pasada y 5,4B activos efectivos tras tres pasadas de bucle sobre las capas 6 a 17.

La relevancia de esta ficha radica en su orientacion a la ejecucion local en Apple Silicon con precision exacta (0-ULP) sobre Metal, manteniendo compatibilidad con NVIDIA mediante el formato universal EXL3. Incluye innovaciones como cuantizacion Block-FP8 128x128 exacta para capas densas, embeddings EXL3-K4, vision en NVFP4-4/6 y un proceso de "KL healing" con longitudes mixtas (1K/4K/8K) que reduce la distorsion respecto a la version anterior.

El modelo conserva la ventana de contexto configurada de 1.048.576 tokens (verificada con needle-in-a-haystack hasta 76.884 tokens) y una licencia Apache 2.0 que permite uso comercial. Esta build esta pensada para desarrolladores que necesitan desplegar un VLM MoE de gran contexto en hardware de consumo o estaciones de trabajo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop: 24 capas MoE unicas (48 aplicaciones efectivas), 8 de 128 expertos activos, atencion hibrida local/global |
| Parametros totales | 26,4B (5.488.730.176 en safetensors del repo) |
| Parametros activos | 3,4B por pasada; 5,4B efectivos en 3 pasadas de bucle (capas 6..17) |
| Longitud de contexto | 1.048.576 tokens configurados; 76.884 tokens verificados en needle-in-a-haystack |
| Tipos de cuantizacion | EXL3 2,67 bpw efectivos (2,64 bpw nominales, trellis, codebook unico mcg); Block-FP8 128x128 exacto en densas y unembed; EXL3-K4 en embeddings; NVFP4-4/6 en vision y drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, Block-FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura inkling2_loop, un transformer MoE con 24 capas unicas que se aplican 48 veces de forma efectiva mediante un esquema de bucle sobre las capas 6 a 17. Cada capa dispone de 128 expertos, de los cuales 8 se activan por token, y combina atencion local con atencion global. Esta configuracion permite un total de 26,4B parametros con solo 3,4B activos por pasada y 5,4B activos efectivos tras las tres pasadas de bucle. El modelo integra un codificador de vision, lo que lo convierte en un VLM completo con pipeline image-text-to-text.

El proceso de cuantizacion de esta build incluye varias tecnicas destacables. Primero, una reasignacion de presupuesto sin coste de ancho de banda: convertir embeddings a EXL3-K4, vision a NVFP4-4/6 y codebooks del drafter a NVFP4-4/6 libero 531,7 MB que se reinvirtieron en elevar 1.536 matrices down_proj de expertos de K=2 a K=3 mcg. Segundo, las 145 proyecciones densas de atencion y el unembed se ejecutan en Block-FP8 128x128 exacto con acumulacion FP32 en Metal. Tercero, se aplico un "KL healing" con destilacion teacher-forced contra el checkpoint oficial sobre un curriculum mixto de 1K, 4K y 8K tokens (65% 1K de seis dominios y 35% 4K/8K de trayectorias agente y tool calling), reduciendo la KLD estandar un 11,9% respecto a la V1 (de 0,0591 a 0,0520) y la KLD agentica de 131K un 6,2% (de 0,1508 a 0,1413). El drafter DFlash2 r4 se ajusto con QAT directamente sobre este tronco V2 con un shortlist de vocabulario de 32K.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto combinadas gracias a su pipeline image-text-to-text.
- Razonamiento multi-paso en modo "Think ON", con etiquetas think integradas en el flujo de generacion.
- Capacidades de codigo y prosa, con velocidades de decodificacion medidas especificamente en tareas de codigo, prosa y chat.
- Soporte de tool calling y trayectorias agenticas, evidenciado por el curriculum de KL healing sobre trayectorias multi-turno de agente y herramientas.
- Contexto largo: ventana configurada de 1.048.576 tokens con verificacion needle-in-a-haystack hasta 76.884 tokens.
- Decodificacion especulativa integrada mediante el drafter DFlash2 r4 empaquetado, que se carga automaticamente sin flags adicionales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el hilo de conversaciones extensas y recuperando informacion de mensajes previos sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y trayectorias agenticas, lo que permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatizada con contexto de repositorio completo.
- Analisis de documentos con imagenes: al ser un VLM image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto para extraer informacion estructurada o responder preguntas sobre el contenido visual.
- Despliegue local en Apple Silicon: con 10,08 GB all-in y ejecucion 0-ULP en Metal, es adecuado para estaciones de trabajo Mac con memoria unificada de 16 GB o superior, permitiendo asistentes privados sin conexion a la nube.
- Agentes autonomos multi-paso: las capacidades de razonamiento con etiquetas think y el soporte de tool calling lo hacen apto para orquestar tareas complejas que requieren planificacion, llamadas a herramientas y verificacion de resultados.
- Procesamiento de corpus extensos: la ventana de 1M tokens permite analisis de contractos, expedientes o bases de conocimiento completas en una sola pasada, reduciendo la necesidad de fragmentacion y recuperacion externa.
- Servicio de inferencia multi-usuario: con 8 streams agregados de 561,4 tok/s en M5 Ultra, puede atender varias sesiones concurrentes en un solo equipo con memoria unificada amplia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD estandar 6 dominios | 0,0520 (-11,9% vs V1) |
| Top-1 accuracy | 93,42% |
| Top-5 accuracy | 99,52% |
| KLD agentico 131K | 0,1413 (-6,2% vs V1) |
| Decodificacion 1 stream (codigo) | 251,7 tok/s |
| Decodificacion 1 stream (prosa) | 170,6 tok/s |
| Decodificacion 1 stream (chat) | 151,7 tok/s |
| Decodificacion 1 stream (pooled) | 184,2 tok/s |
| Decodificacion 8 streams agregado (pooled) | 561,4 tok/s |
| Prefill 2K tokens | 5.462 tok/s |
| Prefill 8K tokens | 6.214 tok/s |
| Prefill 32K tokens | 5.708 tok/s |

Las cifras de decodificacion y prefill corresponden a un M5 Ultra de 64 nucleos con Think ON y ejecucion 0-ULP. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 10,08 GB all-in para el modelo completo con drafter incluido; el autor indica dimensionamiento automatico segun RAM para Macs de 16 GB, 24 GB, 36 GB y 96+ GB.
- GPU recomendadas: Apple Silicon M1 a M6 con Metal para ejecucion 0-ULP; compatible con NVIDIA mediante el formato universal EXL3.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 16 GB o superior; en NVIDIA consumer no se especifica en la informacion disponible.
- Opciones de despliegue: TensorFold v1.3.8 o superior en Apple Silicon Metal (sin variables de entorno); formato EXL3 compatible con NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: decodificacion de 184,2 tok/s en un stream y 561,4 tok/s agregados en 8 streams sobre M5 Ultra 64c; prefill de 5.462 a 6.214 tok/s segun longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3-4bpw (esta ficha) | 26,4B totales / 5,4B efectivos | 1.048.576 | 10,08 GB | Apache 2.0 | Cuantizacion EXL3 2,67 bpw con drafter integrado |
| thinkingmachines/Inkling-2-Mini (oficial) | 26,4B totales / 5,4B efectivos | no disponible | 20,19 GB + 0,99 GB drafter | no disponible | Checkpoint de referencia sin cuantizar |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | no disponible | no disponible | Drafter especulativo base usado para esta build |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,67 bpw introduce distorsion respecto al checkpoint oficial, cuantificada en una KLD estandar de 0,0520 y agentica de 0,1413; en tareas de contexto muy largo la degradacion es mayor.
- El rendimiento medido corresponde exclusivamente a Apple Silicon M5 Ultra; el comportamiento en NVIDIA no esta cuantificado en la informacion disponible.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar cobertura multilingue en produccion.
- Riesgo de alucinacion inherente a los modelos generativos, potencialmente amplificado por la cuantizacion agresiva en dominios alejados de los datos de healing.
- La ventana de contexto configurada de 1M tokens solo esta verificada hasta 76.884 tokens en needle-in-a-haystack; mas alla de esa longitud el comportamiento no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia no se detalla en la informacion disponible.
- Requiere TensorFold v1.3.8 o superior; versiones anteriores pueden no cargar correctamente esta build.
- Los usuarios de la V1 deben volver a descargar la V2 para obtener la reduccion de distorsion del 11,9%.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/grant-ai/Inkling-2-Mini-EXL3-4bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime TensorFold v1.3.8: https://github.com/ashhart/TensorFold/releases/tag/v1.3.8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
