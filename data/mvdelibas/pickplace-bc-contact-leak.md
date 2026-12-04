# mvdelibas/pickplace-bc-contact-leak

## Resumen

`mvdelibas/pickplace-bc-contact-leak` es un conjunto de nueve políticas de imitación (behaviour cloning) entrenadas para la tarea `pick-place-v3` del benchmark Meta-World, con un gripper controlado por fuerza. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de investigación en robótica que sirve como demostración empírica de un fenómeno de confusión causal en el aprendizaje por imitación. Lo publica el usuario `mvdelibas` junto con el dataset `mvdelibas/pickplace-force-grip-contact-leak`, los resultados completos y el código de evaluación.

La contribución principal es un experimento controlado: las nueve políticas comparten arquitectura y datos de entrenamiento, y solo difieren en la composición del vector de estado de entrada. El grupo `leaky_state8` incluye la fuerza del actuador del gripper como variable de estado; como esa señal es un eco del comando de agarre anterior, las políticas aprenden a copiar su última acción (confusión causal) y su tasa de éxito cae al 19 %, frente al 90-91 % de los grupos que excluyen esa variable.

El repositorio tiene un tamaño de 0,0 GB (pesos de redes pequeñas), cero descargas y cero likes en el momento de la consulta, y está liberado bajo CC0-1.0. Es relevante para investigadores que diseñan observaciones en robótica con sensores táctiles o de fuerza, porque cuantifica con datos cómo una variable de estado aparentemente informativa puede degradar una política.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con spatial softmax + MLP (política de behaviour cloning) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: imagen 96x96 + vector de estado) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC0-1.0 |
| Formato de pesos | `.pt` (PyTorch `torch.save`), cargados con `torch.load` |

## Arquitectura y entrenamiento

Cada política es una red pequeña que combina una CNN con spatial softmax sobre un recorte de cámara de 96x96 píxeles y un MLP que fusiona las características visuales con el vector de estado. La salida es una acción de 4 dimensiones: `dx`, `dy`, `dz` y `grip`. El entrenamiento es behaviour cloning supervisado sobre el dataset `mvdelibas/pickplace-force-grip-contact-leak`, en el entorno Meta-World `pick-place-v3` con un gripper comandado por fuerza.

El diseño experimental es la parte destacable: las nueve políticas se agrupan en tres variantes que solo cambian el vector de estado. `leaky_state8` usa mano, apertura del gripper, fuerzas de las almohadillas y fuerza del actuador del gripper (8 dimensiones); `fixed_state7` usa las mismas señales sin la fuerza del actuador (7 dimensiones); `no_contact_state4` usa solo mano y apertura del gripper (4 dimensiones). El resultado reportado con 3 semillas y 150 episodios es de 29/150 (19 %) para la variante leaky, 135/150 (90 %) para la variante de 7 dimensiones y 136/150 (91 %) para la de 4 dimensiones. La explicación del autor es que la fuerza del actuador es un eco del comando de agarre previo, lo que induce a las políticas a copiar la última acción. Los nombres de fichero están en turco: `temasli` significa con contacto y `temassiz` sin contacto.

## Capacidades

- Control robótico de pick-and-place en simulación: genera acciones de 4 dimensiones (desplazamiento y agarre) a partir de una imagen de 96x96 y un vector de estado.
- Procesamiento de observaciones visuales y de estado fusionadas mediante CNN con spatial softmax y MLP.
- Comportamiento reactivo de imitación entrenado por supervisión, sin planificación explícita ni memoria de largo plazo.
- Tres variantes de entrada de estado que permiten estudiar el efecto de variables de contacto y fuerza en el rendimiento.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni otras capacidades propias de modelos fundacionales.

## Casos de uso

- Estudio de confusión causal en aprendizaje por imitación: usar las tres variantes para reproducir el experimento y medir cómo la inclusión de una señal redundante (fuerza del actuador) degrada la política del 90 % al 19 % de éxito.
- Diseño de espacios de observación en robótica táctil: servir de referencia para decidir qué señales de fuerza incluir en el vector de estado antes de entrenar políticas con grippers comandados por fuerza.
- Docencia en robótica e imitación: el código mínimo (`bc.py` con la clase `BC`) y los checkpoints pequeños permiten montar prácticas de behaviour cloning en CPU sin infraestructura pesada.
- Validación de pipelines de evaluación en Meta-World: reutilizar el código de evaluación del dataset asociado para comprobar la reproducibilidad de resultados con 3 semillas y 150 episodios.
- Baseline de comparación para nuevas políticas: los tres grupos actúan como control experimental frente a arquitecturas o datos alternativos en `pick-place-v3`.
- Análisis de ablación de sensores: comparar `fixed_state7` y `no_contact_state4` para determinar si las fuerzas de las almohadillas aportan información útil en esta tarea concreta.

## Benchmarks y rendimiento

| Política | Estado de entrada | Éxito (3 semillas, 150 episodios) |
|---|---|---|
| `leaky_state8` | mano, apertura, fuerzas de almohadillas + fuerza del actuador | 29/150 (19 %) |
| `fixed_state7` | mano, apertura, fuerzas de almohadillas | 135/150 (90 %) |
| `no_contact_state4` | mano, apertura | 136/150 (91 %) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; son redes CNN + MLP pequeñas con entradas de 96x96, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente, e incluso la inferencia en CPU es viable (el ejemplo de la model card carga el checkpoint con `map_location="cpu"`).
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, etc.) y previsiblemente en GPUs integradas.
- Opciones de despliegue: PyTorch nativo mediante el fichero `bc.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mvdelibas/pickplace-bc-contact-leak` | BC (CNN + MLP) | Imagen 96x96 + estado | Meta-World `pick-place-v3` | CC0-1.0 | Hugging Face |
| Políticas BC estándar de Meta-World | BC | Imagen + estado | `pick-place-v3` | según implementación | Repositorios de investigación |
| Políticas de RL (p. ej. SAC, PPO) sobre Meta-World | RL | Imagen + estado | `pick-place-v3` | según implementación | Repositorios de investigación |

No se dispone de datos comparativos de rendimiento con esas alternativas en la información proporcionada; la comparación se limita al tipo de modelo y la tarea.

## Limitaciones y advertencias

- Solo validado en simulación; el autor indica explícitamente que no se ha validado en un robot real.
- El rendimiento de la variante leaky (19 %) demuestra una fragilidad grave ante variables de estado redundantes; no debe interpretarse como una política útil para producción.
- Los nombres de fichero y variables internas están en turco (`temasli`, `temassiz`, `durum_boyut`, `agirlik`, `eylem`), lo que puede complicar su integración en otros proyectos.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de la distribución de entrenamiento más allá de los resultados reportados.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni generación de código.
- Licencia CC0-1.0: permite uso comercial y modificación sin restricciones, pero al ser un artefacto de investigación no hay garantías de idoneidad.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validación por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/pickplace-bc-contact-leak
- Dataset asociado: https://huggingface.co/datasets/mvdelibas/pickplace-force-grip-contact-leak
- Código de evaluación y resultados completos: incluidos en el repositorio del dataset `mvdelibas/pickplace-force-grip-contact-leak` (según la model card)
- Meta-World (benchmark): https://meta-world.github.io/
