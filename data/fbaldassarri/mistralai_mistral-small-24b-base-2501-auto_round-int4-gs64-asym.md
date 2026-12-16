# fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int4-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada a 4 bits del modelo base Mistral Small 24B Base 2501, publicada por el usuario fbaldassarri en Hugging Face. No es un modelo entrenado desde cero, sino un artefacto de cuantización de solo pesos (WoQ) generado con Intel AutoRound v0.17.0 sobre el checkpoint original de Mistral AI, que conserva la licencia Apache 2.0 del modelo base.

El interés práctico del artefacto reside en reducir el peso en memoria de un transformer causal de aproximadamente 24.000 millones de parámetros (4.512.076.800 parámetros en los metadatos del Hub para el checkpoint cuantizado) mediante cuantización INT4 asimétrica con tamaño de grupo 64, manteniendo la arquitectura Mistral original. El autor declara una aceleración de 2-3x y una reducción de memoria, con una ligera caída de precisión en configuración W4G64.

El modelo está orientado a inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en Core Ultra) mediante OpenVINO. Al ser una versión base (completion), no incluye plantilla de chat ni ajuste por instrucciones, y su uso previsto es la generación de texto a partir de prompts en bruto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 4.512.076.800 (pesos del checkpoint cuantizado; el modelo base Mistral Small 24B tiene ~24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 asimetrica, group size 64 (WoQ, algoritmo SignRound / AutoRound) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, formato auto_round) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: parte de `mistralai/Mistral-Small-24B-Base-2501`, un transformer causal de la familia Mistral, y aplica cuantizacion de solo pesos (weights-only quantization) con el algoritmo SignRound implementado en Intel AutoRound 0.17.0. La cuantizacion se realiza en 4 bits con cuantizacion asimetrica (`sym: false`), group size de 64 y calibracion en CPU con `torch.bfloat16`.

Los detalles del proceso de calibracion registrados por el pipeline son: 64 muestras de calibracion, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256, batch size 2 y una duracion total de 30.467,8 segundos (507,8 minutos). El pipeline de orquestacion empleado es `auto-round-pipeline`, con transformers 4.55.3 y torch 2.15.0+cpu.

La telemetria de reconstruccion por bloque (40 bloques) muestra una perdida final media de 0,00046 y maxima de 0,00522 en el bloque 39, con un factor de mejora medio de 6,13x frente a la cuantizacion round-to-nearest inicial. El bloque 39 presenta una degradacion notablemente superior a la mediana (0,00522 frente a 0,00014, aproximadamente 39x), lo que el autor senala como un punto a vigilar en usos downstream exigentes.

## Capacidades

- Generacion de texto autoregresiva en modo completion (modelo base, sin ajuste por instrucciones).
- Razonamiento y generacion de codigo y matematicas heredados del modelo base Mistral Small 24B, aunque no se documentan evaluaciones especificas del artefacto cuantizado.
- No incluye plantilla de chat: el campo `prompt_template` es simplemente `{prompt}`, por lo que no hay soporte nativo de roles system/user/assistant.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (al ser un modelo base, no se espera comportamiento fiable de llamada a herramientas sin ajuste adicional).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de texto en ingles en entornos Intel sin GPU dedicada: el artefacto esta cuantizado para ejecutarse en CPU, iGPU Arc (via intel-extension-for-pytorch) y NPU (via OpenVINO), lo que permite desplegar un modelo de ~24B en equipos Core Ultra con memoria limitada.
- Completado de prompts tecnicos y documentacion: al ser un modelo base, se usa con prompts en bruto para continuar texto, redactar fragmentos de documentacion o generar descripciones a partir de prefijos.
- Prototipado de pipelines de generacion de codigo: el modelo base puede completar funciones o snippets a partir de contexto, aunque sin garantias de seguir instrucciones; es adecuado para experimentacion, no para produccion sin ajuste.
- Evaluacion de calidad de cuantizacion: el artefacto incluye telemetria de reconstruccion por bloque y una receta reproducible, por lo que sirve como referencia para medir el impacto de INT4-gs64 asimetrico sobre Mistral Small 24B.
- Inferencia en edge computing con NPU Intel: mediante OpenVINO en Core Ultra se puede ejecutar el modelo en portatiles o mini-PCs para tareas de generacion de texto offline.
- Base para fine-tuning ligero o LoRA: al conservar la licencia Apache 2.0 y el formato transformers, puede servir como punto de partida para adaptaciones de dominio en ingles antes de cuantizar de nuevo.
- Servicio de completado de bajo coste en TGI: el tag `text-generation-inference` indica compatibilidad con TGI, util para desplegar endpoints de completion en infraestructura con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de reconstruccion de AutoRound (perdida media final 0,00046, maxima 0,00522, mejora media 6,13x) y una afirmacion cualitativa de aceleracion de 2-3x con ligera caida de precision en W4G64, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 17,4 GB en disco; en INT4 con group size 64 se espera un peso en memoria del orden de 12-14 GB mas overhead de activaciones y KV cache, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se documentan GPU NVIDIA/AMD como objetivo principal; el autor indica explicitamente CPU Intel, iGPU Arc y NPU Intel.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 16 GB o mas de VRAM (por ejemplo RTX 4090, RTX 4080), aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: transformers (con `device_map="auto"`), intel-extension-for-pytorch (CPU e iGPU Arc), OpenVINO (NPU AI Boost), text-generation-inference (tag declarado). No se menciona compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; solo la afirmacion generica de 2-3x de aceleracion frente a la version sin cuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int4-gs64-asym | 4.512.076.800 pesos cuantizados (base ~24B) | no disponible | INT4 gs64 asimetrica (AutoRound) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| mistralai/Mistral-Small-24B-Base-2501 | ~24B | no disponible en la informacion proporcionada | bf16/fp16 original | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otras cuantizaciones INT4 de Mistral Small 24B (p. ej. GPTQ/AWQ) | ~24B equivalentes | no disponible | INT4 simetrica/asimetrica segun variante | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base oficial y a variantes genericas de cuantizacion INT4, ya que no se proporcionan datos de benchmarks ni de otros artefactos concretos para contrastar rendimiento.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a instrucciones ni mantiene formato de chat; requiere prompts de completion y no es adecuado para asistentes conversacionales sin fine-tuning.
- Solo ingles: el tag de idioma declarado es `en`; el rendimiento en castellano no esta garantizado.
- Degradacion desigual por bloque: el bloque 39 presenta una perdida de reconstruccion ~39x superior a la mediana, lo que puede afectar a la calidad en tareas sensibles.
- Caida de precision reconocida por el autor en W4G64 ("slight accuracy drop"), sin cuantificacion publicada.
- Sin benchmarks publicados: no hay evidencia numerica de rendimiento downstream frente al modelo base en bf16.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; al ser un modelo base sin RLHF, no hay mitigacion especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Mistral Small 24B Base 2501; conviene verificar la licencia del checkpoint original antes de produccion.
- Compatibilidad de despliegue limitada: el artefacto esta optimizado para stack Intel (IPEX, OpenVINO); no se documenta soporte en vLLM, llama.cpp u Ollama.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion independiente.
- La receta de replicacion apunta a un repositorio externo (`git.epicdynamic.com`), cuya disponibilidad y confianza no se pueden verificar desde la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Base-2501-auto_round-int4-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
