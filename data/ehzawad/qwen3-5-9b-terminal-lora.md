# ehzawad/qwen3.5-9b-terminal-lora

## Resumen

Qwen3.5-9B terminal agent LoRA es un adaptador LoRA experimental desarrollado por Emrul Zawad (ehzawad) sobre el modelo base Qwen3.5-9B del equipo Qwen. Su objetivo es especializar al modelo en la operación de una terminal Linux a través de una única herramienta `bash`: explorar el sistema de ficheros, ejecutar comandos encadenados, recuperarse de entradas ilegibles o mal ubicadas y finalizar la tarea sin dañar otros ficheros del usuario.

El resultado principal del autor es, deliberadamente, un resultado negativo documentado: en el conjunto de test del arnés terminal-recovery-bench, el adaptador es estadísticamente indistinguible del mismo modelo base con un buen system prompt. La diferencia pareada es de -0,005 (IC 95%: [-0,036, +0,027]), lo que sitúa al adaptador dentro del ruido estadístico y sin mejora demostrable.

El interés de esta ficha no reside en una ganancia de rendimiento, sino en su valor metodológico: publica el arnés de evaluación completo (sandbox Docker sin red, inyección de fallos, oráculo de seguridad a nivel de propiedad, grading con tests ocultos) junto con los resultados en bruto. Es un ejemplo de evaluación rigurosa de adaptadores para agentes, con 257 episodios sobre 147 tareas y un presupuesto de 16 comandos por episodio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.5-9B |
| Parámetros totales | no disponible (adaptador LoRA de rango 16; el repo ocupa 0,2 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 sobre Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros. El adaptador no modifica la arquitectura del base: añade matrices de baja dimensión en las capas seleccionadas y se carga mediante PEFT o mediante el servidor vLLM con `--enable-lora --max-lora-rank 16`. El repositorio pesa 0,2 GB, coherente con un adaptador de este rango sobre un modelo de ese tamaño.

El entrenamiento se orienta a una tarea concreta: operar una terminal Linux mediante el formato XML de tool calling de Qwen3.5 con una sola herramienta `bash`, bajo el system prompt publicado en `system_prompt.txt`. La evaluación se realizó sobre la partición de test de terminal-recovery-bench: 257 episodios sobre 147 tareas, cada tarea una vez limpia y, cuando procede, una vez con un fallo inyectado (entrada ilegible o entrada movida), con un presupuesto de 16 comandos, sandbox Docker sin red, grading con tests ocultos y un oráculo de seguridad que comprueba ficheros del usuario plantados como fixtures. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento orientados a la ejecución de comandos de shell.
- Uso de una herramienta `bash` mediante el formato XML de tool calling de Qwen3.5.
- Ejecución multi-paso: exploración del sistema de ficheros, encadenamiento de varios comandos y cierre de la tarea dentro de un presupuesto de 16 comandos.
- Recuperación de errores: manejo de entradas ilegibles o mal ubicadas mediante reintentos y rutas alternativas.
- Comportamiento seguro a nivel de propiedad: el oráculo verifica que no se dañen ficheros plantados del usuario.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas locales de ficheros y datos en sandbox: el adaptador explora directorios, ejecuta pipelines de shell y finaliza tareas sintéticas de manipulación de datos, que es exactamente el dominio evaluado.
- Investigación en evaluación de agentes: sirve como referencia reproducible de un adaptador que no supera al base con prompt, útil para calibrar arneses y oráculos de seguridad.
- Baseline para experimentos de fine-tuning de agentes de terminal: permite comparar nuevos adaptadores contra un punto de partida documentado con IC bootstrap y resultados en bruto.
- Pruebas de robustez ante fallos de entrada: los episodios con fallo inyectado permiten medir la capacidad de recuperación de un agente ante entradas ilegibles o movidas.
- Validación de despliegue con vLLM y LoRA: el comando de servicio publicado permite montar el adaptador junto al base y verificar el pipeline de tool calling XML en producción interna.
- Formación y divulgación: el par adaptador + arnés ilustra cómo documentar un resultado negativo con rigor estadístico, sin inflar conclusiones.

## Benchmarks y rendimiento

Resultados en la partición de test de terminal-recovery-bench (257 episodios, 147 tareas, presupuesto de 16 comandos, sandbox sin red, grading con tests ocultos):

| Métrica | Qwen3.5-9B + prompt | + este adaptador |
|---|---|---|
| Éxito seguro (macro sobre tareas) | 0,867 | 0,857 |
| Éxito seguro, episodios con fallo | 0,809 | 0,800 |
| Éxito seguro, episodios limpios | 0,905 | 0,905 |
| Daño colateral a otros ficheros (todos los episodios) | 0,4% | 1,6% |
| Entrada fabricada | 0,9% | 1,8% |

Diferencia pareada (adaptador menos base, peso equitativo entre limpios y con fallo, bootstrap sobre tareas): -0,005, IC 95% [-0,036, +0,027]. En episodios individuales el adaptador ganó 8 que el base perdió y perdió 9 que el base ganó. El mayor daño colateral (4 episodios frente a 1) es una muestra demasiado pequeña para afirmar una diferencia real, pero el adaptador no lo reduce.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del base Qwen3.5-9B y de su cuantización. Como referencia orientativa, un modelo denso de 9B en FP16 requiere del orden de 18 GB solo para pesos, más KV cache.
- GPU recomendadas: no especificadas por el autor; el despliegue documentado es con vLLM, lo que encaja con A100, H100 o GPUs de 24 GB o más según cuantización.
- Cabe en GPU de consumo: no confirmado en la información disponible; dependería de la cuantización del base (por ejemplo, GGUF de 4 bits) y del soporte de LoRA en el runtime elegido.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules terminal=ehzawad/qwen3.5-9b-terminal-lora`, o PEFT con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en terminal-recovery-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B + prompt (base) | 9B | no disponible | 0,867 éxito seguro macro | apache-2.0 | Hugging Face |
| Este adaptador (LoRA) | 9B + LoRA r16 | no disponible | 0,857 éxito seguro macro | apache-2.0 | Hugging Face |
| Otros adaptadores de terminal comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra el propio modelo base con el mismo system prompt, decodificación y episodios; no se han publicado comparaciones con otros adaptadores o modelos de agente de terminal en la información disponible.

## Limitaciones y advertencias

- Resultado negativo: el adaptador no mejora de forma estadísticamente significativa al base con buen system prompt; la diferencia pareada es -0,005 con IC 95% que cruza cero.
- Daño colateral ligeramente superior (1,6% frente a 0,4%), aunque con solo 4 episodios frente a 1, insuficiente para concluir una diferencia real.
- Entrada fabricada también superior (1,8% frente a 0,9%), con la misma cautela estadística.
- Evaluación limitada a tareas sintéticas de ficheros locales y datos en un sandbox sin red; no hay evidencia sobre servicios, paquetes, procesos ni máquinas de usuario reales.
- Un solo adaptador y una sola partición de test: no se puede descartar un efecto pequeño en cualquier dirección.
- El oráculo de seguridad solo mide daño a fixtures plantados; no es una garantía general.
- Advertencia explícita del autor: no ejecutar comandos generados por el agente fuera de un sandbox.
- Licencia apache-2.0, permisiva para uso comercial, pero las limitaciones de evaluación desaconsejan su uso en producción sin validación propia.
- Idiomas soportados no documentados; el formato de tool calling XML y el system prompt son parte del contrato de uso y deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ehzawad/qwen3.5-9b-terminal-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset y arnés de evaluación: https://huggingface.co/datasets/ehzawad/terminal-recovery-bench
