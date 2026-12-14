# exalandru/GPT-OSS-Coder-MLX

## Resumen

GPT-OSS-Coder-MLX es un ajuste fino (fine-tune) del modelo openai/gpt-oss-120b, desarrollado por el usuario exalandru y publicado en Hugging Face bajo licencia Apache 2.0. El modelo esta especializado en comportamiento de agente de programacion (coding agent) para tareas de ingenieria de software a nivel de repositorio: localizacion de bugs, edicion de codigo, ejecucion de tests e iteracion hasta que la correccion se sostiene bajo pruebas reales. Se distribuye en formato MLX, optimizado para Apple Silicon, con pesos consolidados listos para usar.

La arquitectura subyacente es la del gpt-oss-120b de OpenAI: un transformer con mezcla de expertos (MoE) de aproximadamente 116.800 millones de parametros totales y unos 5.100 millones activos por token, lo que explica una decodificacion mas rapida que la de modelos densos de menor tamano. El fine-tune es deliberadamente pequeno: una actualizacion de bajo rango (low-rank) aplicada solo a las ultimas capas y consolidada de vuelta en los pesos, con el objetivo de modificar el comportamiento del agente sin sobrescribir el conocimiento ya adquirido por el modelo base.

Su relevancia actual radica en que aborda un problema concreto de los agentes de codigo en produccion: las llamadas a herramientas mal formadas, los parches que solo corrigen el sintoma y los turnos que terminan sin un informe real. El autor reporta una reduccion significativa de argumentos JSON malformados y una mejora en la iteracion tras la primera suite de tests en verde. El modelo esta pensado para ejecutarse con Codex mediante un servidor propio del autor, o directamente con la libreria MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en openai/gpt-oss-120b |
| Parametros totales | 116,8 mil millones (segun model card) |
| Parametros activos | ~5,1 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos + atencion en bf16 (formato MLX); version GGUF disponible en repo aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (pesos consolidados); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del gpt-oss-120b de OpenAI, con aproximadamente 116.800 millones de parametros totales y alrededor de 5.100 millones activos por token. En el repositorio MLX, los expertos se almacenan en MXFP4 y la atencion en bf16, con un peso aproximado de 61 GB en disco. Los pesos estan consolidados, por lo que no requieren fusion ni mezcla adicional antes de la inferencia.

El entrenamiento consistio en un ajuste fino supervisado de aproximadamente 10.000 pasos, seleccionados a partir de sesiones reales de agentes de codigo. Las fuentes incluyen sesiones personales del autor con modelos como Opus y GPT 5.6, ademas de trayectorias publicas de SWE-agent, OpenHands, SWE-smith y Fable. Se filtraron unicamente las ejecuciones que resolvieron efectivamente el problema, descartando las que abandonaron o agotaron el contexto y enviaron una solucion de todos modos. Cada ejemplo de entrenamiento combina un estado real de repositorio con la siguiente accion que tomo el agente exitoso, de modo que lo aprendido es el bucle completo: observar, editar, ejecutar, leer el resultado y corregir. El ajuste en si es una actualizacion de bajo rango sobre las ultimas capas, consolidada despues en los pesos. La validacion se realizo con benchmarks internos propios, en los que, segun el autor, fallaron modelos como Qwen3.6, DeepSeek v4 Flash y otras variantes destiladas de gpt-oss, usando Opus 5 y GPT 5.6 como referencias de solubilidad.

## Capacidades

- Generacion de codigo y edicion a nivel de repositorio, con trazado del defecto real en lugar de la correccion del sintoma.
- Razonamiento agentico multi-paso: lectura de multiples archivos, comprobaciones repetidas y reejecucion de tests tras cada edicion.
- Emision de llamadas a herramientas (tool calling) con una tasa notablemente menor de llamadas rechazadas y de argumentos JSON malformados.
- Escritura de tests de regresion que fallan sobre el codigo sin corregir y que despues se validan contra la correccion.
- Iteracion mas alla de la primera suite en verde para detectar defectos acoplados.
- Razonamiento sobre estado e invariantes entre componentes del sistema.
- Respeto de las convenciones de cierre de cada harness: informe final en Codex, llamada `attempt_completion` en Cline.
- Eliminacion de formas de llamada obsoletas o no autorizadas en lugar de mantenerlas aceptadas de forma silenciosa.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Correccion de bugs en repositorios de produccion: el modelo inspecciona el repositorio, sigue la evidencia hasta la causa raiz y reejecuta los tests tras cada cambio, lo que lo hace adecuado para tareas donde un parche plausible pero incorrecto es peor que no hacer nada.
- Integracion en Codex como modelo local: mediante el servidor Codex-GPT-OSS-Server del mismo autor, que implementa el protocolo Responses nativo de Codex y el manejo de Harmony, preservando la continuidad del razonamiento entre turnos de herramientas.
- Automatizacion de tareas de ingenieria en local sobre Apple Silicon: con 96 GB de memoria unificada y un pico de sesion de agente en torno a 82 GB, permite ejecutar un agente de codigo completo sin depender de APIs externas.
- Generacion de tests de regresion: el modelo escribe primero un test que falla sobre el codigo sin corregir y despues demuestra la correccion contra ese test, lo que encaja en flujos de integracion continua que exigen cobertura de regresion.
- Agentes de refactorizacion con multiples componentes: su capacidad de razonar sobre estado e invariantes entre modulos resulta util en cambios que cruzan varias capas del sistema.
- Pipelines de agentes con harness propios (SWE-agent, OpenHands, Cline): el ajuste se entreno sobre trayectorias de estos entornos y respeta sus convenciones de cierre, lo que reduce fallos de protocolo en produccion.
- Depuracion asistida en sesiones largas: la relectura de archivos cuando aparece nueva evidencia y la iteracion tras la primera suite en verde lo hacen adecuado para sesiones de depuracion que se extienden en el tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona benchmarks internos propios en los que, segun su model card, fallaron Qwen3.6, DeepSeek v4 Flash y otras variantes destiladas de gpt-oss, pero no se proporcionan cifras ni nombres de las metricas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta orientado a memoria unificada de Apple Silicon. En disco ocupa aproximadamente 61 GB en formato MLX.
- Memoria unificada recomendada: 96 GB para ejecucion comoda; una sesion completa de agente alcanza un pico de unos 82 GB.
- GPU: el formato MLX esta pensado para chips de Apple (series M). No se documenta soporte para A100, H100 ni RTX 4090 en esta variante.
- Cabe en GPU de consumo: no en el sentido convencional; requiere un equipo Apple Silicon con memoria unificada alta. Para llama.cpp, LM Studio u Ollama existe una variante GGUF en un repositorio separado del mismo autor.
- Opciones de despliegue: `mlx_lm.generate` directamente, o el servidor Codex-GPT-OSS-Server para integracion nativa con Codex. La variante GGUF cubre llama.cpp, LM Studio y Ollama.
- Latencia y throughput: no se proporcionan cifras concretas. El autor senala que la decodificacion es mas rapida que la de modelos densos mucho mas pequenos gracias a los ~5,1 mil millones de parametros activos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPT-OSS-Coder-MLX | 116,8 B totales, ~5,1 B activos (MoE) | no disponible | Apache 2.0 | MLX en Hugging Face; GGUF en repo aparte | Fine-tune orientado a agentes de codigo; optimizado para Codex y Apple Silicon |
| openai/gpt-oss-120b | 116,8 B totales, ~5,1 B activos (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin especializar en comportamiento de agente |
| Qwen3.6 | no disponible | no disponible | no disponible | no disponible | Mencionado por el autor como fallido en sus benchmarks internos |
| DeepSeek v4 Flash | no disponible | no disponible | no disponible | no disponible | Mencionado por el autor como fallido en sus benchmarks internos |

No se dispone de datos verificables de rendimiento comparado para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Idiomas: la model card declara unicamente ingles; no hay evidencia de soporte multilingue solido.
- Longitud de contexto: no documentada en la informacion disponible, lo que impide planificar tareas que dependan de ventanas de contexto concretas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; aunque el ajuste busca reducir los parches plausibles pero incorrectos, no elimina el riesgo en tareas fuera de la distribucion de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; el modelo hereda los del base gpt-oss-120b.
- Entrenamiento con datos de sesiones reales: las trayectorias provienen de sesiones personales y publicas, con el filtrado descrito, pero no se detalla la composicion exacta ni el volumen por fuente.
- Validacion limitada: los benchmarks empleados son internos y no se publican cifras, por lo que las afirmaciones de mejora no son verificables de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openai/gpt-oss-120b y de los datos de trayectorias de terceros empleados en el ajuste.
- Hardware: la variante MLX exige Apple Silicon con memoria unificada alta (96 GB recomendados, pico de ~82 GB), lo que restringe su despliegue en servidores x86 convencionales.
- Dependencia de harness: parte del comportamiento esta ajustado a convenciones concretas de Codex y Cline; en otros entornos puede requerir adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/GPT-OSS-Coder-MLX
- Variante GGUF: https://huggingface.co/exalandru/GPT-OSS-Coder-GGUF
- Servidor Codex GPT-OSS: https://github.com/exalandru/Codex-GPT-OSS-Server
- Pack de skills y reglas Adversarial Agent Engineering: https://github.com/exalandru/Adversarial-Agent-Engineering
- Perfil del autor: https://github.com/exalandru
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
