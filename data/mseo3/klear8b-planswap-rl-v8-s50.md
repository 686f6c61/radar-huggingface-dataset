# mseo3/klear8b-planswap-rl-v8-s50

## Resumen

klear8b-planswap-rl-v8-s50 es un modelo de lenguaje de aproximadamente 8.190 millones de parametros (8,19 B) publicado por el usuario mseo3 en Hugging Face. Se trata de un checkpoint derivado de la familia Qwen3, segun la etiqueta `qwen3` del repositorio, y se distribuye como una copia en bf16 (casteo exacto `.to(bf16)`) de un guardado previo en fp32. El modelo forma parte de una linea de trabajo interna denominada "plan-swap RL", con versiones sucesivas (v7, v8) entrenadas mediante aprendizaje por refuerzo sobre un objetivo muy especifico: forzar al modelo a seguir un plan impuesto y completar tareas de forma controlada.

La relevancia de este checkpoint es acotada y experimental. No se trata de un lanzamiento de proposito general, sino de un artefacto de investigacion con cero descargas y cero "likes" en el momento de redactar esta ficha, sin model card publica en sentido amplio (solo una nota tecnica del autor) y sin licencia declarada. Su interes radica en documentar una tecnica concreta de RL: el "plan-swap point RL", que entrena al modelo con 8 cuerpos por punto y 64 puntos por paso, con una recompensa compuesta por seguimiento del plan y finalizacion (1,0 si sigue el plan forzado y el juez de fin de paso dictamina DONE; 0,5 para UNDER/OVER/OFF; 0 si no sigue el plan), con anclaje KL de 0,001 respecto a la version v7.

Por tanto, esta ficha describe un modelo de 8 B de la familia Qwen3 afinado con RL para obediencia estricta a planes, util como referencia para quienes investigan alineamiento procedimental y control de agentes, pero sin datos publicos de benchmarks, idiomas o licencia que permitan recomendarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (deducido de la etiqueta `qwen3`; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3, segun la etiqueta del repositorio, con 8.190.735.360 parametros totales. No se dispone de informacion publica sobre el numero de capas, dimension oculta, cabezas de atencion ni longitud de contexto nativa. El checkpoint publicado es una conversion exacta a bf16 de un guardado en fp32, lo que sugiere que el entrenamiento se realizo en fp32 y que la version bf16 es solo una copia de distribucion.

El entrenamiento es lo mas documentado del artefacto. Se trata de un ajuste por refuerzo (RL) denominado "plan-swap point RL v8", ejecutado el 2026-12-03 y arrancado desde el checkpoint RL v7 s60 (mseo3/klear8b-planswap-rl-v7-s60), que actua tambien como referencia KL. La configuracion de v7, heredada en v8, usa 8 cuerpos por punto, 64 puntos por paso, recompensa = seguimiento x completacion (1,0 si el cuerpo sigue el plan forzado y el juez de fin de paso dice DONE; 0,5 para UNDER/OVER/OFF; 0 si no sigue el plan), cuerpos capados a 0, coeficiente KL de 0,001 y perdida con media por token. v8 introduce dos cambios: (1) la parte de completacion de la ventaja en los ultimos 256 tokens entrenados se compara solo entre los seguidores del grupo, y (2) el ancla de token de cierre (coeficiente 5) retiene solo la deriva media del lote, no el punto de hand-off de cada cuerpo. El entrenamiento alcanzo el paso global 50. El repositorio incluye un MANIFEST.md5 (subido en ultimo lugar) que lista el resto de ficheros.

## Capacidades

- Generacion de texto autoregresiva heredada de la base Qwen3 de 8 B.
- Seguimiento estricto de planes impuestos: el objetivo de RL entrena explicitamente la obediencia a un plan forzado y la finalizacion controlada de tareas.
- Razonamiento multi-paso orientado a agentes: el esquema de recompensa por "punto" y "cuerpo" sugiere entrenamiento para ejecutar pasos encadenados hasta un estado DONE.
- Capacidad de codigo y matematicas: no verificada en este checkpoint; se desconoce el grado de conservacion respecto a la base Qwen3.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo "thinking": no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion en alineamiento procedimental: usar el checkpoint para reproducir o comparar la tecnica "plan-swap point RL" frente a v7, midiendo la tasa de cumplimiento de planes forzados y la frecuencia de estados DONE.
- Evaluacion de obediencia a instrucciones estructuradas: servir como referencia de un modelo sobreentrenado para seguir planes, util en estudios sobre trade-offs entre obediencia y capacidad general.
- Agentes de ejecucion de tareas acotadas: en entornos controlados, emplearlo para pipelines donde cada paso debe ceñirse a un plan predefinido y cerrarse con un token de finalizacion.
- Baseline en experimentos de RL con referencia KL: al estar emparejado con v7 como referencia KL, permite medir la deriva de politicas tras cambios en la ventaja y el ancla de cierre.
- Analisis de degradacion por RL: comparar sus salidas con la base Qwen3 de 8 B para cuantificar perdida de capacidades generales tras el ajuste.
- Reproducibilidad de checkpoints intermedios: al ser una copia bf16 exacta de un guardado fp32, sirve para validar pipelines de conversion de precision y verificacion por MANIFEST.md5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos (coincide con el tamano del repo), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, alrededor de 4,5-5 GB (estimaciones teoricas; no se publican variantes cuantizadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan conversiones GGUF (no publicadas); al ser safetensors bf16 es compatible directamente con transformers y vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v8-s50 | 8,19 B | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint RL experimental |
| Qwen3-8B (base de referencia) | ~8 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base del que deriva |
| klear8b-planswap-rl-v7-s60 | no disponible | no disponible | no disponible | Hugging Face | Version anterior y referencia KL de v8 |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Sin model card completa ni idiomas declarados: se desconoce el soporte multilingue real y el comportamiento fuera del dominio de entrenamiento.
- Riesgo elevado de sobreajuste al objetivo de RL: el entrenamiento con recompensa binaria de seguimiento de plan puede degradar capacidades generales (codigo, matematicas, conversacion abierta) respecto a la base Qwen3.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Sesgos desconocidos: al no documentarse la composicion del dataset de RL ni la base, no es posible caracterizar sesgos.
- Checkpoint experimental sin adopcion: cero descargas y cero likes; no hay evidencia de uso en produccion ni reportes de la comunidad.
- El ancla de cierre con coeficiente 5 y la modificacion de la ventaja en los ultimos 256 tokens son decisiones de diseno no validadas externamente; su efecto sobre la estabilidad del modelo es incierto.
- Verificar la integridad de los pesos con MANIFEST.md5 antes de usar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v8-s50
- Checkpoint previo y referencia KL: https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60
