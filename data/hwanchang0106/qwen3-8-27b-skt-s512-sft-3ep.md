# HwanChang0106/Qwen3.8-27B-SKT-s512-SFT-3ep

## Resumen

Qwen3.8-27B-SKT-s512-SFT-3ep es un ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario HwanChang0106. El modelo esta especializado en trayectorias de agente que hacen uso de "skills": ficheros de instrucciones especificas de tarea y scripts auxiliares que el agente lee y ejecuta durante la resolucion de un problema. El entrenamiento se realizo sobre SKT, un subconjunto estratificado de 512 trayectorias extraidas de un dataset no publico de 2.487 trayectorias generadas con el harness de agente opencode.

Se trata de un checkpoint de investigacion dentro de una comparacion controlada de datos de SFT orientados al uso de skills: todos los modelos de la comparacion comparten exactamente la misma receta y solo cambia el conjunto de datos. El modelo conserva la arquitectura, configuracion, tokenizer y plantilla de chat del base; unicamente se entrenaron los pesos del modelo de lenguaje, manteniendo intactos el codificador de vision y la cabeza MTP (multi-token prediction).

Por su naturaleza multimodal (pipeline image-text-to-text), su ventana de contexto de 262.144 tokens y su orientacion a tool calling y razonamiento multi-paso, el modelo resulta relevante para quienes investigan el ajuste de agentes sobre modelos Qwen y necesitan un punto de referencia reproducible sobre datos de uso de skills. El autor advierte explicitamente de que el checkpoint no ha sido evaluado todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5, con cabeza MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (longitud maxima de entrenamiento, sin truncacion) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bf16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 55,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de ~27,8 mil millones de parametros con codificador de vision y una cabeza MTP para prediccion multi-token. En este ajuste solo se actualizaron los pesos del modelo de lenguaje: el codificador de vision y la cabeza MTP se copiaron sin cambios del base. El entrenamiento fue un SFT de parametros completos con 3 epocas (96 pasos de optimizador), batch de 16 trayectorias empaquetadas sin padding, learning rate pico de 1e-5 con decaimiento coseno hasta 0, warmup lineal de 3 pasos, AdamW (beta 0.9/0.999, epsilon 1e-8, weight decay 0), clipping de gradiente de norma global 1.0 y precision bf16 mixta con pesos maestros, reduccion de gradiente y estado de Adam en fp32. La perdida se calculo solo sobre tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y el token de fin de turno), promediada sobre todos esos tokens en el batch global, con cada turno del asistente entrenado exactamente una vez. El framework fue Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 sobre 8 GPU H200 con TP4, CP2, DP1 y recomputo completo de activaciones; el entrenamiento duro 36 minutos.

Los datos de entrenamiento (SKT, no publico) son 2.487 trayectorias exitosas de agente recogidas con opencode y generadas por un profesor DeepSeek-V4-Pro, cada una requiriendo 1, 2 o 3 skills (k1/k2/k3 = 1.215/776/496). Antes de entrenar se reconstruyeron el system prompt y el esquema de herramientas exactos de opencode, se renderizo cada trayectoria como una unica muestra con la plantilla de chat del modelo conservando el razonamiento de todos los turnos previos, y se aplico un filtro de longitud a 262.144 tokens sin truncacion (muestra mas larga ~53k tokens). Se verifico que no hubiera solapamiento con SkillsBench y Skill-Use-Bench mediante coincidencia de id, solapamiento de 13-gramas y similitud TF-IDF. El subconjunto de 512 trayectorias se construyo por muestreo estratificado por dominio y, dentro de cada dominio, por numero de skills requeridas, con asignacion de resto mayor anidada y semilla 1234; la mayor diferencia de cuota por dominio entre subconjunto y conjunto completo fue de 0,11 puntos porcentuales. Las estadisticas del set de entrenamiento son 7,8 M de tokens por epoca, 0,91 M de tokens de asistente entrenados por epoca y longitudes p50 14,0k / p90 20,7k / max 52,5k tokens. La perdida media por epoca fue 0,2368 (epoca 1), 0,1327 (epoca 2) y 0,0740 (epoca 3), con perdida de 0,2477 en el paso 1 y 0,0718 en el ultimo paso.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento (etiquetas think) conservado en todos los turnos de la conversacion.
- Uso de herramientas (tool calling / function calling) con el parser `qwen3_coder` en vLLM.
- Ejecucion de agentes basados en skills: lectura de ficheros de instrucciones especificas de tarea y ejecucion de scripts auxiliares.
- Comprension de imagenes y texto (pipeline image-text-to-text), con codificador de vision heredado del base.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3.8-27B.
- Soporte de trayectorias largas: contexto de hasta 262.144 tokens, con muestras de entrenamiento de hasta ~53k tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el autor no declara idiomas).

## Casos de uso

- Agentes de ingenieria de software en opencode: el modelo esta entrenado con el system prompt y el esquema de herramientas exactos de opencode, por lo que puede desplegarse directamente en ese harness para tareas de edicion de codigo, ejecucion de tests y uso de skills de desarrollo con la distribucion de entrada que vio en entrenamiento.
- Automatizacion de tareas de infraestructura y DevOps: las trayectorias de entrenamiento incluyen un 7,8% de tareas de Infrastructure; el modelo puede leer skills de despliegue o configuracion y ejecutar scripts auxiliares en pipelines de aprovisionamiento.
- Analisis de datos con skills especializadas: con un 6,6% de trayectorias de DataAnalytics, el modelo puede cargar instrucciones de analisis, ejecutar scripts de transformacion y razonar sobre los resultados en conversaciones multi-turno con contexto largo.
- Asistentes de ciberseguridad y auditoria: el 6,0% de trayectorias de Cybersecurity permite usar el modelo para tareas de reconocimiento, analisis de configuraciones y ejecucion de utilidades de diagnostico dentro de un agente con tool calling.
- Investigacion sobre SFT de agentes: al ser un checkpoint de una comparacion controlada donde solo cambian los datos, sirve como referencia reproducible para estudiar el efecto del uso de skills en el ajuste de modelos Qwen de ~27B.
- Evaluacion de agentes multimodales con skills: el modelo puede procesar capturas o diagramas junto a instrucciones de tarea y decidir que skill leer y que herramienta invocar, util para construir benchmarks internos de agentes con vision.
- Generacion asistida en dominios como Marketing, Finance o Productividad: con cuotas de entrenamiento del 7,4%, 4,7% y 3,9% respectivamente, el modelo puede ejecutar flujos guiados por skills en estas areas, aunque con menor representacion que SoftwareEngineering (40,8%).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint "has not been evaluated yet". Solo se dispone de las perdidas de entrenamiento por epoca (0,2368 / 0,1327 / 0,0740), que no constituyen una evaluacion de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB por GPU para contexto moderado.
- Para la ventana completa de 262.144 tokens, la cache KV crece de forma proporcional y exige configuraciones multi-GPU o cuantizacion de la cache.
- GPU recomendadas: H100 80 GB, H200 (usadas en entrenamiento con 8 unidades), A100 80 GB. En consumer GPU (RTX 4090 24 GB) no cabe en bf16; seria necesario cuantizar a 4 bits (~14-16 GB de pesos) y reducir drasticamente el contexto.
- Opciones de despliegue: el autor indica compatibilidad con transformers, vLLM y SGLang. Ejemplo de servicio en vLLM: `vllm serve <repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Se recomienda servir con la misma configuracion de contexto y plantilla de chat usada en entrenamiento (razonamiento conservado en cada turno) para coincidir con la distribucion de entrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SKT-s512-SFT-3ep | ~27,8 B | 262.144 | SFT de agente con skills (512 trayectorias, 3 epocas) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | ~27,8 B | 262.144 | Modelo multimodal generalista | Apache 2.0 | Hugging Face (modelo base publico) |
| Otros checkpoints de la misma comparacion SKT | no disponible | 262.144 (misma receta) | Misma receta, distinto tamano de modelo | Apache 2.0 (heredada) | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El checkpoint no ha sido evaluado: el autor lo declara como research checkpoint sin resultados de benchmark, por lo que no debe asumirse calidad en produccion.
- Entrenado sobre un subconjunto de solo 512 trayectorias y 3 epocas; el riesgo de sobreajuste a la distribucion de opencode y a las skills concretas del dataset es alto.
- El dataset SKT no es publico, lo que impide reproducir el entrenamiento o auditar los datos.
- La perdida final de 0,0740 en la epoca 3 sugiere un ajuste fuerte al set de entrenamiento; no hay datos de validacion publicados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de agente puede traducirse en llamadas a herramientas inexistentes o argumentos incorrectos.
- El modelo esta optimizado para ejecutarse dentro de opencode con su system prompt y esquema de herramientas; fuera de ese harness el comportamiento puede degradarse.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.8-27B; conviene revisar la licencia del base por si impone terminos adicionales.
- El codificador de vision y la cabeza MTP no se entrenaron: las capacidades visuales son exactamente las del base y no se adaptaron al dominio de skills.
- La ventana de 262.144 tokens exige hardware considerable; desplegar con contextos menores puede alejar la inferencia de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.8-27B-SKT-s512-SFT-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
