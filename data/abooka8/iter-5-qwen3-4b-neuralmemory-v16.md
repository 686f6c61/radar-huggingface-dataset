# abooka8/ITER-5-Qwen3-4B-NeuralMemory-v16

## Resumen

ITER-5-Qwen3-4B-NeuralMemory-v16 (NM16) es un sistema de investigación construido sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario abooka8 en Hugging Face. No es un ajuste fino clásico: el repositorio contiene código Python junto con pesos de enrutamiento y memoria neuronal, mientras que Qwen3-4B se carga por separado. La propuesta es una arquitectura neuro-simbólica en la que la memoria de trabajo está acotada al prompt actual y un control determinista decide si responder desde la memoria o delegar en el modelo base.

La versión 16 amplía la v15 con aritmética decimal con signo y de varios pasos sobre historiales de registros. El sistema añade un MLP de 23.187 parámetros que aprende la tabla de verdad de operaciones de columna decimales (suma, resta y multiplicación) y, en tiempo de carga, compila sus predicciones en una tabla de búsqueda sobre 1.300 entradas legales. El total de pesos es de 4.028.029.773 parámetros, de los cuales 4.022.468.096 corresponden al Qwen3-4B congelado; solo el nuevo MLP de columna se entrenó para esta versión.

Es relevante ahora porque propone un patrón poco habitual: separar el razonamiento aritmético exacto de la generación neuronal, con control determinista de flujo y gramática restringida, lo que permite resultados exactos verificables en tareas concretas sin modificar los pesos del modelo base. Su alcance, sin embargo, es estrictamente de investigación y no demuestra una mejora general de capacidades de Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema neuro-simbolico sobre Qwen3-4B congelado; MLP de columna decimal como tabla de busqueda en carga y control determinista de flujo |
| Parametros totales | 4.028.029.773 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (memoria acotada al prompt actual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (libreria custom, pesos de enrutamiento y memoria en el repo; Qwen3-4B se carga aparte) |

## Arquitectura y entrenamiento

Una lectura integra el sistema como un enrutador determinista que examina el prompt y decide si hay una respuesta computable mediante su memoria simbólica. En caso afirmativo, la memoria devuelve una decisión y el texto generado proviene de esa ruta; si no existe decisión, la generación recae en el Qwen3-4B congelado. La memoria usa una gramática restringida de programas con asignaciones a registros, literales decimales con signo, sumas, restas, multiplicaciones, parentesis y resto modulo 10. La ruta heredada CP16 de la v15 sigue cubriendo programas de digitos con ramas condicionales y actualizaciones modulares.

El componente entrenado en esta versión es un MLP de 23.187 parámetros que recibe codificaciones one-hot de una operación, dos digitos decimales y un acarreo o préstamo, y predice el digito de salida y el siguiente acarreo o préstamo. Su dominio legal de 1.300 entradas comprende 200 casos de suma, 200 de resta y 900 de multiplicación, y el entrenamiento cubre todas ellas. En carga, el sistema agrupa las predicciones en una tabla de búsqueda y rechaza pesos inciertos. La multiplicación larga se resuelve por filas desplazadas y suma de columnas; el signo, la comparación de magnitudes, el análisis sintáctico, la indexación de registros y el orden de operaciones son deterministas.

Los limites de la gramatica incluyen 32 digitos por literal, 64 digitos por valor intermedio, 32 registros, 12 niveles de anidamiento, 512 operaciones aritmeticas y 50.000 transiciones de columna en la ruta decimal. Las ramas decimales exactas, Python arbitrario, la division, las fracciones y la prosa libre quedan fuera del alcance. La puntuación reportada es una cota inferior de confianzas locales seleccionadas, no una probabilidad calibrada de interpretación correcta. Entorno probado: Linux, Python 3.12, PyTorch 2.14.1 con CUDA 12.6, Transformers 5.27.1 y una Tesla V100 de 32 GB por worker.

## Capacidades

- Aritmetica decimal exacta con signo: suma, resta, multiplicación y modulo 10 sobre programas de una línea, con parentesis y precedencia (multiplicación y `%` antes que suma y resta).
- Manejo de historiales de registros: acceso a valores por indice (`x[0]` como valor original y `x[1]` como primera actualización) con reloj independiente por registro.
- Expresiones compuestas sobre estados de programas de digitos con ramas condicionales (ruta CP16 heredada de NM15).
- Consultas en lenguaje natural de plantilla en inglés y ruso: por ejemplo, "Subtract initial x from y, then multiply by 12" o "Из y вычти x после первого обновления, затем прибавь 105".
- Enrutamiento con abstención: cuando no hay una decisión de memoria, la generación pasa al modelo base congelado.
- Inspección de la decision de memoria sin generación mediante la llamada `read`.
- Generacion de texto generica a traves del Qwen3-4B base cuando se delega.
- No hay soporte declarado de tool calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Verificacion aritmetica exacta en pipelines internos: el sistema puede resolver expresiones decimales con varios pasos sobre registros y devolver una cadena exacta, util como oraculo en tests de sistemas que gestionan cuentas, inventarios o contadores.
- Simulacion de lenguajes de digitos con ramas: la ruta CP16 permite evaluar programas de digitos con actualizaciones condicionales y modulares, algo util en investigación sobre razonamiento simbolico o en la generación de conjuntos de datos sinteticos controlados.
- Evaluacion de investigacion en sistemas neuro-simbolicos: el repositorio proporciona una base reproducible (con verificación de hashes de memoria, recuentos de parametros y compatibilidad de tokenizador) para comparar rutas neuronales frente a deterministas.
- Depuracion de expresiones con historial de registro: en análisis de lineas de tiempo de actualizaciones, el acceso indexado `x[n]` permite consultar estados concretos sin reejecutar el programa completo.
- Generacion asistida limitada con delegacion: para prompts fuera de la gramatica, el sistema cae a Qwen3-4B, reutilizando conocimiento general de inglés y ruso en un flujo unico de despliegue.
- Pruebas de control y abstención: los controles negativos (1.000 en la evaluacion nueva) sirven para auditronizar que el sistema no inventa lecturas de memoria en entradas que no le competen.
- Investigacion sobre multilingüismo en plantillas: las pruebas con 16 parafrasis ruso/inglesas sobre 25 trazas (250/400 correctas) dan una señal directa de cobertura de plantillas antes de desplegar cambios de idioma.
- Procesado seguro de textos de usuario: el codigo se analiza sintacticamente sin ejecutarse, lo que permite aceptar entradas no confiables en investigacion y en entornos de pruebas.

## Benchmarks y rendimiento

Resultados publicados por el autor en `evaluation.json`, con 3.500 prompts nuevos compartidos entre NM15 y NM16. Las puntuaciones se refieren a las tareas indicadas y no implican mejora general de Qwen3-4B.

| Test | NM15 | NM16 |
|---|---:|---:|
| Prompts decimales nuevos y de varios pasos, respuestas exactas de memoria | 0/2.500 | 2.500/2.500 |
| Controles nuevos, lecturas de memoria | 0/1.000 | 0/1.000 |
| Positivos originales de dos operandos | 800/800 | 800/800 |
| Controles originales de dos operandos, lecturas en bruto | 0/400 | 75/400 |
| Respuestas historicas exactas | 7.124/7.180 | 7.160/7.180 |
| Controles historicos, lecturas en bruto | 64/2.657 | 64/2.657 |
| Algo y Transfer | 672/672 y 240/240 | 672/672 y 240/240 |

Notas del autor: las abstenciones en positivos cuentan como respuestas fallidas; NM15 se abstuvo en los 2.500 positivos; la generación de reserva con Qwen se excluyo de la comparativa. Los positivos incluyen 1.000 programas decimales de plantilla fija, 1.000 programas de digitos con ramas y consultas compuestas, y 500 programas rectos aleatorizados. La referencia usa enteros de Python. Son pruebas sinteticas de desarrollo. La deriva de controles (75 casos) se debe a que las consultas `Add 12 and x`, `x + -3` y `x * y + 2` estaban fuera de alcance y ahora se responden bajo la semantica extendida. Cobertura de idioma: 250/400 correctas, 150 abstenciones y 0 lecturas en 200 controles sobre 16 parafrasis ruso/inglesas y 25 trazas; solo cubierto 10 de 16 plantillas positivas.

## Requisitos de hardware

- Entorno probado: una Tesla V100 de 32 GB por worker (Linux, Python 3.12, PyTorch 2.14.1, CUDA 12.6, Transformers 5.27.1).
- Al cargar, el sistema pide el modelo base Qwen3-4B (4.022.468.096 parámetros), por lo que la huella dominante sera la del modelo de 4B en el formato y cuantizacion elegidos; el repositorio de NM16 ocupa 0,0 GB (solo codigo y pesos de memoria y enrutamiento).
- VRAM estimada: no disponible en la informacion proporcionada; puede orientarse a partir del modelo base de 4B, pero el autor no publica cifras.
- Cabe en GPU de consumo según el formato de Qwen3-4B que se cargue, aunque no se especifican GPUs de consumo concretas ni el máximo de tokens por Euro/segundo.
- Opciones de despliegue: el sistema no usa vLLM, llama.cpp, Ollama ni TGI; se ejecuta con la libreria custom del repositorio (`code/memory8.py`) y soporta uso offline fijando `NM14_BASE_DIR` a una copia local de la revision de `config_manifest.json`.
- Presupuesto de generacion: usar al menos 65 tokens para un entero con signo de 64 digitos. El mecanismo de memoria solo mezcla el primer token de respuesta; la generación codiciosa emite la respuesta completa de memoria hasta el presupuesto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ITER-5-Qwen3-4B-NeuralMemory-v16 | 4.028.029.773 (base 4B congelado + MLP de 23.187) | No disponible | Neuro-simbolico con gramatica restringida y control determinista | Apache 2.0 | Hugging Face, libreria custom, 0 descargas |
| ITER-5-Qwen3-4B-NeuralMemory-v15 | 4B + componentes de memoria (no detallado) | No disponible | Neuro-simbolico con ruta CP16 de digitos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | No disponible | Transformer generativo para texto | Apache 2.0 | Hugging Face (modelo base) |

Advertencia: no se han publicado datos comparativos con otros sistemas neuro-simbolicos de la misma categoria en la informacion disponible; la comparativa se limita a la version anterior del sistema y al modelo base.

## Limitaciones y advertencias

- Alcance estrictamente de investigacion: el autor lo describe como sistema experimental con gramatica restringida, componentes neuronales entrenados y control determinista, no como un asistente general.
- Memoria acotada al prompt actual: no hay persistencia entre peticiones ni contexto extendido documentado.
- Gramatica limitada: fuera de su ambito quedan las ramas decimales exactas, Python arbitrario, la division, las fracciones y la prosa libre; las preguntas en lenguaje natural solo funcionan si coinciden con plantillas codificadas.
- Cobertura linguistica: solo en y ru; en las pruebas de parafrasis solo se cubrieron 10 de 16 plantillas positivas.
- Riesgo de truncado: el mecanismo solo mezcla el primer token de respuesta y el presupuesto normal de generación puede truncar respuestas largas; se necesitan al menos 65 tokens para enteros de 64 digitos.
- Ambiguedad de sintaxis: en la gramática heredada de dos operandos, un `% 10` final con espacio se interpreta como modificador de toda la operación; debe usarse `mod 10` o `по модулю 10` para el resto completo.
- No es una probabilidad calibrada: la puntuación es una cota inferior de confianzas locales, no una medida calibrada de corrección.
- Falsos positivos en controles: aunque los controles nuevos son 0/1.000 y los historicos 64/2.657, la v16 introduce 75/400 lecturas en bruto en los controles originales de dos operandos debido a la semantica extendida; conviene revisar el impacto en despliegues que dependan de esas etiquetas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no avala capturas comerciales sin validacion previa; el modelo base subyacente es Qwen3-4B y queda sujeto a su propia licencia.
- Sesgos: no se han documentado sesgos conocidos, pero al incluir un LLM de base generico se heredan los sesgos de Qwen3-4B en las rutas que delegan.
- Despliegue atipico: no hay integración con los runners habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la operación en producción.
- Dos versiones de la ruta de memoria y del entorno (variable `NM14_BASE_DIR` y referencias a manifiestos NM14) suponen un riesgo de mantenimiento y de configuración incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Versión anterior NM15: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v15
- Manifiesto de configuración: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v16/blob/main/config_manifest.json
- Resultados de evaluacion: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v16/blob/main/evaluation.json
