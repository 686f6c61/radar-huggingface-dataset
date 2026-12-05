# leapshared/nari-router-4b

## Resumen

nari-router-4b es un modelo de clasificación y enrutamiento en coreano desarrollado por leapshared, obtenido mediante fine-tuning de blackmallangcow/nari-decision-4b (v3.2, commit 029c4628a38859dce5b0db1742e9c97545aabe12). Su función no es generar texto libre, sino clasificar el habla transcrita de estudiantes y docentes, junto con el contexto de la escena, en una de once categorías de decisión (pause, stop, proceed, retry, start_switch, leaf_side, hands, question, answer, chitchat, unclear) para un robot de experimentos científicos de aula (OpenArm SciEdu).

El modelo conserva la arquitectura y el código remoto del modelo base (modeling_sysone.py) y se invoca mediante model.decide(). Tiene 4.216.792.578 parámetros en pesos bf16 con LoRA fusionado (rango 16, alpha 32.0) sobre todas las capas lineales del backbone, más una cabeza de decisión. Es relevante para quienes construyen interfaces de voz para robótica educativa en coreano, porque convierte transcripciones ruidosas de STT en acciones discretas y seguras con una calibración explícita de probabilidades.

El modelo está publicado con licencia Apache 2.0, pero los datos de entrenamiento son privados y no se distribuyen. El repositorio ocupa 67,7 GB y acumula 167 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con código remoto propio (modeling_sysone.py), cabeza de decisión y fusión de LoRA en bf16 |
| Parametros totales | 4.216.792.578 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 con LoRA fusionado) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de blackmallangcow/nari-decision-4b y reutiliza su implementación remota (modeling_sysone.py), que expone una cabeza de decisión además de la salida de lenguaje. El fine-tuning aplicó LoRA con rango 16 y alpha 32.0 sobre todas las capas lineales del backbone, más la cabeza de decisión, con los adaptadores fusionados en los pesos bf16 finales. La cabeza se entrena con pérdida logarítmica combinada con Brier score, mientras que las respuestas de texto usan entropía cruzada. El orden de las opciones se baraja en cada fila durante el entrenamiento.

Los hiperparámetros documentados son: learning rate 0.0002, 2 épocas, batch de 8, semilla 2 y un peso de 2.0 para las clases stop y pause. En inferencia, las probabilidades de la cabeza de decisión y del log-probabilidad de la respuesta textual se combinan con lm_weight 0.0, y se aplica una temperatura de calibración de 1.45 para la opción choice:6+, reajustada sobre validación y desarrollo. La entrada sigue un formato estricto: una línea con los campos 장면, 실험, 나뭇잎 활동, AI 제안 y 말한 사람 separados por barras verticales, seguida de || y la transcripción. El texto se normaliza con la función nari_route.stt_form, que elimina puntuación como ..., …, ! y ~, y borra todos los signos en enunciados de tres caracteres o menos. Los datos de entrenamiento proceden de un repositorio privado y no se publican.

## Capacidades

- Clasificación de intención en once categorías discretas para el dominio de un robot de experimentos científicos de aula.
- Procesamiento conjunto de transcripción STT y contexto estructurado de la escena (escena, experimento, actividad, sugerencia de IA, interlocutor).
- Respuesta a preguntas de tipo choice con opciones en formato fijo, con calibración de probabilidades mediante temperatura.
- Manejo de enunciados ruidosos de reconocimiento de voz gracias a la normalización stt_form compartida entre entrenamiento, validación y servicio.
- Distinción de clases críticas de seguridad (stop, pause) con ponderación de pérdida reforzada.
- Capacidad de lenguaje residual heredada del modelo base, aunque la configuración de servicio fija lm_weight 0.0, por lo que la decisión depende de la cabeza.
- Sin soporte documentado de tool calling, agentes multi-paso, visión, audio directo ni modo de razonamiento explícito.

## Casos de uso

- Control de parada de emergencia en robótica educativa: el modelo clasifica enunciados como "para" o "espera" en la clase stop o pause, que recibieron peso 2.0 en el entrenamiento, y el robot puede detener su brazo antes de ejecutar la siguiente acción.
- Enrutamiento de comandos de experimento: a partir de la transcripción y del campo 실험, decide entre proceed, retry o start_switch para que el sistema de control del OpenArm SciEdu seleccione la rutina adecuada sin intervención del docente.
- Gestión de turnos de palabra en el aula: las clases question, answer y chitchat permiten al robot distinguir si el alumno pregunta, responde a una pregunta previa o mantiene una conversación social, y ajustar su comportamiento en consecuencia.
- Detección de instrucciones ambiguas: la clase unclear actúa como mecanismo de rechazo cuando la transcripción o el contexto no permiten una decisión fiable, evitando que el robot ejecute una acción incorrecta.
- Asistente de actividad con hojas: las clases leaf_side y hands permiten guiar al estudiante sobre qué lado de la hoja observar o si debe usar las manos, integrado en la secuencia del experimento.
- Filtro previo en pipelines de voz a acción: al ser un modelo de 4B parámetros, puede desplegarse como clasificador intermedio entre el STT y el planificador de alto nivel, reduciendo el espacio de acciones que el sistema grande debe considerar.
- Evaluación de calidad de STT en dominios educativos: las probabilidades calibradas de la cabeza permiten detectar transcripciones de baja confianza comparando la distribución de salida con el umbral de unclear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las secciones 12 a 15 del documento docs/measurements/routing.md del repositorio del autor para las métricas de enrutamiento, pero esos números no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,5 GB solo para pesos (4.216.792.578 parámetros × 2 bytes), más overhead de activaciones y del código remoto; en la práctica, entre 10 y 12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5 a 5,5 GB; en 4 bits, alrededor de 2,5 a 3,5 GB, aunque no se documentan artefactos cuantizados oficiales y el código remoto puede no ser compatible con todas las rutas de cuantización.
- GPU recomendadas: A100 40 GB u H100 para servicio de alta concurrencia; L40S o RTX 6000 Ada para despliegue en un solo nodo; RTX 4090 (24 GB) para desarrollo y pruebas en bf16.
- GPU de consumo: cabe en RTX 4090, RTX 4080 y RTX 3090 en bf16; en GPUs de 8 a 12 GB requiere cuantización, con la salvedad de la compatibilidad del código remoto.
- Opciones de despliegue: transformers con trust_remote_code habilitado es la vía documentada, dado que model.decide() forma parte del código del modelo. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama, y la presencia de código remoto y una cabeza de decisión personalizada dificulta su portabilidad a esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leapshared/nari-router-4b | 4,22 B | No disponible | Clasificación de intención en coreano para robótica educativa | Apache 2.0 | Hugging Face, código remoto |
| blackmallangcow/nari-decision-4b | No disponible | No disponible | Modelo base de decisión del que deriva | No disponible | Hugging Face |
| Clasificadores BERT multilingües (p. ej. mBERT) | ~0,18 B | 512 tokens | Clasificación de texto genérica | Apache 2.0 | Hugging Face |
| LLM generalistas de 4B (p. ej. Qwen3-4B) | ~4 B | Decenas de miles de tokens | Generación y razonamiento general | Apache 2.0 | Hugging Face |

La comparación con modelos generalistas de 4B no es directa: nari-router-4b no está pensado para generar texto, sino para emitir una etiqueta calibrada en un dominio muy concreto. Frente a clasificadores BERT, ofrece mayor capacidad de contexto estructurado y una cabeza de decisión específica, a costa de un tamaño y unos requisitos de hardware mucho mayores.

## Limitaciones y advertencias

- Dominio muy restringido: solo está entrenado para el vocabulario y las opciones del enrutamiento del robot OpenArm SciEdu; fuera de ese contexto, las salidas no son fiables.
- Dependencia estricta del formato de entrada: los campos de contexto, el separador || y las opciones de choice deben coincidir con los del repositorio (nari_route.py, variante short_stop). Cualquier otra formulación queda fuera de la distribución de entrenamiento.
- Normalización obligatoria del texto: si no se aplica stt_form antes de la inferencia, el rendimiento puede degradarse, ya que entrenamiento, validación y servicio asumen la misma transformación.
- Idioma único: solo coreano; no hay soporte multilingüe documentado.
- Datos de entrenamiento privados y no publicados, lo que impide auditar la composición del dataset y los posibles sesgos.
- Riesgo de alucinación en la rama de lenguaje: aunque lm_weight 0.0 desactiva la mezcla con la salida textual en la configuración de servicio, el modelo conserva la cabeza de lenguaje y puede generar texto si se invoca fuera de decide().
- Licencia Apache 2.0 permite uso comercial, pero el código remoto (modeling_sysone.py) debe revisarse y confiarse explícitamente con trust_remote_code, lo que implica ejecutar código del autor.
- Tamaño del repositorio de 67,7 GB, muy superior al de los pesos en bf16, lo que complica la descarga y el almacenamiento en entornos con recursos limitados.
- Sin métricas de benchmarks publicadas en la información disponible, lo que impide una evaluación comparativa objetiva.
- No hay garantías documentadas sobre el comportamiento ante entradas adversariales o ruido extremo de STT más allá de la clase unclear.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leapshared/nari-router-4b
- Modelo base: https://huggingface.co/blackmallangcow/nari-decision-4b
- Repositorio del autor con el script de enrutamiento y las mediciones (referenciado en la model card): dialogue/routing/nari_route.py y docs/measurements/routing.md, dentro del repositorio del autor; no se proporciona URL directa en la información disponible.
