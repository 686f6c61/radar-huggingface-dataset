# GinDuck/microduck-gin-sock-r29

## Resumen

GinDuck/microduck-gin-sock-r29 ("QuackPack Sock r29") es una política de control para el robot bípedo microduck, desarrollado por Pollen Robotics, publicada por el autor GinDuck en Hugging Face. Resuelve la locomoción continua del robot: no es una skill puntual, sino una política perpetua que se ejecuta de forma indefinida (un *gait*) dentro de una ranura de política de la plataforma.

Técnicamente es un modelo de reinforcement learning exportado a ONNX, con 61 dimensiones de observación y 14 acciones, ejecutado a 50 Hz. El tamaño del repositorio es de 0,0 GB según la ficha de Hugging Face, lo que sugiere un archivo de pesos extremadamente pequeño, coherente con una política compacta de control embebido en lugar de una red de gran tamaño.

Su relevancia es limitada y experimental: la propia model card indica que es "simulation only", con un número de descargas y likes igual a 0, y con datos de entrenamiento reconstruidos a partir de runs de otros autores (jrubiosainz y DenRakEiw). Es interesante como ejemplo de ecosistema de políticas de RL para robótica de bajo coste, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para control robótico; arquitectura de red no especificada |
| Parametros totales | no disponible (tamano de repo 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera con 61-D de observación y ventana de control a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportado en ONNX; normalizador de observaciones integrado en policy.onnx) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (schema 2 del policy manifest de microduck) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de la red: solo especifica el contrato de interfaz (61 dims de observación cruda, 14 acciones, 50 Hz) y que el normalizador de observaciones está horneado dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones sin normalizar. El formato de despliegue es un manifiesto JSON conforme al schema 2 de `docs/policy-manifest.md` del repositorio del daemon de microduck.

El entrenamiento se basó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y el propio autor advierte de que el export se realizó desde un checkout con cambios sin registrar. Los ecosistemas de entrenamiento descritos son híbridos: según la card, los arranques 1-3 provienen de una búsqueda propia sobre runs previos de jrubiosainz y DenRakEiw, mientras que 4-5 reproducen el relevo `relay106` de jrubiosainz, construido sobre DenRakEiw v21. No se reportan datos sobre número de episodios, función de recompensa, algoritmo de RL (PPO u otro) ni detalles de simulación.

## Capacidades

- Locomoción continua: política perpetua que se ejecuta hasta que se le indique lo contrario, pensada como gait en una ranura de política.
- Observación de 61 dimensiones y salida de 14 acciones a 50 Hz, correspondiente al espacio de control del microduck.
- Inferencia sobre ONNX con normalizador de observaciones incorporado en el propio archivo.
- Carga directa en robot físico mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-r29`.
- Unidad de medida en el sistema microduck en general: locomoción bípeda de un robot de bajo coste con actuadores de hobby.
- Reproducibilidad de relevos: la card describe si la política convoluciona sobre arranques de búsqueda propia o sobre cadenas de relevos de otros autores.
- No dispone de generación de texto, tool calling, soporte de agentes, capacidades multilingües, visión ni audio, ni modo de razonamiento.

## Casos de uso

- Investigación en locomoción bípeda: sirve como punto de partida (*baseline*) para experimentos de RL en el robot microduck; la card facilita la rama y commit del repo de entrenamiento para reproducir el entorno.
- Evaluación de relevos y cadenas de autoría: dado que los arranques 4-5 reproducen `relay106` de jrubiosainz sobre DenRakEiw v21, la política es útil para analizar cómo se componen mejoras entre relevos en un mismo ecosistema.
- Demostración continua en simulación: al ser perpetua y estar pensada para ejecutarse hasta recibir orden de parada, encaja en demos largas de caminata dentro de simuladores compatibles con microduck.
- Banchmarking de formatos ONNX embebidos: la integración del normalizador dentro de `policy.onnx` y el manifiesto en schema 2 la convierten en referencia para probar el *pipeline* de exportación de políticas de `microduck_rl`.
- Docencia e iniciación en robótica: al ser un formato de política cargable con un comando `robotctl`, sirve para practicar el flujo de carga de políticas en robot sin escribir infraestructura de inferencia.
- Seguimiento de competiciones: la card remite a `Arena` y a la app QuackPack (https://www.imundo.ch/quackpack/) para seguir carreras y copas, por lo que puede usarse como referencia de políticas que participan en esos eventos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de recompensa, velocidad de marcha, distancia recorrida, tasa de caídas ni comparaciones cuantitativas con otras políticas del mismo robot.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0,0 GB, lo que orienta a una política muy compacta plausiblemente ejecutable en CPU.
- GPU recomendadas: no disponible; no se requieren requisitos específicos en la card.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño declarado del repositorio, aunque no hay confirmación.
- Despliegue: carga en el robot mediante `robotctl policy load <slot>`, según el daemon de microduck. La card no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de control robótico.
- Latencia y throughput: no disponibles; el bucle de control especificado es de 50 Hz, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

No se han encontrado en la información disponible policies comparables publicadas para el microduck ni datos de benchmark que permitan contrastar redes o política concreta. Las únicas referencias son las cadenas de autore citadas en la card:

| Politica o run | Origen | Uso en esta ficha | Comparativa técnica |
|---|---|---|---|
| GinDuck/microduck-gin-sock-r29 | GinDuck | Política descrita | Arranques 1-3 de búsqueda propia relativos a jrubiosainz y DenRakEiw |
| DenRakEiw v21 | DenRakEiw | Base de los arranques 4-5 | Descrita como base de `jrubiosainz relay106` |
| jrubiosainz relay106 | jrubiosainz | Relevo reproducido por gin-sock-r29 | Construida sobre DenRakEiw v21 |

No se dispone de parámetros, contexto, rendimiento ni licencia de estas alternativas, por lo que no es posible hacer una comparativa cuantitativa.

## Limitaciones y advertencias

- "Simulation only": la card advierte expresamente de que no está validada en robot físico.
- Licencia no disponible: sin licencia declarada no hay datos sobre permisos de uso comercial ni de redistribución; debe tratarse como uso no autorizado por defecto hasta confirmación del autor.
- Idiomas no disponibles: no aplica, pero los campos de Hugging Face están vacíos, lo que dificulta la clasificación para uso multilingüe o cualquiera.
- Export no reproducible exactamente: la card indica que el export se hizo desde un checkout con cambios sin registrar, por lo que la política final no se puede reconstruir bit a bit desde `debcfcae0`.
- Procedencia mixta: los arranques provienen de runs de terceros y de relevos, lo que complica atribuir el rendimiento a una búsqueda propia.
- Normalizador integrado: alimentarlo con observaciones normalizadas por error producirá un comportamiento incorrecto.
- Sin métricas de seguridad ni de estabilidad: no hay información sobre tasa de caídas, límites de torque ni comportamientos anómalos.
- Riesgo de alucinación: no aplica, el modelo no genera lenguaje.
- Contexto y memoria limitados por diseño: no hay ventana histórica más allá de las 61 dimensiones de observación del bucle de control.
- Repositorio sin uso: descargas y likes a cero en la ficha; ausencia de validación por la comunidad.
- La búsqueda web no devolvió información relevante del modelo: el único resultado encontrado trata de comparativas de insecticidas, por lo que toda la ficha se apoya en la model card y la ficha de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-r29
- Repositorio de microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- App QuackPack para seguir la Arena y las copas: https://www.imundo.ch/quackpack/
- Repositorio de entrenamiento citado: pollen-robotics/microduck_rl, rama `talent-3`, commit `debcfcae0` (no se incluye URL en la información proporcionada)
- Referencia al manifiesto: `docs/policy-manifest.md` en el repositorio del daemon (no se incluye URL en la información proporcionada)
