# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-4bit

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-4bit es una conversión a formato MLX de 4 bits del modelo Inkling-2-Mini, optimizada para ejecución en Apple Silicon. El modelo original lo desarrolla thinkingmachines, y esta versión concreta la publica el usuario fritskarl combinando tres ajustes finos sobre la base: los pesos Lucebox *Fast* (razonamiento más corto), el merge *Unbound v2.1* (elimina la mayoría de los rechazos) y un pulido *Anti-Overthinking* sobre la capa `output.weight`. La arquitectura es de tipo Mixture of Experts (MoE) con aproximadamente 26.400 millones de parámetros totales.

El modelo está pensado para generación de texto y conversación, con capacidad de razonamiento y uso de herramientas. Su atractivo principal es que cabe y funciona a velocidad razonable en un MacBook Pro con Apple Silicon, alcanzando 59,4 tok/s en una configuración medida (oMLX → Splash con el drafter DFlash2), lo que lo hace útil para prototipado local y agentes de código sin depender de GPU dedicada.

Es importante señalar que el propio autor marca esta versión como obsoleta: en pruebas con un agente de código (pi) el modelo entró en un bucle de llamadas a herramientas (286 llamadas idénticas) en una de dos ejecuciones y se detuvo a mitad de tarea en la otra. Recomienda usar las builds v3 + Fast + pi en su lugar. Los archivos se mantienen por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; runtime `inkling2_loop` |
| Parametros totales | 26.388.641.280 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion recomendada `max_context_window`) |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base GGUF usa IQ4_NL; tambien existen variantes 8-bit e IQ3_M en el ecosistema |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una variante MoE de Inkling-2-Mini, con unos 26,4 mil millones de parámetros totales, convertida a MLX de 4 bits para Apple Silicon. Sobre la base original se aplicaron tres capas de ajuste: los pesos *Fast* de Lucebox, orientados a reducir la longitud del razonamiento; el merge *Unbound v2.1*, que elimina la mayoría de los rechazos; y un ajuste *Anti-Overthinking* sobre la capa `output.weight`. El resultado mantiene las tres partes del finetune de origen.

El autor no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, ni si hubo RLHF o DPO en el modelo base. Sí documenta innovaciones en el runtime: decodificación especulativa mediante el drafter DFlash2 (que acepta entre 3,4 y 4,8 tokens por ciclo de borrador), un drafter alternativo DSpark MTP (que no aporta mejora en el motor propio de oMLX para este finetune) y la técnica LoopCD de oMLX 0,8,4 (que resultó más lenta y alargó el razonamiento un 35 % en las pruebas). También soporta caché de prompt persistente.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento con niveles de esfuerzo configurables (`high` por defecto, `low` también funcional), con etiquetas think para el modo de pensamiento.
- Generación de código: en pruebas resolvió un proyecto Python con tres bugs en 3 de 3 ejecuciones por nivel de razonamiento.
- Uso de herramientas y function calling, con soporte para agentes multi-paso (aunque con los problemas de bucle documentados).
- Capacidad de seguir instrucciones de forma literal, lo que el autor señala como una limitación en algunos flujos.
- Modelo sin censura (*uncensored*): el merge Unbound elimina la mayoría de los rechazos.
- Multilingüe: no hay información disponible sobre idiomas concretos.
- Caché de prompt persistente para reutilizar prefijos largos (por ejemplo, un system prompt de 9,1K tokens reutilizado en 9.088/9.100 tokens).

## Casos de uso

- Prototipado local de agentes de código en Apple Silicon: con 59,4 tok/s en un M3 Max y soporte de tool calling, permite iterar sobre tareas de programación sin GPU dedicada, usando oMLX o Splash como motor.
- Asistente de conversación con contexto largo: la ventana de 131K tokens permite mantener conversaciones extensas o procesar documentos largos en una sola sesión.
- Generación de código en pipelines de desarrollo: puede integrarse en flujos de CI/CD para generar funciones y tests, aunque el autor advierte de que conviene vigilar los bucles de llamadas a herramientas.
- Experimentación con modelos sin censura: útil en investigación sobre alineación, filtrado y comportamiento de rechazo, dado que el merge Unbound elimina la mayoría de las negativas.
- Evaluación de técnicas de decodificación especulativa: sirve como banco de pruebas para comparar DFlash2, DSpark MTP y LoopCD en hardware Apple.
- Automatización de tareas con razonamiento corto: el ajuste *Fast* reduce la longitud del razonamiento, adecuado para tareas donde la latencia importa más que la profundidad de análisis.
- Reproducción de experimentos: los archivos se mantienen para reproducibilidad, útil para replicar los resultados de velocidad y calidad del autor.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y una prueba de cordura de 12 preguntas en un MacBook Pro M3 Max (GPU de 40 núcleos, 128 GB de memoria unificada, 400 GB/s). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Motor y modelo | Generación (tok/s) | Set de 12 preguntas | Tokens de razonamiento |
|---|---:|---:|---:|
| oMLX 0.8.4 → Splash 1.7.3, este MLX 4-bit + DFlash2 | 59,4 | 12/12 | 641 |
| Splash 1.7.3, GGUF IQ4_NL de origen + DFlash2 | 50,7 | 12/12 | 642 |
| Splash 1.7.3, GGUF IQ4_NL-16GB + DFlash2 | 50,9 | 12/12 | 693 |
| oMLX 0.8.4 motor propio, este modelo, DSpark MTP activado | 38,2 | 12/12 | 568 |
| oMLX 0.8.4 motor propio, este modelo, DSpark MTP desactivado | 38,9 | 12/12 | 568 |
| oMLX 0.8.4 motor propio, este modelo, MTP + LoopCD | 32,5 | 12/12 | 774 |

En la prueba con el agente pi (proyecto Python con tres bugs, 3 ejecuciones por nivel), a esfuerzo `low` resolvió 3/3 con 0 llamadas repetidas y aproximadamente la mitad de pensamiento (13 s frente a 18 s por tarea); a esfuerzo `high` también 3/3 con 0 llamadas repetidas. La caché de prompt con pi reutilizó 9.088/9.100 tokens, con primer token en 0,06 s frente a 14,6 s en frío.

## Requisitos de hardware

- VRAM/memoria: al ser un modelo de ~26,4 mil millones de parámetros en 4 bits, el repositorio ocupa 16,9 GB; se necesita memoria unificada suficiente para pesos, caché KV y overhead del runtime (el autor lo probó con 128 GB, pero el tamaño de pesos sugiere que 24-32 GB podrían ser el mínimo práctico).
- GPU recomendadas: Apple Silicon (probado en M3 Max con GPU de 40 núcleos). Para GGUF equivalente en el ecosistema, el autor menciona GPUs de 16 GB con la variante IQ3_M.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada; en GPU dedicada, la variante GGUF IQ3_M está pensada para 16 GB.
- Opciones de despliegue: oMLX (con Splash como motor externo recomendado), Splash ≥ 1.7.3, llama.cpp para las variantes GGUF.
- Latencia y throughput: 59,4 tok/s con oMLX → Splash + DFlash2; 38,2-38,9 tok/s con el motor propio de oMLX; 32,5 tok/s con LoopCD. Primer token desde caché en 0,06 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit) | ~26,4 mil M | 131.072 | 59,4 tok/s (M3 Max, Splash) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e | no disponible | no disponible | sin bucles en 8 ejecuciones, 3,9 min de media | no disponible | Hugging Face (recomendado por el autor) |
| Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF | no disponible | no disponible | para llama.cpp / GPUs de 16 GB | no disponible | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo linaje que el autor menciona; no hay datos de benchmarks frente a modelos de otras familias en la información disponible.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor: recomienda migrar a las builds v3 + Fast + pi.
- En pruebas con el agente pi entró en bucle de llamadas a herramientas (286 llamadas idénticas) en una de dos ejecuciones y se detuvo a mitad de tarea en la otra.
- Usuarios reportaron que toma las instrucciones de forma demasiado literal y repite llamadas a herramientas.
- Modelo sin censura: el merge Unbound elimina la mayoría de los rechazos; el usuario es responsable del filtrado en su aplicación.
- Pruebas limitadas: una sola persona, un solo MacBook Pro M3 Max, un set de 12 preguntas y un benchmark corto de velocidad.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el carácter sin censura puede requerir controles adicionales en producción.
- El ajuste LoopCD fue más lento y alargó el razonamiento un 35 %; el DSpark MTP no aportó mejora en el motor propio de oMLX.
- Una pérdida de caché a 128K implica minutos de re-prefill.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-MLX-4bit
- Modelo base GGUF: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante recomendada Apple Silicon: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Variante recomendada llama.cpp: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
- Variante IQ4_NL-16GB: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- oMLX: https://github.com/jundot/omlx
- Splash: https://github.com/incoai/splash
