# cytmo/Hy4-Flash-Natural-Chinese-Control-Vector

## Resumen

Hy4-Flash-Natural-Chinese-Control-Vector es un vector de control (control vector) publicado por el usuario cytmo para el modelo Hy4-Flash (Hy4F). No es un modelo de lenguaje completo, sino un fichero GGUF de 505.792 bytes que se aplica en tiempo de inferencia sobre las representaciones internas del modelo anfitrion para modificar el estilo de generacion en chino moderno.

El vector actua sobre las capas 16 a 33 del modelo (18 capas de 42) y su objetivo es corregir patrones de escritura considerados poco naturales: omision de particulas funcionales, compresion de sintagmas verbales en caracteres sueltos y fragmentacion de una misma accion en varias oraciones cortas. Se aplica mediante las opciones `--control-vector-scaled` y `--control-vector-layer-range` de llama.cpp, sin modificar los pesos del modelo base.

Es relevante por su enfoque metodologico: un pipeline de extraccion reproducible denominado Mean + Anchors, basado en 22 pares de textos alineados por token ID y promediados por capas. La documentacion es inusualmente detallada para un artefacto de este tipo, e incluye pruebas ciegas del propio autor, ejemplos antes/despues y advertencias explicitas de compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control (activation steering) sobre un transformer; se aplica sobre el modelo anfitrion Hy4-Flash, de arquitectura `hy_v4_flash` |
| Parametros totales | No aplica: el fichero pesa 505.792 bytes y contiene vectores de direccion por capa |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el vector; depende del modelo anfitrion (el ejemplo de la documentacion usa 131.072 tokens) |
| Tipos de cuantizacion | El vector se exporta en FP32 (vectores de 3072 dimensiones); se usa con el modelo anfitrion en cualquier cuantizacion, aunque solo se verifico con IQ2_S |
| Idiomas soportados | zh (chino) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`mean_anchors.gguf`) |

## Arquitectura y entrenamiento

El artefacto es un vector de direccion por capa derivado de activaciones del modelo Hy4-Flash, que segun los metadatos del Hub tiene 125.952 parametros de pesos completos y una dimension de oculto de 3072. El modelo anfitrion tiene 42 capas; el fichero contiene `direction.1` hasta `direction.41` siguiendo la convencion de numeracion de llama.cpp.

El metodo de extraccion, llamado Mean + Anchors, consta de cinco pasos documentados: recopilacion de texto generado por el modelo en muestreo normal y seleccion manual de fragmentos de expresion torpe; revision humana en pares (texto original como negativo, revision local como positivo), con dos rondas de revision que dejan 22 pares; alineacion de tokens mediante subsecuencia comun mas larga por token ID, excluyendo posiciones iniciales, particulas y pronombres frecuentes, lo que produce 1.033 anclas (entre 11 y 76 por par); calculo de la diferencia de estado oculto "revision menos original" en las cuatro corrientes residuales tras la salida de la red feed-forward, promediando dentro de cada par y luego de forma equiponderada entre los 22 pares; y normalizacion L2 por capa.

La extraccion requirio un programa de captura de estados ocultos a medida; segun la documentacion, ejecutar `llama-cvector-generator` por defecto no reproduce este pipeline de alineacion y agregacion. No se documenta proceso de RLHF, DPO ni entrenamiento adicional: el vector se obtiene por diferencia de activaciones, no por ajuste de pesos.

## Capacidades

- Control de estilo de escritura en chino moderno: ajusta tono, ritmo de prosa y naturalidad de particulas funcionales.
- Modificacion de la generacion en tiempo de inferencia sin reentrenar ni reemplazar los pesos del modelo anfitrion.
- Aplicacion selectiva por rango de capas (verificado en las capas 16 a 33) y con intensidad graduable (0.4, 0.7, 1.0, 1.3 en las pruebas).
- Efecto desactivable eliminando los dos parametros de llama.cpp y reiniciando.
- Integracion con llama.cpp y `llama-server`, incluido el modo servidor compatible con API HTTP local.
- No aporta herramientas propias: hereda las capacidades del modelo anfitrion (tool calling, razonamiento, etc.), que no se documentan para este vector.

## Casos de uso

- Escritura creativa y roleplay con modelo local: aplicar el vector a intensidad 0.7 en las capas 16-33 sobre Hy4-Flash para obtener dialogos con mas particulas modales y menos frases telegraficas; la documentacion muestra el caso de un dialogo entre abuela y nieto donde el texto pasa de una explicacion resumida a una conversacion plausible.
- Generacion de narrativa breve y microrelatos: los ejemplos de la ficha muestran relatos de 80-100 caracteres de longitud en chino; util para pipelines que producen piezas cortas de prosa.
- Correccion estilistica en asistencia de escritura: el vector reduce la omision de particulas y la fragmentacion, dos fenomenos que la documentacion identifica como problemas recurrentes del modelo base en muestreo normal.
- Investigacion sobre activation steering: el fichero sirve como caso practico reproducible de extraccion de vectores de control con alineacion por anclas, util para quien estudie tecnicas de steerabilidad en modelos locales.
- Evaluacion comparativa de estilo en experimentation con llama.cpp: permite comparar generaciones con vector desactivado y con intensidades distintas (0.4 frente a 0.7 frente a 1.0) manteniendo constantes `seed`, `temperature`, `top_k`, `top_p` y `min_p`.
- Ajuste de asistente conversacional local en chino: en un servidor `llama-server` con contexto de 131.072 tokens, aplicar el vector para que las respuestas no caigan en registro de informe punto por punto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares). La informacion disponible incluye unicamente una prueba ciega del autor con escala de 1 a 5, dos rondas de 6 preguntas, una generacion por pregunta y ajuste:

| Ajuste | Ronda 1 (media) | Ronda 2 (media) |
|---|---:|---:|
| Vector desactivado | 1,33 | 1,33 |
| Mean + Anchors 0.4 | No medido | 1,67 |
| Mean + Anchors 0.7 | 3,50 | 2,83 |
| Mean + Anchors 1.0 | No medido | 3,17 |
| Mean + Anchors 1.3 | No medido | 2,17 |

La propia documentacion advierte de que estas puntuaciones reflejan unicamente la preferencia personal del autor sobre expresion en chino, que un mayor valor de intensidad no produce siempre mejores resultados y que las pruebas no validan estabilidad en contexto largo ni precision factual.

## Requisitos de hardware

- El vector en si es despreciable: 505.792 bytes, sin requisito de VRAM adicional relevante.
- Los requisitos reales los determina el modelo anfitrion Hy4-Flash, con 125.952 parametros de pesos completos segun metadatos del Hub; no hay datos publicados en la informacion disponible sobre VRAM necesaria por cuantizacion.
- La combinacion verificada es Hy4-Flash-Maya-S IQ2_S, cuantizacion agresiva que reduce la huella frente a pesos completos.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo; el ejemplo de la documentacion usa hasta 131.072 tokens de contexto, lo que en la practica exige memoria proporcional a KV cache mas pesos.
- Opciones de despliegue: llama.cpp y su servidor (`llama-server`) con los parametros `--control-vector-scaled` y `--control-vector-layer-range`. Se recomienda ruta relativa del fichero en Windows para evitar conflictos con el separador de intensidad (dos puntos).
- Se requiere una version de llama.cpp que ejecute la suma del vector de control dentro del grafo de calculo de Hy4-Flash; las pruebas usaron un snapshot con hash `30b3543c9`, con soporte para `per_layer_token_embd.weight` en FP8 sin tensor de escala independiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativa de rendimiento publicada frente a otros modelos. A modo de contexto de categoria, se indican alternativas funcionales al mismo problema:

| Alternativa | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Natural-Chinese-Control-Vector | Vector de control GGUF | 505.792 bytes | No aplica (hereda del anfitrion) | No disponible | Hugging Face, 74 descargas |
| `llama-cvector-generator` (llama.cpp) | Herramienta de extraccion de vectores | No aplica | No aplica | MIT (llama.cpp) | Repositorio de llama.cpp |
| Ajuste fino supervisado o DPO sobre el modelo base | Metodo de alineamiento | No aplica | Depende del modelo | Depende del modelo | Requiere pesos completos |
| System prompts con instrucciones de estilo | Intervencion a nivel de prompt | No aplica | Depende del modelo | No aplica | Inmediata, sin ficheros extra |

La diferencia operativa principal del vector frente a un prompt es que actua sobre estados ocultos en capas intermedias sin consumir presupuesto de contexto, mientras que su limitacion es la estricta dependencia de la arquitectura y de la cuantizacion concretas del modelo anfitrion.

## Limitaciones y advertencias

- Compatibilidad muy restrictiva: solo verificado en Hy4-Flash-Maya-S IQ2_S con arquitectura `hy_v4_flash`. Otras cuantizaciones, ajustes finos o pesos oficiales sin modificar no han sido probados, y coincidir en dimension de oculto (3072) no implica compatibilidad.
- El vector no incluye el modelo base ni los pesos con ablacion de direccion de rechazo que se usaron en la extraccion y evaluacion.
- Ejemplos sesgados por seleccion: los cuatro casos mostrados se escogieron por magnitud de diferencia y no sirven para estimar la tasa de mejora real.
- Efectos no deseados documentados: en un ejemplo de prosa personal el vector empeoro el inicio ("晨起乘车犯困") y produjo expresiones comprimidas; en pruebas se observaron incoherencias logicas en un ejemplo tecnico, exceso de particulas modales y acciones ilogicas.
- La intensidad no es monotona: 1.3 puntuo peor que 0.7 y 1.0 en la segunda ronda.
- Las pruebas son unicamente del autor, con 6 preguntas por ronda y una generacion por pregunta; no hay validacion independiente ni evaluacion de estabilidad en contexto largo.
- No hay evidencia de mejora en precision factual ni en robustez ante alucinaciones.
- Idioma: solo documentado para chino; el comportamiento en otros idiomas no se ha probado.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene consultar con el autor antes de integrarlo en produccion.
- Requiere un build de llama.cpp con ejecucion efectiva del vector de control en la arquitectura Hy4-Flash; si el modelo no carga sin vector por falta de `per_layer_token_embd.scale`, el problema es del anfitrion, no del vector.
- El uso y los terminos dependen tambien del modelo Hy4-Flash y de su propio regimen de licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cytmo/Hy4-Flash-Natural-Chinese-Control-Vector
- Documentacion de `llama-server` y de los parametros de control vector: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero de referencia: `mean_anchors.gguf` (SHA-256 b016e8153b3b6068176242573c424234965e1824d7c42933735cffb6bc2f65ca)
- Version en ingles del README: `./README.en.md` del repositorio del modelo
- Paper, blog o demo: no disponibles
