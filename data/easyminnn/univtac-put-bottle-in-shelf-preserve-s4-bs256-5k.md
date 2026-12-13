# easyminnn/univtac-put-bottle-in-shelf-preserve-s4-bs256-5k

## Resumen

univtac-put-bottle-in-shelf-preserve-s4-bs256-5k es un checkpoint de pesos de política (policy weights) entrenado con el framework Cosmos, en su variante cosmos3-tactile-wam, para una tarea de manipulación robótica concreta: introducir una botella en una estantería preservando el estado. El autor del repositorio es el usuario de Hugging Face easyminnn y el código de entrenamiento procede del repositorio github.com/jiminlx/cosmos-framework, en la rama alin-dev.

El artefacto publicado no es un modelo de lenguaje ni un modelo generativo de propósito general, sino el resultado final de un entrenamiento de 5.000 iteraciones (iter_000005000) con pesos EMA en bf16 en formato torch DCP. El repositorio ocupa 32,0 GB e incluye únicamente los pesos de la política final, sin estado del optimizador, lo que lo hace apto para evaluación o despliegue de la política aprendida, pero no para reanudar el entrenamiento.

La relevancia de esta ficha es limitada para el público general de desarrolladores: se trata de un experimento de investigación en robótica con aprendizaje por refuerzo o imitación sobre un framework propietario del ecosistema NAVER, con documentación mínima y sin métricas de rendimiento publicadas. No obstante, resulta útil como referencia para quienes trabajan con el framework Cosmos o con políticas táctiles para manipulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política entrenada con cosmos3-tactile-wam del framework Cosmos) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (distributed checkpoint), bf16 |
| Tamaño del repositorio | 32,0 GB |
| Checkpoint | iter_000005000 (pesos EMA finales) |
| Estado del optimizador | no incluido |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. El nombre del run (cosmos3-tactile-wam) sugiere una política de tipo world-action model con entrada táctil, integrada en el framework Cosmos del autor. El entrenamiento se realizó con un batch size de 256 (bs256) y 5.000 iteraciones, según la nomenclatura del checkpoint, partiendo de un directorio de checkpoints en almacenamiento NAVER DDN y con una configuración recogida en los ficheros config.yaml y launch_info.yaml del repositorio de código.

No se especifican el número de tokens, la composición del dataset, ni si hubo RLHF, DPO u otro tipo de ajuste. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. La única información sobre el proceso es que los pesos publicados corresponden a la EMA final de la política, generados por el componente FinalEMAWeights, y que el código de referencia se encuentra en el commit b903e790b5e76ecc11e06003b60994137860e930 de la rama alin-dev.

## Capacidades

- Ejecución de una política de manipulación robótica para la tarea específica de colocar una botella en una estantería preservando el estado.
- Entrada multimodal con componente táctil, según el nombre del run (tactile-wam).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión general.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Evaluación de políticas de manipulación en investigación: el checkpoint permite reproducir la política entrenada durante 5.000 iteraciones y comparar su comportamiento con otras variantes del mismo framework Cosmos.
- Benchmarking de world-action models táctiles: sirve como referencia para medir el efecto de la señal táctil en tareas de inserción de objetos en entornos estructurados.
- Reproducibilidad de experimentos: al publicarse los pesos EMA finales junto con el commit del código y los ficheros de configuración, un tercero puede reconstruir el pipeline de inferencia y verificar resultados.
- Desarrollo de sistemas de pick-and-place en robótica industrial: la tarea de introducir una botella en una estantería es representativa de operaciones de logística automatizada, y la política puede integrarse en un bucle de control perceptivo.
- Estudio de estabilidad de políticas entrenadas con batch grande: el run con bs256 y 5.000 iteraciones permite analizar la convergencia y la calidad de los pesos EMA frente a los pesos no promediados.
- Base para fine-tuning en tareas relacionadas: aunque no se incluye el estado del optimizador, los pesos pueden servir como inicialización para ajustes posteriores dentro del mismo framework.
- Docencia y divulgación en robótica con aprendizaje: el tamaño manejable del repositorio (32 GB) y la ausencia de dependencias de modelos de lenguaje lo hacen adecuado para prácticas centradas en políticas de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (32,0 GB) da una cota superior del espacio en disco necesario, pero no se especifica el consumo en memoria durante la ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato torch DCP requiere el framework Cosmos para su carga.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas táctiles para manipulación robótica) con parámetros, contexto, rendimiento, licencia y disponibilidad documentados.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no puede asumirse ningún permiso de uso comercial ni de redistribución.
- El repositorio no incluye el estado del optimizador, de modo que no es posible reanudar el entrenamiento desde este checkpoint.
- No se documentan sesgos conocidos, pero al ser una política entrenada para una tarea concreta, su comportamiento fuera de la distribución de entrenamiento es incierto.
- El riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras en el entorno físico.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa lenguaje natural de forma documentada.
- La ausencia de métricas de rendimiento impide validar la calidad de la política antes de desplegarla.
- El checkpoint depende de un commit concreto del framework Cosmos y de la rama alin-dev, lo que puede dificultar la reproducibilidad si el repositorio cambia.
- El tamaño de 32,0 GB y el formato torch DCP implican requisitos de almacenamiento y de toolchain específicos que no están documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/easyminnn/univtac-put-bottle-in-shelf-preserve-s4-bs256-5k
- Código del framework: https://github.com/jiminlx/cosmos-framework (commit b903e790b5e76ecc11e06003b60994137860e930, rama alin-dev)
