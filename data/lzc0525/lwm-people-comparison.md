# lzc0525/LWM-People-comparison

## Resumen

LWM-People-comparison es un repositorio de Hugging Face publicado por el usuario lzc0525 el 25 de diciembre de 2026 que recopila una comparativa experimental de metodologias de ajuste sobre el modelo base Qwen/Qwen3-1.7B para la tarea PeopleWorld, una tarea de respuesta a consultas sobre entidades en un "language world model" (LWM). El repositorio no es un modelo autonomo en sentido estricto, sino un archivo de comparacion con checkpoints, predicciones, registros de entrenamiento y datos de procedencia de distintos enfoques: ajuste supervisado (SFT), atencion lineal y variantes de LWM entrenadas desde cero o inicializadas con un modelo profesor.

La relevancia del artefacto reside en la metodologia: documenta con trazabilidad (provenance.json, manifiestos SHA256, registros de trabajos en el clúster Babel con GPUs L40) los resultados de F1 de entidad y exact match sobre un conjunto de validacion de 1.608 filas, ademas de la NTP minima sobre tokens de respuesta. La variante LWM con inicializacion de profesor alcanza 94,4 % de F1 y 69,3 % de EM en la epoca 64, frente al 53,1 % de F1 del SFT y el 55,8 % de F1 del LWM desde cero, lo que proporciona un punto de referencia reproducible para investigacion sobre modelos de mundo en lenguaje.

El tamano del repositorio es de 5,6 GB, con cinco checkpoints retenidos y el backbone Qwen3-1.7B congelado en la variante de experimento query/answer. La informacion disponible no especifica el pipeline de inferencia ni los idiomas soportados del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LWM sobre backbone Qwen3-1.7B congelado; modulos adicionales Ground, Graph, Read y Selector; configuracion L8/L16/L24, W2048, S96, C16, R128, dos hops de grafo |
| Parametros totales | No disponible (backbone Qwen3-1.7B congelado + modulos adicionales de tamano no especificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de PyTorch (biblioteca pytorch); no se especifica formato GGUF ni safetensors |

## Arquitectura y entrenamiento

El componente principal sigue un esquema de "language world model": el backbone Qwen3-1.7B se mantiene congelado y sobre el se anaden modulos especificos de la tarea. En el experimento query/answer, Ground agrupa todas las posiciones de la consulta, Graph calcula su salida final una sola vez en el ultimo token de la consulta y Read reutiliza esa salida tanto en la prediccion de fin de consulta como durante la decodificacion de la respuesta. E_G se inicializa con la media de embeddings de entrada de nombres de entidad y el resto de parametros del modulo usa inicializacion aleatoria con semilla 7310. Los hiperparametros declarados incluyen batch global de 64, 64 epocas, dos hops de grafo, y tasas de aprendizaje de 1e-3 para Graph, 3e-4 para Read, 1e-4 para Ground, Selector y modulos.

El entrenamiento combina NTP sobre tokens de respuesta, una entropia de fila fuente de Graph con peso 0,001 y una penalizacion L1 del Selector con peso 0,001. La campana query/answer completo 64 epocas y 68.608 pasos programados en 16.951,11 segundos en el trabajo 11654251 sobre ocho GPUs L40; la regla de picos de gradiente omitio 364 actualizaciones. La evaluacion de las epocas 16, 32 y 64 se hizo sobre las 1.608 filas de validacion con ocho motores vLLM y decodificacion greedy con limite de 320 tokens; la concurrencia medida fue de 128 por GPU y la NTP minima de respuesta fue 0,38299023 en la epoca 8.

La comparativa tambien documenta una variante de atencion lineal (fuente Wright k11_people/v20/out/la_L8_16_24) sobre el split original de 9.648 filas, mientras que las campanas scratch usan un split ampliado de 68.592 filas. Cada campana conserva sus propios registros y predicciones, y el repositorio incluye un archivo provenance.json con la procedencia por celda y las comprobaciones de artefactos.

## Capacidades

- Generacion de respuestas sobre consultas de entidades en el dominio PeopleWorld, con evaluacion mediante F1 de entidad a nivel de micro y exact match.
- Experimento query/answer que separa la consulta como x y la respuesta completa mas EOS como y.
- Verificacion de equivalencia entre decodificacion greedy en Hugging Face y vLLM, con coincidencia en las cuatro generaciones comparadas tras normalizar el token EOS.
- Reutilizacion de slots de peticion en vLLM con reproduccion exacta de salidas.
- Tareas de grounding y seleccion sobre consultas mediante los modulos Ground y Selector.
- Clasificacion y comparativa de metodos de ajuste (SFT, atencion lineal, LWM scratch, LWM con inicializacion de profesor).
- No se documentan capacidades de vision, audio, tool calling, agentes o multilingues fuera del alcance de la tarea PeopleWorld.

## Casos de uso

- Evaluacion de metodologias de ajuste sobre Qwen3-1.7B: el repositorio permite comparar SFT, atencion lineal y variantes LWM con las mismas 1.608 filas de validacion, usando F1, exact match y NTP minima como metricas.
- Reproduccion de experimentos academicos: los logs, checkpoints, predicciones y manifiestos SHA256 permiten volver a puntuar modelos y verificar resultados en un entorno controlado.
- Investigacion sobre modelos de mundo en lenguaje: la variante LWM con inicializacion de profesor, que pasa de 53,1 % a 94,4 % de F1 frente a SFT, sirve como punto de partida para estudiar inicializacion y congelado de backbone.
- Auditoria de entrenamiento a gran escala: los registros del trabajo 11654251 en ocho L40, con 64 epocas, 68.608 pasos y 16.951 segundos, documentan el coste y los fallos encontrados en nodos babel-t5-32 y babel-v5-32.
- Validacion cruzada de inferencia: las pruebas de equivalencia entre HF y vLLM con diferencias de NLL inferiores a 0,007 permiten comparar motores de servicio antes de desplegar.
- Analisis de estabilidad de atencion lineal: la comparativa incluye la variante de atencion lineal con 51,3 % de F1 en la epoca 64 para estudiar su coste frente a LWM completo.
- Referencia para tareas de respuesta cerrada sobre entidades: el experimento query/answer ofrece un protocolo con Ground, Graph, Read y Selector reutilizable en dominios similares.

## Benchmarks y rendimiento

F1 de entidad micro y exact match (%) sobre las 1.608 filas de validacion de PeopleWorld; NTP minima de respuesta en tokens:

| Metodo | Epoca 16 F1 / EM | Epoca 32 F1 / EM | Epoca 64 F1 / EM | NTP minimo |
|---|---|---|---|---|
| Modelo base | — | — | 1,3 / 0,1 | 4,94 |
| Supervised Fine-Tuning | 37,1 / 12,8 | 50,6 / 33,8 | 53,1 / 32,6 | 0,407 |
| Linear Attention | 28,8 / 3,4 | 40,3 / 19,9 | 51,3 / 29,7 | 0,438 |
| LWM from scratch ntp | 40,3 / 15,4 | 53,2 / 24,3 | 55,8 / 31,9 | 0,372 |
| LWM + teacher initialization | 91,5 / 63,06 | 93,3 / 67,9 | 94,4 / 69,3 | 0,091 |
| LWM from scratch x/y | 36,1 / 13,7 | 40,5 / 18,5 | 33,1 / 10,4 | 0,383 |

Notas de la model card: la fila scratch ntp combina dos campanas (K11 en epocas 16 y 32; K13 del 21 de diciembre en epoca 64), y la campana K11 alcanza 59,31906 / 33,14677 en epoca 64 con NTP minimo de 0,36037517. El SFT reporta entrenamiento a epoca 32 con 50,62208 / 33,76866 y a epoca 64 con 53,06978 / 32,58706. La fila de inicializacion de profesor mantiene los numeros reportados por el usuario con coincidencia exacta de artefacto pendiente. Para el experimento query/answer, la NTP minima de respuesta fue 0,38299023 en la epoca 8 y la mayor diferencia media de NLL fue 0,00691652 entre HF y vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone es Qwen3-1.7B congelado mas modulos adicionales de tamano no especificado, y el repositorio ocupa 5,6 GB.
- GPU observadas en el entrenamiento: ocho NVIDIA L40 en el trabajo 11654251 con concurrencia medida de 128 por GPU.
- Inferencia de evaluacion: ocho motores vLLM con decodificacion greedy y limite de 320 tokens por respuesta.
- Compatibilidad con GPU de consumo: no documentada; Qwen3-1.7B en cuantizacion FP16 requiere del orden de 3,4 GB de pesos mas sobrecarga, pero no se han publicado medidas para este artefacto.
- Opciones de despliegue: vLLM y Hugging Face Transformers, ambas verificadas experimentalmente; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles mas alla de los tiempos totales de entrenamiento (16.951,11 segundos para 68.608 pasos en ocho L40).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PeopleWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LWM-People-comparison (este artefacto) | Qwen3-1.7B congelado + modulos | No disponible | 94,4 % F1 / 69,3 % EM (epocha 64, con inicializacion de profesor) | No disponible | Repositorio publico en HF, 5,6 GB, 0 descargas |
| Qwen/Qwen3-1.7B como modelo base | 1,7B | No disponible en la ficha | 1,3 % F1 / 0,1 % EM (epoca 64) | Licencia de Qwen3 no indicada | Disponible en HF |
| Variante Linear Attention | No disponible | No disponible | 51,3 % F1 / 29,7 % EM (epoca 64) | No disponible | Incluida en historical/ |
| Supervised Fine-Tuning | Qwen3-1.7B ajustado | No disponible | 53,1 % F1 / 32,6 % EM (epoca 64) | No disponible | Checkpoint FT64 guardado |

## Limitaciones y advertencias

- El artefacto es una compilacion de experimentos, no un modelo con ficha de uso independiente; el pipeline de inferencia, los idiomas y la licencia no estan declarados.
- Los resultados de la fila "LWM + teacher initialization" estan pendientes de coincidencia exacta con artefactos guardados; la campana query/answer en epoca 16 alcanzo el limite de 320 tokens en 203 respuestas.
- La campana query/answer excluye una ejecucion parcial superada por un fallo en el regularizador (numerador con conteos de posiciones de respuesta y denominador con conteos de tokens de entrada completos), corregido y reiniciado desde la semilla 7310.
- Se observo divergencia entre decodificacion HF de peticion unica y batched en una respuesta larga; el rendimiento en produccion puede depender del modo de batching.
- Los fallos en nodos babel-t5-32 y babel-v5-32 por montajes ausentes de home y user-data requirieron exclusion y reinicio.
- La fila "from scratch" mezcla dos campanas (K11 y K13) con splits de entrenamiento distintos (9.648 frente a 68.592 filas), lo que limita la comparacion directa entre filas.
- No se han documentado sesgos conocidos ni riesgos de alucinacion especificos; en cualquier caso, el dominio PeopleWorld es una tarea cerrada y su generalizacion a otros dominios no esta evaluada.
- El repositorio registra 0 descargas y 0 likes en la informacion disponible, y la licencia no consta, por lo que no se puede asumir uso comercial sin consultar al autor.

## Enlaces

- Hugging Face: https://huggingface.co/lzc0525/LWM-People-comparison
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Artefactos de procedencia citados en la model card: provenance.json, directorio historical/, directorio runs/people-xy-babel-20261225/, slide 14 de la presentacion archivada (no se proporcionan URL directas)
