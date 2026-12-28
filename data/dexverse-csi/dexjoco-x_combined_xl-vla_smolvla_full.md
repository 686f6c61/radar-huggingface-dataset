# Dexverse-CSI/DexJoCo-X_combined_XL-VLA_smolvla_full

## Resumen

DexJoCo-X_combined_XL-VLA_smolvla_full es una política de visión-lenguaje-acción (VLA) para manipulación robótica diestra, publicada por Dexverse-CSI bajo el identificador de Hugging Face `Dexverse-CSI/DexJoCo-X_combined_XL-VLA_smolvla_full`. El modelo está construido sobre SmolVLA, la arquitectura VLA compacta de 450 millones de parámetros de LeRobot (Hugging Face), y se presenta como una política única ("combined") que cubre tanto tareas de un solo brazo como tareas bimanuales dentro del entorno de simulación DexJoCo-X.

El entrenamiento cubre las 42 celdas (tarea, mano) disponibles (21 de un solo brazo y 21 bimanuales) durante 30.000 pasos, lo que lo convierte en un ejemplo de aprendizaje *cross-embodiment* y de política multi-tarea en un solo checkpoint. Los resultados de evaluación reportados son de 473/1050 episodios exitosos (45,0 %) en un solo brazo y 225/1050 (21,4 %) en bimanual, con 50 episodios por celda.

Es relevante porque muestra el estado actual de las políticas VLA pequeñas (sub-500 M de parámetros) aplicadas a manipulación diestra con espacio de acciones combinado, un caso de uso habitualmente reservado a modelos mucho más grandes. El repositorio pesa 0,9 GB en formato safetensors y se publicó el 28 de diciembre de 2026, sin descargas ni *likes* en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (política visión-lenguaje-acción de LeRobot); detalles internos no disponibles |
| Parametros totales | 450.097.062 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint de política en formato LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue la familia SmolVLA de LeRobot: una política VLA que combina un *backbone* de visión-lenguaje con un módulo de acción para emitir comandos motores a partir de observaciones visuales e instrucciones en lenguaje. La *model card* no detalla la composición interna (encoder visual, modelo de lenguaje, cabeza de acción, número de capas ni dimensión oculta), por lo que esa información debe considerarse no disponible.

El entrenamiento se realizó sobre el conjunto DexJoCo-X, cubriendo las 42 celdas (tarea, mano) —21 de un solo brazo y 21 bimanuales— durante 30.000 pasos, con un único checkpoint que agrupa ambas configuraciones. El modelo depende de dos espacios de acciones y observaciones denominados `DexJoCo-X_XL-VLA_space_combined_right_full` y `DexJoCo-X_XL-VLA_space_combined_left_full`, también publicados por Dexverse-CSI. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF, DPO u otras técnicas de ajuste por preferencias.

## Capacidades

- Generación de acciones motoras para manipulación robótica diestra a partir de observaciones visuales e instrucciones (pipeline `robotics`).
- Política única para tareas de un solo brazo y bimanuales ("combined").
- Soporte *cross-embodiment*: cubre 42 celdas (tarea, mano) con un solo checkpoint.
- Integración con el ecosistema LeRobot (`pretrained_model`), con archivos `settings.json` y `CONVENTION.md` que documentan convenciones de observación y acción.
- Evaluación reproducible mediante `eval/metrics.json` con resultados por celda.
- No disponible: soporte de *tool calling*, agentes multi-paso, capacidades multilingües, modo *thinking*, visión general, audio o generación de texto libre.

## Casos de uso

- Evaluación comparativa de políticas VLA en simulación: el checkpoint permite reproducir la tabla principal "Cross-Dex" de Dexverse-CSI y comparar SmolVLA frente a otras arquitecturas VLA en las mismas 42 celdas.
- Investigación en *cross-embodiment*: sirve como línea base para estudiar cómo una única política compartida entre manos izquierda y derecha y entre configuraciones uni y bimanual afecta al rendimiento por tarea.
- Manipulación diestra de un solo brazo en simulación: las 21 celdas de un solo brazo alcanzan un 45,0 % de éxito (473/1050), útil para tareas de agarre y reorientación con manos articuladas.
- Desarrollo de *baselines* bimanuales: con 21,4 % de éxito (225/1050), el modelo sirve como referencia de partida para mejoras en coordinación de dos brazos.
- Integración en pipelines LeRobot: al cargarse como `pretrained_model` con `settings.json` y `CONVENTION.md`, puede insertarse en flujos de entrenamiento y evaluación existentes de LeRobot sin adaptadores adicionales.
- Prototipado de bajo coste computacional: con 450 M de parámetros y un repositorio de 0,9 GB, es viable ejecutar *rollouts* de evaluación en una única GPU de gama alta de consumo, algo inviable con VLA de varios miles de millones de parámetros.
- Estudio de espacios de acción combinados: los espacios `combined_right_full` y `combined_left_full` permiten investigar representaciones de acción unificadas para manos diestras.

## Benchmarks y rendimiento

Resultados reportados en la *model card* (50 episodios por celda, 21 celdas por configuración):

| Configuracion | Episodios exitosos | Total | Tasa de exito |
|---|---|---|---|
| Un solo brazo (21 celdas) | 473 | 1050 | 45,0 % |
| Bimanual (21 celdas) | 225 | 1050 | 21,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con otras políticas VLA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa basada en el tamaño (450 M de parámetros en safetensors, repositorio de 0,9 GB), la inferencia en FP16/BF16 requiere del orden de 1 GB para pesos más el *overhead* del encoder visual y los búferes de observación; no se especifica la cifra exacta.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es ejecutable en GPU de consumo con suficiente VRAM para el *backbone* visual, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente sí (sub-500 M de parámetros), aunque no se indica hardware validado.
- Opciones de despliegue: LeRobot (formato `pretrained_model` con `settings.json` y `CONVENTION.md`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son el *runtime* habitual para políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_XL-VLA_smolvla_full | 450.097.062 | no disponible | 45,0 % un brazo; 21,4 % bimanual (DexJoCo-X) | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (LeRobot, Hugging Face) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Otras politicas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos alternativos en la información proporcionada; la comparación numérica queda por tanto no disponible.

## Limitaciones y advertencias

- Tasa de éxito limitada: 21,4 % en bimanual y 45,0 % en un solo brazo sobre 50 episodios por celda; no es un modelo listo para producción sin ajuste o *fine-tuning* adicional.
- Entrenado exclusivamente para el entorno DexJoCo-X y sus 42 celdas; no hay evidencia de transferencia a otros simuladores o al mundo real.
- Dependencia de espacios de acción y observación específicos (`space_combined_right_full` y `space_combined_left_full`); un uso incorrecto de las convenciones documentadas en `CONVENTION.md` invalidaría las predicciones.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Idiomas no disponibles: no se especifica soporte multilingüe de las instrucciones en lenguaje natural.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto: no disponibles en la documentación.
- Modelo con 0 descargas y 0 *likes* en el Hub y publicado el mismo día de la consulta; no hay validación externa de los resultados reportados.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_XL-VLA_smolvla_full
- Espacio de acciones derecho: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_full
- Espacio de acciones izquierdo: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_full
- Perfil del autor: https://huggingface.co/Dexverse-CSI
