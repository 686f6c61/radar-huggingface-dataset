# abooka8/ITER-5-Qwen3-4B-Unified-v2.3

## Resumen

ITER-5 Qwen3-4B Unified v2.3 es un checkpoint experimental de generacion de texto derivado de Qwen/Qwen3-4B, publicado por el usuario abooka8 en Hugging Face. El modelo se especializa en tareas de razonamiento simbolico y estructurado: seguimiento de enlaces clave-valor, resolucion de cadenas competitivas y trazado de programas cortos. Mantiene el backbone Qwen3-4B congelado y aplica un ajuste fino selectivo sobre 18.960.865 de los 4.054.599.137 parametros totales, durante 1.800 pasos partiendo de la version ITER-5 v2.2.

La relevancia del checkpoint radica en su especializacion: frente a Qwen3-4B base, mejora sustancialmente en tareas de trazado algorítmico (585/672 frente a 226/672 en Algo-672) y en resolucion de cadenas competitivas (935/960 frente a 481/960), a costa de una ligera degradacion en algunos benchmarks generales como ARC-Challenge. El modelo incluye codigo Python personalizado de Transformers, lo que exige `trust_remote_code` y revisar el codigo del repositorio antes de ejecutarlo. Su licencia Apache 2.0 permite uso comercial, aunque el caracter experimental del checkpoint y la ausencia de validacion exhaustiva fuera de los protocolos del proyecto recomiendan cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B con codigo Python personalizado (cabecera `iter5_unified`) |
| Parametros totales | 4.054.599.137 (4,05 B) |
| Parametros activos | No aplica (no es MoE); 18.960.865 parametros actualizados en el ajuste fino |
| Longitud de contexto | No disponible (el ejemplo de la model card usa prompts sin padding y sin KV cache) |
| Tipos de cuantizacion | No disponible (el ejemplo oficial usa FP16 en CUDA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.safetensors`, 8.150.158.388 bytes) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-4B, congelado durante esta fase de entrenamiento, y anade una cabecera personalizada (`iter5_unified`) implementada como codigo Python propio de Transformers. El ajuste fino actualizo 18.960.865 parametros (aproximadamente el 0,47 % del total) a lo largo de 1.800 pasos, partiendo del checkpoint ITER-5 v2.2. El ejemplo oficial se ejecuta en FP16 sobre una NVIDIA Tesla V100 con Python 3.12, PyTorch 2.14.1+cu126 y Transformers 5.27.1.

Las innovaciones tecnicas destacables son la especializacion en tareas de trazado y resolucion de cadenas mediante el ajuste selectivo, y un mecanismo de early exit medido por separado en un harness de evaluacion propio del proyecto. El modelo admite plantilla de chat con la opcion `enable_thinking=False` (etiquetas think desactivadas en el ejemplo oficial). No se documentan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y modo de razonamiento opcional (etiquetas think).
- Seguimiento de enlaces clave-valor: 160/160 en Multi-hop lookup, frente a 27/160 de Qwen3-4B base.
- Resolucion de cadenas competitivas: 935/960 en Competing chains (finalpair).
- Trazado de programas cortos: 585/672 en Algo-672, con 200 respuestas correctas adicionales atribuidas al trazado de programas, 134 al recorrido clave-valor y 25 a expresiones booleanas.
- Generacion de codigo: 118/164 en HumanEval y 183/257 en MBPP (subconjunto).
- Razonamiento matematico: 265/300 en GSM8K (subconjunto), aunque la aritmetica de fracciones es poco fiable (33/48 en un diagnostico con teacher forcing).
- Conocimiento general: 836/1140 en MMLU (subconjunto de 57 materias), 668/1172 en ARC-Challenge, 615/1000 en HellaSwag y 876/1267 en WinoGrande.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente, orientado a trazado de programas y cadenas, sin documentacion de agentes generales.

## Casos de uso

- Evaluacion de trazado de programas: el modelo puede ejecutar mentalmente programas cortos y devolver el resultado de la ejecucion, gracias a su especializacion en Algo-672 (585/672) y a las mejoras documentadas en recorrido clave-valor y expresiones booleanas.
- Resolucion de cadenas competitivas de razonamiento: util en tareas donde varias cadenas de inferencia compiten y hay que resolver cual es la final; el modelo alcanza 935/960 en Competing chains frente a 481/960 de Qwen3-4B base.
- Recuperacion multi-hop sobre estructuras clave-valor: adecuado para escenarios de consulta encadenada sobre diccionarios o tablas, con 160/160 tanto en v2.2 como en v2.3.
- Investigacion sobre early exit y decodificacion eficiente: el checkpoint documenta la medicion de salida temprana en un harness propio, lo que lo hace util como banco de pruebas para tecnicas de decodificacion.
- Generacion de codigo asistida en pipelines internos: con 118/164 en HumanEval y 183/257 en MBPP es viable como asistente de codigo en tareas cotidianas, siempre que el codigo generado se revise.
- Prototipado de asistentes conversacionales en espanol o multilingue: la plantilla de chat y el modo con etiquetas think permiten construir asistentes de proposito general; no obstante, la cobertura de idiomas no esta documentada.
- Evaluacion comparativa de ajustes selectivos: el modelo sirve como referencia para estudiar el efecto de actualizar menos del 0,5 % de parametros sobre un backbone de 4 B.

## Benchmarks y rendimiento

Los resultados provienen de la model card del proyecto, bajo sus protocolos emparejados. Las tareas algorítmicas usan formatos propios y se interpretan por separado de los benchmarks generales.

| Tarea | Preguntas | Qwen3-4B | ITER-5 v2.2 | ITER-5 v2.3 |
|---|---:|---:|---:|---:|
| Algo-672 (generacion) | 672 | 226 | 586 | 585 |
| Competing chains (finalpair) | 960 | 481 | 926 | 935 |
| Multi-hop lookup | 160 | 27 | 160 | 160 |
| Sealed800 (tareas objetivo) | 560 | 118 | 117 | 134 |
| Transfer-240 | 240 | 19 | 30 | 32 |
| HumanEval | 164 | 115 | 118 | 118 |
| MBPP (subconjunto) | 257 | 182 | 184 | 183 |
| GSM8K (subconjunto) | 300 | 268 | 265 | 265 |
| MMLU (57 materias, subconjunto) | 1140 | 820 | 834 | 836 |
| ARC-Challenge | 1172 | 633 | 683 | 668 |
| HellaSwag (subconjunto) | 1000 | 583 | 610 | 615 |
| WinoGrande | 1267 | 835 | 872 | 876 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8,1 GB solo de pesos, mas overhead de activaciones y contexto; el ejemplo oficial se ejecuta en una NVIDIA Tesla V100.
- GPU recomendadas por gama: NVIDIA Tesla V100 (validada por el autor), A100 o H100 para inferencia con mas margen; en consumer GPU, una RTX 4090 (24 GB) deberia acomodar el modelo en FP16 sin KV cache.
- Sin KV cache ni padding: el ejemplo oficial desactiva `use_cache` y no admite entradas con padding, lo que reduce la eficiencia en generacion autoregresiva larga.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es el unico camino documentado; no hay datos sobre soporte en vLLM, llama.cpp, Ollama o TGI, y la dependencia de codigo Python personalizado complica su integracion en esos motores.
- Latencia y throughput: no disponibles. El autor reporta early exit medido en un harness propio, pero no publica cifras de latencia.
- Cuantizaciones: no documentadas; el unico formato probado es FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Algo-672 | Competing chains | HumanEval | Licencia |
|---|---:|---|---:|---:|---:|---|
| ITER-5 Qwen3-4B Unified v2.3 | 4,05 B | No disponible | 585/672 | 935/960 | 118/164 | Apache 2.0 |
| ITER-5 Qwen3-4B Unified v2.2 | 4,05 B | No disponible | 586/672 | 926/960 | 118/164 | Apache 2.0 (heredada del repositorio) |
| Qwen/Qwen3-4B (base) | 4,05 B | No disponible | 226/672 | 481/960 | 115/164 | Apache 2.0 |

Frente a Qwen3-4B base, ITER-5 v2.3 gana 359 respuestas correctas en Algo-672 y 454 en Competing chains, mientras que las diferencias en HumanEval (+3), MBPP (+1) y GSM8K (-3) no son concluyentes. Frente a ITER-5 v2.2, las mejoras se concentran en Competing chains (+9), Sealed800 (+17), Transfer-240 (+2), MMLU (+2) y WinoGrande (+4), con una caida de 15 puntos en ARC-Challenge y de 1 en Algo-672.

## Limitaciones y advertencias

- La transferencia a formatos no familiares sigue siendo limitada: la branching en Sealed800 puntua 17/80, frente a 22/80 de v2.1.
- La aritmetica de fracciones es poco fiable (33/48 en un diagnostico con teacher forcing).
- Las pequenas diferencias en HumanEval, MBPP y GSM8K no establecen una mejora general del modelo.
- Ocho de 426 prompts de diagnostico coincidian exactamente con prompts de entrenamiento de esta fase; excluyendolos, el resultado baja a 401/418. La verificacion no descarta plantillas similares ni exposicion en fases previas.
- El modelo usa codigo Python personalizado: es obligatorio revisar el codigo del repositorio antes de habilitar `trust_remote_code`.
- No admite entradas con padding ni decodificacion con cache KV, lo que limita su uso en batch y en generacion larga.
- No hay documentacion sobre sesgos, idiomas soportados ni riesgo de alucinacion; el ejemplo oficial esta en ruso, pero la cobertura linguistica no se declara.
- Caracter experimental del checkpoint y ausencia de validacion fuera de los protocolos del proyecto; el codigo generado puede contener errores y debe revisarse.
- Integridad verificable: SHA-256 de `model.safetensors` (8.150.158.388 bytes) es `1547fabaa9377add23300d000fb8e15f626ae163aebee7aee2c544f178a4b347`.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-Unified-v2.3
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
