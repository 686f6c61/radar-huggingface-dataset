# mvdelibas/meridian-vl-2b

## Resumen

Meridian-VL 2B es un modelo de vision-lenguaje compacto especializado en la lectura e interpretacion de mapas coropleticos y de categorias de regiones (provincias, estados). Lo desarrolla mvdelibas y se distribuye en formato GGUF, derivado de Qwen/Qwen3-VL-2B-Instruct mediante ajuste fino con LoRA. Responde preguntas sobre mapas en turco e ingles, devolviendo las respuestas en formato JSON estructurado.

El modelo lee la leyenda, identifica clases por region, compara orientaciones (norte, este, etc.), genera tablas con todas las regiones y admite la respuesta "desconocido" cuando la pregunta no es respondible a partir del mapa. Con 1.720.574.976 parametros en los pesos originales, la cuantizacion Q8_0 junto con el codificador de imagen ocupa unos 2,7 GB, lo que permite inferencia sin conexion en GPU de 4 GB. Se entrena con aproximadamente 118.000 preguntas sinteticas generadas sobre fronteras Natural Earth 10m con valores ficticios y respuestas calculadas geometricamente, no generadas por un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL-2B-Instruct, ajustado con LoRA) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens segun el ejemplo de ejecucion; no disponible en metadatos |
| Tipos de cuantizacion | GGUF: Q8_0 y Q4_K_M (mmproj en F16) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 3,8 GB) |

## Arquitectura y entrenamiento

Modelo de vision-lenguaje construido sobre la arquitectura de Qwen3-VL-2B-Instruct, ajustado mediante LoRA. La entrada combina imagen del mapa y prompt de texto, con el prompt de inferencia mantenido identico al usado en entrenamiento (la utilidad `kullan.py` gestiona este formateo).

El conjunto de entrenamiento consta de aproximadamente 118.000 preguntas sinteticas sobre mapas coropleticos artificiales. Las fronteras provienen de Natural Earth 10m (dominio publico), los valores de clase son ficticios y las respuestas se calcularon directamente a partir de la geometria de las fronteras, sin pasar por un modelo de lenguaje. Los mapas reales no se emplearon en entrenamiento: solo se usaron para las pruebas de evaluacion (Wikimedia Commons, TUBS, CC BY-SA 3.0), y no se distribuyen con el modelo.

## Capacidades

- Lectura de leyenda y asignacion de regiones a clases.
- Comparacion de orientaciones (que region esta mas al norte o al este).
- Extraccion de una tabla completa con todas las regiones del mapa.
- Identificacion de la clase maxima y minima.
- Preguntas de adyacencia o vecindad (rendimiento limitado, ver benchmarks).
- Salida en JSON estructurado.
- Soporte de preguntas en turco e ingles.
- Respuesta explicita "desconocido" cuando la informacion no se puede deducir del mapa.
- Capacidad conversacional y compatibilidad con endpoints (marca `endpoints_compatible`).
- No dispone de tool calling, modo thinking ni vision general documentada fuera del dominio cartografico.

## Casos de uso

- Analisis automatizado de mapas electorales o de categorias publicas: el modelo puede extraer a JSON que region pertenece a cada clase de la leyenda, util para convertir figuras cartograficas en datos tabulares.
- Integracion en pipelines GIS: limpieza previa o verificacion rapida de mapas coropleticos generados con un programa de trazado, comprobando que las etiquetas de clase coinciden con la leyenda.
- Herramientas educativas de geografia: responder preguntas sobre orientacion y extremos (mas al norte, mas al este) en mapas de provincias y estados, con soporte bilingue turco-ingles.
- Asistentes de redaccion de informes: generar descripciones textuales de mapas regionales indicando clase maxima y minima de cada zona.
- Validacion de visualizaciones en publicacion: comprobacion automatica de que un grafico coropletico comunica correctamente las categorias antes de publicarlo.
- Prototipos sin conexion: despliegue en portatil con GPU de 4 GB para consultas locales sobre mapas sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisions sobre preguntas sinteticas y reales):

| Conjunto | Preguntas | Modelo completo | Q8_0 | Q4_K_M |
|---|---|---|---|---|
| Diseño de mapa no visto, 9 paises y Turquia | 200 | 88,0 % | 88,3 % | 87,8 % |
| Diseño de mapa no visto, solo Turquia | 240 | 97,9 % | 97,3 % | 97,2 % |
| Mapas reales (Wikimedia Commons, 4 mapas) | 70 | 77,1 % | 78,6 % | 75,7 % |

Desglose por tipo de pregunta (Q8_0):

| Tipo de pregunta | Diseño no visto | Mapa real |
|---|---|---|
| Lectura de leyenda | 100,0 % | no preguntado |
| Orientacion | 100,0 % | 72,7 % |
| Region mas al norte / al este | 100,0 % | 100,0 % |
| Volcar todas las regiones a tabla | 87,7 % | no preguntado |
| Clase mas alta / mas baja | 72,4 % | no preguntado |
| Adyacencia | 58,6 % | 68,6 % |

El modelo completo se evaluo en un H200; los GGUF en una GPU de portatil de 4 GB.

## Requisitos de hardware

- Inferencia con Q8_0 junto con el mmproj: aproximadamente 2,7 GB; cabe en una GPU de 4 GB (el autor lo ejecuto en una tarjeta de portatil de 4 GB).
- Q4_K_M: menos de 2,7 GB, adecuado para GPUs consumer pequenas (GTX 1650, RTX 3050, portatiles con 4-6 GB).
- Modelo completo sin cuantizar: 3,8 GB de repositorio; evaluado por el autor en un H200.
- GPUs recomendadas: cualquier GPU con 4 GB o mas para GGUF; A100/H100 solo necesarias para el modelo sin cuantizar o procesamiento en lote.
- Despliegue: llama.cpp (`llama-server` con `--mmproj`), LM Studio (compatible con API OpenAI en `http://127.0.0.1:1234/v1`). vLLM, TGI u Ollama no estan documentados como soportados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meridian-VL 2B | 1.720 M | hasta 8192 (segun ejemplo) | 88,3 % Q8_0 en diseño no visto (200 preguntas); 78,6 % en mapas reales | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-VL-2B-Instruct (base) | ~2 000 M | no disponible | no disponible para la tarea de mapas | Apache-2.0 | Hugging Face |
| Otros modelos VL especializados en cartografia | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay benchmarks publicados de Qwen3-VL-2B-Instruct sobre esta tarea concreta; la comparacion directa con modelos generalistas de 2B en lectura de mapas no esta disponible.

## Limitaciones y advertencias

- Preguntas de adyacencia debiles: falla aproximadamente el 41 % en mapas de diseño nuevo y el 31 % en mapas reales. Para vecindad conviene usar datos de fronteras en lugar de la imagen.
- Alucinacion en mapas reales: el 14,3 % de respuestas a preguntas no respondibles a partir del mapa fueron inventadas (sobre 7 preguntas de ese tipo).
- Evaluacion con mapas reales limitada: 4 mapas y 70 preguntas; diferencias de uno o dos aciertos no son significativas.
- Todos los mapas de entrenamiento se generaron con un unico programa; no se han probado mapas escaneados, dibujados a mano, multicapa ni en relieve.
- Todos los distritos administrativos de Turquia estaban en entrenamiento: los resultados para Turquia evaluan diseños de mapa nuevos, no regiones nuevas. Los otros 9 paises de test no aparecieron en entrenamiento.
- Solo mapas de regiones (provincias, estados): no hay soporte para mapas de calles, imagenes de satelite ni lectura de distancias a partir de la escala.
- El prompt debe ser identico al de entrenamiento para obtener el comportamiento esperado.
- Licencia Apache-2.0 sin restricciones adicionales conocidas para uso comercial, heredada del Qwen3-VL-2B-Instruct base.
- Descargas y likes en el Hub: 0 en el momento de la consulta; disponibilidad muy reciente (creado el 2026-12-28).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/meridian-vl-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Natural Earth (fronteras, dominio publico): no disponible como enlace en la informacion proporcionada
- Mapas reales de evaluacion (Wikimedia Commons, TUBS, CC BY-SA 3.0): no disponible como enlace concreto en la informacion proporcionada
