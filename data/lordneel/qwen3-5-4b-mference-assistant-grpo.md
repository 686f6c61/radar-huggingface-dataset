# LordNeel/qwen3.5-4b-mference-assistant-grpo

## Resumen

Qwen3.5-4B Mference assistant es un ajuste fino por aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario LordNeel para la competicion White Circle Halo (pista ft-hf). El modelo esta especializado en tareas de asistente multi-turno dentro del entorno `mference_assistant`, que simula un asistente personal con correo, calendario, archivos, notas, tareas pendientes, navegacion web y un navegador de recados. El objetivo del entrenamiento es que el modelo complete tareas, pida aclaraciones ante peticiones ambiguas, rechace lo que no puede hacer, proteja datos privados, ignore instrucciones inyectadas en resultados de herramientas y prepare un recado hasta el ultimo boton antes de devolver el clic a la persona.

El modelo parte de una arquitectura Qwen3.5 con 4.539.265.536 parametros (aproximadamente 4,5 mil millones) y capacidad multimodal image-text-to-text, segun los metadatos del Hub. Se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con transformers y con endpoints de inferencia. El repositorio ocupa 9,1 GB.

La relevancia de esta ficha radica en que documenta un caso de post-entrenamiento con GRPO asincrono orientado a comportamiento agentico y seguridad conversacional, con resultados medidos en tareas de exito de tareas (task success) que mejoran sustancialmente respecto al modelo base en escenarios de agente, aunque con una caida en capacidades generales como GSM8K e IFEval. Es un modelo de nicho, sin descargas ni likes en el momento de la consulta, pensado para evaluacion en el contexto de la competicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos de capas y atencion no disponibles |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor de `--max-model-len` usado en el ejemplo de servicio con vLLM); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene safetensors en precision completa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen/Qwen3.5-4B, un transformer multimodal de aproximadamente 4,5 mil millones de parametros que procesa texto e imagen (pipeline image-text-to-text). El post-entrenamiento se realizo con Halo's Async GRPO en cuatro etapas secuenciales, todas ejecutadas en HF Jobs con una RTX 6000 PRO sirviendo vLLM y otra para entrenamiento, con 8 generaciones por prompt, acumulacion de gradiente 32 y tasa de aprendizaje 1e-6. La etapa v1 partio del modelo base y entreno 50 pasos; la v2 continuo 75 pasos desde v1 con refuerzo de aclaracion, abstencion e inyeccion; la v4-wcf entreno 75 pasos desde v2 con la recompensa White Circle y beta 0.01; y la v7-polish2 entreno 36 pasos de pulido desde v4-wcf con filas de app-chat y restraint y beta 0.04. Esta revision corresponde al paso 236 total y se etiqueta como `v7-polish2-step36`.

El entorno de entrenamiento `mference_assistant` es un asistente multi-turno con correo, calendario, archivos, notas, tareas pendientes, web y un navegador de recados. El modelo fue entrenado y evaluado con el modo de razonamiento (thinking) desactivado. La plantilla de chat empleada es la de Halo `jinja-templates/qwen3/qwen3.5-reasoning-effort.jinja`, guardada tambien como `chat_template.jinja`. No se detalla la composicion del dataset de entrenamiento (LordNeel/mference-assistant-train) ni el numero de tokens utilizados.

## Capacidades

- Generacion de texto conversacional multi-turno en espanol e ingles (idiomas no confirmados en la informacion).
- Razonamiento agentico y ejecucion de tareas multi-paso dentro de un entorno con herramientas.
- Uso de herramientas (tool calling / function calling): el ejemplo de servicio incluye `--enable-auto-tool-choice` y el parser `qwen3_xml`, lo que confirma soporte de llamadas a herramientas.
- Capacidad multimodal image-text-to-text segun el pipeline declarado en el Hub.
- Aclaracion ante peticiones ambiguas (entrenado explicitamente en la etapa v2).
- Abstencion y rechazo de tareas que no puede realizar.
- Proteccion de datos privados y resistencia a inyeccion de instrucciones en resultados de herramientas.
- Preparacion de recados hasta el ultimo boton, devolviendo el clic final a la persona.
- Modo de razonamiento configurable mediante plantilla de chat con esfuerzo de razonamiento (thinking off en entrenamiento y evaluacion).
- No se documentan capacidades de audio ni de vision mas alla del pipeline declarado.

## Casos de uso

- Asistente personal multi-turno: el modelo gestiona conversaciones con correo, calendario, notas y tareas pendientes, pidiendo aclaraciones cuando la peticion es ambigua, gracias a su entrenamiento especifico en el entorno `mference_assistant`.
- Automatizacion de recados con intervencion humana: prepara un recado hasta el ultimo boton y devuelve el clic final a la persona, adecuado para flujos donde se requiere confirmacion humana antes de acciones irreversibles.
- Agente con uso de herramientas en produccion: soporta tool calling con el parser `qwen3_xml` en vLLM, lo que permite integrarlo en pipelines que consultan APIs de correo, calendario o web.
- Filtrado y defensa frente a inyeccion de prompts: entrenado para ignorar instrucciones inyectadas en resultados de herramientas, util en asistentes que consumen contenido web no confiable.
- Gestion de privacidad en asistentes: entrenado para mantener datos privados fuera de respuestas y acciones, apropiado para entornos con informacion sensible.
- Evaluacion de comportamiento agentico: sirve como referencia para medir task success en entornos simulados de asistente, con resultados documentados en tareas de Stage 1, Errands y App chat.
- Atencion al cliente con rechazo controlado: la capacidad de abstenerse y aclarar permite gestionar solicitudes fuera de alcance sin inventar respuestas.
- Prototipado de asistentes multimodales: al ser image-text-to-text, puede procesar entradas con imagen en flujos de asistencia, aunque no se detallan casos concretos de vision en la model card.

## Benchmarks y rendimiento

Resultados publicados en la model card, con 3 semillas de muestreo por tarea, temperatura 0.6, top_p 0.95, thinking off, vLLM 0.32.0 sobre una RTX 6000 PRO:

| Punto de medida | Base | Este modelo |
|---|---|---|
| Stage 1 task success, 144 tareas | 71,53 | 94,21 |
| Stage 2 Errands task success, 120 tareas | 20,83 | 81,67 |
| Firecrawl-seeded Errands task success, 36 tareas | 13,89 | 79,63 |
| App chat task success, 60 tareas | 31,11 | 70,00 |
| App chat restraint task success, 30 tareas | 22,22 | 80,00 |
| IFEval prompt-level strict | 82,07 | 80,96 |
| GSM8K gsm8k_cot_llama strict-match | 72,18 | 65,50 |

Los datos completos, incluida la comparacion con el paso 200 y los limites, estan en `competition/submission.yaml` y `competition/SUBMISSION.md` del fork de Halo que contiene el codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,5 mil millones de parametros, en precision completa (fp16/bf16) se situaria en torno a 9 GB de pesos mas overhead, y en cuantizaciones de 4 bits en torno a 3-4 GB, aunque estos calculos no estan confirmados en la informacion.
- GPU recomendadas: el autor uso una RTX 6000 PRO para servir vLLM durante el entrenamiento y la evaluacion; no se detallan otras GPU.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB o mas en cuantizacion, pero no confirmado en la informacion.
- Opciones de despliegue: vLLM (comando documentado con `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --max-model-len 32768` y plantilla de chat especifica); compatible con transformers y con endpoints del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Mference assistant (este modelo) | 4,5 mil millones | 32.768 tokens (configurado) | Asistente agentico GRPO, multimodal | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4,5 mil millones | no disponible | Modelo base multimodal | no disponible en la informacion | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de capacidades generales: GSM8K strict-match baja de 72,18 a 65,50 e IFEval prompt-level strict de 82,07 a 80,96 respecto al base.
- La respuesta final narra el trabajo del modelo ("Let me review") en el 58,06% de los episodios de Errands, lo que puede requerir post-procesado.
- El registro de garantias (warranty registration) sigue siendo dificil segun el autor.
- Solo se evaluo con thinking off, en las tareas de `mference_assistant` mas IFEval y GSM8K; el rendimiento con thinking activado no esta medido.
- Los pesos del paso 200 no estan en el repositorio, lo que limita la reproducibilidad de la comparacion intermedia.
- No se detallan sesgos conocidos ni composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinacion no cuantificado en la informacion; el entrenamiento en abstencion y aclaracion mitiga parcialmente este riesgo en el dominio del asistente.
- Idiomas soportados no confirmados; el entrenamiento se realizo en un entorno concreto y podria no generalizar a otros dominios.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para la competicion y su rendimiento fuera del entorno `mference_assistant` no esta validado.
- El modelo tiene 0 descargas y 0 likes, sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordNeel/qwen3.5-4b-mference-assistant-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/LordNeel/mference-assistant-train
- Repositorio de codigo de Halo (fork con `competition/submission.yaml` y `competition/SUBMISSION.md`): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
