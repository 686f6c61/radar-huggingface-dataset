# AJ0015/inkling-2-mini-looped-lens

## Resumen

Inkling 2 Mini Looped Lens es un conjunto de artefactos de interpretabilidad (no un modelo generativo completo) construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario AJ0015 (equipo "13:12") para participar en el Looped Lens Challenge organizado por NDIF (National Deep Inference Fabric). El objetivo del reto es extraer información legible del estado interno de un transformer con capas recurrentes ("looped"), es decir, averiguar qué representaciones intermedias contienen la respuesta a una pregunta antes de que el modelo la emita.

El repositorio contiene dos tipos de "lentes": una lente de bajo rango (low-rank lens) que aproxima el logit lens clásico corrigiendo la representación leída en la entrada de la parte MoE de cada visita a capa, y mapas de tipo "run-on" que reescriben el estado oculto en las capas 34, 36, 38, 39 y 40 (tercera pasada del bucle) antes de dejar que las capas posteriores lo procesen. Ambos se entrenaron con preguntas sintéticas propias (unas 2.000 y 6.000 respectivamente) y se distribuyen como pesos `safetensors` en float32.

Es relevante para investigadores de interpretabilidad mecanicista que trabajen con arquitecturas recurrentes o MoE, porque ofrece un método reproducible para leer representaciones internas sin acceso directo al modelo en producción (vía NDIF/nnsight). No es un modelo para generar texto ni para desplegar en aplicaciones: es una herramienta de análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes de interpretabilidad (low-rank lens y run-on maps) sobre el transformer MoE recurrente Inkling-2-Mini |
| Parametros totales | no disponible (el repo pesa 0.0 GB; los tensores X, Y, z tienen forma [5, 2304, 32], [5, 32, 2304] y [5, 2304]) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (el entrenamiento incluyó prompts en otros idiomas además del inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`runon_maps_step*.safetensors` y ficheros de lente de bajo rango) |

## Arquitectura y entrenamiento

La lente de bajo rango opera en cada visita a capa seleccionada: toma la entrada de `post_attention_layernorm` (la parte MoE de la visita), la normaliza a tamaño unitario (z), le suma una corrección de bajo rango `z + (z A) B + c` y decodifica el resultado con la normalización final y el unembedding del propio modelo. Con A, B y c a cero equivale al logit lens estándar. Las claves son `<shape>.<visit>.<A|B|c>` en float32, donde `shape` es `chat` o `plain`. Se entrenó con unas 2.000 preguntas propias (hechos consultables en formato chat; hechos de dos pasos, otros idiomas y palabras mal escritas en texto plano), usando la pérdida del token de respuesta más una pérdida de cinco vías contra las opciones incorrectas de cada pregunta.

Los run-on maps actúan en las visitas a capas 34, 36, 38, 39 y 40 (tercera pasada de las capas recurrentes). En el token de lectura, el estado h se sustituye por `h' = rms(h) * (x + (x X) Y + z)` con `x = h / rms(h)`; después se ejecutan las capas posteriores del modelo y se lee la predicción en ese token. Hay un mapa por visita y cada pregunta se ejecuta una vez por visita aplicando solo el mapa correspondiente. Tensores `X` [5, 2304, 32], `Y` [5, 32, 2304], `z` [5, 2304], float32. Se entrenaron sobre NDIF (gradientes a través de las capas posteriores, dentro de una sesión nnsight por petición) con unas 6.000 preguntas propias y entropía cruzada sobre cualquier forma de un token de la palabra oculta. Ni las preguntas del reto ni los ítems de WorkspaceBench se usaron en el entrenamiento.

## Capacidades

- Lectura de representaciones internas: extrae la predicción del modelo en visitas intermedias a capas mediante una lente de bajo rango corregida.
- Reescritura de estado oculto: los run-on maps modifican el estado en las capas 34-40 para observar qué hacen las capas posteriores con él.
- Soporte de dos formatos de prompt: `chat` (última "?" del prompt como posición de lectura) y `plain` (último token no compuesto solo por espacios).
- Entrenamiento multi-idioma parcial: incluye prompts en otros idiomas y con palabras mal escritas en el conjunto de entrenamiento.
- Integración con NDIF y nnsight para ejecución remota de gradientes y hooks.
- No genera texto de forma autónoma: es un artefacto de análisis, no un modelo de chat.
- No soporta tool calling, agentes ni multi-step reasoning como tales.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar la lente de bajo rango para localizar en qué visita a capa aparece la respuesta a un hecho consultable, comparando `chat` y `plain`.
- Auditoría de modelos recurrentes: aplicar los run-on maps en las capas 34-40 para estudiar cómo la tercera pasada del bucle transforma el estado y qué información sobrevive a las capas posteriores.
- Reproducción del Looped Lens Challenge: validar la metodología del equipo 13:12 sobre el modelo Inkling-2-Mini y comparar con otras lentes del reto.
- Análisis de robustez ortográfica: emplear los prompts con palabras mal escritas del conjunto de entrenamiento para medir si la representación interna codifica la palabra correcta pese al error.
- Estudio multilingüe de representaciones: usar los prompts en otros idiomas para comprobar si la información factual emerge en la misma visita a capa que en inglés.
- Docencia y formación: ilustrar la diferencia entre logit lens y lentes corregidas de bajo rango con un caso reproducible y pesos públicos (MIT).
- Desarrollo de nuevas lentes: reutilizar los tensores X, Y, z y las convenciones de claves como punto de partida para entrenar mapas en otras visitas o arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; los artefactos de lente son tensores de pequeño tamaño (X, Y, z con formas [5, 2304, 32] y similares) que caben holgadamente en cualquier GPU.
- GPU recomendadas: no disponible para el modelo base; para ejecutar las lentes se necesita cargar Inkling-2-Mini completo, cuyos requisitos no se detallan en la información proporcionada.
- Cabe en GPU de consumo: no disponible (depende del modelo base, no especificado).
- Opciones de despliegue: ejecución vía NDIF con nnsight (método usado en el entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AJ0015/inkling-2-mini-looped-lens | Lente de interpretabilidad sobre Inkling-2-Mini | no disponible | no disponible | MIT | Hugging Face |
| Logit lens clásico | Técnica de interpretabilidad | N/A | N/A | N/A | Método publicado, sin pesos |
| Tuned lens (Belrose et al.) | Lente entrenada por capa | Pequeña (afín por capa) | N/A | Variable | Repos públicos |
| Otras lentes del Looped Lens Challenge | Lentes sobre modelos recurrentes | no disponible | no disponible | no disponible | NDIF |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los run-on maps modifican lo que el modelo calcula después de la visita: una lectura muestra lo que las capas posteriores hacen del estado reescrito, pero por sí sola no es evidencia de que el estado original contuviera la palabra. El propio autor lo advierte.
- El conjunto de entrenamiento son preguntas sintéticas escritas por el equipo; puede no generalizar a dominios factuales, estilos o idiomas no representados.
- No se usaron preguntas del reto ni ítems de WorkspaceBench, lo que evita filtración pero limita la validación externa publicada.
- La lente de bajo rango con A, B y c a cero degenera en el logit lens simple; sin esos coeficientes no aporta corrección.
- El repositorio pesa 0.0 GB y tiene 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en producción porque no es un modelo generativo desplegable.
- La licencia MIT permite uso comercial de los artefactos, pero el modelo base Inkling-2-Mini puede tener condiciones propias que no se detallan aquí.
- Los idiomas soportados no están declarados; el multilingüismo del entrenamiento es parcial y no sistemático.

## Enlaces

- Hugging Face: https://huggingface.co/AJ0015/inkling-2-mini-looped-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- NDIF: https://ndif.us/
