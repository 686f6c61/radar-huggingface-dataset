# Nanthasit/sakthai-context-0.5b-tools-sft-v5

## Resumen
`sakthai-context-0.5b-tools-sft-v5` es un adaptador LoRA (rsLoRA) entrenado mediante SFT sobre `Qwen/Qwen2.5-0.5B-Instruct` que lo especializa en tool calling y function calling. El autor, Nanthasit, lo ha diseñado para seleccionar herramientas y emitir argumentos en un formato ChatML canónico, manteniendo el tamaño reducido de un modelo de 0,5B para despliegue en entornos con pocos recursos. Su cuantización e instrucciones siguientes están en inglés y el propio autor marca esta versión como deprecada.

El modelo se presenta dentro del experimento "SakThai / House of Sak", un ciclo de crecimiento en seis fases, y se acompaña de un banco propio (`sakthai-bench-v2`) y de evaluaciones con el Berkeley Function Calling Leaderboard v3. Por su tamaño y sus métricas, es relevante para quien busca un pipeline de generación de llamadas a API con requisitos mínimos de VRAM en CPU o GPU de gama baja.

La licencia es Apache-2.0 y los pesos son un adaptador PEFT, no un modelo fusionado; para su uso descargado hace falta el modelo base Qwen2.5-0.5B-Instruct original, de la familia Qwen 2.5, de arquitectura Transformer de decodificación densa con 0,5B parámetros.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de decodificación (Qwen2.5-0.5B-Instruct) con adaptador LoRA rsLoRA (`r=16`, `lora_alpha=32`, `lora_dropout=0.05` en las proyecciones lineales de atención y MLP) |
| Parametros totales | Aproximadamente 0,5B (modelo base); el tamaño del adaptador LoRA no se indica con precisión |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponibles; el autor evaluó en `float16` sobre Tesla T4 |
| Idiomas soportados | Inglés (según la model card, `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador PEFT en `safetensors`; repositorio de 0,1 GB |

## Arquitectura y entrenamiento
El modelo base es Qwen2.5-0.5B-Instruct, un Transformer denso de la familia Qwen 2.5. Sobre él se ha entrenado un adaptador LoRA con la variante rsLoRA (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicada a las siete proyecciones lineales de atención y MLP. El ajuste se realizó en modo SFT con la librería TRL, usando `completion_only_loss=True` y selección del mejor checkpoint con `eval_mean_token_accuracy` durante 2 épocas. Las instrucciones se formatearon con ChatML canónico mediante `sakthai_render.py`, con paridad 500/500 en la suite de pruebas.

Los datos de entrenamiento provienen de `Nanthasit/sakthai-cycle-suite-v1` en versión `v1.4.0`, una mezcla en inglés de casos agénticos de herramientas (`agentic_tools`) y un suplemento de function calling de borde (`edge_function_calling`), depurada para eliminar fugas de evaluación tanto entre particiones de entrenamiento y validación como respecto al benchmark. La model card no informa del número total de tokens ni de si se utilizó RLHF o DPO. El adaptador se publica como evolución "v5.3" de la serie y queda marcado como deprecado frente a `sakthai-context-0.5b-tools-sft-v8` y `v10`, cuyos propios resultados no forman parte de este ficha.

## Capacidades
- Generación de texto conversacional en inglés, orientada a instrucciones en formato ChatML.
- Tool calling y function calling: selección de herramienta y generación de argumentos con JSON compatible con herramientas definidas por el usuario.
- Selección multiconjunto de herramientas: evalúa varias llamadas posibles y devuelve la mejor combinación según el autor.
- Capacidad de manejar herramientas no vistas ("held-out") según la evaluación del autor.
- Razonamiento de multiples pasos limitado al formato de llamada a herramientas; no se documenta modo de pensamiento explícito ni etiquetas think.
- Capacidades multilingües: no disponibles; la model card restringe el idioma a inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso
- Asistente de consultas a API REST: el adaptador puede elegir entre varias funciones definidas en el prompt y emitir argumentos JSON; por su tamaño de 0,5B se puede ejecutar en una Raspberry Pi o una VM sin GPU con llama.cpp y el modelo base cuantizado.
- Orquestador de agentes en edge: dado un conjunto de herramientas locales (calendario, ficheros, comandos), selecciona la herramienta adecuada con el 85,4 % reportado en herramientas no vistas, lo que permite servicios de bajo coste en locales o IoT.
- Generación de llamadas en un pipeline CI: puede validar o generar invocaciones a funciones a partir de esquemas, sirviendo como primer filtro antes de un modelo mayor por su baja latencia y huella de memoria.
- Enrutador de función en un sistema multi-agente: recibe el mensaje del usuario y el catálogo de herramientas y devuelve la herramienta y argumentos; su porcentaje de selección de 86 % en el benchmark propio le permite usarse como capa de desambiguación barata.
- Prototipado e investigación de SFT de herramientas: el repositorio incluye el adaptador LoRA y el dataset de entrenamiento, de modo que se puede reproducir o continuar el ajuste sobre GPU de gama media.
- Interfaz de chat con herramientas en un asistente educativo o de demostración: el modelo puede conversar en inglés y emitir llamadas a funciones para obtener datos externos en un entorno con menos de 1 GB de pesos en runtime.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (`verified: false`, es decir, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 86,0 |
| SakThai Bench v2 | Overall Strict / Args | 35,7 |
| SakThai Bench v2 | Partial Arguments | 47,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 Non-Live (AST + Irrelevance, n=1240) | Non-Live Selection | 77,12 |
| BFCL v3 Non-Live | Non-Live AST | 46,25 |
| BFCL v3 Non-Live | Overall AST | 49,03 |

No se han publicado en la información disponible otros resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: el modelo base de 0,5B en `float16` ocupa alrededor de 1 GB de pesos; los resultados del autor se obtuvieron en una Tesla T4 en `float16`.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; el autor usó Tesla T4. También funciona en RTX 3090, RTX 4090, A100 u H100 sin aprovechar su capacidad.
- Consumer GPU: cabe en GPU de gama baja, como GTX 1650, RTX 3050 o incluso integradas con 4 GB compartidos; en cuantización 4 bits puede ejecutarse en CPU.
- Opciones de despliegue: PEFT con transformers, vLLM, llama.cpp y Ollama una vez fusionado el adaptador o convertido a GGUF; TGI no se menciona en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `sakthai-context-0.5b-tools-sft-v5` | 0,5B + LoRA | no disponible | Adaptador PEFT (`safetensors`) | Apache-2.0 | Deprecado; BFCL AST 46,25; bench-v2 selection 86,0 |
| `sakthai-context-0.5b-tools-sft-v8` | 0,5B + LoRA | no disponible | Adaptador PEFT (`safetensors`) | no disponible | Sucesor recomendado; 47,6 % BFCL AST; 84,4 % bench-v2 selection |
| `sakthai-context-0.5b-tools-sft-v10` | 0,5B + LoRA | no disponible | Adaptador PEFT (`safetensors`) | no disponible | Más reciente; 44,4 % BFCL AST; rechazado a 0,5B según el autor |
| `sakthai-context-0.5b-merged-v8` | 0,5B | no disponible | Pesos fusionados + GGUF | no disponible | Versión fusionada del v8; alrededor de 1 GB en ejecución |

No se dispone de comparación con otros modelos de tool calling del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias
- Advertencia del propio autor: esta versión (`v5`) está marcada como **deprecada/superada**; recomienda `sakthai-context-0.5b-tools-sft-v8` o `v10`.
- Results no verificados: todos los números del model-index tienen `verified: false` y proceden del autor, no de una evaluación independiente.
- Desde el model-index no se acredita: el benchmark SakThai Bench v2 es propiedad del mismo autor, lo que puede introducir sesgo de diseño en los resultados de selección.
- El porcentaje de argumentos estrictos es bajo (35,7 % en bench-v2 y 46,25 % en BFCL AST): el modelo tiende a acertar la herramienta pero no a producir argumentos exactos; requiere validación en producción.
- Idioma: solo inglés; el uso con usuarios en castellano no está soportado por la model card.
- Contexto: no se ha publicado la longitud de contexto de Qwen2.5-0.5B-Instruct en esta ficha; asumir la del modelo base, no la especificada aquí.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5-0.5B-Instruct y de los datasets empleados, cuyos detalles no se incluyen.
- Al ser un adaptador LoRA, existe riesgo de alucinación de argumentos y de errores de formato JSON; se recomienda un validador de esquema posterior.
- El modelo no incluye mecanismos de seguridad adicionales documentados; su tamaño reduce la capacidad de razonamiento complejo más allá de la selección de funciones.

## Enlaces
- Ficha de Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Sucesor recomendado (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo fusionado recomendado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version mas reciente (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Berkeley Function Calling Leaderboard v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
