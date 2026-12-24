# firelzrd/Muse-Glimmer-1.5-30B-INT4-HIA

## Resumen

Muse-Glimmer-1.5-30B-INT4-HIA es un repositorio de pesos cuantizados a INT4 del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicado por el usuario firelzrd. No se trata de un modelo nuevo: los pesos de las carpetas `INT4` e `INT4-assistant` son copias exactas de las revisiones `a40eef9` e `1966a87` de los repositorios oficiales de Meta, sin modificacion alguna. El valor anadido del repositorio es servir como base para HIA (Hierarchical Indexed Attention), una atencion dispersa (*sparse attention*) sin entrenamiento que acelera la inferencia en contextos largos.

El modelo cubre la tarea *image-text-to-text* y esta pensado para despliegues en vLLM (dos RTX 3090) y en Gufo (una Radeon 8060S Strix Halo). Incluye tambien un *drafter* DFlash-2 para decodificacion especulativa, que verifica hasta 15 tokens redactados por paso. Es relevante ahora porque permite manejar contextos de hasta 1,039k tokens en hardware de consumo con mejoras medidas de 2x en prompt y hasta 2.5x en latencia de paso, si bien el codigo de HIA para ambos motores aun no estaba publicado en el momento de crear la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con atencion dispersa jerarquica HIA aplicada en el motor; detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 en Gufo; probado hasta 1.039k en vLLM |
| Tipos de cuantizacion | INT4 (pesos); vision encoder en bf16 tras conversion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta en `INT4/USAGE_POLICY.md`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay informacion en el repositorio sobre la arquitectura interna del modelo base (numero de capas, mecanismo de atencion, datos de entrenamiento, tokens consumidos, composicion del dataset ni uso de RLHF/DPO). Lo que si consta es que el modelo es multimodal (*image-text-to-text*) y que los pesos estan cuantizados a INT4 por Meta, mientras que el codificador de vision se convierte a bf16 al preparar el despliegue en vLLM.

La innovacion tecnica del repositorio es HIA (Hierarchical Indexed Attention), una atencion dispersa sin entrenamiento aplicada en el motor de inferencia, no en los pesos ("HIA is in the engine, not in the model"). Ademas se acompaña de un drafter DFlash-2 para decodificacion especulativa que verifica hasta 15 tokens por paso y genera los siguientes. La configuracion de HIA se fija por variables de entorno: en Gufo, `MUSE_GLIMMER_HIA=49216,768,2048,8` y `MUSE_GLIMMER_HIA_PROMPT=24640,384,512`; en vLLM se activa con `HIA=1`. El codigo de HIA para vLLM y Gufo no estaba publicado al crear la ficha (preveia publicarse como ramas `hia-vllm` y `hia-gufo` del repositorio hiattn); hasta entonces los pesos funcionan con atencion completa.

## Capacidades

- Generacion de texto e interaccion imagen-texto (*image-text-to-text*), segun el pipeline declarado.
- Razonamiento de contexto muy largo: probado con exito en la recuperacion de codigos ocultos hasta 1.039k tokens en vLLM y 241k en Gufo.
- Decodificacion especulativa via drafter DFlash-2, con verificacion de hasta 15 tokens por paso.
- Atencion dispersa jerarquica (HIA) para reducir el coste de atencion en contextos largos, sin reentrenar.
- Compatibilidad con dos motores: vLLM en par de RTX 3090 y Gufo en Radeon 8060S (Strix Halo).
- Soporte de *tool calling*, agentes y capacidades multilingues: no documentado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con contexto de hasta 1.039k tokens en vLLM, el modelo permite procesar libros, expedientes o repositorios completos sin trocear, y HIA reduce el coste de atencion a partir de 500k tokens (paso de 67,8 ms a 27,1 ms).
- Recuperacion y verificacion en contextos masivos: los tests de codigos ocultos (60/60 en vLLM a 500k y en Gufo a 241k; 58/60 con atencion completa frente a 60/60 con HIA a 1.039k) muestran que el modelo es apto para tareas de busqueda sobre documentos muy largos.
- Servicio multimodal de bajo presupuesto: el despliegue en dos RTX 3090 (24 GB cada una) permite ofrecer entrada de imagen y texto con cuantizacion INT4, sin GPUs de datacenter.
- Inferencia local en equipos Strix Halo: con Gufo sobre una Radeon 8060S el modelo maneja 241k tokens con 85,3 ms por paso con HIA, util para asistentes locales que consultan grandes corpus.
- Agentes con memoria extensa: el contexto de 262.144 tokens en Gufo y la decodificacion especulativa facilitan agentes multi-paso que mantienen historial largo y tool calling, siempre que se verifique el soporte de herramientas con el modelo base.
- Evaluacion de tecnica de atencion dispersa: investigadores pueden reproducir las comparativas atencion completa frente a HIA con el drafter incluido y medir tasas de aceptacion de tokens.
- Despliegue con conversacion imagn-texto: al ser un modelo image-text-to-text y admitir codificador de vision en bf16 tras conversión, sirve para preguntas sobre imagenes junto a texto largo ya cargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Si se ofrecen metricas de motor y atencion:

| Motor, GPU | Contexto | Paso, atencion completa | Paso, HIA | Prompt, atencion completa | Prompt, HIA |
|---|---|---|---|---|---|
| vLLM, dos RTX 3090 | 500k | 44,4 ms | 25,9 ms | 1.291 tokens/s | 2.387 tokens/s |
| vLLM, dos RTX 3090 | 1.039k | 67,8 ms | 27,1 ms | 800 tokens/s | 2.218 tokens/s |
| Gufo, Radeon 8060S | 241k | 108,7 ms | 85,3 ms | 372 tokens/s | 559 tokens/s |

| Codigos ocultos encontrados | Atencion completa | HIA |
|---|---|---|
| vLLM, 500k | 60/60 | 60/60 |
| vLLM, 1.039k | 58/60 | 60/60 |
| Gufo, 241k | 60/60 | 60/60 |

Notas del autor: las pruebas se midieron una sola vez cada una, con decodificacion especulativa, y los tokens/s dependen de cuantos tokens redactados se acepten. La linea base en vLLM es una version con kernel int8 acelerado, no la stock. A unos 100k tokens en vLLM y 85k en Gufo la diferencia es pequena (un paso solo 2-3 % mas corto en Gufo). Las pruebas fueron solo de texto: no se probaron imagenes con HIA.

## Requisitos de hardware

- VRAM estimada: no se da cifra explicita; el repositorio ocupa 17,8 GB y los pesos son INT4, por lo que cabe en el par de RTX 3090 (48 GB combinados) declarado por el autor. Ademas el codificador de vision se escribe en bf16 al convertir, lo que suma memoria.
- GPUs recomendadas segun el autor: dos NVIDIA RTX 3090 con vLLM; AMD Radeon 8060S (Strix Halo) con Gufo.
- GPU de consumo: si, dos RTX 3090; tambien una Radeon 8060S integrada en Strix Halo. No hay datos de RTX 4090, A100 ni H100.
- Opciones de despliegue: vLLM (basado en `Muse-Glimmer-1.5-30B-vLLM-2x-RTX3090`), Gufo con la extension `muse-glimmer-gufo-extension`, y descarga con `hf download`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en concreto 25,9-27,1 ms por paso con HIA en vLLM a 500k-1.039k tokens y 2.218-2.387 tokens/s de prompt.

## Comparativa con modelos similares

No hay datos suficientes para comparar con otros modelos de 30B o multimodales. La unica comparativa disponible es frente a la atencion completa sobre el mismo modelo, resumida en la tabla de benchmarks. Como referencia de repositorio relacionado se menciona su propio modelo base en INT4 de Meta y el drafter DFlash-2, pero no se publican metricas de calidad frente a modelos equivalentes.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | igual que HIA sin HIA | Apache 2.0 | Hugging Face (rev. a40eef9) |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | drafter | no disponible | decodificacion especulativa | Apache 2.0 | Hugging Face (rev. 1966a87) |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- HIA es una aproximacion: las respuestas pueden diferir de las obtenidas con atencion completa.
- El codigo de HIA para vLLM y Gufo no estaba publicado al crear la ficha; hasta su liberacion los archivos solo corren con atencion completa, lo que anula la mejora de rendimiento.
- Las pruebas con HIA fueron solo de texto: las imagenes no se probaron con HIA, pese a que el modelo es image-text-to-text.
- Los benchmarks son mediciones unicas, no medias con intervalos; y dependen de la tasa de aceptacion del drafter.
- La linea base de vLLM no es la stock, sino una version con kernel int8 optimizado, lo que condiciona la comparacion.
- La diferencia de HIA frente a atencion completa es minima por debajo de ~100k tokens en vLLM y ~85k en Gufo.
- Idiomas soportados no disponibles; riesgo de sesgo y de alucinacion no evaluado en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo original, pero se incluye `USAGE_POLICY.md` de Meta cuya aplicacion conviene revisar antes de uso comercial.
- El autor no aporta credit por el modelo base: los pesos no estan modificados y corresponden a los repositorios oficiales de Meta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/firelzrd/Muse-Glimmer-1.5-30B-INT4-HIA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos INT4 originales: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Codigo HIA: https://github.com/firelzrd/hiattn
- Repositorio vLLM de referencia: https://github.com/tonyd2wild/Muse-Glimmer-1.5-30B-vLLM-2x-RTX3090
- Extension Gufo: https://github.com/franzmoca/muse-glimmer-gufo-extension
