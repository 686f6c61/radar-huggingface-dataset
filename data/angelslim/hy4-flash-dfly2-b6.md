# AngelSlim/Hy4-flash-DFly2-B6

## Resumen

Hy4-flash-DFly2-B6 es un modelo borrador (drafter) de decodificación especulativa diseñado para acelerar la inferencia del modelo objetivo Hy4-flash de Tencent. No es un modelo de lenguaje autónomo: se despliega junto al modelo objetivo y su única función es proponer bloques de tokens candidatos que el modelo grande verifica en paralelo, reduciendo el coste por token generado. Lo desarrolla AngelSlim, el equipo detrás del framework AngelSpec, y se distribuye bajo licencia Apache 2.0.

La innovación principal es la arquitectura DFly2, un borrador block-parallel pensado para objetivos con atención dispersa nativa (DeepSeek Sparse Attention o DSA). Cada una de sus tres capas MoE se empareja con una capa DSA del objetivo y reutiliza tanto la caché KV como el índice top-k que esa capa ya ha calculado, de modo que el borrador no mantiene caché propia ni ejecuta su propio indexador. El resultado es un coste de memoria adicional nulo y una tasa de aceptación superior a la de borradores alternativos como DFlash o DSpark.

Con 3.119.838.752 parámetros en BF16 y un tamaño de bloque de 6 (un token ancla más cinco tokens propuestos), el modelo está entrenado sobre un corpus de ajuste de instrucciones de 989.861 conversaciones y 7.42B tokens, con un 61,6% de muestras que incluyen traza de razonamiento. Está pensado para entornos de servicio de alto rendimiento donde cada milisegundo y cada gigabyte de VRAM cuentan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFly2 (borrador block-parallel para objetivos con DSA); 3 capas MoE con 128 expertos enrutados cada una |
| Parametros totales | 3.119.838.752 |
| Parametros activos | no disponible (MoE con 128 expertos enrutados por capa; no se especifica el número activo) |
| Longitud de contexto | entrenado hasta 32.768 tokens; lee la selección top-2048 del objetivo en cada paso |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

DFly2 es un borrador de decodificación especulativa con tamaño de bloque 6: un token ancla más cinco tokens propuestos por paso. Sus tres capas MoE (128 expertos enrutados cada una) se emparejan con las capas 33, 37 y 41 del objetivo Hy4-flash, que son capas con DeepSeek Sparse Attention. De cada capa emparejada el borrador hereda dos cosas: la caché KV ya calculada (KV sharing) y el conjunto de posiciones que el indexador del objetivo ya ha seleccionado (index sharing). El borrador no mantiene caché KV propia, no ejecuta indexador y lee un número fijo de posiciones (la selección top-2048 del objetivo en la fila anterior al ancla) que pueden estar en cualquier punto del contexto.

La inicialización copia la atención de la capa objetivo emparejada. El estado oculto de la última capa del objetivo se inyecta fusionado con el embedding del ancla y con compuerta en la ranura del ancla. La corrección intra-bloque combina una corrección oculta, una atención de contexto y una atención de prefijo con compuerta, aplicadas ranura a ranura. El embedding y la LM head se comparten con el objetivo y no se almacenan en este repositorio.

El entrenamiento usa DFly-SFT, un corpus de ajuste de instrucciones de 989.861 conversaciones y 7.42B tokens procedente de datasets públicos, dividido en diez dominios de capacidad. Las muestras se limitan a 32.768 tokens y cada dominio se rellena empezando por las muestras más largas, lo que produce una mezcla de formato largo y con mucho razonamiento: el 61,6% de las muestras llevan traza de razonamiento explícita y el 34,9% superan los 8K tokens. El corpus está deduplicado globalmente y descontaminado contra los doce conjuntos de evaluación de DeepSpec mediante una prueba de solapamiento de n-gramas. El tokenizador usado para contar tokens es GLM-5.3-Flash.

## Capacidades

- Decodificación especulativa: propone bloques de hasta 5 tokens por paso para que el objetivo los verifique en paralelo.
- Reutilización de caché e índice del objetivo: no añade memoria KV propia ni ejecuta indexador.
- Lectura de contexto de tamaño fijo: cada paso lee la selección top-2048 del objetivo, independientemente de la longitud total del contexto.
- Mayor aceptación que DFlash y DSpark en todos los benchmarks reportados, con thinking activado y desactivado y a dos temperaturas.
- Generalización más allá de los 32K tokens de entrenamiento: en conjuntos agénticos mantiene una longitud aceptada media cercana a su media general (4,11 / 3,88 frente a 3,96 / 3,95 a T = 0 / 0,9 con thinking desactivado).
- Compatibilidad con prefix caching del objetivo: cada acierto de caché de prefijo del objetivo es también un acierto del borrador.
- No soporta generación autónoma, tool calling ni razonamiento propio: depende enteramente del modelo objetivo.

## Casos de uso

- Servicio de inferencia de alto rendimiento con Hy4-flash: desplegar el borrador junto al objetivo en vLLM para reducir el coste por token generado en cargas de producción con muchos usuarios concurrentes.
- Desagregación prefill-decode: al no necesitar caché KV propia, el borrador no ocupa espacio en las instancias de prefill, lo que simplifica el reparto de recursos entre pools.
- Aumento de la concurrencia efectiva: la misma piscina de KV aloja 1,19 veces más peticiones a 32K tokens que si el borrador mantuviera caché propia, lo que permite atender más solicitudes con el mismo hardware.
- Cargas de razonamiento largo: el entrenamiento con 61,6% de trazas de razonamiento y muestras de hasta 32K tokens lo hace adecuado para escenarios donde el objetivo genera cadenas de pensamiento extensas.
- Flujos agénticos con prompts largos: su longitud aceptada media se mantiene estable en conjuntos agénticos cuyos prompts superan a menudo los 32K tokens, a diferencia de DSpark, que cae de 3,81 / 3,73 a 3,16 / 2,95.
- Reducción de latencia en atención al cliente multi-turno: al reutilizar la caché de prefijo del objetivo, las conversaciones largas se benefician de aciertos de caché compartidos entre objetivo y borrador.
- Evaluación comparativa de borradores: servir como referencia para medir el impacto de DFly2 frente a DFlash y DSpark sobre el mismo objetivo y la misma receta de entrenamiento.

## Benchmarks y rendimiento

La model card reporta métricas de longitud aceptada por paso (tokens aceptados), no resultados de benchmarks de calidad tipo MMLU o HumanEval, ya que el borrador no genera respuestas por sí mismo. Los datos disponibles son:

| Metrica | DFly2 | DSpark | DFlash (cache propia) |
|---|---|---|---|
| Longitud aceptada media, conjuntos generales, T=0 / 0,9, thinking off | 3,96 / 3,95 | 3,81 / 3,73 | no disponible |
| Longitud aceptada media, conjuntos agénticos, T=0 / 0,9, thinking off | 4,11 / 3,88 | 3,16 / 2,95 | hasta 1,08 con prompts >32K |
| Aceptación por encima de 32K tokens | se mantiene estable | cae | cae drásticamente |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con la naturaleza del modelo: es un componente de aceleración, no un generador autónomo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB en BF16 para los pesos del borrador (tamaño del repo), adicionales a los del objetivo Hy4-flash.
- Memoria KV adicional: ninguna; el borrador no mantiene caché propia, lo que supone un ahorro de 3,4 KiB por token frente a un borrador de tres capas con caché completa.
- GPU recomendadas: no disponible en la información proporcionada; al ser un componente auxiliar, la GPU debe ser la misma que aloja el objetivo, por lo que se recomiendan A100, H100 o GPUs de clase similar con suficiente VRAM para objetivo más borrador.
- GPU de consumo: no disponible; depende enteramente de si el objetivo Hy4-flash cabe en la GPU de consumo en cuestión.
- Opciones de despliegue: vLLM con decodificación especulativa (soporte en progreso según la model card); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras absolutas de latencia o throughput; solo métricas relativas de aceptación y de ocupación de caché (1,19× más peticiones a 32K tokens).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceptacion | Licencia |
|---|---|---|---|---|---|
| Hy4-flash-DFly2-B6 | Borrador DFly2, block size 6 | 3,12B | 32K entrenamiento | 3,96 / 3,95 (general, T=0/0,9) | Apache 2.0 |
| DFlash | Borrador con caché KV propia | no disponible | no disponible | cae hasta 1,08 en prompts >32K | no disponible |
| DSpark | Borrador entrenado con la misma receta | no disponible | no disponible | 3,81 / 3,73 general; 3,16 / 2,95 agéntico | no disponible |

DFly2 supera a DFlash y DSpark en aceptación en todos los benchmarks reportados, con la ventaja clave de no consumir memoria KV adicional y de generalizar mejor a contextos largos. No se dispone de datos de otros borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Hy4-flash para funcionar; no genera respuestas por sí mismo.
- El soporte en vLLM está en progreso según la model card, por lo que el despliegue en producción puede requerir versiones específicas o parches.
- El embedding y la LM head no se almacenan en el repositorio: se comparten con el objetivo, lo que obliga a tener ambos disponibles.
- Entrenado hasta 32.768 tokens; aunque generaliza mejor que alternativas más allá de esa longitud, no se garantiza un comportamiento óptimo en contextos mucho mayores.
- Idiomas soportados no disponibles: la cobertura lingüística depende del corpus DFly-SFT y del objetivo, pero no se detalla.
- Sesgos y alucinación: al ser un borrador que solo propone tokens verificados por el objetivo, el riesgo de alucinación recae en el objetivo; no se reportan sesgos específicos del borrador.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Hy4-flash por separado.
- El rendimiento de aceptación depende de la coincidencia entre el dominio de la carga y la mezcla de entrenamiento (61,6% con razonamiento, 34,9% de muestras >8K tokens); dominios muy distintos pueden reducir la tasa de aceptación.

## Enlaces

- Hugging Face: https://huggingface.co/AngelSlim/Hy4-flash-DFly2-B6
- Modelo objetivo Hy4-flash: https://huggingface.co/tencent/Hy4-flash
- Informe técnico AngelSpec: https://arxiv.org/abs/2607.25852
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Documentación: https://angelspec.readthedocs.io
- Colección en Hugging Face: https://huggingface.co/collections/AngelSlim/angelspec
- Repositorio GitHub: https://github.com/Tencent/AngelSpec
