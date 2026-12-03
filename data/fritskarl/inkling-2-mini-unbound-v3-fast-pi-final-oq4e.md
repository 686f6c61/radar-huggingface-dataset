# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e es una cuantización de 4 bits en formato MLX de un modelo de lenguaje de tipo mezcla de expertos (MoE) con capacidades de visión, derivado de la familia Inkling-2-Mini de Thinking Machines. El checkpoint apila tres modificaciones publicadas sobre la base de 26B: Unbound v3 de nokeepai (eliminación de rechazos y modo Prime de acción directa), Fast de Lucebox (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento) y el adaptador pi final de harness-hub, entrenado con RL para el agente de programación pi con esfuerzo de razonamiento alto. La cuantización la realiza fritskarl mediante oMLX con el esquema oQ4e.

El modelo resuelve el despliegue local de un agente de programación en Apple Silicon: ocupa 16 GB, conserva la visión y mantiene la misma velocidad que la build v3 previa. Su orientación es explícitamente práctica (ejecución de tareas de agente sobre repositorios, generación de tests y docstrings, uso de herramientas), y está pensado para ejecutarse en memoria unificada de un Mac con GPU integrada.

Es relevante ahora porque demuestra un patrón de composición de adaptadores sobre un MoE de 26B que cabe en hardware de consumo, con métricas publicadas de velocidad por turno (s/turn) y de reducción de tokens de salida. La licencia es Apache 2.0, aunque el modelo está marcado como sin censura y con pruebas limitadas a una única máquina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con bucle (inkling2_loop), transformer con visión |
| Parámetros totales | 26.388.646.400 (26,4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K (usado en las pruebas del autor) |
| Tipos de cuantización | 4 bits (oQ4e de oMLX); existe también IQ3_M GGUF y una variante 16 GB / 128K GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en variantes separadas |

## Arquitectura y entrenamiento

La base es un transformer MoE con mecanismo de bucle (loop) de Thinking Machines, de 26,4B parámetros totales. Sobre esa base se apilan tres adaptadores: Unbound v3 actúa sobre atención y expertos y elimina los rechazos, con un complemento Prime que reduce la deliberación; Fast actúa únicamente sobre `attn.wo_ud` y recorta el razonamiento a aproximadamente la mitad de tokens; el adaptador pi final se aplica sobre las proyecciones q/k/v/o de atención y fue entrenado con RL para el agente pi con esfuerzo alto sobre una mezcla de datos nueva denominada UltraTerminals.

No se dispone de datos sobre el número de tokens de entrenamiento de la base, la composición del dataset original ni los detalles del proceso de alineación (RLHF/DPO) de Thinking Machines. El autor reporta que harness-hub midió +12,7 puntos en Terminal-Bench 2.1 bajo un límite de una hora y entre un 38 y un 40 % menos de tokens de salida por tarea resuelta con el adaptador pi. La cuantización oQ4e de oMLX produce un checkpoint de 16,9 GB en el repositorio.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (esfuerzo bajo y alto).
- Programación y uso de agentes: ejecución de tareas multi-paso con llamadas a herramientas en el agente pi.
- Generación de docstrings y tests sobre módulos Python, verificado en el benchmark del autor (80 módulos).
- Comprensión de imágenes: pipeline image-text-to-text, con visión conservada tras la cuantización.
- Razonamiento conciso gracias al adaptador Fast (menos tokens de pensamiento).
- Modo Prime de Unbound: reduce la deliberación y pasa a la acción.
- Soporte de contexto largo de hasta 128K, con compactación de conversación en el agente.
- Capacidades multilingües: no disponible.
- Modelo sin censura: sigue instrucciones dañinas y elimina rechazos.

## Casos de uso

- Agente de programación local: ejecutar pi u otro agente sobre un repositorio en un Mac con memoria unificada, aprovechando los 128K de contexto y la compactación para tareas de varias horas.
- Generación de tests y docstrings: recorrer módulos Python y producir documentación y pruebas ejecutables, como en el benchmark de 80 módulos del autor.
- Automatización de terminal: tareas de agente con esfuerzo alto y adaptador entrenado en Terminal-Bench, adecuado para pipelines de CI/CD que requieran ejecución de comandos y verificación.
- Asistente de código con imagen: analizar capturas de interfaz o diagramas junto con el código mediante la capacidad de visión.
- Prototipado rápido en Apple Silicon: desplegar un MoE de 26B en 16 GB con MLX y oMLX, sin GPU dedicada.
- Investigación sobre alineación y seguridad: estudiar el comportamiento de un modelo sin censura en entornos controlados, con el filtrado que la aplicación requiera.
- Evaluación de composición de adaptadores: comparar el efecto de Unbound, Fast y pi sobre la misma base para estudiar transferencia entre adaptadores.

## Benchmarks y rendimiento

Datos publicados por el autor en su model card (Apple M3 Max, 40-core GPU, 128 GB):

| Setup | s/turn | Pausa en compactación | Primer turno tras compactar | Ejecución completa (turnos) |
|---|---:|---:|---:|---|
| Esta build en oMLX + Splash, con pi-warm-compact | 2,98 / 2,45 | 0 s | 17 / 17 s | 730 s (245) / 601 s (245) |
| Esta build en oMLX + Splash, sin pi-warm-compact | 2,78 / 2,86 | 89 / 86 s | 42 / 37 s | 682 s (245) / 475 s (166) |
| Mismo checkpoint en IQ3_M GGUF (PolyStrata Metal beta), con pi-warm-compact | 5,83 / 6,07 | 0 s | 39 / 38 s | 972 s (167) / 1.005 s (166) |
| Mismo checkpoint en IQ3_M GGUF (PolyStrata Metal beta), sin pi-warm-compact | 5,55 | 143 s | 64 s | 914 s (165) |

Comparativa de builds en la tarea de agente (photo-gallery loop test):

| Build | Ejecuciones | Tests | Bucles | Llamadas a herramientas | Tiempo |
|---|---:|---|---|---|---|
| v3 + Fast + pi final (esta build) | 2 | 10/10, 10/10 | ninguno | 38, 40 | 2,7, 2,4 min |
| v3 + Fast + pi preview (build anterior) | 2 | 10/10, 10/10 | ninguno | 33, 44 | 3,3, 3,7 min |

Comprobación de API (6 preguntas cortas de código, temperatura 0,6, mediana por pregunta): esfuerzo bajo, 215 tokens de salida, 194 caracteres de razonamiento, 3,0 s; esfuerzo alto, 272 tokens de salida, 449 caracteres de razonamiento, tiempo no disponible en el extracto. El autor advierte que la diferencia de tiempo entre builds es indicativa, no concluyente, con dos ejecuciones cada una. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 16,9 GB de pesos en el repositorio; el autor indica que el modelo más 128K de contexto cabe en memoria unificada de un Mac de 128 GB.
- Apple Silicon: probado en M3 Max de 40 núcleos GPU y 128 GB con oMLX 0.8.5.dev1 y Splash 1.7.3.
- GPU NVIDIA: una RTX 5060 Ti de 16 GB ejecuta el checkpoint como GGUF 16 GB / 128K en PolyStrata a 2,26–2,48 s/turn con pi-warm-compact.
- Cabe en GPU de consumo con 16 GB o más en formato GGUF; en MLX requiere memoria unificada de Apple Silicon.
- Opciones de despliegue: oMLX + Splash (MLX), PolyStrata (Metal y NVIDIA), llama.cpp/GGUF mediante las variantes publicadas.
- Latencia: entre 2,45 y 2,98 s/turn en M3 Max con oMLX + Splash; entre 5,55 y 6,07 s/turn con IQ3_M GGUF en PolyStrata Metal beta; 2,26–2,48 s/turn en RTX 5060 Ti con GGUF 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ4e MLX) | 26,4B MoE | 128K | safetensors MLX | Apache 2.0 | Sin censura, visión, adaptador pi final |
| Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e | 26,4B MoE | 128K | safetensors MLX | Apache 2.0 | Build previa con adaptador pi preview |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF | 26,4B MoE | 128K | GGUF IQ3_M | Apache 2.0 | Mismo checkpoint en 3 bits, más lento en Metal |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF | 26,4B MoE | 128K | GGUF | Apache 2.0 | Variante para GPU de 16 GB |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: Unbound elimina los rechazos y sigue instrucciones dañinas; la responsabilidad de filtrado recae en la aplicación.
- Pruebas limitadas: una sola máquina, seis ejecuciones de agente y dos comprobaciones cortas de API; es una actualización directa de la build v3, no una evaluación nueva.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Diferencias de tiempo entre builds basadas en dos ejecuciones: no son concluyentes estadísticamente.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- El rendimiento depende fuertemente del motor: PolyStrata Metal es beta y el autor reporta que oMLX + Splash es el doble de rápido por turno en su Mac.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de plataformas o requisitos legales según el contexto.
- La cuantización de 4 bits puede degradar capacidades frente a los pesos originales; no se publican comparativas de calidad con la base sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Build previa (pi preview): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Variante IQ3_M GGUF: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Variante 16 GB / 128K GGUF: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Unbound v3 (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Fast (Lucebox): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Base Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Benchmark pi-warm-compact: https://github.com/fritskarl/pi-warm-compact
