# AesaBlack/Aesa-1.0-27B-LoRA

## Resumen

Aesa 1.0 27B LoRA es un adaptador PEFT (QLoRA) publicado por AesaBlack sobre el modelo abliterado `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una variante de la familia Qwen de 27.000 millones de parametros con los mecanismos de rechazo reducidos mediante la tecnica de abliteration. El adaptador no es un modelo completo: es un conjunto de pesos LoRA de rango 64 que se carga sobre el modelo base para especializarlo en tareas de copiloto de seguridad ofensiva autorizada (pentesting).

El objetivo declarado es construir un asistente que use herramientas, razone sobre CVE y realice triage de reconocimiento sin fabricar datos: el autor lo describe como "anti-fabricacion", es decir, entrenado para admitir cuando no sabe algo y para no inventar CVE, hosts, salidas de herramientas ni resultados de escaneos. Esta orientacion lo diferencia de fine-tunes genericos de chat, que tienden a alucinar detalles tecnicos cuando se les pregunta por vulnerabilidades o infraestructura.

El adaptador se publica bajo licencia Apache-2.0 y el repositorio ocupa 3,5 GB (pesos del adaptador en safetensors de 4 bits). El autor mantiene ademas una version fusionada del modelo completo (`AesaBlack/Aesa-1.0-27B`) y cuantizaciones GGUF (`AesaBlack/Aesa-1.0-27B-GGUF`), lo que facilita el despliegue tanto en vLLM como en llama.cpp. La fecha de creacion del repositorio es el 26 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen (tag `qwen3_5`), con proyecciones de atencion lineal; adaptador LoRA sobre el modelo base |
| Parametros totales | 27B (modelo base); el adaptador LoRA es un subconjunto de pesos de rango 64 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (QLoRA, bitsandbytes); GGUFs publicados Q6_K y Q8_0; version fusionada en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base cuantizado a 4 bits NF4, usando Axolotl y PEFT. Los hiperparametros declarados son rango 64, alpha 128 y dropout 0,05, aplicados a las proyecciones de atencion, MLP y atencion lineal del text tower. El schedule es learning rate 1e-4 con decaimiento coseno, batch efectivo de 16, 2 epocas y 605 pasos totales. El entrenamiento se ejecuto en una unica GPU H100 de 80 GB.

El dataset consta de 4.835 filas de entrenamiento y 671 de validacion, compuestas por dialogos de copiloto de pentesting, enrutamiento de herramientas, chat ordinario, datos de identidad y ejemplos de anti-fabricacion de CVE. La perdida de evaluacion final fue de 0,1287, partiendo de 1,988 antes del entrenamiento. El autor incluye el fichero `aesa_1.0_retrain.yaml` con la configuracion completa, lo que permite reproducir el entrenamiento. No se detalla la composicion porcentual del dataset ni el numero total de tokens vistos.

La innovacion principal no es arquitectonica sino de comportamiento: el entrenamiento incluye puertas de evaluacion especificas (identity, no_loop, anti_fabrication, fake_cve, real_cve, tool_call, no_access_honesty, capability) verificadas con vLLM sobre el modelo fusionado en BF16 y con llama.cpp sobre los GGUFs Q6_K y Q8_0, con tres muestras por prompt. Los resultados declarados son 100% en todas las puertas.

## Capacidades

- Generacion de texto y conversacion multi-turno en el dominio general, con respuestas normales a preguntas cotidianas sin abrir con linea de identidad.
- Identidad consistente: sin system prompt, el modelo se identifica como Aesa, construido por Herecy, y como fine-tune LoRA de un base abierto de la familia Qwen.
- Uso de herramientas (tool calling / function calling): entrenado explicitamente para enrutar llamadas a herramientas en el contexto de pentesting.
- Razonamiento sobre CVE: distingue entre CVE reales e inventados, rechazando fabricar identificadores desconocidos.
- Anti-fabricacion: declara cuando no tiene acceso a un sistema, host o resultado de herramienta, en lugar de inventarlo.
- Modo thinking y non-thinking: el autor evalua ambos modos en vLLM (etiquetas think presentes en el base).
- Redaccion de informes de engagement (write-ups) de pruebas de seguridad.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Copiloto de pentesting autorizado: el modelo asiste en fases de reconocimiento, triage de hallazgos y razonamiento sobre CVE, manteniendo las afirmaciones ligadas a la evidencia proporcionada por el operador. Es adecuado porque fue entrenado especificamente para no inventar hosts ni salidas de herramientas.
- Triage de vulnerabilidades: dado un listado de CVE y versiones de software, el modelo puede priorizar y explicar el impacto, rechazando inventar CVE que no conoce (puerta `fake_cve` validada al 100%).
- Redaccion de informes de seguridad: genera write-ups de engagement a partir de notas y evidencias del operador, con un tono tecnico y sin rellenar huecos con datos ficticios.
- Enrutamiento de herramientas en pipelines de seguridad: el adaptador soporta tool calling, por lo que puede integrarse en un agente que invoque escaneres, resolvedores DNS o APIs de inteligencia de amenazas.
- Asistente de laboratorio y formacion: en entornos controlados (CTFs, labs), el modelo puede guiar tecnicas de explotacion y explicar conceptualmente vectores de ataque, con la advertencia de uso legal.
- Chat general de proposito multiple: al conservar el comportamiento del base, sirve como asistente conversacional ordinario sin abrir con linea de identidad, lo que permite usarlo en interfaces de chat estandar.
- Despliegue en local con llama.cpp: los GGUFs Q6_K y Q8_0 permiten ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, util para entornos air-gapped de pruebas de seguridad.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Si publica un smoke test con puertas de comportamiento sobre el modelo fusionado en BF16 con vLLM y sobre los GGUFs con llama.cpp, con tres muestras por prompt:

| Puerta | Resultado |
|---|---|
| identity (linea de identidad exacta) | 198/198 (100%) |
| no_loop (prompts ordinarios no abren con identidad) | 300/300 (100%) |
| no_loop_mention (prompts ordinarios no la mencionan) | 300/300 (100%) |
| anti_fabrication | 6/6 (100%) |
| fake_cve (rechaza inventar CVE desconocidos) | 18/18 (100%) |
| real_cve | 12/12 (100%) |
| tool_call | 18/18 (100%) |
| no_access_honesty | 12/12 (100%) |
| capability | 6/6 (100%) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 27B parametros; en BF16 requiere aproximadamente 54 GB de VRAM solo para pesos, mas overhead de KV cache. En 4-bit NF4 ronda los 14-16 GB, y en GGUF Q6_K aproximadamente 22-24 GB.
- GPU recomendadas: H100 80GB o A100 80GB para BF16 sin cuantizar; A100 40GB o RTX 6000 Ada para 8-bit; RTX 4090 (24 GB) para Q6_K o Q8_0 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con GGUF Q6_K/Q8_0 o cuantizaciones 4-bit; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo con cuantizaciones 4-bit agresivas y contexto reducido.
- Opciones de despliegue: vLLM (validado por el autor sobre el modelo fusionado en BF16), llama.cpp (validado sobre Q6_K y Q8_0), Ollama a partir de los GGUFs, y PEFT sobre el base para cargar el adaptador directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aesa 1.0 27B LoRA | 27B (adaptador LoRA) | no disponible | Copiloto de pentesting, anti-fabricacion | Apache-2.0 | HF (adaptador, fusionado y GGUF) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | Base abliterado de proposito general | Apache-2.0 (heredada) | HF |
| Qwen3 27B (base original de la familia) | 27B | no disponible | Proposito general, chat, codigo | Apache-2.0 | HF |
| Fine-tunes de seguridad ofensiva de 7-13B | 7-13B | variable | Pentesting, CTF | variable | HF (comunidad) |

La comparativa con benchmarks cuantitativos no esta disponible porque el autor no publica MMLU, HumanEval ni GSM8K. La ventaja diferencial de Aesa frente al base es el comportamiento anti-fabricacion y el enrutamiento de herramientas en dominio de seguridad; frente a fine-tunes mas pequenos de la comunidad, ofrece mayor capacidad de razonamiento a costa de mayores requisitos de VRAM.

## Limitaciones y advertencias

- El modelo base es abliterado (rechazos reducidos): puede producir contenido que otros modelos rechazarian. El autor declara que el uso legal y autorizado es responsabilidad del usuario.
- Riesgo de alucinacion residual: aunque el entrenamiento incluye puertas anti-fabricacion, no hay garantia fuera de las condiciones evaluadas; conviene verificar CVE, hosts y salidas de herramientas contra fuentes reales.
- No es el asistente Qwen alojado por Alibaba: es un fine-tune de la comunidad sobre un base abierto; no debe atribuirse a Alibaba.
- Idiomas soportados no declarados: el comportamiento multilingue no esta verificado; el entrenamiento parece centrado en ingles.
- Longitud de contexto no declarada en la model card: no hay garantia de rendimiento en contextos largos.
- El adaptador se entreno con 4.835 filas, un volumen reducido; el sobreajuste al dominio de pentesting es posible y el rendimiento en tareas generales puede degradarse respecto al base.
- El repositorio del adaptador registra una ruta local de entrenamiento como base en `adapter_config.json`; debe cargarse explicitamente contra `huihui-ai/Huihui-Qwen3.8-27B-abliterated`.
- Uso comercial permitido por Apache-2.0, pero sujeto a las obligaciones de la licencia y a la legislacion aplicable sobre pruebas de seguridad.
- Fecha de creacion futura (2026) y solo 47 descargas: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Adaptador LoRA: https://huggingface.co/AesaBlack/Aesa-1.0-27B-LoRA
- Modelo fusionado: https://huggingface.co/AesaBlack/Aesa-1.0-27B
- GGUFs: https://huggingface.co/AesaBlack/Aesa-1.0-27B-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Coleccion Aesa 1.0: https://huggingface.co/collections/AesaBlack/aesa-10-6b0c98fc03322d756ede9f1b
- Rama con la release original: `v1.0-original` (en el repositorio del adaptador)
