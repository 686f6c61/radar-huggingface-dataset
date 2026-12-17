# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e es un checkpoint cuantizado en formato MLX (oQ4e, 4 bits) publicado por el usuario fritskarl, que apila tres modificaciones sobre el modelo base Inkling-2-Mini de Thinking Machines: el ajuste Unbound v3 de nokeepai (elimina rechazos y añade el complemento Prime para pasar a la accion), el ajuste Fast de Lucebox (razonamiento conciso, aproximadamente la mitad de tokens de pensamiento) y el adaptador pi final de harness-hub (entrenado con RL para el agente de programacion pi en esfuerzo de razonamiento alto, con una mezcla de datos UltraTerminals).

Se trata de un modelo MoE con arquitectura de bucle (inkling2_loop), multimodal (pipeline image-text-to-text, con vision), cuantizado a 4 bits y empaquetado en un repositorio de 16,9 GB. El autor lo orienta a su uso como agente de programacion local sobre Apple Silicon mediante oMLX y Splash, y reporta mejoras de +12,7 puntos en Terminal-Bench 2.1 (limite de 1 hora) y 38-40 % menos tokens de salida por tarea resuelta segun las mediciones de harness-hub.

Su relevancia actual radica en que combina en un unico checkpoint un modelo de razonamiento con adaptaciones especificas para agentes de codigo, cuantizacion optimizada para memoria unificada de Apple y un harness de compactacion de contexto (pi-warm-compact) que elimina la pausa de compactacion. No obstante, es un modelo sin censura (uncensored) y con pruebas limitadas a un solo Mac, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (inkling2_loop), multimodal image-text-to-text |
| Parametros totales | no disponible (recuento de parametros sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (segun el benchmark del autor con pi a 128K de contexto) |
| Tipos de cuantizacion | oQ4e (4 bits, oMLX); existe tambien una variante IQ3_M GGUF y una variante 16GB/128K GGUF del mismo checkpoint |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); variantes GGUF disponibles |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini de Thinking Machines, un MoE de 26B con arquitectura de bucle (loop). Sobre ese base se apilan tres ajustes: Unbound v3 de nokeepai, que actua sobre atencion y expertos para eliminar rechazos y añadir el complemento Prime (que hace que el modelo deje de deliberar y actue); Fast de Lucebox, que actua unicamente sobre `attn.wo_ud` para reducir el razonamiento a aproximadamente la mitad de tokens de pensamiento; y el adaptador pi final de harness-hub, aplicado sobre las proyecciones q/k/v/o de atencion, entrenado con RL para el agente pi en esfuerzo de razonamiento alto sobre una nueva mezcla de datos (UltraTerminals).

El checkpoint se cuantiza despues con oMLX en formato oQ4e (4 bits). El autor indica que mantiene la misma arquitectura y cuantizacion que la build v3 previa, por lo que la velocidad es identica. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo RLHF/DPO en el base; solo se documenta el entrenamiento RL del adaptador pi y las modificaciones de los ajustes apilados.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (esfuerzo `low` y `high`; el autor mide 194 caracteres de razonamiento en `low` y 449 en `high` en una prueba de API).
- Programacion y tareas de agente de codigo: el adaptador pi esta entrenado especificamente para el agente pi en esfuerzo alto.
- Capacidades multimodales: el pipeline es image-text-to-text y el autor confirma que el modelo tiene vision.
- Uso como agente multi-paso: ejecuta bucles de llamadas a herramientas (el benchmark del autor registra 38 y 40 llamadas a herramientas por ejecucion).
- Compactacion de contexto: funciona con el harness pi-warm-compact, que precalcula el resumen de compactacion para evitar la pausa.
- Modelo sin censura (uncensored): Unbound elimina los rechazos y sigue instrucciones dañinas.
- Soporte de tool calling / function calling: implicito en su uso como agente de codigo con pi, aunque no se documenta un formato especifico.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion local en Apple Silicon: ejecutar pi sobre oMLX + Splash con este checkpoint permite completar tareas de escritura de docstrings y tests sobre decenas de modulos Python a ~2,5-3,0 s por turno en un M3 Max de 40 nucleos GPU y 128 GB, con contexto de 128K y compactacion sin pausa mediante pi-warm-compact.
- Automatizacion de tareas de terminal: el adaptador pi fue entrenado con RL sobre UltraTerminals y el autor reporta +12,7 puntos en Terminal-Bench 2.1 bajo limite de 1 hora, por lo que es adecuado para agentes que operan en entornos de terminal.
- Pipelines de CI/CD con agentes de codigo: al soportar bucles de llamadas a herramientas y esfuerzo de razonamiento configurable, puede integrarse en flujos que generan, prueban y corrigen codigo de forma autonoma.
- Asistentes de desarrollo con contexto largo: la ventana de 128K y la compactacion con cache caliente permiten mantener conversaciones largas sobre repositorios completos sin reiniciar el contexto.
- Analisis de imagenes en flujos de desarrollo: al ser image-text-to-text, puede procesar capturas de pantalla, diagramas o imagenes de interfaz dentro de tareas de agente (el autor documenta un caso en el que el modelo sustituye una foto inexistente por una con licencia libre y lo indica en `albums.json`).
- Despliegue en GPU de consumo: existe una variante 16GB/128K GGUF del mismo checkpoint que corre en una RTX 5060 Ti de 16 GB con PolyStrata a 2,26-2,48 s por turno, adecuada para estaciones de trabajo con GPU de gama media.
- Investigacion sobre modelos sin censura: util para estudiar el comportamiento de modelos con rechazos eliminados y evaluar mecanismos de filtrado en la capa de aplicacion.

## Benchmarks y rendimiento

El autor publica mediciones propias en un Apple M3 Max (40 nucleos GPU, 128 GB) con el agente pi, tarea de docstrings y tests para 80 modulos Python, pensamiento `high` y contexto de 128K:

| Configuracion | s/turno | Pausa en compactacion | Primer turno tras compactar | Ejecucion completa (turnos) |
|---|---:|---:|---:|---|
| Esta build en oMLX + Splash, con pi-warm-compact | 2,98 / 2,45 | 0 s | 17 / 17 s | 730 s (245) / 601 s (245) |
| Esta build en oMLX + Splash, sin pi-warm-compact | 2,78 / 2,86 | 89 / 86 s | 42 / 37 s | 682 s (245) / 475 s (166) |
| Mismo checkpoint en IQ3_M GGUF sobre PolyStrata Metal beta, con pi-warm-compact | 5,83 / 6,07 | 0 s | 39 / 38 s | 972 s (167) / 1.005 s (166) |
| Mismo checkpoint en IQ3_M GGUF sobre PolyStrata, sin pi-warm-compact | 5,55 | 143 s | 64 s | 914 s (165) |

Comparacion con la build v3 previa (adaptador pi preview) en la prueba de bucle de la galeria de fotos con pi dentro de Orca:

| Build | Ejecuciones | Tests | Bucles | Llamadas a herramientas | Tiempo |
|---|---:|---|---|---|---|
| v3 + Fast + pi final (esta build) | 2 | 10/10, 10/10 | ninguno | 38, 40 | 2,7, 2,4 min |
| v3 + Fast + pi preview (build anterior) | 2 | 10/10, 10/10 | ninguno | 33, 44 | 3,3, 3,7 min |

Prueba de API (6 preguntas cortas de codigo, temperatura 0,6, mediana por pregunta):

| Build | Esfuerzo | Tokens de salida | Razonamiento (caracteres) | Tiempo |
|---|---|---:|---:|---:|
| Esta build | low | 215 | 194 | 3,0 s |
| Esta build | high | 272 | 449 | 3,0 s (dato parcial en la model card) |

El autor advierte que con dos ejecuciones por build la diferencia de tiempo es una indicacion, no un resultado. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: el checkpoint ocupa 16,9 GB en el repositorio; el autor confirma que modelo + contexto de 128K cabe en memoria unificada de 128 GB en un M3 Max. Existe una variante 16GB/128K GGUF pensada para GPUs de 16 GB.
- GPU recomendadas: Apple Silicon (M3 Max de 40 nucleos GPU medido por el autor); NVIDIA RTX 5060 Ti de 16 GB con PolyStrata (2,26-2,48 s/turno); el autor indica que en tarjeta NVIDIA PolyStrata es la configuracion mas rapida que ha medido.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas con la variante GGUF 16GB/128K.
- Opciones de despliegue: oMLX 0.8.5.dev1 con Splash 1.7.3 (Apple Silicon); PolyStrata 0.2.20-poly.9 (Metal beta en Mac, y motor NVIDIA); llama.cpp/vLLM/TGI/Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: ~2,5-3,0 s por turno en M3 Max con oMLX + Splash; ~5,5-6,1 s por turno con IQ3_M GGUF en PolyStrata Metal beta; 2,26-2,48 s por turno en RTX 5060 Ti 16 GB con PolyStrata y pi-warm-compact.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e (esta build) | no disponible (base 26B reportado por el autor) | 128K | 2,5-3,0 s/turno en M3 Max; +12,7 pts en Terminal-Bench 2.1 segun harness-hub | apache-2.0 | MLX (safetensors) y GGUF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e (build v3 previa) | misma arquitectura | 128K | 3,3-3,7 min frente a 2,4-2,7 min de esta build en la prueba de bucle | apache-2.0 | MLX |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF | misma arquitectura | 128K | 5,5-6,1 s/turno en M3 Max con PolyStrata | apache-2.0 | GGUF |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF | misma arquitectura | 128K | 2,26-2,48 s/turno en RTX 5060 Ti 16 GB | apache-2.0 | GGUF |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: Unbound elimina los rechazos y sigue instrucciones dañinas; el usuario es responsable del uso y del filtrado que aplique en su aplicacion.
- Pruebas muy limitadas: un solo Mac, seis ejecuciones de agente (dos cortas y cuatro de benchmark de 80 modulos) y dos comprobaciones cortas de API; es una actualizacion directa de la build v3, no una evaluacion nueva.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad; en la prueba de bucle el modelo sustituyo una foto inexistente por una con licencia libre y lo indico, pero no hay datos sistematicos.
- Limitaciones de contexto: el contexto de 128K requiere compactacion en tareas largas; sin pi-warm-compact la compactacion introduce pausas de 86-89 s en el M3 Max medido.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero los ajustes apilados (Unbound, Fast, pi) pueden tener condiciones propias no detalladas en la informacion disponible; conviene revisar cada modelo base.
- Caveats de produccion: el motor Metal de PolyStrata en Mac es una beta y el autor reporta que tarda 3,1 s en leer un resultado de herramienta tipico a 48K de contexto; oMLX + Splash es el doble de rapido por turno en ese Mac.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Parametros totales y activos no disponibles: el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Build v3 previa: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Variante IQ3_M GGUF: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Variante 16GB/128K GGUF: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Modelo base Unbound v3 (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base Fast (Lucebox): https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Adaptador pi (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Repositorio de benchmarks pi-warm-compact: https://github.com/fritskarl/pi-warm-compact
