# abooka8/ITER-5-Qwen3-4B-NeuralMemory-v13

## Resumen

ITER-5-Qwen3-4B-NeuralMemory-v13 (también denominado NM13.2) es un adaptador de memoria de trabajo híbrida, bilingüe (inglés y ruso), construido sobre el modelo base ITER-5-Qwen3-4B-v0.1 del autor abooka8. Combina un donante congelado de la familia Qwen3 (4.000 millones de parámetros) con módulos de memoria aprendidos que seleccionan un registro y un punto concreto de su historial, calculan un valor mediante celdas aritméticas, de comparación, booleanas y de grafo, y dirigen la decodificación cuando leen memoria. En modo bypass preserva los logits de siguiente token del donante.

El paquete no incluye el modelo base ni el tokenizador, que se descargan por separado; sí incluye el adaptador, los pesos de memoria y código Python propio. El total declarado es de 4.046.123.568 parámetros, contando el donante congelado. La propuesta es de investigación: el autor verifica el enrutado de memoria con conjuntos sintéticos de preguntas sobre actualizaciones de variables, lógica anidada, recorridos de grafos y pronombres, no con evaluación general de lenguaje.

Es relevante como ejemplo de arquitectura híbrida que sep-ara el conocimiento del modelo de la gestión explícita de estado temporal, un patrón útil para tareas de seguimiento de estado en conversaciones largas sin reentrenar el modelo base. El repositorio se publicó el 30 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, y ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer Qwen3 congelado más adaptador de memoria neuronal híbrida (celdas aritméticas, de comparación, booleanas y de grafo, puntero aprendido y red MLP de 615 parámetros con arquitectura 11 → 32 → 7 y activación SiLU) |
| Parametros totales | 4.046.123.568 (incluye el donante congelado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (incluye `phase13-retrained.safetensors`) y ficheros `.pt` para los pesos de memoria; el runtime requiere ambos |
| Modelo base | abooka8/ITER-5-Qwen3-4B-v0.1 |
| Pipeline | text-generation |
| Libreria | custom |
| Requisitos de software probados | PyTorch 2.14.1 y Transformers 5.27.1 sobre GPU V100 |

## Arquitectura y entrenamiento

El sistema sigue un esquema híbrido: el modelo donante Qwen3 de 4B permanece completamente congelado y el adaptador añade una capa de memoria de trabajo. El runtime de la versión v8.1 aporta celdas aritméticas, de comparación, booleanas y de grafo, un puntero aprendido y características congeladas de Qwen. NM13 incorpora comprobaciones de sujeto y de ámbito de exclusión, y selecciona la dirección de lectura en el historial propio del registro elegido. La red de enrutado de direcciones es un MLP de 615 parámetros (11 → 32 → 7 con SiLU) que consume indicios de eventos bilingües hechos a mano y predice una de siete acciones: bypass, inicial, final, anterior, primera actualización, antes de una actualización numerada o después de ella. Se entrenó con 260 pares de ejemplos mediante entropía cruzada y una pérdida de margen, que representan 49 vectores de características distintos. Las cabezas de dirección anteriores permanecen disponibles cuando la nueva no tiene evidencia suficiente.

NM13.2 añade normalización determinista de ordinales escritos en inglés y ruso del 2 al 12 en frases de evento soportadas, y corrige el filtrado de sujeto, las cláusulas subordinadas y los posesivos en ruso. El entrenamiento se ejecuta con `fit_phase.py`, que escribe un fichero `phase13-retrained.safetensors` separado; las pruebas de dirección verifican fronteras en historiales de 1 a 128 actualizaciones y las 50.000 pruebas de estrés en CPU ejercitan componentes, no la capacidad lingüística general. El modelo no ejecuta código incluido en los prompts.

## Capacidades

- Seguimiento de estado temporal sobre actualizaciones sucesivas de variables, incluido el valor previo a una actualización numerada.
- Razonamiento aritmético acotado (operaciones con módulo sobre variables de estado) y comparaciones.
- Lógica booleana y lógica anidada, incluidas condicionales con potencias.
- Recorrido de grafos y mapas.
- Resolución de pronombres y control de sujeto en frases de evento.
- Enrutado selectivo entre lectura de memoria y bypass: en bypass reproduce los logits de siguiente token del donante.
- Soporte bilingüe inglés y ruso, con normalización de ordinales escritos del 2 al 12.
- No dispone de soporte documentado de tool calling, function calling, agentes ni visión.
- No dispone de modo de razonamiento extendido documentado.

## Casos de uso

- Seguimiento de estado en diálogos multi-turno: el adaptador mantiene el valor vigente y el histórico de variables actualizadas, de modo que el sistema puede responder qué valor tenía una variable antes de un cambio concreto sin reenviar todo el historial como texto.
- Interpretación de scripts o trazas de ejecución: dada una secuencia de instrucciones como `x = (x + 3) % 10`, el modelo responde por el estado intermedio; el autor incluye un ejemplo que devuelve 5.
- Depuración de secuencias de configuración: al aplicar cambios sucesivos a parámetros de configuración, el modelo devuelve el valor previo a un paso numerado, útil en pipelines de despliegue con rollback.
- Sistemas de reglas con lógica anidada y condicionales: el conjunto de evaluación cubre condicionales con potencias y lógica anidada, por lo que el adaptador puede apoyar la evaluación de reglas de negocio con dependencias de estado.
- Recorrido de estructuras de datos tipo mapa o grafo: el runtime v8.1 incluye celdas de grafo y rutas de ejecución de mapas, aplicables a consultas sobre grafos de dependencias o tablas de enrutamiento.
- Investigación sobre arquitecturas híbridas de memoria: el repositorio incluye scripts de entrenamiento, estrés, ablación y evaluación (`fit_phase.py`, `address_test.py`, `stress8.py`, `eval_pairs.py`) reutilizables para reproducir y extender el experimento.
- Aplicaciones bilingües español-inglés o inglés-ruso: no cubre español, pero el par en/ru sirve para asistentes o herramientas documentales en esos dos idiomas con necesidad de estado explícito.

## Benchmarks y rendimiento

El autor publica evaluaciones sobre conjuntos sintéticos propios, no sobre benchmarks estándar (MMLU, HumanEval, GSM8K no figuran). Los resultados de la suite de pares emparejados (40 grupos, 800 prompts retenidos fuera del ajuste de NM13):

| Sistema | Valor exacto / 560 | Lecturas falsas / 240 | Pares estrictos / 400 | Variantes de ubicación |
|---|---:|---:|---:|---:|
| v8.1 | 364 | 0 | 240 | 40 |
| Server v12 | 219 | 0 | 120 | 20 |
| NM13 | 520 | 0 | 360 | 40 |
| NM13.2 | 520 | 0 | 360 | 40 |
| NM13 sin nueva cabeza | 440 | 0 | 280 | 40 |

El valor exacto se mide sobre la cadena de memoria completa o sobre el token de mayor probabilidad decodificado en bypass, no sobre generación libre. Un par estricto exige ambas respuestas correctas, decisiones correctas de lectura o bypass y el registro y la dirección objetivo cuando se especifican. La columna de variantes de ubicación cuenta discrepancias exactas debidas únicamente a preposiciones rusas (por ejemplo, `в порт` frente a `порт`).

Suite Gemini (12 formulaciones aportadas tras el congelado inicial, diez trazas cada una) y suite de transferencia (60 trazas adicionales, diez posiciones ordinales distintas de la tercera):

| Sistema | Respuestas Gemini / 100 | Lecturas falsas / 20 | Respuestas transfer / 240 | Pares transfer / 120 |
|---|---:|---:|---:|---:|
| v8.1 | 80 | 0 | 19 | 0 |
| Server v12 | 49 | 0 | 22 | 0 |
| NM13 | 80 | 0 | 19 | 0 |
| NM13.2 | 100 | 0 | 240 | 120 |

El resultado de Gemini para NM13.2 es diagnóstico, ya que dos formulaciones con ordinales escritos motivaron el cambio de la versión. Regresiones históricas sobre once suites (9.837 filas, con etiquetas de referencia originales):

| Sistema | Exacto / 7180 | Lecturas falsas / 2657 | Subconjunto algorítmico / 672 |
|---|---:|---:|---:|
| v8.1 | 6893 | 110 | 672 |
| Server v12 | 6682 | 63 | 518 |
| NM13 | 6983 | 64 | 672 |
| NM13.2 | 6997 | 64 | 672 |

El autor documenta 20 errores conocidos en las etiquetas de referencia para claves penúltimas en el conjunto `new8` de 900 filas. Los resultados provienen de suites sintéticas con plantillas propias y gramática compartida con los ejemplos de desarrollo, por lo que no deben extrapolarse a capacidad lingüística general.

## Requisitos de hardware

- VRAM estimada: no disponible con cifra oficial; el runtime necesita el donante Qwen3-4B (aproximadamente 8 GB en FP16 por los 4.000 millones de parámetros) más los pequeños ficheros `.pt` de memoria y el adaptador de 0,1 GB.
- Sistema RAM: el autor advierte de que se necesita RAM suficiente para cargar una copia en FP32 del donante.
- Espacio en disco: unos 8,1 GB de ficheros del donante en el primer uso, descargados aparte.
- GPU probadas por el autor: V100. No se documentan pruebas en A100, H100 ni RTX 4090.
- En GPU de consumo: no publicado; por tamaño del donante, una GPU con 12 GB o más sería el mínimo razonable en FP16, pero no hay confirmación del autor.
- Despliegue: el proyecto usa un runtime Python propio con `demo.py` y `smoke_test.py`, dependiente de PyTorch y Transformers; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo menciona 50.000 pruebas de estrés en CPU sobre componentes y una repetición de la pasada completa en 573 filas.
- Variables de entorno para instantáneas locales: `ITER5_DONOR_DIR` e `ITER5_TOK_PATH`, apuntando a las revisiones fijadas en `config_manifest.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITER-5-Qwen3-4B-NeuralMemory-v13 | 4.046.123.568 (con donante) | No disponible | Adaptador de memoria de trabajo sobre Qwen3-4B | Apache-2.0 | Hugging Face, repositorio propio |
| ITER-5-Qwen3-4B-NeuralMemory (v8.1) | No disponible | No disponible | Versión anterior del mismo adaptador, con celdas aritméticas, booleanas, de comparación y de grafo | No disponible | Hugging Face |
| Server v12 (rama del autor) | No disponible | No disponible | Módulos de memoria distintos, sin rutas de ejecución de mapas ni condicionales de v8.1 | No disponible | No disponible |
| ITER-5-Qwen3-4B-v0.1 | No disponible | No disponible | Modelo donante base congelado sobre Qwen3-4B | No disponible | Hugging Face |

Nota: el modelo base Qwen3-4B se cita como donante, pero no se han proporcionado fichas de otros adaptadores de memoria comparables de terceros; los datos de esta tabla se limitan a los artefactos del mismo autor mencionados en la información disponible.

## Limitaciones y advertencias

- Evaluación circunscrita a suites sintéticas: plantillas propias con gramática compartida con los ejemplos de desarrollo; el propio autor señala que el alcance estrecho de la suite de transferencia limita la generalización.
- No hay resultados en benchmarks estándar de lenguaje, código o matemáticas; no se debe asumir rendimiento general de Qwen3-4B más mejoras.
- El resultado de la suite Gemini para NM13.2 es diagnóstico, porque dos formulaciones motivaron el cambio de versión.
- Se documentan 20 errores en las etiquetas de referencia de las claves penúltimas en el conjunto `new8` de 900 filas, lo que afecta a la interpretación de las cifras de regresión.
- Idiomas limitados a inglés y ruso; las variantes que solo difieren en preposiciones rusas cuentan como fallo en el valor exacto.
- El runtime no ejecuta código incluido en los prompts.
- Requiere código Python personalizado y ficheros `.pt` además de los safetensors; no hay rutas de despliegue estándar documentadas.
- El donante y el tokenizador se descargan por separado, lo que añade dependencia de revisiones fijadas en `config_manifest.json`.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluación general y de pruebas fuera de V100 debe tenerse en cuenta antes de producción.
- Repositorio de investigación con 0 descargas y 0 likes en la fecha de consulta; expectativa de mantenimiento no confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v13
- Modelo base: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-v0.1
- Runtime v8.1: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
