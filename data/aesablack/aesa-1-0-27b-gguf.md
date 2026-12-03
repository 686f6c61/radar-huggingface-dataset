# AesaBlack/Aesa-1.0-27B-GGUF

## Resumen

Aesa 1.0 27B GGUF es la distribucion cuantizada en formato GGUF del modelo Aesa 1.0 27B, un ajuste fino tipo LoRA sobre una base abliterated de la familia Qwen (etiquetada como `qwen3_5` en los metadatos) con 27.320.697.856 parametros totales. El modelo lo desarrolla AesaBlack (bajo la marca Herecy) y esta pensado como copiloto con uso de herramientas para pruebas de penetracion autorizadas e ingenieria de seguridad: reconocimiento, triaje, razonamiento sobre CVE, enrutado de herramientas y redaccion de informes de engagement.

El problema que aborda es la tendencia de los LLM generalistas a fabricar resultados (CVE inexistentes, hosts, salidas de herramientas) en contextos de seguridad ofensiva, donde una alucinacion puede invalidar un informe o provocar acciones erroneas. La model card declara un entrenamiento orientado a la antifabricacion, con pruebas de humo especificas sobre rechazo de CVE falsos y honestidad sobre accesos no disponibles.

Esta publicacion concreta contiene unicamente los pesos GGUF (Q6_K y Q8_0) generados con llama.cpp a partir del BF16 fusionado, con plantilla de chat embebida y sin proyector de vision. Es relevante para quien quiera ejecutar el modelo en local o en servidores con llama.cpp sin depender del formato original de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (tag `qwen3_5`), con proyecciones de atencion lineal segun la configuracion de LoRA; detalles completos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K y Q8_0 (GGUF); el modelo base se entreno en 4-bit NF4 QLoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base es `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una variante abliterated (con rechazos reducidos) de un modelo abierto de 27B de la familia Qwen. Sobre esa base se aplico un ajuste fino QLoRA con base cuantizada en 4-bit NF4 usando Axolotl y PEFT: rango LoRA 64, alpha 128, dropout 0,05, aplicado a las proyecciones de atencion, MLP y atencion lineal del text tower. El schedule fue learning rate 1e-4 con decaimiento coseno, batch efectivo 16, 2 epocas y 605 pasos, sobre 1x H100 80GB. La perdida de evaluacion final fue 0,1287 (partiendo de 1,988).

El dataset de entrenamiento consta de 4.835 filas de entrenamiento y 671 de validacion, compuestas por dialogos de copiloto de pentesting, enrutado de herramientas, chat ordinario, identidad y casos de antifabricacion de CVE. La model card no detalla el numero de tokens ni la composicion porcentual del corpus. La innovacion principal declarada no es arquitectonica sino de comportamiento: el modelo se entrena para mantener las afirmaciones ligadas a la evidencia recibida y para declarar desconocimiento en lugar de inventar.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles (idiomas no declarados oficialmente).
- Uso de herramientas y function calling: la model card reporta 18/18 en la prueba de tool_call.
- Razonamiento sobre CVE reales y rechazo de CVE inventados (12/12 y 18/18 en las pruebas correspondientes).
- Modo thinking y no-thinking: las pruebas de humo se ejecutaron en ambos modos bajo vLLM.
- Identidad consistente: sin system prompt se identifica como Aesa, construido por Herecy, y como LoRA de una base abierta de la familia Qwen (198/198).
- Comportamiento antifabricacion: no inventa hosts, salidas de herramientas ni resultados, y declara cuando no tiene acceso (12/12 en no_access_honesty).
- Soporte de agentes y razonamiento multi-paso orientado a flujos de pentesting.
- Sin capacidades de vision: el GGUF es solo texto y no incluye proyector.

## Casos de uso

- Copiloto de reconocimiento en pentesting autorizado: el modelo puede razonar sobre la salida de escaneos y proponer siguientes pasos manteniendo las conclusiones ligadas a la evidencia proporcionada, lo que encaja con su entrenamiento antifabricacion.
- Triaje y razonamiento sobre CVE: dado un conjunto de CVE reales y contexto de versiones, el modelo ayuda a priorizar y explicar impacto; su prueba de fake_cve reduce el riesgo de citar identificadores inexistentes en un informe.
- Enrutado de herramientas en pipelines de seguridad: con soporte de tool calling verificado, puede seleccionar y encadenar herramientas (escaneo, consulta de bases de datos, parseo) en un agente automatizado.
- Redaccion de informes de engagement: genera secciones de hallazgos y recomendaciones a partir de notas y salidas reales, evitando rellenar huecos con datos inventados.
- Asistente de ingenieria de seguridad en local: al distribuirse en GGUF Q6_K (22,4 GB) y Q8_0 (29,0 GB), puede desplegarse con llama.cpp en entornos aislados sin salida a internet, requisito habitual en trabajos de seguridad.
- Chat general y soporte a desarrolladores: la model card indica que las preguntas ordinarias de codigo y conversacion se responden con normalidad sin abrir con la linea de identidad, por lo que sirve como asistente general en el mismo despliegue.
- Evaluacion de robustez y red teaming de LLM: al ser una base abliterated con rechazos reducidos, es util para estudiar comportamientos de rechazo y alineacion en entornos controlados y autorizados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo incluye pruebas de humo internas ejecutadas sobre vLLM (BF16 fusionado) y sobre los GGUF Q6_K y Q8_0 en llama.cpp, con 3 muestras por prompt:

| Prueba | Resultado |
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

- VRAM estimada para Q6_K: en torno a 22,4 GB de pesos mas overhead de contexto y cache KV; con contexto moderado, un GPU de 24 GB (RTX 3090/4090) puede quedar justo y requerir offload parcial a CPU.
- VRAM estimada para Q8_0: unos 29,0 GB de pesos; no cabe en GPU consumer de 24 GB sin offload; encaja en A100 40 GB, A6000 48 GB, L40S 48 GB o H100 80 GB.
- Entrenamiento original: 1x H100 80GB con QLoRA 4-bit, lo que da una referencia del piso de memoria para ajuste fino.
- Despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF; el modelo base en BF16 puede servirse con vLLM, segun indica la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aesa 1.0 27B GGUF | 27,3 B | no disponible | Apache-2.0 | GGUF (Q6_K, Q8_0) | Copiloto de pentesting, base abliterated, antifabricacion |
| Base: Huihui-Qwen3.8-27B-abliterated | 27 B aprox. | no disponible | no disponible | safetensors | Base abliterated sin el ajuste de comportamiento de Aesa |
| Qwen3 32B (referencia de familia) | 32 B aprox. | no disponible | no disponible | safetensors, GGUF | Modelo generalista de la misma familia; sin especializacion en seguridad ni entrenamiento antifabricacion |

La comparativa con alternativas de la misma categoria (modelos de seguridad ofensiva de 27-32 B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Base abliterated: los rechazos estan reducidos deliberadamente; el autor declara que la responsabilidad de un uso legal y autorizado recae en el usuario.
- Riesgo de alucinacion residual: aunque el entrenamiento y las pruebas apuntan a la antifabricacion, no hay benchmarks estandar que cuantifiquen la tasa de alucinacion fuera del conjunto de pruebas interno.
- Idiomas no declarados: la model card esta en ingles y no se especifica cobertura multilingue; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible: no se puede planificar el despliegue para tareas de contexto largo sin verificar la configuracion del modelo base.
- Solo texto: sin vision; no apto para tareas con imagenes o capturas.
- Uso dual: las capacidades de pentesting y la reduccion de rechazos implican que el modelo puede producir contenido ofensivo; debe restringirse a sistemas con autorizacion explicita.
- Datos de entrenamiento pequenos (4.835 filas): el ajuste puede no generalizar bien fuera de los dominios cubiertos (pentesting, tool routing, chat, identidad, CVE).
- Licencia Apache-2.0 permite uso comercial, pero la base abliterated y las implicaciones de seguridad deben evaluarse antes de produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/AesaBlack/Aesa-1.0-27B-GGUF
- Modelo base (Aesa 1.0 27B): https://huggingface.co/AesaBlack/Aesa-1.0-27B
- Base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Coleccion Aesa 1.0: https://huggingface.co/collections/AesaBlack/aesa-10-6b0c98fc03322d756ede9f1b
- Rama con la release original: `v1.0-original` en el repositorio del modelo base
- llama.cpp (commit de conversion `0e4e925e`): https://github.com/ggml-org/llama.cpp
- Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- PEFT: https://github.com/huggingface/peft
