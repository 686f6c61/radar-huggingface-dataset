# Karl28/CodeAnything-Qwen3.5-9B-SFT

## Resumen
CodeAnything-Qwen3.5-9B-SFT es un ajuste fino supervisado de Qwen/Qwen3.5-9B, un modelo multimodal de 9.000 millones de parametros que acepta imagenes y texto como entrada y genera texto, desarrollado por el usuario Karl28 para su harness de agente Code Anything. El modelo combina las capacidades vision-lenguaje del checkpoint base con un entrenamiento específico para generar, ejecutar, verificar y revisar codigo dentro de un bucle de agente automatizado.

El ajuste se realizo sobre 2.898 turnos objetivo durante tres epocas, actualizando todos los parametros (full fine-tuning), y el autor reporta 42,76 de promedio y 48,77 de puntuacion global en siete benchmarks, con una mejora de 8,66 puntos sobre el checkpoint base usando el mismo harness. Es relevante para quien busque un modelo ligero de tarea especifica que actue como agente de programacion con capacidades de imagen dentro de un entorno verdaderamente open source (licencia Apache 2.0).

El checkpoint ocupa 18,8 GB en Hugging Face, se distribuye en formato safetensors (cuatro shards) junto con el tokenizador y el procesador multimodal, y esta optimizado para servirse con vLLM usando el parser de razonamiento de Qwen3, con soporte de etiquetas think en el razonamiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tuning completo sobre Qwen3.5-9B |
| Parametros totales | 9B (según el nombre del checkpoint; el repo no detalla recuento verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se menciona soporte de cuantizacion via vLLM pero sin tipos listados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards), tokenizador y procesador multimodal incluidos |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer multimodal de Qwen3.5-9B, con un procesador de imagen-texto integrado. Se ha aplicado un ajuste fino supervisado de parametros completos durante 3 epocas sobre 2.898 turnos objetivo (target turns): cada turno contiene el historial disponible para el modelo cuando eligio su siguiente accion, y solo el turno actual contribuye a la función de perdida. Esta formulacion de mascara de perdida orientada a turnos es clave para un agente que debe aprender a elegir acciones de forma consistente en contextos de historial largo.

Los pesos publicados corresponden al final de la epoca 3. El autor entreno el modelo para el harness Code Anything, que incluye ejecucion de programas, verificacion y revision automatica. No se detalla la composicion de los datos de entrenamiento (proporcion de imagenes, codigo o lenguaje natural), ni se menciona RLHF o DPO. Tampoco se indica innovaciones tecnicas mas alla del pipeline multimodal y el soporte de etiquetas think heredado de Qwen3.

## Capacidades
- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) o no, segun el parser de razonamiento de Qwen3 usado en el servido.
- Comprension de imagenes y texto (pipeline image-text-to-text) para resolver tareas que requieren interpretar diagramas, capturas o especificaciones visuales.
- Generacion de codigo dentro de un bucle de agente: el modelo escribe programas, y el harness los ejecuta, verifica y le devuelve los resultados para que revise o itere.
- Razonamiento de accion multi-paso orientado a agentes: dado un historial de acciones y observaciones, el modelo decide la siguiente accion.
- Integracion con tool calling / function calling a traves del harness (no se lista soporte nativo de function calling en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agente de programacion autonomo en entornos sandbox: desplegado con vLLM frente al harness Code Anything, el modelo genera programas a partir de instrucciones e imagenes, y la infraestructura ejecuta y devuelve errores para iterar con revision automatica, lo que aprovecha la mejora de 8,66 puntos sobre el base en este mismo harness.
- Generacion de codigo a partir de diagramas o capturas de interfaz: al aceptar entrada image-text-to-text, permite reconstruir interfaces, esquemas o scripts a partir de una imagen y validarlos ejecutandolos contra tests.
- Evaluacion de agentes con bucle de verificacion y revision: integrable en pipelines de evaluacion donde el modelo propone codigo, el harness ramifica imagenes de ejecucion y valida resultados, usando la configuracion `--reasoning-parser qwen3` de vLLM.
- Automatizacion de tareas de refactorizacion y reparacion de codigo: con historial de turnos largos como entrada, el modelo puede recomendar y generar patches que el harness ejecuta y testea contra la suite existente.
- Experimentacion de investigacion en armonizacion de models con RL-like loops sin RL: como este checkpoint es un SFT de parametros completos sobre Qwen3.5-9B, sirve como linea base para investigar el efecto del entrenamiento orientado a agente o la comparacion de estrategias de turn masking.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0 y habilitarse mediante vLLM, se puede servir en infraestructura propia para tareas de generacion y validacion de codigo con entrada multimodal sin dependencias de APIs cerradas.

## Benchmarks y rendimiento
El autor proporciona puntuaciones agregadas de evaluacion con Code Anything, pero no desglosa por benchmark individual. Los datos disponibles son:

| Metrica | Valor | Nota |
|---|---|---|
| Average (7 benchmarks, igual peso por benchmark) | 42,76 | Incluye ejecucion, verificacion y revision del harness |
| Overall (igual peso por tarea) | 48,77 | Idem |
| Mejora sobre el checkpoint base | +8,66 puntos en Average | Mismo harness |
| Benchmark individual (MMLU, HumanEval, GSM8K, etc.) | no disponible en la informacion proporcionada | |
| Modelos comparados en benchmarks | no disponible en la informacion proporcionada | |

Nota: estas puntuaciones son con el harness Code Anything, no en evaluacion aislada del modelo; no son comparables directamente con benchmarks zero-shot estandar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo no especifica cuantizaciones ni requisitos de memoria. El tamano del repo es 18,8 GB en safetensors (4 shards), con aproximadamente 9.000 millones de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de 9B y los 18,8 GB del repo, la inferencia en precision completa exige eliminar el sobrecoste de carga; no se afirma compatibilidad con GPU concretas en la model card.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (documentado explicitamente con `vllm serve ... --served-model-name CodeAnything-Qwen3.5-9B-SFT --reasoning-parser qwen3`). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Notas |
|---|---|---|---|---|---|
| CodeAnything-Qwen3.5-9B-SFT | 9B | no disponible | 42,76 Average / 48,77 Overall con Code Anything (7 benchmarks) | apache-2.0 | SFT de parametros completos en 2.898 turnos; multimodal; optimizado para el harness Code Anything |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 8,66 puntos menos en Average con el mismo harness | no disponible en la informacion proporcionada | Modelo base multimodal sin ajuste orientado al agente |
| Otras alternativas (modelos 9B de codigo/agente) | no disponible | no disponible | no disponible | no disponible | No se han encontrado datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del checkpoint base Qwen3.5-9B, no detallados por el autor.
- Riesgo de alucinacion: el autor advierte explicitamente que las salidas del modelo pueden contener programas defectuosos o comprobaciones incorrectas; el harness ejecuta, verifica y revisa el codigo generado.
- Entrenamiento muy acotado: solo 2.898 turnos objetivo durante 3 epocas; el rendimiento fuera del dominio Code Anything no esta caracterizado y los benchmarks se obtuvieron dentro del propio harness (posible sobreajuste al bucle de evaluacion).
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni lista de idiomas soportados; las capacidades multilingues son inciertas.
- Restricciones de licencia: Apache 2.0, permite uso comercial; la licencia del modelo base Qwen3.5-9B no se detalla en la informacion proporcionada y debe comprobarse por separado.
- Caveat para produccion: se recomienda ejecutar el codigo generado en un entorno desechable con acceso restringido a red, ficheros y credenciales, por el riesgo de comportamiento arbitrario en la ejecucion.
- Despliegue: requiere un entorno vLLM que soporte Qwen3.5; otros motores de inferencia no estan documentados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Karl28/CodeAnything-Qwen3.5-9B-SFT
- Code (repositorio del proyecto): https://github.com/zfkarl/CodeAnything
- Datos de entrenamiento: https://huggingface.co/datasets/Karl28/CodeAnything-SFT
- Project Space: https://huggingface.co/spaces/Karl28/CodeAnything
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
