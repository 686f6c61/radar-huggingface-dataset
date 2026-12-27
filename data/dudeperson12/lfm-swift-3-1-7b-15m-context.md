# DudePerson12/LFM-Swift-3-1.7B-15M-Context

## Resumen
LFM-Swift 3 1.7B — 15M Context es un modelo de generacion de texto de 1,73B parametros publicado por el usuario DudePerson12 y derivado del modelo base LiquidAI/LFM3-1.7B de Liquid AI. El autor lo distribuye empaquetado en el formato propietario SwiftBlood (`.sfw`, 1.750.073.470 bytes) con cuantizacion Q8, plantilla de chat y tokenizador embebidos, de modo que no requiere descargar por separado el modelo base ni adaptadores. La identidad del asistente esta fijada en el prompt de sistema `You are Swift Mini.`.

El elemento diferenciador del paquete es su sistema de "contexto de 15M", que no es atencion nativa de 15 millones de tokens sino un diseno de memoria recuperable: un indice empaquetado sobre corpus de hasta 15M tokens y una busqueda que inyecta ventanas de unos 8k tokens al modelo, con registro de evidencia y trazabilidad de citas. El autor advierte explicitamente de que la respuesta extremo a extremo sobre el corpus completo de 15M sigue pendiente de validacion en GPU.

El modelo incorpora un esquema de control de acceso por clave basado en Ed25519 y SHA-256: la inferencia y la inspeccion son libres, pero el fine-tuning, la modificacion y la exportacion exigen la prueba de clave del propietario. La licencia es LFM 1.0 (`license: other`, `license_name: lfm1.0`), y el repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida tripartita de Liquid AI (capas de convolucion corta con puerta + atencion de ventana deslizante + atencion global), 24 capas |
| Parametros totales | ~1,73B (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Nativa del base: 262.144 (config), con 131.072 probados en troceado sobre T4 y OOM a 262.144; "15M" corresponde al diseno de memoria recuperable, no a atencion nativa |
| Tipos de cuantizacion | Q8 publicada (int8 por fila con escalas fp32); el pipeline oficial soporta Q4, Q5, Q6, Q8 y Q16 |
| Idiomas soportados | no disponible (el campo de idiomas del repositorio figura como no disponible) |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | SwiftBlood `.sfw` firmado (1.750.073.470 bytes); config, tokenizador y plantilla de chat embebidos |

## Arquitectura y entrenamiento
El modelo hereda de LiquidAI/LFM3-1.7B una arquitectura tri-hibrida de 24 capas y aproximadamente 1,73B de parametros que combina capas de convolucion corta con compuerta, atencion de ventana deslizante y atencion global. El port a SwiftBlood reempaqueta los pesos como int8 por fila con escalas en fp32 dentro de un archivo `.sfw` firmado con Ed25519 y verificable por SHA-256; el manifiesto incluye la identidad de clave (`key_id` `61923f1c8f192a00`) que controla las operaciones de modificacion.

En cuanto al entrenamiento, la model card indica un post-entrenamiento de portado al formato SwiftBlood con un diseno de contexto recuperable de hasta 15M tokens: indice de memoria empaquetado, recuperacion de fragmentos en multiples lotes con registro de evidencia cuando la primera ventana falla, ventanas presentadas de unos 8k tokens, trazabilidad de procedencia y mecanismos de actualizacion, olvido y filtrado de envenenamiento. La recuperacion esta validada sobre un corpus sintetico de 15,67M tokens con needles al 1–99% de profundidad (7/7 recall@3, coincidencia exacta primero, ~107 MB de RAM en consulta); la respuesta extremo a extremo sobre el corpus completo no estaba verificada en GPU. No se han publicado la composicion del dataset de entrenamiento, el numero de tokens vistos ni el uso de RLHF o DPO. El pipeline oficial de fine-tuning admite SFT, full FT, preentrenamiento continuado, LoRA/DoRA/VeRA/ADORA/prefijo/IA3, DPO/ORPO/KTO/IPO, PPO/GRPO/RLHF/RLAIF, destilacion y NEFTune, todas ellas bloqueadas por clave.

## Capacidades
- Generacion de texto en un unico turno o en conversacion con plantilla de chat embebida, respondiendo con la identidad Swift Mini bajo el prompt de sistema `You are Swift Mini.`.
- Consulta sobre corpus extensos mediante el sistema de busqueda con ventanas de ~8k tokens, registro de evidencia y trazabilidad de citas.
- Recuperacion iterativa en varios lotes cuando la primera ventana no contiene la informacion relevante.
- Inspeccion y verificacion de integridad del paquete mediante `swiftblood inspect` sin necesidad de clave.
- Cuantizacion no restringida a Q4/Q5/Q6/Q8/Q16 conservando el mismo `key_id` y permisos.
- Fine-tuning y adaptacion (SFT, LoRA, DPO y familia, RLHF/RLAIF, destilacion) sujetos a prueba de clave del propietario.
- Funciones de actualizacion, olvido y filtrado de envenenamiento de memoria descritas en la model card; no se detalla la interfaz expuesta al usuario.
- Soporte de tool calling, razonamiento multi-paso, capacidades multimodales (vision o audio) y multilingues: no disponible en la informacion disponible.

## Casos de uso
- Asistente conversacional de identidad personalizada: el paquete fija el prompt de sistema `You are Swift Mini.` y embebe la plantilla de chat, lo que permite desplegar un asistente libre de configuracion externa con `Model(...)` y verificar la integridad del archivo en cada arranque.
- Busqueda sobre documentacion interna de hasta 15M tokens: el indice de memoria recuperable fragmenta el corpus y sirve ventanas de ~8k tokens al modelo, adecuado para manuales tecnicos o bases normativas que no caben en una ventana nativa.
- Analisis de registros o incidencias con citas: el registro de evidencia y la trazabilidad de procedencia permiten que la respuesta identifique el fragmento que la sostiene, util en tareas de auditoria.
- Prototipado de cuantizacion comparando Q4 a Q16 frente a Q8 con el mismo `key_id`, sin reemitir permisos ni volver a firmar el paquete.
- Adaptacion por dominio mediante LoRA o SFT tras presentar la clave, partiendo de un modelo de 1,73B que cabe en una GPU de consumo.
- Generacion aumentada por recuperacion con decodificacion especulativa por copia de sufijo: el autor mide 65,0 tok/s frente a 57,5 tok/s con cache estatica en textos de estilo copia/RAG sobre T4.
- Despliegue en entornos con requisitos de procedencia: el formato firmado y el control por clave permiten demostrar la integridad y el origen de los pesos en flujos internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de laboratorio medidas en Colab T4 con batch 1 mediante el harness de Hugging Face:

| Metrica | Valor medido |
|---|---|
| Decodificacion int8 con cache estatica | 57,5 tok/s |
| Decodificacion con especulacion por copia de sufijo | 65,0 tok/s (texto tipo copia/RAG) |
| Decodificacion del baseline LFM3-1.7B Q8/int8 en el mismo harness | 16,4 tok/s |
| Prefill 8k | 5.436–5.540 tok/s |
| Prefill 8k baseline | 3.574 tok/s |
| Arranque en caliente / validate+inspect | ~1,05–1,94 s |
| Perplejidad en el conjunto de evaluacion | base 6,20; post-entrenado 5,91; Q8 5,90 |
| Recuperacion sobre corpus sintetico de 15,67M tokens | 7/7 recall@3, coincidencia exacta primero, ~107 MB de RAM en consulta |

El kernel nativo de decodificacion Q8 de SwiftBlood no tiene TPS declarado. La respuesta extremo a extremo del modelo sobre el corpus completo de 15M esta pendiente de validacion en GPU.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra publicada; con pesos int8 Q8 de ~1,75 GB y escalas fp32, el modelo cabe con holgura en cualquier GPU de 8 GB o superior, y el contexto nativo de 131.072 en troceado si requiere mayor capacidad (a 262.144 el harness base agoto memoria en una T4 de 16 GB).
- GPU utilizadas en las mediciones: NVIDIA T4 de Colab; `device="cuda"` falla de forma cerrada si CUDA no esta disponible.
- GPU de referencia en produccion: no disponible.
- Opciones de despliegue: motor SwiftBlood (`pip install "swiftblood[hf] @ git+https://github.com/virusdeflect21/SwiftBlood-Open.git#subdirectory=python"`), con backend de Hugging Face, `static_cache=True` e `int8=True` (torchao weight-only, CUDA). Soporte de vLLM, llama.cpp, Ollama y TGI: no disponible, condicionado al formato `.sfw`.
- Latencia y throughput: decodificacion de 57,5 tok/s y prefill de 8k de 5.436–5.540 tok/s en T4 con batch 1; arranque y validacion entre ~1,05 y ~1,94 s.

## Comparativa con modelos similares
Los datos comparables solo existen frente al baseline en el mismo harness. Para el resto de alternativas no hay cifras publicadas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento (T4, mismo harness) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM-Swift 3 1.7B — 15M Context (Q8 `.sfw`) | ~1,73B | Nativa 262.144 (131.072 probados en troceado); memoria recuperable de hasta 15M | 57,5 tok/s decodificacion; 65,0 con especulacion; prefill 8k 5.436–5.540 tok/s; perplejidad Q8 5,90 | LFM 1.0 | Hugging Face, 0 descargas; motor SwiftBlood |
| LiquidAI/LFM3-1.7B (baseline) | ~1,73B | 262.144 en config | 16,4 tok/s decodificacion; prefill 8k 3.574 tok/s; perplejidad 6,20 | Licencia de Liquid AI (no disponible el detalle) | Repositorio publico de LiquidAI |
| Otras alternativas de ~1,7B (Qwen, Llama, Gemma) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- "15M Context" no significa atencion nativa de 15 millones de tokens: es un diseno de recuperacion con ventanas de ~8k tokens, y la validacion extremo a extremo sobre el corpus completo de 15M esta pendiente en GPU.
- La clave de fine-tuning publica en la model card (`c482c29cca332b13ab66fa6ae85a26d70b440c450f5e06dc12ac3b8e37e9c857`) permite a cualquiera adaptar, exportar o modificar el modelo; el propio autor la describe como demostracion y advierte de que no puede revocarse en copias ya descargadas.
- El control por clave no es DRM: pesos legibles en el cliente pueden modificarse fuera del pipeline oficial; el bloqueo solo aplica al pipeline oficial y al camino gestionado.
- La licencia LFM 1.0 (`license: other`) no ha sido detallada en la informacion disponible; conviene revisar sus terminos antes de uso comercial, y las modificaciones SwiftBlood quedan sujetas a las condiciones anti-abliteration del autor.
- Riesgo de alucinacion: no cuantificado; la perplejidad de 5,90 sobre el conjunto de evaluacion del autor es el unico indicador de calidad publicado.
- Idiomas soportados: no disponibles, por lo que no puede asumirse cobertura multilingue.
- Cero descargas y cero likes en el repositorio, con fecha de subida del 27 de diciembre de 2026: ecosistema muy inmaduro y sin validacion independiente.
- El despliegue depende de un motor propio (`swiftblood`) con backend de Hugging Face; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- El entrenamiento exige el backend PyTorch y los extras correspondientes (LoRA requiere `swiftblood[adapter]`); sin ellos el proceso falla tras desbloquear la clave.

## Enlaces
- Hugging Face: https://huggingface.co/DudePerson12/LFM-Swift-3-1.7B-15M-Context
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del motor: https://github.com/virusdeflect21/SwiftBlood-Open
- Licencia: archivo LICENSE en el repositorio de Hugging Face del propio modelo
- Papers, blogs y demos adicionales: no disponible en la informacion proporcionada
