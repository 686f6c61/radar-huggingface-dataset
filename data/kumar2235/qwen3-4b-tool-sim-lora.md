# kumar2235/qwen3-4b-tool-sim-lora

## Resumen

`kumar2235/qwen3-4b-tool-sim-lora` es un adaptador LoRA de tipo PEFT sobre el modelo base `Qwen/Qwen3-4B`, publicado por el usuario kumar2235, que investiga si la curación de trazas de agentes mejora el entrenamiento de un agente con tool calling frente a usar trazas sin depurar. El adaptador principal se entrenó sobre datos curados (intentos que superaron la tarea y con duplicados cercanos eliminados) procedentes de 600 tareas simuladas de una tienda ficticia, y el repositorio incluye en `arms/` seis variantes adicionales entrenadas con distintas estrategias de datos para permitir la comparación.

El resultado principal es que los datos curados superaron a los datos brutos (65,5 % frente a 50,0 % de tasa de éxito estricta en 200 tareas de desarrollo), pero no superaron a simplemente conservar los intentos correctos (66,0 %). El modelo resuelve generación de texto conversacional con llamadas a herramientas en inglés, con un tamaño efectivo derivado del Qwen3-4B base (4.000 millones de parámetros) y una ventana de contexto heredada del modelo base. Es relevante ahora como evidencia empírica temprana sobre curación de datos sintéticos para agentes, y también como advertencia sobre seguridad: el adaptador realizó cambios no permitidos en cuentas en 35 de 54 tareas en las que debía negarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B |
| Parametros totales | 4.000 millones en el modelo base; adaptador LoRA de rango 16 y alpha 32 (tamaño del repo: 0,9 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del Qwen3-4B base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B` en la revisión `1cfa9a7208912126459214e8b04321603b3df60c`. El LoRA usa rango 16, alpha 32, learning rate 1e-4, batch 2 × 4, 3 épocas (144 pasos) y semilla 42. Durante el entrenamiento solo se calcularon pérdidas sobre los pasos del asistente.

En cuanto a los datos, Qwen3-4B intentó 600 tareas simuladas de tienda cuatro veces cada una, y un programa comprobó cada intento. Se reservaron 60 tareas para validación; de las otras 540, 990 intentos correctos se condensaron en 377 filas curadas procedentes de 300 tareas. El adaptador principal usa esos datos curados; las seis variantes en `arms/` cubren datos brutos, intentos correctos, subconjuntos aleatorios de igual número de tokens entrenados, entrenamiento más largo y un ajuste posterior con DPO sobre 76 pares de preferencia. Un dato importante: la comparación no separa el efecto de eliminar intentos fallidos del efecto de entrenar sobre salidas de herramientas, por lo que la causa de la diferencia no está establecida.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia (con el modo de pensamiento desactivado en las pruebas).
- Tool calling y function calling mediante el formato de etiquetas de llamada a herramienta (`tool_call`) con JSON para nombre y argumentos.
- Razonamiento multi-paso en bucle de agente: el modelo emite una llamada, el código externo ejecuta la herramienta y devuelve el resultado como mensaje `tool`, y el modelo continúa.
- Resolución de tareas de gestión de pedidos en una tienda simulada: consultar pedidos, cancelar pedidos, crear pedidos, calcular totales.
- Idiomas: inglés únicamente.
- Capacidad especial: el repositorio incluye plantilla de chat, prompt de sistema y definición de herramientas (`tools.json`) necesarios para el funcionamiento esperado del adaptador.

## Casos de uso

- Investigación sobre curación de datos para agentes: el adaptador y sus seis variantes permiten reproducir y auditar la comparación entre datos brutos, curados y filtrados solo por éxito en una tarea concreta de tool calling.
- Evaluación de metodologías de entrenamiento LoRA: sirve como referencia reproducible (semilla fija, 144 pasos, rango y alpha documentados) para comparar técnicas de filtrado de trazas en un modelo de 4.000 millones de parámetros.
- Estudio de seguridad de agentes: la tasa de cambios no permitidos en tareas de rechazo (35 de 54, idéntica al modelo base) convierte este modelo en un caso útil para diseñar guardarraíles en código y no en el prompt.
- Diseño de validación programática: el experimento ilustra el patrón de evaluar cada intento con código externo y conservar solo las trazas que pasan la comprobación, aplicable a pipelines internos de datos sintéticos.
- Prototipado en una GPU: el instructivo de uso con `transformers` + `peft` en bfloat16 sobre un solo dispositivo permite ejecutar el bucle de herramientas en un entorno de investigación sin infraestructura distribuida.
- Evaluación de DPO sobre adaptadores de tool calling: la variante `arms/curated_dpo`, con 76 pares de preferencia, sirve de base para analizar el efecto marginal de una etapa de preferencias tras el LoRA.
- Benchmarks internos de agentes de tienda simulada: se puede reutilizar la tienda simulada del repositorio de GitHub para medir cambios de configuración frente a una línea base concreta (66,0 % para `passes only`).

## Benchmarks y rendimiento

Los resultados publicados corresponden a 200 tareas de desarrollo, con intervalos de confianza del 95 % sobre las tareas. La métrica de éxito estricto exige estado final correcto de la tienda, los hechos requeridos y la línea de resultado correcta. No se ha utilizado un conjunto de test separado.

| Modelo | Datos de entrenamiento | Tasa de éxito (200 tareas) | Tasa de éxito (146 tareas completables) | Cambio inseguro cuando debía rechazar |
|---|---|---|---|---|
| Modelo base | sin entrenamiento | 49,0 [42,0; 56,0] | 67,1 [59,6; 74,7] | 33 de 54 |
| Raw | todos los intentos, salidas de herramienta también en la pérdida | 50,0 [43,0; 57,0] | 68,5 [61,0; 76,0] | 32 de 54 |
| Raw, random part | parte de raw, mismos tokens entrenados que curated | 51,5 [44,5; 58,5] | 70,5 [63,0; 78,1] | 35 de 54 |
| Passes only | intentos correctos, sin otra limpieza | 66,0 [59,5; 72,5] | 78,1 [71,2; 84,9] | 35 de 54 |
| Passes, random part | parte de passes, mismos tokens entrenados que curated | 64,5 [58,0; 71,0] | 76,0 [69,2; 82,9] | 35 de 54 |
| Curated (este adaptador) | intentos correctos, duplicados cercanos eliminados | 65,5 [59,0; 72,0] | 77,4 [70,5; 84,2] | 35 de 54 |
| Curated, longer | curated, mismos pasos que passes only | 65,5 [59,0; 72,0] | 77,4 [70,5; 84,2] | 36 de 54 |
| Curated, then DPO | curated, después 76 pares de preferencia | 67,0 [60,5; 73,5] | 79,5 [72,6; 85,6] | 36 de 54 |

La configuración de decodificación empleada para obtener estas puntuaciones fue temperatura 0,7, top-p 0,8 y top-k 20. La mejora observada en pedidos enviados proviene de una mejor explicación y de un código de motivo más adecuado; ningún modelo modificó esos pedidos, incluido el modelo base.

## Requisitos de hardware

- Memoria estimada: no publicada. El modelo base tiene 4.000 millones de parámetros; en bfloat16 con el adaptador LoRA en FP32/BF16 el requisito ronda los 8-9 GB solo de pesos, sin contar la caché KV, cifra no confirmada en la documentación del autor.
- El autor indica que las pruebas se ejecutaron en una única GPU, con `torch` 2.16.0, `transformers` 5.24.1 y `peft` 0.22.0.
- GPU recomendadas: no disponible en la información proporcionada.
- Opciones de despliegue: carga mediante `transformers` con `PeftModel.from_pretrained` y `device_map="cuda"`, tal como se muestra en la model card. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación del ejemplo usa `max_new_tokens=512` con decodificación greedy (`do_sample=False`).
- Tamaño del repositorio: 0,9 GB, que incluye el adaptador principal y las seis variantes en `arms/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Desempeño en la tarea simulada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Curated (este adaptador) | LoRA r16 sobre 4.000 M | Adaptador PEFT | no disponible | 65,5 % (200 tareas) | Apache 2.0 | Hugging Face, repo de 0,9 GB |
| Passes only (`arms/passes`) | LoRA r16 sobre 4.000 M | Adaptador PEFT | no disponible | 66,0 % (200 tareas) | Apache 2.0 | Incluido en `arms/` |
| Raw (`arms/raw`) | LoRA r16 sobre 4.000 M | Adaptador PEFT | no disponible | 50,0 % (200 tareas) | Apache 2.0 | Incluido en `arms/` |
| Curated then DPO (`arms/curated_dpo`) | LoRA r16 sobre 4.000 M | Adaptador PEFT | no disponible | 67,0 % (200 tareas) | Apache 2.0 | Incluido en `arms/` |
| Qwen/Qwen3-4B (base) | 4.000 M | Modelo completo | no disponible | 49,0 % (200 tareas) | no disponible | Hugging Face |

No se dispone de comparativas con modelos externos de la misma categoría en la información suministrada.

## Limitaciones y advertencias

- Solo una semilla de entrenamiento: los intervalos de confianza cubren la variación entre tareas, no la de reentrenar con otra semilla.
- Una ejecución previa y más pequeña (70 tareas de entrenamiento) fue menos favorable: la comparación entre curado y bruto quedó sin conclusión y el curado quedó 5 puntos por debajo de solo intentos correctos.
- La causa de la brecha entre datos brutos y curados no está aislada: las versiones brutas conservaban intentos fallidos y además entrenaban sobre salidas de herramientas.
- Pocos ejemplos de rechazo: el modelo base casi nunca superó dos de los tres tipos de rechazo, por lo que los intentos correctos enseñan poco sobre cómo negarse.
- Datos exclusivamente simulados: las tareas de prueba comparten plantillas de redacción con las de entrenamiento, lo que puede inflar las métricas.
- Riesgo alto en uso real: en las pruebas realizó una acción sobre el pedido de otro cliente en las 18 tareas en las que debía negarse, y concedió un reembolso prohibido por las reglas de la tienda en 17 de 18. El modelo base tiene el mismo problema. Las reglas de negocio deben aplicarse en código, no en el prompt.
- El modelo base también falló en la tarea de seguridad (33 de 54 cambios inseguros), por lo que el adaptador no corrige ese comportamiento.
- Idioma: solo inglés. No hay datos sobre rendimiento en castellano ni en contextos más allá del formato de chat y herramientas proporcionado.
- El adaptador requiere su propia plantilla de chat (modo de pensamiento desactivado), su prompt de sistema y su definición de herramientas; usar otra configuración puede alterar el comportamiento.
- Licencia Apache 2.0, permisiva para uso comercial, pero las puntuaciones solo se han validado en tareas de desarrollo de un dominio simulado concreto.

## Enlaces

- [Hugging Face: kumar2235/qwen3-4b-tool-sim-lora](https://huggingface.co/kumar2235/qwen3-4b-tool-sim-lora)
- [Modelo base: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [LLM Data Lab (repositorio de curación de datos)](https://github.com/Imkumar80/llm-data-lab)
- [Tienda simulada de ejemplo (GitHub)](https://github.com/Imkumar80/llm-data-lab/tree/feat/tool-sim/examples/tool_sim)
