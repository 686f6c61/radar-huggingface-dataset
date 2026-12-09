# mvdelibas/tr-touch-hint-bc

## Resumen

`tr-touch-hint-bc` es un modelo de robótica basado en clonación de comportamiento (behavior cloning) desarrollado por el usuario mvdelibas. Resuelve una tarea concreta de manipulación en el simulador Meta-World: recoger un disco (puck) y colocarlo en un objetivo, donde el disco puede ser frágil, resbaladizo, pesado o normal, y todos los tipos tienen la misma apariencia visual. La política infiere el tipo de objeto a partir de una señal de "pista" (hint) extraída de un comando en turco y, opcionalmente, de lecturas de fuerza en las yemas de los dedos del agarre.

El modelo es una política de control (pipeline `robotics`) implementada en PyTorch plano, no en LeRobot. Recibe una imagen de cámara de 96×96, un vector de estado de 7 dimensiones (posición, apertura del agarre y fuerzas de contacto) y una etiqueta de pista de 5 clases, y emite una acción de 4 dimensiones (desplazamiento y comando de fuerza del agarre hasta 40 N). Su relevancia reside en que demuestra cómo combinar percepción táctil y comprensión del lenguaje en turco para desambiguar objetos visualmente idénticos en tareas de manipulación.

La información disponible es limitada: el modelo tiene 25 descargas y 0 likes, y la model card no detalla arquitectura interna, número de parámetros ni datos de entrenamiento más allá de las métricas de éxito. Todo lo que sigue se basa estrictamente en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de clonación de comportamiento, PyTorch plano; no LeRobot) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) para el comando de entrada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bcd_temasli_0.safetensors`) |

Especificaciones de interfaz:

| Elemento | Valor |
|---|---|
| Entrada visual | `observation.image`, forma (3, 96, 96), recortada y reducida desde cámara de 480×480 |
| Entrada de estado | `observation.state`, forma (7): x, y, z, apertura del agarre, fuerza yema izquierda, fuerza yema derecha, fuerza tangencial (en variante sin contacto solo los 4 primeros) |
| Entrada de lenguaje | `ipucu`, forma (1), clases: yok, kirilgan, kaygan, agir, normal (0-4) |
| Salida de acción | `action`, forma (4): dx, dy, dz, agarre (+1 = 40 N) |
| Robot | Meta-World Sawyer (brazo fijo, simulación), pinza con comando de fuerza y sensores en yemas |
| Entorno de validación | simulación (Meta-World pick-place-v3) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red (capas, tipo de encoder visual, etc.) en la información disponible. Se sabe que es una política de clonación de comportamiento entrenada sobre el dataset `mvdelibas/tr-touch-hint` y que se distribuye como pesos en formato safetensors cargables con un script `load.py`. La política no lee texto directamente: la clase de pista (0-4) proviene de una capa de lenguaje separada en turco, y el modelo de comportamiento solo consume esa etiqueta junto con la imagen y el estado.

El entrenamiento se realizó en el simulador Meta-World sobre la tarea pick-place-v3 con un brazo Sawyer de base fija, pinza con comando de fuerza y sensores de fuerza en las yemas de los dedos. Existen dos variantes: una "con contacto" (`bcd_temasli_*`) que usa las 7 dimensiones de estado incluyendo fuerzas, y una "sin contacto" (`bcd_temassiz_*`) que solo usa las 4 primeras. No se especifican en la información disponible el número de episodios de entrenamiento, la composición exacta del dataset ni si hubo técnicas adicionales como RLHF o DPO (no aplicables a una política de control de este tipo).

## Capacidades

- Manipulación robótica pick-and-place en simulación: recoger un disco y colocarlo en un objetivo.
- Desambiguación de objetos visualmente idénticos mediante una pista de clase derivada de un comando en turco (frágil, resbaladizo, pesado, normal).
- Uso opcional de percepción táctil (fuerzas en las yemas de los dedos y fuerza tangencial) para modular la fuerza de agarre.
- Comprensión de comandos en turco a través de una capa de lenguaje separada que clasifica la pista (el modelo de comportamiento no procesa texto directamente).
- Control de fuerza del agarre hasta 40 N (+1 = 40 N) mediante la dimensión de acción de pinza.
- Generalización limitada a comandos indirectos en turco: 125 comandos del tipo "cam gibi tut" evaluados con un clasificador de lenguaje de zero-shot.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Manipulación de objetos frágiles en simulación: el modelo ajusta la fuerza de agarre según la pista "frágil" para evitar romper el disco, logrando un 86,67 % de éxito en discos frágiles vistos en entrenamiento. Adecuado para investigar agarre sensible a la fuerza.
- Desambiguación por lenguaje natural en turco: un operador emite un comando como "Bu kırılgan, yavaşça alıp hedefe koy" y la capa de lenguaje extrae la pista que la política usa para decidir la estrategia de agarre.
- Investigación en percepción táctil: la variante con contacto usa las fuerzas de las yemas para modular el agarre, permitiendo estudiar la contribución de la señal táctil frente a la puramente visual (64,44 % con contacto e pista frente a 6,67 % sin contacto ni pista en discos frágiles).
- Evaluación de robustez ante pistas erróneas: el modelo permite medir el daño de una clasificación de lenguaje incorrecta (0/30 al llamar "frágil" a un disco pesado), útil para diseñar capas de lenguaje que se abstengan cuando no están seguras.
- Benchmark de clonación de comportamiento en Meta-World: sirve como referencia reproducible en la tarea pick-place-v3 con objetos de propiedades ocultas.
- Estudio de generalización fuera de distribución: el modelo se evaluó con discos "muy frágiles" fuera del rango de entrenamiento (64,44 % de éxito), lo que permite analizar la degradación ante condiciones no vistas.
- Prototipado de pipelines de lenguaje-a-acción en turco: la combinación de un clasificador de comandos y una política de control es un ejemplo de arquitectura modular para instrucciones en un idioma de bajos recursos.

## Benchmarks y rendimiento

Resultados de éxito en Meta-World pick-place-v3 (criterio: disco colocado en el objetivo sin romperse ni caerse). Episodios: 3 semillas × 30 = 90, salvo donde se indique.

| Variante | Condición | Éxito | Épocas | Tipo |
|---|---|---|---|---|
| bcd_temasli_* | Disco frágil, con pista | 78/90 (86,67 %) | 90 | Visto en entrenamiento |
| bcd_temasli_* | Disco muy frágil (fuera de rango), con pista | 58/90 (64,44 %) | 90 | Fuera de distribución |
| bcd_temasli_* | Disco frágil, sin pista | 44/90 (48,89 %) | 90 | Visto en entrenamiento |
| bcd_temassiz_* | Disco frágil, con pista | 58/90 (64,44 %) | 90 | Visto en entrenamiento |
| bcd_temassiz_* | Disco frágil, sin pista | 6/90 (6,67 %) | 90 | Visto en entrenamiento |
| bcd_temasli_* | Todos los tipos de disco, con pista (general) | 82 % | no disponible | Visto en entrenamiento |
| bcd_temasli_* | 125 comandos indirectos en turco, pista de clasificador zero-shot | 76,1 % | no disponible | No visto en entrenamiento |

Notas adicionales de la model card: con pista perfecta el éxito es 0,776; sin pista, 0,712; con un clasificador de n-gramas de caracteres, 0,605 (0,730 si se abstiene cuando no está seguro). Los denominadores de estas últimas cifras no se indican en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB y no se especifica el número de parámetros; por el tamaño de las entradas, 96×96 píxeles y estado de 7 dimensiones, es presumiblemente muy ligero, pero no se confirma).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible, aunque el reducido tamaño del repositorio sugiere que sí; no confirmado.
- Opciones de despliegue: PyTorch plano mediante el script `load.py`; no es compatible con LeRobot según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de control).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas de clonación de comportamiento con pista de lenguaje en turco y percepción táctil en Meta-World). No disponible.

## Limitaciones y advertencias

- Una pista incorrecta causa más daño que ninguna pista: llamar "frágil" a un disco pesado da 0/30 (agarre flojo y caída) y llamar "pesado" a uno frágil da 0-1/30 (lo aplasta). La capa de lenguaje debe abstenerse cuando no esté segura.
- Validado únicamente en simulación; las fuerzas de contacto son sin ruido, por lo que la transferencia a un robot real no está demostrada.
- El modelo de comportamiento no lee texto: depende de una capa de lenguaje externa que clasifique el comando en turco; errores de esa capa degradan el rendimiento (76,1 % con clasificador zero-shot frente a 77,6 % con pista perfecta).
- Rendimiento limitado fuera de distribución: 64,44 % en discos muy frágiles frente a 86,67 % en discos frágiles vistos.
- Sin percepción táctil y sin pista, el éxito cae al 6,67 % en discos frágiles, lo que evidencia una fuerte dependencia de ambas señales.
- Idioma: solo turco para los comandos; no se documenta soporte de otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni condiciones adicionales.
- No hay datos sobre sesgos, alucinación (no aplica a una política de control) ni latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/tr-touch-hint-bc
- Dataset: https://huggingface.co/datasets/mvdelibas/tr-touch-hint
