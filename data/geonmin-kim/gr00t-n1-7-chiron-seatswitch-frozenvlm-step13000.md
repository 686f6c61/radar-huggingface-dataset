# geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000

## Resumen

GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000 es un checkpoint de robótica de tipo vision-language-action (VLA) obtenido mediante fine-tuning de `nvidia/GR00T-N1.7-3B`. Lo publica el usuario geonmin-kim y está especializado en una única tarea: predecir la posición donde un brazo robótico debe pulsar un interruptor de asiento (seat switch) a partir de imágenes de muñeca, profundidad, estado articular y una instrucción en lenguaje natural. El modelo es, por tanto, una política de imitación entrenada sobre el dataset `geonmin-kim/chiron-seat-switch-duco-gcr7`, no un modelo de propósito general.

La arquitectura subyacente es GR00T N1.7 de NVIDIA, un modelo de 3.144.016.000 parámetros que combina un codificador de visión, un modelo de lenguaje y una cabeza de acción. En este checkpoint concreto se congela el VLM (codificador visual y modelo de lenguaje) y solo se entrena la cabeza de acción, con 1.620 millones de parámetros entrenables. El entrenamiento se realizó durante 13.000 pasos con 8 GPU NVIDIA B300 en aproximadamente una hora.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo reproducible de adaptación de un VLA generalista a una tarea industrial muy específica mediante LeRobot, con datos propios y una receta de entrenamiento documentada. No obstante, es un artefacto de investigación con cero descargas y sin métricas de éxito publicadas en la tarea final, por lo que no debe considerarse listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (codificador visual + modelo de lenguaje + cabeza de acción con flow matching) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (las instrucciones del dataset están en coreano, según el README) |
| Licencia | NVIDIA Open Model License (heredada del modelo base) |
| Formato de pesos | safetensors (checkpoint LeRobot/GR00T N1.7) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B` con el embodiment `new_embodiment`. La política recibe como entrada una imagen de color de muñeca, una imagen de profundidad de 3 canales, seis posiciones articulares y una instrucción textual. La salida es un vector de 15 campos definido en `labels.csv`: desplazamiento en 3 ejes entre el punto de pulsación y el punto de mira, eje del interruptor en 3 componentes, dirección, velocidad, límite de fuerza, timeout y cinco campos que identifican el interruptor objetivo. Estos valores se repiten a lo largo de un chunk de 40 pasos. La ejecución física del empuje no la realiza este modelo, sino un controlador separado.

El entrenamiento congela el codificador visual y el modelo de lenguaje (valores por defecto de GR00T) y solo actualiza la cabeza de acción, con 1.620 millones de parámetros entrenables. Se usaron 64 de batch (8 GPU × 8), 13.000 pasos, learning rate 1e-4 con schedule cosine y warmup del 5 %, y dropout de estado articular de 0.2. La normalización es min-max con percentiles q01/q99; las columnas de posición de pulsación se calculan con cuatro muestras por frame registradas en `stats.json`. El split reserva 102 de 1.016 episodios como hold-out, estratificado por tarea y fecha de grabación con seed 0 (`split.json`). El entrenamiento completo llevó aproximadamente una hora en 8 GPU NVIDIA B300.

La pérdida de validación (flow matching) sobre el hold-out evolucionó de 0.045 a 1.000 pasos, a un mínimo de 0.0225 a 7.500 pasos, y repuntó a 0.0264 a 13.000 pasos, lo que sugiere un cierto sobreajuste en la fase final. El autor indica explícitamente que no ha medido todavía el error de posición de pulsación en milímetros ni la tasa de acierto del interruptor objetivo en inferencia de tres etapas.

## Capacidades

- Predicción de punto de contacto para pulsar interruptores de asiento a partir de percepción visual y de profundidad.
- Procesamiento multimodal: imagen de color de muñeca, mapa de profundidad de 3 canales, estado articular de 6 grados de libertad e instrucción en lenguaje natural.
- Inferencia por etapas: primera etapa con imagen completa y profundidad de 8 bits; etapas 2 y 3 con recortes centrados en el punto de mira de 0.2 m y 0.1 m respectivamente, remuestreados a 640×480, más un mapa de coordenadas XYZ de la herramienta.
- Generación de comandos de acción estructurados en 15 campos (desplazamiento, eje, dirección, velocidad, límite de fuerza, timeout e identificación del interruptor).
- Salida en chunks de 40 pasos con valores repetidos para estabilidad del controlador.
- No soporta tool calling, function calling, razonamiento multi-paso genérico ni generación de texto libre: es una política de robótica, no un asistente conversacional.
- Capacidades multilingües: no documentadas; las instrucciones del dataset están en coreano.
- No incluye visión general, audio ni modo de razonamiento explícito más allá del pipeline VLA.

## Casos de uso

- Automatización de pruebas de interruptores en línea de montaje: el modelo predice el punto exacto de pulsación sobre un asiento y entrega el vector de acción al controlador, que ejecuta el empuje. Adecuado porque la tarea está acotada y el modelo fue entrenado específicamente sobre ella.
- Investigación en adaptación de VLA a dominios industriales: sirve como referencia reproducible de fine-tuning con VLM congelado y solo cabeza de acción entrenada, útil para comparar recetas de entrenamiento.
- Prototipado de pipelines LeRobot: al publicarse `code/` con `chiron_data.py`, `prep.py`, `train.py` y `run.sh`, se puede reutilizar la infraestructura para otras tareas de manipulación con el mismo esquema de datos.
- Validación de percepción con profundidad en robótica de precisión: el uso de recortes progresivos (0.2 m y 0.1 m) y mapas XYZ permite estudiar cómo afecta la resolución espacial a la precisión del punto de contacto.
- Generación de datos sintéticos de política para simulación: las salidas estructuradas en 15 campos pueden alimentar simuladores que reproduzcan la tarea de pulsación antes de desplegar en hardware.
- Benchmark interno de generalización entre grabaciones: el split estratificado por fecha permite evaluar la robustez del modelo ante cambios de iluminación, posición o utillaje entre sesiones de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la pérdida de validación de flow matching sobre el hold-out:

| Metrica | Paso 1.000 | Paso 7.500 | Paso 13.000 |
|---|---|---|---|
| Pérdida de validación (flow matching) | 0.045 | 0.0225 (mínimo) | 0.0264 |

El autor declara que el error de posición de pulsación en milímetros y la tasa de acierto del interruptor objetivo en inferencia de tres etapas no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.144 millones de parámetros en safetensors, la inferencia en fp16 requeriría del orden de 6-7 GB solo para pesos, más memoria para activaciones y buffers de imagen, por lo que se recomienda al menos 16-24 GB.
- GPU recomendadas: el entrenamiento se realizó en 8 × NVIDIA B300; para inferencia se puede usar una GPU de datacenter (A100, H100, L40S) o una consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) en fp16; en tarjetas de 8-12 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: LeRobot con la integración de GR00T N1.7 (librería declarada en la model card). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para una política VLA de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000 | 3.144 M | no disponible | Pulsación de interruptor de asiento (fine-tuning) | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3.000 M aprox. | no disponible | VLA generalista de manipulación | NVIDIA Open Model License | Hugging Face (modelo base) |
| Políticas de imitación tipo ACT / Diffusion Policy | variable (decenas a cientos de M) | no aplica | Manipulación específica por tarea | variable (MIT/Apache en muchos casos) | Hugging Face / LeRobot |

La comparación con el modelo base es la más directa: este checkpoint hereda la arquitectura y añade especialización, a costa de perder generalidad. Frente a políticas ligeras como ACT o Diffusion Policy, GR00T N1.7 aporta el componente de lenguaje y percepción preentrenada, pero con un coste computacional mucho mayor. No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo predice la posición de pulsación de interruptores de asiento dentro del dominio del dataset de entrenamiento; no generaliza a otras tareas de manipulación.
- Sin métricas de éxito en la tarea final: el autor no ha medido error en milímetros ni tasa de acierto del interruptor, por lo que se desconoce su fiabilidad real en producción.
- Señal de sobreajuste: la pérdida de validación repunta de 0.0225 (paso 7.500) a 0.0264 (paso 13.000), lo que sugiere que el checkpoint final no es el óptimo en validación.
- Dependencia de un controlador externo: el modelo no ejecuta el empuje físico; requiere un controlador separado que interprete los 15 campos de salida.
- Dependencia de calibración de cámara y profundidad: los recortes de 0.2 m y 0.1 m y los mapas XYZ asumen una geometría de sensor concreta; cambios de montaje o calibración pueden degradar la predicción.
- Idiomas: las instrucciones del dataset están en coreano; no hay evidencia de soporte multilingüe.
- Licencia: NVIDIA Open Model License, heredada del modelo base; conviene revisar sus condiciones antes de cualquier uso comercial, ya que no es una licencia permisiva estándar tipo Apache 2.0.
- Sesgos: no documentados; al entrenarse sobre un único dataset de un entorno concreto, puede heredar sesgos de posición, iluminación y utillaje de las grabaciones.
- Riesgo de alucinación de acciones: como política generativa, puede producir comandos plausibles pero incorrectos si la escena se sale de la distribución de entrenamiento; se recomienda validación con límites de fuerza y timeout (que el propio modelo emite) antes de ejecutar.
- Madurez: cero descargas y cero likes en el momento de la ficha; es un artefacto de investigación, no un modelo validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geonmin-kim/GR00T-N1.7-chiron-seatswitch-frozenVLM-step13000
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/chiron-seat-switch-duco-gcr7
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
