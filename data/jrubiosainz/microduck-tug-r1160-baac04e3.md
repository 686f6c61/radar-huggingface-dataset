# jrubiosainz/microduck-tug-r1160-baac04e3

## Resumen

microduck-tug-r1160-baac04e3 es una política de control entrenada por jrubiosainz para la prueba de Tug of War de Microduck Arena, un entorno de simulación de robótica basado en MuJoCo. Se publica con el identificador jrubiosainz/microduck-tug-r1160-baac04e3 y la etiqueta de pipeline robotics; no es un modelo de lenguaje, sino una red neuronal de política que genera acciones de control para un agente simulado.

El modelo es un remix construido a partir de una veintena de políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Para cada una de las cinco rondas de rating (seed 1 a seed 5) parte del mejor resultado publicado para esa semilla y aplica una búsqueda propia que modifica únicamente las últimas acciones de la ronda, manteniendo intactas las primeras 26. La media reportada es de 169,724172 cm.

Su relevancia es acotada pero clara para quien sigue el ecosistema Microduck Arena: documenta de forma trazable una mejora marginal (hasta 0,013864 cm en la seed 4 y 0,000197 cm en la seed 1) con evidencia reproducible (hash SHA-256 de la política y recibo de repetición en dos procesos x86_64 independientes). El repositorio ocupa 0,0 GB, no registra descargas ni likes y su licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política exportada a ONNX (library_name: microduck); arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no declaran licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (política en formato microduck; SHA-256 baac04e3953e0667efce5a66a7b3517163936539c2915e2fb5acc599a1e369d9) |

Datos adicionales del repositorio: tamaño 0,0 GB, creado el 2026-12-28T20:45:42.000Z, actualizado el 2026-12-28T20:45:44.000Z, 0 descargas, 0 likes.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red ni los datos de entrenamiento. Se sabe que la política se ejecuta bajo la librería microduck y que se exporta en formato ONNX, con inferencia verificada sobre ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0 en Linux x86_64.

El procedimiento de entrenamiento documentado es una búsqueda de acciones guiada por evaluación: cada ronda de rating parte de la mejor ronda publicada para esa semilla, la búsqueda altera unas pocas acciones cerca del final de la ronda, se reproduce con el código propio de la Arena y el cambio se conserva solo si la puntuación mejora. Las primeras 26 acciones de cada ronda no se tocan. No hay información sobre RLHF, DPO, número de tokens ni composición de dataset, porque no se trata de un modelo de lenguaje.

Procedencia de cada ronda (según la tabla de la model card): seed 1 parte de alinalabaz/tug-rating-v123 (169,71912 cm; mejora propia de 0,000197 cm); seed 2 de jrubiosainz/tug-r806-21fea38e (169,23400 cm, sin cambios); seed 3 de alinalabaz/tug-rating-v171 (170,02003 cm, sin cambios); seed 4 de alinalabaz/tug-rating-v157 (170,31189 cm; mejora propia de 0,013864 cm); seed 5 de alinalabaz/tug-rating-v150 (169,32176 cm, sin cambios). El resto de rondas (todas las de copa) las juega la red de jrubiosainz/microduck-tug-cup8-a66-g66-centre.

## Capacidades

- Generación de acciones de control para el entorno simulado de Tug of War de Microduck Arena.
- Especialización en las cinco semillas de rating (seed 1 a seed 5), con resultados por semilla entre 169,23400 cm y 170,32576 cm.
- Ejecución de rondas de copa mediante la red asociada de microduck-tug-cup8-a66-g66-centre.
- Inferencia en formato ONNX con ONNX Runtime, reproducible de forma determinista (dos procesos x86_64 independientes produjeron los mismos cinco resultados y la misma traza).
- Capacidades de lenguaje, visión, audio, tool calling, agentes o razonamiento multi-paso: no disponibles; no es un modelo generativo de texto.
- No sirve como controlador de un robot real: la propia model card indica "Simulation only. Not a controller for a real robot."

## Casos de uso

- Evaluación de políticas en Microduck Arena: la política se inscribe en la prueba de Tug of War y se evalúa con el código de la Arena; es adecuada porque está construida y verificada específicamente contra ese evaluador.
- Experimentación con búsqueda local de acciones: sirve de referencia para diseñar búsquedas que modifiquen solo el tramo final de una ronda y conserven el cambio si mejora la puntuación.
- Reproducibilidad de resultados de competición: el hash SHA-256 y el recibo x86-replay-receipt.json permiten comprobar que una traza concreta procede de esta política.
- Fusión e iteración sobre políticas existentes: con 20 modelos base y relación de merge documentada, el modelo ilustra cómo combinar mejoras de varias políticas por semilla en lugar de mezclar pesos globalmente.
- Análisis comparativo de métodos de fine-tuning frente a búsqueda de acciones: las cinco semillas permiten comparar la ganancia marginal de la búsqueda (0 a 0,013864 cm) frente a los gradientes entre políticas fuente.
- Docencia e investigación sobre optimización de recompensa con evaluador costoso: el bucle "modifica unas pocas acciones, reproduce, conserva si mejora" es un ejemplo de bajo coste computacional para políticas de control.

## Benchmarks y rendimiento

La model card publica resultados de la prueba de rating, no benchmarks de lenguaje. Se reproducen tal cual:

| Ronda de rating | Resultado (cm) | Fuente | Mejora propia |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz/tug-rating-v123 (169,71912 cm) | 0,000197 cm |
| Seed 2 | 169,23400 | jrubiosainz/tug-r806-21fea38e (169,23400 cm) | sin cambios |
| Seed 3 | 170,02003 | alinalabaz/tug-rating-v171 (170,02003 cm) | sin cambios |
| Seed 4 | 170,32576 | alinalabaz/tug-rating-v157 (170,31189 cm) | 0,013864 cm |
| Seed 5 | 169,32176 | alinalabaz/tug-rating-v150 (169,32176 cm) | sin cambios |
| Media | 169,724172 | — | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y no se publican parámetros ni tamaño de la política ONNX.
- GPU recomendadas: no disponibles; el autor valida la ejecución en CPU x86_64 con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0.
- Cabe en GPU de consumo: no disponible; dado que la inferencia se ha verificado en CPU, no hay evidencia de que se necesite GPU.
- Opciones de despliegue: ONNX Runtime (1.24.4 en la configuración de verificación) con el entorno de simulación MuJoCo 3.10.0 y la librería microduck.
- Latencia y throughput: no disponibles. Se documenta únicamente la reproducibilidad: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado o relevancia | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-tug-r1160-baac04e3 (este) | Política ONNX para Tug of War | Media 169,724172 cm en 5 semillas | no disponible | Público en Hugging Face |
| alinalabaz/microduck-tug-rating-v171 | Política de rating | 170,02003 cm (seed 3, sin mejora posterior) | no disponible | Público en Hugging Face |
| alinalabaz/microduck-tug-rating-v157 | Política de rating | 170,31189 cm de partida en seed 4 | no disponible | Público en Hugging Face |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Política de copa y base del remix | Juega todas las rondas de copa | no disponible | Público en Hugging Face |
| alexhegit/microduck-tug-rocm | Política base | Fuente del remix; licencia Apache-2.0 | Apache-2.0 | Público en Hugging Face |

Las comparaciones de parámetros, contexto y benchmarks de lenguaje no aplican por tratarse de políticas de control; no disponible.

## Limitaciones y advertencias

- Solo simulación: la model card excluye explícitamente su uso como controlador de un robot real.
- Licencias sin aclarar: las fuentes distintas de alexhegit no declaran licencia; el autor no re-licencia su trabajo y reconoce no haber contactado con los autores antes de publicar. Riesgo para uso comercial hasta que se clarifique la cadena de licencias.
- Mejora marginal: las ganancias declaradas son de 0,000197 cm y 0,013864 cm; en tres de las cinco semillas no hay cambio alguno respecto a la política fuente.
- Alcance restringido a cinco semillas de rating; el rendimiento en rondas de copa depende de otra red (microduck-tug-cup8-a66-g66-centre).
- Sin métricas de generalización fuera de Microduck Arena; el diseño de modificar solo las últimas acciones (las primeras 26 son idénticas a las fuentes) puede sobreajustar al replanteo concreto del evaluador.
- Sin datos de sesgo, alucinación o idioma: no aplican al ser un modelo de robótica y no de lenguaje.
- Metadatos incompletos: sin licencia declarada, sin idiomas, 0 descargas y 0 likes en el momento de la consulta.
- La política puede ser retirada o contestada en el repositorio si alguna de las fuentes se opone al remix, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1160-baac04e3
- Microduck Arena (Space de referencia citado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes del remix citadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v157, https://huggingface.co/alinalabaz/microduck-tug-rating-v171, https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e, https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Licencia Apache-2.0 de una fuente: https://huggingface.co/alexhegit/microduck-tug-rocm
- Artefacto de evidencia citado: `x86-replay-receipt.json` (en el repositorio); `NOTICE` lista cada fuente con su revisión exacta.
