# cliffatresera/inkling-2-mini-resera-arithmetic-reader

## Resumen

Resera arithmetic reader for Inkling 2 Mini es un adaptador de lectura (readout) de rango 64 entrenado sobre las activaciones internas del modelo base Inkling 2 Mini, desarrollado por el usuario cliffatresera. No es un modelo generativo completo, sino un conjunto de tensores ajustados que se aplican a las activaciones de las capas 43 a 46 del modelo base para extraer informacion sobre aritmetica intermedia, es decir, resultados parciales de sumas de dos pasos calculados durante el razonamiento del modelo.

El adaptador se enmarca en el Looped Lens Challenge, una iniciativa de interpretabilidad mecanicista que busca leer estados intermedios de modelos con arquitecturas recurrentes o en bucle. El repositorio contiene unicamente los tensores del lector y una tabla de tokens numericos, con un tamano de 0,0 GB, lo que indica que es un artefacto muy ligero. El modelo base, Inkling 2 Mini de Thinking Machines, se distribuye por separado bajo licencia Apache 2.0.

Su relevancia es acotada pero tecnica: permite inspeccionar si el modelo base representa correctamente resultados aritmeticos parciales en capas concretas, lo que resulta util para investigacion en interpretabilidad, depuracion de razonamiento y evaluacion de la fidelidad interna de modelos en tareas de suma. No esta pensado para uso en produccion como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de rango 64 sobre activaciones del modelo base (no es un transformer completo) |
| Parametros totales | No disponible (el repo ocupa 0,0 GB; solo contiene tensores del lector y tabla de tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Inkling 2 Mini) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (el modelo base es Apache 2.0) |
| Formato de pesos | No disponible (tensores del lector; el base se distribuye aparte) |

## Arquitectura y entrenamiento

El artefacto es un readout de rango 64, es decir, una proyeccion lineal de baja dimension que se aplica a las activaciones de las visitas a las capas 43 a 46 del modelo base Inkling 2 Mini. Incluye ademas una puerta (gate) fija sobre tokens numericos, materializada en una tabla de tokens numericos. Esta disenado para el Looped Lens Challenge, un marco de interpretabilidad orientado a modelos con procesamiento en bucle, donde las activaciones de una misma capa se visitan varias veces.

El entrenamiento se realizo con 15.009 sumas de dos pasos que el modelo base respondio correctamente, generadas por Resera a partir de reglas con semilla, junto con 1.200 prompts de control generados para preservar el comportamiento del readout inicial. Se excluyeron elementos del banco aritmetico publico de WorkspaceBench (tripletas ordenadas) y se uso una comparacion de desarrollo separada. No entraron en el ajuste ni items de benchmark ni pesos de competidores. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO, ya que el ajuste es supervisado sobre etiquetas aritmeticas generadas.

## Capacidades

- Lectura de resultados aritmeticos intermedios (sumas de dos pasos) a partir de las activaciones de las capas 43 a 46 del modelo base.
- Aplicacion de una puerta fija sobre tokens numericos para filtrar la senal relevante.
- Inspeccion de representaciones internas en un marco de procesamiento en bucle (Looped Lens Challenge).
- No genera texto por si mismo: requiere el modelo base Inkling 2 Mini para producir activaciones.
- No soporta tool calling, agentes ni capacidades multilingues propias.
- No dispone de modo de razonamiento ni vision o audio.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: el lector permite comprobar si el modelo base codifica el resultado parcial de una suma en las capas 43 a 46, lo que ayuda a validar hipotesis sobre circuitos aritmeticos en modelos con procesamiento en bucle.
- Depuracion de errores aritmeticos: al comparar la lectura interna con la respuesta final del modelo base en sumas de dos pasos, un investigador puede distinguir si el fallo ocurre en la representacion intermedia o en la decodificacion final.
- Evaluacion de fidelidad de razonamiento: el readout sirve para medir si el modelo "sabe" el resultado parcial antes de emitirlo, un indicador util en estudios de cadena de pensamiento.
- Reproduccion de experimentos del Looped Lens Challenge: el artefacto permite replicar el ajuste y la comparacion de desarrollo publicados por el autor sobre el banco aritmetico de WorkspaceBench.
- Analisis de sensibilidad por capa: al aplicar el lector en las visitas 43 a 46 se puede estudiar que visita aporta mas informacion aritmetica, lo que informa sobre el diseno de arquitecturas en bucle.
- Filtrado de datos de entrenamiento: la puerta sobre tokens numericos y el lector pueden usarse para identificar ejemplos donde el modelo base representa correctamente sumas intermedias, util para curar datasets de razonamiento aritmetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el lector (el repo ocupa 0,0 GB, por lo que el lector es minimo); la VRAM real depende del modelo base Inkling 2 Mini, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible; dependera del modelo base sobre el que se extraigan las activaciones.
- Cabe en GPU de consumo: no disponible; el lector en si es ligero, pero la extraccion de activaciones de las capas 43 a 46 requiere cargar el modelo base.
- Opciones de despliegue: no disponible; al ser un readout de interpretabilidad, no se distribuye como modelo servible en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Resera arithmetic reader (este) | Readout de interpretabilidad | No disponible (repo 0,0 GB) | Depende del base | MIT | Hugging Face |
| Inkling 2 Mini (base) | Modelo generativo | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros readouts del Looped Lens Challenge | Readout de interpretabilidad | No disponible | Depende del base | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para producir texto, codigo ni respuestas; solo lee activaciones del modelo base.
- Depende estrictamente de Inkling 2 Mini y de sus capas 43 a 46; no es portable a otros modelos sin reentrenamiento.
- Entrenado solo sobre sumas de dos pasos respondidas correctamente por el base; su validez fuera de ese dominio aritmetico no esta demostrada.
- La puerta sobre tokens numericos es fija y puede introducir sesgos en la seleccion de tokens.
- Riesgo de sobreajuste a las 15.009 sumas y a los 1.200 prompts de control; el rendimiento en distribuciones distintas no se ha publicado.
- La licencia MIT del lector no exime del cumplimiento de la licencia Apache 2.0 del modelo base al distribuirlo o usarlo.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face del lector: https://huggingface.co/cliffatresera/inkling-2-mini-resera-arithmetic-reader
- Model card del modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- WorkspaceBench: https://github.com/camila-blank/workspace-bench
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
