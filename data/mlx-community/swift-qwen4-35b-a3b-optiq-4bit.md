# mlx-community/Swift-Qwen4-35B-A3B-OptiQ-4bit

## Resumen

`mlx-community/Swift-Qwen4-35B-A3B-OptiQ-4bit` es una cuantizacion de precision mixta en formato MLX del modelo `ukisai/Swift-Qwen4-35B-A3B`, un fine-tune de `Qwen/Qwen4-35B-A3B` entrenado para llegar a sus respuestas con menos tokens de razonamiento. Lo publica la organizacion `mlx-community` mediante el toolkit `mlx-optiq`, orientado a ejecutar LLM en local sobre Apple Silicon sin PyTorch ni servicios en la nube.

El modelo es un MoE multimodal (texto e imagen, pipeline `image-text-to-text`) de la familia Qwen4, con una torre de vision incluida en bf16 dentro de `optiq_vision.safetensors`. La cuantizacion no aplica un 4-bit uniforme: reparte 63 capas a 3-bit, 41 a 4-bit, 69 a 5-bit, 80 a 6-bit y 449 a 8-bit, de modo que la etiqueta "4bit" identifica la familia y no una media de bits. El repositorio ocupa 33,4 GB en disco, cifra que incluye los pesos cuantizados y la torre de vision.

Su relevancia ahora es doble: por un lado, permite probar en un Mac un MoE de razonamiento y vision sin recurrir a GPUs de datacenter; por otro, el ajuste "Swift" reduce el coste de los tokens de pensamiento, lo que baja la latencia percibida en tareas de razonamiento. La ficha de la organizacion advierte de que el reparto de bits se reutilizo de `Qwen4-35B-A3B-OptiQ-4bit` (misma arquitectura y tamanos de capa) y no se midio de nuevo sobre este fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (familia Qwen4, `qwen4_moe`); transformer con torre de vision bf16 |
| Parametros totales | No disponible (la model card no publica el recuento; la nomenclatura del modelo indica "35B-A3B", no verificado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la unica referencia es una metrica HashHop a ~8,8k tokens de contexto en el modelo fuente de la cuantizacion) |
| Tipos de cuantizacion | OptiQ de precision mixta: 63 capas a 3-bit, 41 a 4-bit, 69 a 5-bit, 80 a 6-bit y 449 a 8-bit; torre de vision en bf16; KV cache de precision mixta (`kv_config.json`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`; requiere `mlx-optiq` 0.9.1 o superior) |

## Arquitectura y entrenamiento

La arquitectura base es un MoE de la familia Qwen4 con capacidades multimodales; el repositorio expone la etiqueta de arquitectura `qwen4_moe` y el pipeline `image-text-to-text`. La torre de vision se distribuye sin cuantizar en bf16 (`optiq_vision.safetensors`) para admitir entrada de imagenes, y el cache KV usa una configuracion de precision mixta propia de `optiq serve`. El modelo deriva de `ukisai/Swift-Qwen4-35B-A3B`, que a su vez es un fine-tune de `Qwen/Qwen4-35B-A3B`; el objetivo declarado del ajuste es alcanzar las mismas respuestas con menos tokens de pensamiento.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron etapas de RLHF o DPO en el fine-tune. El proceso de cuantizacion si esta detallado: OptiQ elige el ancho de bits por capa y reutiliza la asignacion medida sobre `Qwen4-35B-A3B-OptiQ-4bit`, comunidad de arquitectura identica en tamanos de capa, sin repetir la medicion en este modelo.

## Capacidades

- Generacion de texto conversacional y de razonamiento, con un modo de pensamiento activado por defecto que puede desactivarse mediante la etiqueta `enable_thinking` en los argumentos de la plantilla de chat.
- Razonamiento matematico (el modelo fuente obtiene 92,9 en GSM8K, medido sobre la cuantizacion hermana) y resolucion de problemas de varios pasos.
- Generacion de codigo (HumanEval pass@1 de 93,9 en la cuantizacion hermana).
- Tool calling y function calling; la model card cita BFCL-V3 simple con 72,5 en el modelo fuente de la cuantizacion.
- Entrada de imagenes combinada con texto gracias a la torre de vision en bf16.
- Seguimiento de instrucciones (IFEval strict 74,3 en la cuantizacion hermana).
- Contexto de trabajo documentado de forma indirecta: la metrica HashHop se midio a ~8,8k tokens.
- Soporte multilingue: no disponible en la ficha del modelo.

## Casos de uso

- Asistentes locales en Mac con vision: un desarrollador puede pasar capturas de pantalla o diagramas junto con preguntas tecnicas y obtener analisis sin enviar datos a la nube, usando `optiq serve` como endpoint compatible con OpenAI y Anthropic.
- Revision de codigo en local: el modelo combina generacion de codigo (HumanEval 93,9 en la cuantizacion hermana) con seguimiento de instrucciones estrictas, lo que permite pedirle revisiones con formato fijo de salida desde un script de pre-commit.
- Automatizacion de agentes con tool calling: BFCL-V3 simple de 72,5 en el modelo fuente indica que puede emitir llamadas a funciones estructuradas, util para encadenar herramientas en un flujo multi-paso local.
- Resolucion de problemas matematicos y de calculo: con GSM8K de 92,9 en la cuantizacion hermana, es adecuado para asistentes de ejercicios donde se espera una cadena de razonamiento corta gracias al ajuste Swift.
- Clasificacion y extraccion sobre documentos escaneados: al aceptar imagen y texto en el mismo prompt, se puede extraer informacion estructurada de tablas o facturas dentro de un pipeline MLX.
- Prototipado rapido de modelos MoE en la investigacion: la precision mixta con capas de 3 a 8 bits permite evaluar el comportamiento de un MoE grande en un portatil Apple Silicon y comparar con la version sin cuantizar.
- Despliegue en portatil con memoria limitada: cuando la RAM es menor que el modelo, `optiq serve` transmite los pesos de expertos desde SSD, lo que hace viable la inferencia aunque el throughput sea menor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este modelo en la informacion disponible; la model card indica explicitamente que la cuantizacion no fue evaluada. Las puntuaciones que figuran a continuacion corresponden a `Qwen4-35B-A3B-OptiQ-4bit`, la cuantizacion de la que se copio el reparto de bits, tal como las reproduce la ficha:

| Metrica | Resultado (Qwen4-35B-A3B-OptiQ-4bit) |
|---|---:|
| MMLU (5-shot) | 79,8 |
| GSM8K | 92,9 |
| IFEval (strict) | 74,3 |
| BFCL-V3 simple (tool calls) | 72,5 |
| HumanEval (pass@1) | 93,9 |
| HashHop (~8,8k tokens de contexto) | 77,0 |
| Capability Score | 81,73 |

## Requisitos de hardware

- El repositorio ocupa 33,4 GB en disco; esa es la referencia de almacenamiento, no una estimacion de VRAM, que la ficha no proporciona.
- Disenado para Apple Silicon con MLX: requiere `mlx-optiq` 0.9.1 o superior para registrar la arquitectura y los archivos auxiliares.
- En Macs con menos memoria que el modelo, `optiq serve` transmite los pesos de expertos desde SSD, lo que introduce penalizacion de latencia.
- Despliegue: `optiq serve` expone un endpoint compatible con OpenAI y Anthropic; en Python se usa `mlx_lm.load` junto a `optiq`.
- No se indican GPU CUDA recomendadas, ni VRAM objetivo, ni latencia o throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-OptiQ-4bit | No disponible (MoE de la familia 35B-A3B) | No disponible | Apache 2.0 | MLX (Apple Silicon), 33,4 GB | Cuantizacion mixta 3-8 bits; vision en bf16 |
| Qwen4-35B-A3B-OptiQ-4bit | No disponible | No disponible | No disponible | MLX | Misma arquitectura y reparto de bits; es la fuente de los benchmarks mostrados |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face | Modelo fuente sin cuantizar; ajuste para reducir tokens de pensamiento |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | Hugging Face | Modelo base de la familia |

Los cuatro comparten la misma arquitectura Qwen4 MoE; los datos de parametros y contexto no se detallan en la informacion disponible. No se identifican alternativas de otras familias que sean directamente comparables con datos publicados en esta ficha.

## Limitaciones y advertencias

- La cuantizacion no ha sido evaluada: los benchmarks mostrados proceden de otro modelo (`Qwen4-35B-A3B-OptiQ-4bit`) y no predicen el rendimiento de este fine-tune.
- La asignacion de bits por capa se reutilizo sin medirla de nuevo sobre Swift-Qwen4, por lo que puede no ser optima para este modelo concreto.
- La etiqueta "4bit" no describe una media ponderada de bits, sino la familia; la precision real varia entre 3 y 8 bits segun capa.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos, evaluaciones de seguridad ni tasas de alucinacion.
- Idiomas e longitud de contexto no disponibles; no se puede garantizar cobertura multilingue ni inferir el contexto maximo mas alla de la medicion HashHop a ~8,8k tokens en el modelo fuente.
- Requiere `mlx-optiq` 0.9.1 o superior y esta limitado al ecosistema MLX/Apple Silicon; no hay pesos GGUF ni soporte documentado para vLLM, TGI o llama.cpp.
- El ajuste Swift reduce los tokens de pensamiento, lo que puede degradar tareas de razonamiento muy largo si se apaga o se acorta el modo de pensamiento.
- Licencia Apache 2.0: uso comercial permitido segun la licencia, aunque conviene revisar las condiciones del finetune y del modelo base Qwen4 en sus fichas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-OptiQ-4bit
- Modelo fuente: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia del reparto de bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-OptiQ-4bit
- Proyecto mlx-optiq: https://mlx-optiq.com/
- Catalogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentacion de mlx-optiq: https://mlx-optiq.com/docs/
