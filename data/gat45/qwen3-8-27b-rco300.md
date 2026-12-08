# gat45/Qwen3.8-27B-RCO300

## Resumen

Qwen3.8-27B-RCO300 es una cuantización GGUF de precisión mixta del checkpoint comunitario `mrfakename/Qwen3.8-27B-abliterated`, un derivado de Qwen3.8-27B con ablación direccional de los mecanismos de rechazo. Lo publica el usuario `gat45` bajo licencia Apache-2.0 y está pensado exclusivamente para inferencia local con llama.cpp en una GPU de 12 GiB. No es un modelo nuevo ni un preentrenamiento: es un artefacto de cuantización sobre un linaje existente.

La innovación del release es RCO300, una asignación de tipos GGML tensor a tensor que reserva más bits para determinadas familias de tensores FFN y comprime otras, con un resultado de aproximadamente 3,071 bits por peso y un fichero de 10.001,90 MiB. El autor documenta el proceso con informes de cartografía de 866 tensores, intervalos de confianza, KLD frente a Q8_0 y una campaña de cierre sobre 25.500 posiciones evaluadas.

Es relevante ahora porque demuestra una vía práctica para ejecutar un modelo de 27.320 millones de parámetros con arquitectura híbrida (Gated DeltaNet y atención completa) en hardware de consumo, a costa de asumir que el resultado es un build experimental de investigación y no una release estable verificada de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 bloques de decodificador, 48 de Gated DeltaNet y 16 de atención completa (patrón 3:1) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens según la arquitectura base; no validado en esta cuantización |
| Tipos de cuantización | GGUF de precisión mixta RCO300 (~3,071 BPW); no es Q3_K uniforme |
| Idiomas soportados | inglés, francés, chino (según etiquetas del autor); cobertura real no evaluada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`RCO300.gguf`, 10.487.755.456 bytes) |

## Arquitectura y entrenamiento

La arquitectura registrada por el proyecto corresponde a un decodificador híbrido de 64 bloques: 48 bloques Gated DeltaNet intercalados con 16 bloques de atención completa en proporción 3:1. Emplea 24 cabezas de consulta, 4 cabezas KV y dimensión de cabeza 256. El inventario GGUF contiene 866 nombres de tensor, con una zona separada `blk.64` de 15 tensores asociada a MTP (multi-token prediction). El flujo de cuantización fusiona nombres emparejados (`attn_qkv` + `attn_gate`, `ssm_alpha` + `ssm_beta`) hasta una lista de 770 entradas, que no equivale al número físico de tensores del fichero.

No hay entrenamiento nuevo en este release: se parte del checkpoint BF16 de `mrfakename/Qwen3.8-27B-abliterated` y se aplica cuantización GGUF con matriz de importancia (`imatrix_27b_fused.gguf`). El protocolo prohíbe recuantizar desde un GGUF ya cuantizado. La evaluación usa WikiText-2 test, 100 fragmentos, contexto 512, batch 2048 y `-ngl 40`, con Q8_0 como referencia de logits, 25.500 posiciones puntuadas y llama.cpp b12803 sobre CUDA 12.4. El objetivo de ranking con conciencia de cola es `J = mean_KLD + 0,5 × CVaR99.9`, que separa el comportamiento medio del peor percentil de posiciones. No se documentan datos de RLHF, DPO ni composición del corpus de preentrenamiento en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, francés y chino según las etiquetas declaradas.
- Razonamiento de múltiples pasos y respuesta a instrucciones, heredado de Qwen3.8-27B.
- Generación de código y matemáticas: capacidad del modelo base, no reevaluada en esta cuantización.
- Tool calling y function calling: presumiblemente soportado por el modelo base; no verificado en el artefacto RCO300.
- Comportamiento de agente y razonamiento multi-turno: depende del linaje base, sin pruebas específicas publicadas.
- Modo de pensamiento (etiquetas think): no confirmado para esta build.
- Visión: explícitamente no validada en este release; no asumir entrada de imagen.
- Ablación direccional: reduce los rechazos del modelo original, lo que cambia el perfil de respuesta.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 12 GiB: el build está dimensionado para caber con un pico de VRAM reportado de 11.215 MiB, incluyendo buffers y KV, lo que permite ejecutar un modelo de 27B en hardware de consumo.
- Prototipado de asistentes conversacionales multilingües: cubre inglés, francés y chino en una sola instancia local, útil para equipos que necesitan privacidad de datos sin depender de API.
- Investigación sobre cuantización: los informes de cartografía, KLD y CVaR99.9 permiten reproducir y auditar la asignación tensor a tensor, útil para estudiar el impacto de la precisión mixta en la calidad.
- Evaluación de ablación y seguridad: sirve para comparar el comportamiento de un modelo abliterado frente a su versión original en tareas de filtrado de contenido y análisis de sesgos.
- Generación de código en entornos aislados: al ejecutarse con llama.cpp sin telemetría, encaja en pipelines de desarrollo con requisitos de confidencialidad.
- Fine-tuning ligero o adaptación con LoRA sobre el modelo base abliterado, usando este GGUF solo para validación rápida antes de entrenar en BF16.
- Docencia y experimentación con arquitecturas híbridas SSM/atención: el patrón 3:1 de Gated DeltaNet y atención completa es un caso de estudio práctico para comparar latencia y memoria frente a transformers puros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son métricas internas de cuantización del proyecto:

| Métrica | Valor registrado |
|---|---|
| Tamaño del GGUF | 10.001,90 MiB |
| Bytes efectivos de tensores (suma GGML) | 9.991,42 MiB |
| Bits por peso efectivos | ~3,071 BPW |
| Pesos en CUDA | 9.603,04 MiB |
| `token_embd` mapeado en CPU | 388,38 MiB |
| Pico de VRAM con `ngl=70` | 11.215 MiB |
| Buffers + overhead KV en esa ejecución | 1.611,96 MiB |
| Margen bajo presupuesto de 11,6 GiB | 663,4 MiB |
| Posiciones puntuadas en campaña KLD | 25.500 |
| Referencia KLD | Q8_0 |

## Requisitos de hardware

- VRAM estimada: ~11,2 GiB de pico con `ngl=70`, incluyendo buffers y KV; los pesos en CUDA suman 9.603 MiB.
- GPU recomendadas: RTX 4090 (24 GiB), RTX 4080 (16 GiB), RTX 4070 Ti Super (16 GiB); en 12 GiB encaja con el margen reportado de 663 MiB bajo el presupuesto del proyecto.
- Cabe en GPU de consumo de 12 GiB, pero con `token_embd` (388,38 MiB) mapeado en CPU: no es residencia completa en GPU de todos los pesos.
- El override `-ot token_embd.weight=CUDA0` no anula la evidencia de colocación observada según el autor.
- Opciones de despliegue: llama.cpp (runtime validado, b12803, CUDA 12.4); compatible con endpoints según etiquetas, pero sin pruebas publicadas en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; no se publican tokens por segundo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-RCO300 (este) | 27,32B | hasta 262.144 (no validado) | GGUF mixto ~3,071 BPW | Apache-2.0 | Hugging Face, 593 descargas |
| mrfakename/Qwen3.8-27B-abliterated | 27,32B | hasta 262.144 | BF16 (checkpoint fuente) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27,32B | hasta 262.144 | BF16 y cuantizaciones oficiales | Apache-2.0 | Hugging Face |

La comparación con alternativas de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Build experimental de investigación: las cifras proceden del repositorio del autor y sus campañas internas, no de benchmarks independientes.
- Verificar el SHA-256 (`706ee3ecbe28d98510c213d627b54138929de915712c356d2a063f3283433fc8`) y la configuración exacta antes de tratarlo como release final.
- No es residencia completa en GPU: 388,38 MiB de `token_embd` quedan mapeados en CPU, lo que puede afectar a la latencia en el primer token.
- El contexto de 262.144 tokens es una propiedad de la arquitectura base, no una garantía de que esta cuantización mantenga throughput o calidad a esa longitud; las pruebas cubren contextos más cortos.
- Visión no validada: no asumir entrada de imagen ni codificador visual funcional.
- Modelo abliterado: la ablación direccional altera el perfil de rechazo y puede aumentar la probabilidad de respuestas no filtradas; requiere evaluación de seguridad propia antes de producción.
- Riesgo de alucinación inherente al modelo base, no medido en esta cuantización.
- Idiomas declarados (inglés, francés, chino) sin evaluación de cobertura real; el castellano no está listado.
- Licencia Apache-2.0 permite uso comercial, pero deben preservarse los avisos upstream y verificar la revisión exacta del checkpoint fuente.
- La recuantización desde GGUF ya cuantizado está prohibida por el protocolo del proyecto; partir siempre del BF16 fuente.

## Enlaces

- Hugging Face: https://huggingface.co/gat45/Qwen3.8-27B-RCO300
- Modelo base inmediato: https://huggingface.co/mrfakename/Qwen3.8-27B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de investigación del autor (privado según la model card): `gat45/27b`
