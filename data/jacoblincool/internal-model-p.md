# JacobLinCool/internal-model-p

## Resumen

Internal Model P es un modelo de generacion de patrones ritmicos para la creacion automatica de charts de osu!taiko, un modo de juego de ritmo derivado de Taiko no Tatsujin. Lo desarrolla JacobLinCool y se distribuye como un conjunto de pesos en formato Safetensors bajo la libreria PyTorch. El modelo resuelve un problema muy concreto: dado un tema musical, produce un par de cursos jugables (Oni e Inner Oni) con patrones de golpeo alineados a la musica, exportables a los formatos OSZ y TJA mediante el codigo de inferencia publicado.

El modelo es de escala muy reducida: 5.564.063 parametros totales, entrenado durante 8.000 actualizaciones sobre 8.393 charts de Oni e Inner Oni de la comunidad. No es un modelo de lenguaje general ni un transformer de gran escala, sino un modelo enmascarado de prediccion de patrones por beat que decodifica en 16 rondas y usa un modelo auxiliar (Model R) para la puerta de subdivision fina. Su relevancia es la de una herramienta de nicho para la comunidad de generacion de charts asistida por IA en juegos de ritmo.

La ficha se basa exclusivamente en la model card y en los metadatos del repositorio de Hugging Face; no hay informacion publica sobre arquitectura detallada, idiomas o benchmarks estandar de NLP, ya que el modelo no pertenece a esa categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo enmascarado de prediccion de patrones por beat (masked beat-pattern model) con decodificacion en 16 rondas; modelo auxiliar R para puerta de subdivision fina |
| Parametros totales | 5.564.063 (checkpoint original, incluye parametros y buffers) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especifico de dominio musical, no linguistico) |
| Licencia | other (pesos sin licencia separada; codigo de inferencia MIT) |
| Formato de pesos | safetensors (p.safetensors, r.safetensors, b9fix.safetensors) y config.json |

## Arquitectura y entrenamiento

El modelo es un generador de patrones ritmicos enmascarado: elige un patron ritmico por beat a lo largo de 16 rondas de decodificacion enmascarada. Se inicializo a partir de Model R, un modelo de posicion condicionado por audio que tambien se usa como puerta de subdivision fina para P. El checkpoint publicado corresponde al Stage 5d, seleccionado a las 8.000 actualizaciones de entrenamiento sobre 8.393 charts de Oni e Inner Oni de osu!taiko. El modelo genera primero el curso Inner Oni y lo usa como contexto para generar el curso Oni, produciendo un par de cursos coherentes.

El repositorio incluye tres ficheros de pesos: `p.safetensors` (Stage 5d Model P), `r.safetensors` (Model R) y `b9fix.safetensors` (timing, color de notas, tamano de acento, velocidad de scroll y kiai para la demo publica). El entrenamiento usa datos de charts escritos por la comunidad; no se publican los charts fuente ni el audio de entrenamiento. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO (no procede en este dominio).

## Capacidades

- Generacion de charts de osu!taiko a partir de un tema musical, con pares de cursos Oni e Inner Oni.
- Prediccion de patrones ritmicos por beat con decodificacion enmascarada en 16 rondas.
- Alineacion de onsets a la musica (AUC de 0,820 en Oni y 0,790 en Inner Oni en validacion).
- Exportacion a formatos OSZ y TJA mediante el codigo de inferencia y la demo publica.
- Control de timing, color de notas, tamano de acento, velocidad de scroll y kiai a traves de `b9fix.safetensors`.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio de entrada general ni modo de razonamiento explicito.
- No se documentan capacidades multilingues (no aplica al dominio).

## Casos de uso

- Generacion asistida de charts para mappers de osu!taiko: el modelo produce un primer borrador de par Oni/Inner Oni a partir del audio, que el mapper puede revisar y ajustar en lugar de partir de cero.
- Prototipado rapido de dificultades: dado un tema, obtener dos cursos con orden fijo (Oni seguido de Inner Oni) para evaluar si la estructura ritmica encaja antes de invertir tiempo en el mapeo manual.
- Herramientas de comunidad y modding: integracion del codigo de inferencia (MIT) en pipelines que exporten OSZ/TJA para su distribucion en la comunidad.
- Investigacion sobre generacion musical condicionada: el modelo sirve como caso de estudio de generacion de patrones ritmicos con decodificacion enmascarada y modelos auxiliares de posicion.
- Generacion de contenido para demos y streams: la demo publica permite generar paquetes OSZ/TJA de forma interactiva para mostrar el sistema en directo.
- Evaluacion comparativa de sistemas de chart generation: las metricas de validacion (chequeos ritmicos, repeticion de compases, alineacion de onsets) permiten comparar variantes del propio sistema (P frente a Stage 5c) frente a referencias humanas.
- Creacion de datasets sinteticos de charts para entrenar o evaluar otros modelos de generacion de ritmo, siempre que se respeten las condiciones de los charts originales.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (412 canciones de validacion, dos extracciones por cancion; cada celda muestra Oni / Inner Oni):

| Medida de validacion | Model P | Stage 5c | Referencia humana |
|---|---|---|---|
| Todos los chequeos ritmicos superados, proporcion de charts (0-1, mayor es mejor) | 0,759 / 0,797 | 0,746 / 0,783 | 0,769 / 0,815 |
| Compas repetido, proporcion de compases identicos a uno de los ocho anteriores (0-1) | 0,085 / 0,090 | 0,100 / 0,105 | 0,353 / 0,360 |
| Alineacion de onsets, AUC (0-1, mayor es mejor) | 0,820 / 0,790 | 0,788 / 0,764 | 0,817 / 0,788 |

Los resultados de "todos los chequeos" usan 278 canciones de validacion Oni y 281 de Inner Oni con chequeos elegibles. Model P mejoro la colocacion local de notas frente a Stage 5c, pero no cumplio los criterios prespecificados de tasa de repeticion ni de subdivision fina entre cursos, por lo que el proyecto mantuvo su sistema incumbente. Los resultados provienen de una sola semilla de entrenamiento y miden colocaciones ritmicas antes del coloreado de notas. Un clasificador separado con caracteristicas de posicion combinadas distinguio tanto a P como a 5c de los charts escritos por humanos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,56 millones de parametros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32 para los pesos, mas el modelo auxiliar R y `b9fix`).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no se requiere A100 ni H100. Una GTX 1650, RTX 3050 o superior es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el codigo de inferencia propio (licencia MIT) y la demo en Hugging Face Spaces; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de generacion de charts de osu!taiko en la documentacion proporcionada. La unica comparacion interna publicada es frente a la variante Stage 5c del mismo proyecto (ver tabla de benchmarks). No se identifican alternativas publicas con parametros, contexto, licencia y disponibilidad comparables en la informacion disponible.

## Limitaciones y advertencias

- Los criterios prespecificados de tasa de repeticion y de subdivision fina entre cursos no se cumplieron; el proyecto retuvo su sistema incumbente en lugar de adoptar P como solucion final.
- Los resultados provienen de una sola semilla de entrenamiento y miden colocaciones ritmicas antes del coloreado de notas; no hay evaluacion de preferencia de jugadores.
- Un clasificador separado distingue los charts generados por P y por 5c de los escritos por humanos, lo que indica que la deteccion de charts sinteticos es posible.
- El renderizador TJA mapea Oni e Inner Oni a TJA Oni y Edit; las distribuciones nativas de TJA y la preferencia de jugadores no se han evaluado.
- Sesgos conocidos: no documentados; el modelo aprende de charts de la comunidad y puede reproducir sus sesgos de estilo y dificultad.
- Riesgo de alucinacion: no aplica en el sentido de NLP, pero puede generar patrones ritmicamente invalidos o poco jugables; los chequeos ritmicos superados rondan el 76-80 % de los charts.
- Restricciones de licencia: los pesos no tienen licencia separada (licencia "other"); el codigo de inferencia es MIT. Los charts fuente y el audio de entrenamiento no se distribuyen y siguen sujetos a los permisos de sus creadores, lo que limita el uso comercial y la redistribucion de datos derivados.
- No hay informacion sobre idiomas (no aplica) ni sobre cuantizaciones; el modelo no es un LLM y no soporta tool calling ni agentes.
- El repositorio tiene 28 descargas y 0 likes, con lo que la validacion externa por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacobLinCool/internal-model-p
- Demo e inferencia (Space): https://huggingface.co/spaces/JacobLinCool/internal-model-p
