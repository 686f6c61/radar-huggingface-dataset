# jgk948/inkling-2-mini-simple-lens-v16

## Resumen

Inkling-2-Mini Simple Lens v16 es un artefacto de interpretabilidad mecanicista publicado por el usuario jgk948 en Hugging Face, no un modelo de lenguaje completo. Se trata de un conjunto de mapas de traducción residual de bajo rango (rank-128) que se aplican por visita sobre las activaciones de un modelo base denominado inkling-2-mini, presumiblemente un transformer con capas recurrentes o "loopeadas". Cada mapa transforma el estado oculto `h` mediante la fórmula `h' = h + ((rms_norm(h) @ A_v) @ B_v + b_v) * rms(h)`, lo que permite aproximar el efecto de una visita concreta sobre la representación interna sin ejecutar la capa completa.

El artefacto se enmarca en el NDIF Looped Lens Challenge, una iniciativa de interpretabilidad centrada en modelos con cómputo recurrente, donde resulta especialmente costoso rastrear cómo evoluciona la representación a lo largo de múltiples pasadas. El equipo autor, loop-cartography, incluye diez visitas concretas (finales de la pasada 2 y la pasada 3: índices 26, 27, 28, 29, 34, 35, 36, 38, 39 y 40) con un peso total de 11,30 MB en fp16, lo que lo convierte en un complemento ligero para herramientas de análisis de activaciones.

Su relevancia es acotada pero específica: ofrece una vía barata de aproximar visitas intermedias en un modelo loopeado, útil para investigadores que estudian circuitos, sondas lineales o atribución sin acceso a cómputo intensivo. No es un modelo generativo ni sustituye al modelo base; es una lente de interpretabilidad entrenada sobre aproximadamente 19.500 ejemplos de razonamiento de un salto y multi-salto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mapas residuales de bajo rango (rank-128) por visita sobre un modelo loopeado; no es un transformer completo |
| Parámetros totales | No disponible (11,30 MB en fp16; ~1,13 MB por visita) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos almacenados en fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (probablemente safetensors o binario; el repo ocupa 0,0 GB según Hugging Face) |

## Arquitectura y entrenamiento

El artefacto implementa una lente residual de bajo rango por visita. Para cada índice de visita `v`, se almacenan dos matrices `A_v` y `B_v` y un sesgo `b_v`; la transformación aplica una normalización RMS sobre la activación, proyecta a rango 128, vuelve a proyectar al espacio original y suma el resultado escalado por la norma RMS original. Esta formulación es invariante a escala y permite aproximar la contribución de una visita concreta sin ejecutar la capa real del modelo base.

El entrenamiento se realizó sobre aproximadamente 19.500 ejemplos de dominio abierto estrictamente sin fuga de datos, compuestos por TriviaQA, MuSiQue, GSM8K, SQuAD y ejemplos equilibrados de razonamiento multi-paso. No se especifica en la información disponible el número de tokens de entrenamiento, el algoritmo de optimización, ni si hubo ajuste fino con RLHF o DPO; tampoco se detalla la composición exacta por tarea más allá de la enumeración de datasets.

## Capacidades

- Aproximación de visitas intermedias: reconstruye el efecto de diez visitas concretas (26, 27, 28, 29, 34, 35, 36, 38, 39, 40) sobre las activaciones del modelo base.
- Análisis de representaciones internas: permite estudiar cómo evoluciona el estado oculto a lo largo de pasadas sucesivas en un modelo loopeado.
- Soporte para sondas y atribución: al ser lineal y de bajo rango, facilita la interpretación de direcciones y subespacios en el espacio de activaciones.
- Entrenamiento orientado a razonamiento: los datos incluyen tareas de un salto y multi-salto, lo que sesga la lente hacia representaciones útiles en QA y razonamiento.
- No soporta generación de texto, tool calling, agentes, visión ni audio; no es un modelo de lenguaje.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar la lente sobre activaciones del modelo base para aproximar visitas sin ejecutar las capas completas, reduciendo coste computacional en experimentos de circuitos.
- Análisis de modelos loopeados: estudiar cómo se transforma la representación entre la pasada 2 y la pasada 3 en las visitas cubiertas, útil para entender el cómputo recurrente.
- Sondas lineales y probing: entrenar clasificadores sobre las activaciones traducidas para detectar conceptos o entidades en capas intermedias.
- Atribución y análisis de fuga de información: comparar activaciones reales frente a las aproximadas para medir cuánta información aporta cada visita.
- Reproducción de experimentos del NDIF Looped Lens Challenge: el artefacto permite replicar o extender los resultados del equipo loop-cartography sin reentrenar.
- Docencia y divulgación: ilustrar con un ejemplo ligero (11,30 MB) cómo funcionan las lentes residuales de bajo rango en modelos recurrentes.
- Validación de pipelines de interpretabilidad: usar la lente como referencia para comprobar que las herramientas propias de análisis de activaciones producen resultados coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: mínima; el artefacto ocupa 11,30 MB en fp16, aunque la inferencia real requiere cargar el modelo base inkling-2-mini.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para la lente; el modelo base determinará el requisito real.
- Cabe en GPU consumer: sí, la lente por sí sola cabe en cualquier GPU e incluso en CPU.
- Opciones de despliegue: no se especifican; al ser un artefacto de interpretabilidad, se integraría mediante scripts de PyTorch personalizados, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; dependen del modelo base y de la implementación.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamaño | Visitas cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Simple Lens v16 | Lente residual rank-128 | 11,30 MB (fp16) | 10 | MIT | Hugging Face (0 descargas) |
| Otras lentes del Looped Lens Challenge | No disponible | No disponible | No disponible | No disponible | No disponible |
| Sondas lineales estándar | Clasificador lineal | No disponible | Una capa | Variable | Librerías de interpretabilidad |

No se dispone de información sobre otras lentes comparables del mismo reto ni de sus métricas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; su uso está restringido al análisis de activaciones.
- Cobertura parcial: solo cubre diez visitas (finales de la pasada 2 y la pasada 3); no aproxima el resto de capas ni pasadas.
- Dependencia del modelo base: los resultados solo son válidos para inkling-2-mini en la configuración exacta con la que se entrenó la lente.
- Sesgo de dominio: entrenada sobre TriviaQA, MuSiQue, GSM8K, SQuAD y razonamiento multi-paso; puede no generalizar a otros dominios.
- Riesgo de aproximación: al ser una lente de bajo rango, la reconstrucción de la visita es aproximada y puede perder información de alta frecuencia.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones de fidelidad en la información disponible, lo que impide cuantificar su precisión.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base puede tener su propia licencia que prevalezca.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jgk948/inkling-2-mini-simple-lens-v16
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
