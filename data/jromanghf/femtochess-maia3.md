# jromanghf/femtochess-maia3

## Resumen

femtochess-maia3 es una conversión de formato de los pesos de Maia-3 5M, un transformer desarrollado por el CSSLab de la Universidad de Toronto que predice el movimiento que jugaría un humano de una determinada categoría Elo. El modelo original se distribuye en PyTorch (`maia3-5m.pt`) y esta versión lo reempaqueta en safetensors para que pueda consumirse desde FemtoChess, una implementación en Rust de un ordenador de ajedrez para tableros electrónicos basados en el microcontrolador ESP32-P4.

El autor de la conversión (jromanghf) declara explícitamente que no hay trabajo nuevo sobre el modelo: los tensores son los mismos valores float32, solo cambia el contenedor. Los cambios se limitan a almacenar una única copia de la matriz de sesgo de atención compartida entre bloques (`gab_shared_weight`) y a escribir la arquitectura en los metadatos del fichero (`history`, `dim_vit`, `num_blocks`), de modo que un lector no necesite información externa.

La relevancia es acotada pero concreta: permite ejecutar un modelo de ajedrez con perfil de juego humano en hardware embebido de gama baja, algo poco habitual, ya que la mayoría de motores de ajedrez neuronal requieren GPU. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos aún no se han subido o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Chessformer, según el paper arXiv:2605.19091) |
| Parametros totales | 5M (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | no disponible (modelo específico de ajedrez, sin entrada de texto) |
| Licencia | no disponible en el repo; el código del proyecto original es AGPL-3.0 |
| Formato de pesos | safetensors (`maia3-5m.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Maia3-5M es un transformer con 5 millones de parámetros, descrito en el paper *Chessformer* (arXiv:2605.19091) del CSSLab. Su tarea es predecir el movimiento que elegiría un jugador humano de un rating Elo dado, condicionando la predicción al nivel de juego. La arquitectura incluye una matriz de sesgo de atención compartida entre todos los bloques (`gab_shared_weight`), que en el checkpoint original aparece replicada en cada bloque y que la conversión almacena una sola vez tras verificar que las copias son idénticas.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión no modifica los pesos: mantiene los mismos valores float32 y los nombres y disposiciones de PyTorch (el peso de una capa Linear es `(out, in)`). La implementación en Rust de FemtoChess lee el fichero tensor a tensor y coincide con el código de referencia en PyTorch sobre 1000 posiciones, con el mismo movimiento principal en todas ellas y logits con una diferencia máxima de 2·10⁻⁵.

## Capacidades

- Predicción del movimiento que jugaría un humano de un rating Elo determinado en una posición de ajedrez.
- Modelado del estilo de juego humano, no de juego óptimo, orientado a entrenamiento y análisis.
- Inferencia en hardware embebido (ESP32-P4) mediante la implementación en Rust de FemtoChess.
- Carga autocontenida: la arquitectura se describe en los metadatos del fichero safetensors.
- No dispone de generación de texto, código, matemáticas, visión ni audio.
- No dispone de soporte de tool calling ni de razonamiento multi-paso.
- No dispone de capacidades multilingües: la entrada es una posición de ajedrez, no texto.

## Casos de uso

- Tableros de ajedrez electrónicos: el modelo se ejecuta en el ESP32-P4 de FemtoChess para sugerir o mostrar el movimiento que haría un jugador humano del nivel del usuario, sin necesidad de conexión a un servidor.
- Entrenamiento con sparring realista: al condicionar por Elo, permite a un jugador practicar contra un oponente que comete errores propios de su categoría, en lugar de contra un motor de fuerza máxima.
- Análisis de partidas por niveles: comparar los movimientos jugados por un humano con la distribución predicha por el modelo para un rating concreto y detectar desviaciones de estilo.
- Docencia y ajedrez escolar: un dispositivo de bajo coste y bajo consumo puede ofrecer respuestas con perfil humano adaptadas al nivel del alumno.
- Investigación en modelado cognitivo del ajedrez: el modelo sirve como referencia reproducible para estudiar cómo varía la selección de jugadas con el nivel de juego.
- Prototipado en Rust: la implementación de FemtoChess y el formato safetensors autocontenido facilitan integrar el modelo en otros proyectos Rust sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5M parámetros en float32, los pesos ocupan del orden de 20 MB, aunque no se confirma el tamaño exacto porque el repo figura con 0.0 GB.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en un microcontrolador ESP32-P4, no en GPU.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se han publicado requisitos ni pruebas en GPU.
- Opciones de despliegue: implementación en Rust de FemtoChess sobre ESP32-P4; lectura directa del fichero safetensors. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| femtochess-maia3 | 5M | no disponible | Predicción de jugadas humanas por Elo | no disponible | Hugging Face (0 descargas) |
| Maia3-5M (original) | 5M | no disponible | Predicción de jugadas humanas por Elo | no disponible | Hugging Face (UofTCSSLab) |
| Maia 2 | no disponible | no disponible | Predicción de jugadas humanas por Elo | no disponible | Repositorio CSSLab |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no declara licencia; el código del proyecto original es AGPL-3.0, lo que condiciona la redistribución y el uso en productos derivados. Conviene verificar la licencia de los pesos originales antes de cualquier uso comercial.
- No es un motor de ajedrez de fuerza máxima: predice jugadas humanas, incluyendo errores deliberados según el nivel, por lo que no debe usarse como referencia de juego óptimo.
- El repositorio figura con 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que el artefacto es de tamaño despreciable; conviene comprobar la integridad con el SHA-256 publicado.
- La conversión no ha sido validada más allá de las 1000 posiciones reportadas por el autor; no hay evaluación independiente.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de la distribución de posiciones de ajedrez.
- Al ser un modelo de 5M parámetros, su capacidad de representación es limitada en comparación con motores neuronales de mayor tamaño; no se han publicado métricas que cuantifiquen esa diferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jromanghf/femtochess-maia3
- Modelo base: https://huggingface.co/UofTCSSLab/Maia3-5M
- Código y paper del proyecto original: https://github.com/CSSLab/maia3
- Paper *Chessformer*: https://arxiv.org/abs/2605.19091
- Safetensors: https://github.com/huggingface/safetensors
