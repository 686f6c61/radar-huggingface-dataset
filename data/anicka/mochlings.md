# anicka/mochlings

## Resumen

Mochlings (Project Mochi) es un repositorio de puntos de control de enlace (bridge checkpoints) y adaptadores de ejecución en CPU para un experimento de vida artificial y terrario interactivo inspirado en Creatures (1996). Lo desarrolla anicka y no contiene un modelo de lenguaje autónomo: combina un ancestro BabyLM congelado (qyxu1994/instanton-childes-heavy, un transformer de aproximadamente 27 millones de parámetros) con capas de proyección sensoriomotora, cabezas de acción, una cabeza de puntero a objetivo, proyección de memoria episódica y estado de interacción.

El repositorio resuelve el problema de la IA encarnada de simulación: dotar a un agente de percepción aterrizada, máquinas de estado fisiológicas y controladores motores en lugar de un chatbot dirigido por prompts. Es relevante para investigadores interesados en interpretabilidad mecanística, agentes encarnados de baja escala y experimentos de vida artificial que corren íntegramente en CPU sin exigir GPU.

Los artefactos publicados están vacíos en tamaño (0.0 GB) y carecen de pipeline y de idiomas declarados; los puntos de control se cargan exclusivamente desde el juego y el runtime de Mochlings.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer congelado (ancestro BabyLM) + capas de proyección sensoriomotora, cabezas de acción y cabeza de puntero a objetivo |
| Parametros totales | Aproximadamente 27 millones en el ancestro congelado; parámetros adicionales de adaptadores no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefactos `.pt` en punto flotante; ejecución en CPU) |
| Idiomas soportados | No disponible |
| Licencia | MIT (código, bridge checkpoints y adaptadores) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Cada Mochling parte de un transformer congelado de aproximadamente 27 millones de parámetros, el ancestro BabyLM `qyxu1994/instanton-childes-heavy`, que no se incluye dentro de los ficheros `.pt` de enlace. Sobre él se añaden capas aprendidas de proyección sensoriomotora, cabezas de acción, una cabeza de puntero a objetivo, proyección de memoria episódica, percepción del cuidador y estado de interacción de trabajo. El ancestro permanece congelado durante el entrenamiento de los puentes.

Los puntos de control publicados son variantes incrementales: MVP-0.7b (estado de interacción de trabajo y puente sensoriomotor con memoria episódica), MVP-0.10 (encarnación del cuidador, acción PUSH y control motor condicionado por lenguaje) y MVP-0.11 (puente de dinámica de entorno con novedad de eventos, recompensa modulada por necesidades y diseños con semilla). Los adaptadores de runtime incluyen habla aterrizada (v3 y v4 RC1), forrajeo motor (v1) y un adaptador motor desambiguado por trayectoria (V6). No se han publicado datos sobre número de tokens, composición del dataset de los adaptadores, ni uso de RLHF o DPO en la información disponible.

## Capacidades

- Percepción aterrizada y máquinas de estado fisiológicas, en lugar de generación de texto mediante prompts.
- Control motor condicionado por lenguaje (MVP-0.10).
- Cabeza de puntero a objetivo y proyección de memoria episódica.
- Habla aterrizada mediante adaptador (`speech_grounded_v3.pt` y `speech_grounded_v4_rc1.pt`).
- Forrajeo motor y desambiguación por trayectoria en adaptadores específicos.
- Estado de interacción de trabajo y percepción del cuidador.
- Ejecución completamente local en CPU sin CUDA.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en IA encarnada: usar los puentes y adaptadores como banco de pruebas para estudiar cómo un transformer congelado de 27 millones de parámetros adquiere control sensoriomotor aterrizado en un entorno simulado.
- Interpretabilidad mecanística: analizar la cabeza de puntero a objetivo, la proyección de memoria episódica y las cabezas de acción para trazar cómo se mapean percepciones y estado fisiológico a acciones concretas.
- Experimentos de vida artificial: reproducir el terrario jugable con diseños con semilla, novedad de eventos y recompensa modulada por necesidades para estudiar dinámicas emergentes en agentes.
- Evaluación de habla aterrizada: probar `speech_grounded_v4_rc1.pt` en interacciones con el cuidador y registrar fallos conocidos (respuestas irrelevantes o repetitivas ante preguntas fuera de tema) como criterio de falsificación.
- Docencia y demostración offline: ejecutar el AppImage de Linux x86_64 en equipos sin GPU para mostrar un agente encarnado completo sin dependencias de red.
- Desarrollo de controladores motores: sustituir o comparar `motor_foraging_v1.pt` y `traj_disambiguated.pt` en tareas de forrajeo y desambiguación de trayectorias dentro del terrario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU; la model card indica explícitamente que no se requiere GPU.
- VRAM estimada: no disponible (el ancestro de aproximadamente 27 millones de parámetros y los adaptadores corren en CPU).
- GPU recomendadas: no aplica ni se especifican.
- Cabe en cualquier equipo con CPU compatible con PyTorch; no se detallan requisitos mínimos de memoria RAM.
- Opciones de despliegue: AppImage offline de Linux x86_64 (v0.1.0) y ejecución desde fuente con `uv`, `mochi-terrarium --family-demo`; el lanzador descarga `mvp-0.11` en la primera ejecución y escribe un sidecar SHA-256 de procedencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (vida artificial encarnada con ancestro BabyLM congelado).

## Limitaciones y advertencias

- El adaptador de habla aterrizada es temprano e imperfecto: un Mochling dormido puede seguir insistiendo en que no tiene sueño, y `speech_grounded_v4_rc1.pt` puede responder de forma irrelevante o repetitiva a preguntas fuera de tema.
- No se reclama juego autónomo de pelota sin intervención.
- Los ficheros son puentes y adaptadores dependientes del juego y del runtime de Mochlings; no son modelos de lenguaje independientes.
- El código y los pesos del ancestro Instanton se documentan como MIT, pero la mezcla de entrenamiento BabyLM incluye corpus con términos heterogéneos, incluidas restricciones de investigación y no comercial; no debe asumirse que el corpus ancestral sea redistribuible ni comercialmente libre.
- El repositorio de Hugging Face figura con 0.0 GB y sin pipeline ni idiomas declarados; la disponibilidad de los artefactos depende del runtime y del lanzador.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anicka/mochlings
- Página del juego: https://www.anicka.net/mochlings/
- Release v0.1.0 (AppImage Linux x86_64): https://github.com/anicka-net/mochlings/releases/tag/v0.1.0
- Código fuente y notas de investigación: https://github.com/anicka-net/mochlings
- Ancestro BabyLM: https://huggingface.co/qyxu1994/instanton-childes-heavy
