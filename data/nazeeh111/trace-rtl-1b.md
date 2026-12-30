# nazeeh111/Trace-RTL-1B

## Resumen

Trace-RTL-1B es un modelo experimental publicado por el usuario nazeeh111 en Hugging Face, orientado a la síntesis lógica y la generación de circuitos booleanos en RTL combinacional. Se trata de un Transformer disperso (sparse) de aproximadamente 1 000 millones de parámetros totales, de los que solo una fracción (del orden de 1,3 millones en las versiones descritas en la model card) se activa por decisión mediante un árbol aprendido que enruta cada estado a una de las 1 216 rutas entrenadas.

El modelo no es un generador de texto generalista: su propósito es asistir en optimización de circuitos, proponiendo decisiones sobre puertas y cables que luego se validan con verificación de equivalencia, comprobaciones de temporización y ganancia de área frente a herramientas clásicas de síntesis. La versión V3 se continúa desde V2 sobre 181 342 estados de circuito y la card documenta resultados de desarrollo en diseños concretos (por ejemplo, una reducción de área enrutada del 11,07 % en una ALU Amber A23 frente a ABC por defecto mediante una reconstrucción clásica), aunque el propio autor advierte de que no se ha demostrado ventaja en CPUs no vistas.

Su relevancia actual es la de una release de investigación reproducible: incluye pesos, protocolos congelados, registros de entrenamiento y comparaciones repetidas con OpenROAD, lo que permite auditar afirmaciones y reproducir experimentos, algo poco habitual en modelos de este nicho. La licencia MIT facilita su uso experimental y comercial, pero el estado del proyecto es explícitamente experimental y con capacidades de propósito muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso con árbol de enrutado aprendido hacia 1 216 rutas (cuatro bloques feed-forward) |
| Parametros totales | 1 000 525 006 (V3); 1 000 509 889 (V2) |
| Parametros activos | 1 309 006 por decisión (V3); 1 293 889 (V2) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (optimizador descrito en la model card); otras no disponibles |
| Idiomas soportados | no disponible (etiqueta de idiomas no informada) |
| Licencia | MIT |
| Formato de pesos | no disponible (tamaño del repo: 3,4 GB) |

## Arquitectura y entrenamiento

Trace-RTL-1B emplea un Transformer disperso en el que un árbol aprendido enruta cada estado del circuito hacia una de 1 216 rutas entrenadas que atraviesan cuatro bloques feed-forward, activando alrededor de 1,3 millones de parámetros por decisión sobre un total de mil millones. El Transformer compartido se preentrenó desde cero sobre lógica sintética. La versión V3 continúa el entrenamiento desde V2 sobre 181 342 estados de circuito; tras las actualizaciones de expertos, las decisiones conjuntas correctas de puerta y cable pasaron de 8 719 a 8 880 sobre 12 877 estados de validación internos. En V2, con la misma red compartida actualizada, los aciertos de acción más barata en 2 507 estados de desarrollo iniciales subieron de 2 213 a 2 252.

La card describe además componentes complementarios: un decodificador contrafactual entrenado con 300 666 decisiones forzadas y sus consecuencias (con registro de continuaciones fallidas), un optimizador local que usa retroalimentación de implementación para cambiar el siguiente candidato, y políticas clásica y neuronal de construcción de redes de control. Se documenta una adaptación de rango 12 sobre un backbone TinyLlama 1,1B preentrenado que rindió peor que el decodificador compacto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de circuitos booleanos y programas lógicos locales en RTL combinacional.
- Decisión sobre cuándo un cable puede eliminarse y qué puertas construyen el circuito.
- Política de optimización con retroalimentación de implementación (cambia el siguiente candidato según resultados).
- Soporte de optimizador INT8 documentado en la card.
- Enrutado de estados mediante árbol aprendido con 1 216 rutas especializadas.
- Validación asociada: la card vincula el modelo a verificación de equivalencia, comprobaciones de temporización y ganancia de área antes de aceptar una reescritura.
- No se documentan capacidades de chat, visión, audio, tool calling genérico ni multilingüismo.

## Casos de uso

- Optimización de lógica combinacional en bloques RTL existentes: el optimizador parte del RTL original y solo devuelve una reescritura tras verificaciones de equivalencia, temporización y ganancia de área en ocho ejecuciones de síntesis, lo que encaja en flujos de mejora de área con validación estricta.
- Exploración de reescrituras en microcódigo o circuitos de control: la card documenta un ejemplo con dos ediciones que reducen el área enrutada de 349,790 a 275,044 µm² en una tarea sintética de 20 bits, útil para estudiar cuándo la combinación de cambios locales supera la suma de sus partes.
- Evaluación reproducible de métodos de síntesis: los protocolos congelados (59 métodos registrados y una muestra fija de procesadores) permiten ejecutar comparaciones repetidas con OpenROAD y medir ganancia media con fallos puntuados como cero.
- Investigación en decisión secuencial sobre grafos lógicos: el decodificador contrafactual y los registros de continuaciones fallidas sirven para entrenar y auditar políticas que deciden acciones locales con consecuencias a largo plazo.
- Desarrollo y validación de optimizadores de redes de control: la card describe la construcción y verificación de una red de direccionamiento (steering) con política INT8 o clásica, aplicable a la síntesis de lógica de control en procesadores.
- Repliegue de resultados para artículos y auditorías: la release incluye pesos, trazas, hojas de entrenamiento y comparaciones congeladas, lo que permite reproducir cifras como el 11,07 % de ahorro en área enrutada en la ALU Amber A23 frente a ABC por defecto.
- Estudio de límites de modelos dispersos en EDA: la comparación entre política dispersa y modelo compacto (ganancias medias del 0,8115 % y 1,097 % respectivamente sobre 40 diseños originales) es material directo para analizar cuándo la especialización por expertos no compensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con métricas estándar (MMLU, HumanEval, GSM8K u otras). La model card sí incluye mediciones de experimentos propios, que se recogen a continuación como referencia, sin comparación con benchmarks generales:

| Medicion | Resultado |
|---|---|
| Decisiones conjuntas correctas de puerta y cable (V3, validacion interna) | 8 880 sobre 12 877 estados (frente a 8 719 antes de las actualizaciones de expertos) |
| Aciertos de accion mas barata (V2, desarrollo) | 2 252 sobre 2 507 estados (frente a 2 213) |
| Problemas generados completados en una pasada (escritor de circuitos compacto) | 420 de 512 frente a 385 de imitacion; con reintentos, 489 frente a 491 |
| Ganancia media en area enrutada (40 disenos, fallos como cero) | 0,8115 % politica dispersa; 1,097 % modelo compacto; 7 disenos cualificaron |
| Ahorro en area enrutada en ALU Amber A23 (reconstruccion clasica) | 11,07 % frente a ABC por defecto |
| Ahorro en area enrutada en shifter de procesador (politica INT8 y clasica) | 70,35 % frente a mapeo por defecto, con el mismo circuito en ambas |

## Requisitos de hardware

- El repositorio ocupa 3,4 GB, aunque no se indica el formato exacto de los pesos ni la memoria necesaria para cada cuantización.
- Con 1 000 millones de parámetros totales y ~1,3 millones activos por decisión, la inferencia en el camino de decisión es ligera; la carga del modelo disperso completo condiciona la memoria.
- La card menciona una versión con optimizador INT8, sin detallar VRAM mínima.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible (no hay datos de VRAM ni de formato de despliegue).
- Opciones de despliegue: la card indica "Install V2 for offline use" y enlaces de ejecución local, pero no especifica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trace-RTL-1B (V3) | 1 000 525 006 totales; 1 309 006 activos | no disponible | Generacion y optimizacion de RTL combinacional | MIT | Pesos en Hugging Face, experimental |
| Decodificador compacto de Trace-RTL (referencia interna) | no disponible | no disponible | Optimizacion de RTL | no disponible | Documentado en la card; gano al disperso en media (1,097 % frente a 0,8115 %) |
| Adaptacion de rango 12 sobre TinyLlama 1,1B | ~1,1B base | no disponible | Adaptacion RTL (backbone preentrenado) | no disponible | Rindio por debajo del decodificador compacto segun la card |
| Politica analitica / clasica de la misma suite | no aplica | no disponible | Construccion de redes de control | no disponible | Referencia en los experimentos de la card |

No se dispone de información sobre modelos de código abierto comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que no se ha establecido una ventaja en CPUs no vistas ni se ha completado un preentrenamiento denso de 1B.
- Solo cubre RTL combinacional; no se documentan capacidades secuenciales ni de generación de texto general.
- En la comparación repetida con OpenROAD, el modelo compacto superó en media al disperso; las ganancias estrictas del disperso se dieron en 3 de 40 diseños.
- En una optimización sobre un bloque SCR1, el optimizador aprendido venció a la construcción voraz antes del enrutado y perdió después.
- En los experimentos de lógica de control, la mejor finalización analítica siguió ganando en el panel completo de desarrollo.
- En un ejemplo aritmético, permutar las asignaciones de expertos mantuvo el mismo resultado, por lo que el ahorro no puede atribuirse a especialización de expertos.
- Las métricas de validación son objetivos de supervisión locales y no miden ahorro en RTL real no visto.
- En 1 210 estados, toda continuación más barata observada empezaba conservando ambos operandos y añadiendo un cable vivo, un sesgo del decodificador contrafactual.
- No hay datos sobre sesgos, alucinación, idiomas soportados ni longitud de contexto; cualquier uso en producción debe aplicar verificación de equivalencia e implementación antes de aceptar reescrituras.
- Licencia MIT: permite uso comercial, pero sin garantía y con las advertencias de experimentalidad del propio proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/nazeeh111/Trace-RTL-1B
- Pesos V3: https://huggingface.co/nazeeh111/Trace-RTL-1B/tree/main/studies/liveness/results/v3
- Model card extendida: MODEL.md (referenciada en la model card, sin URL directa en la información disponible)
- Ejecutar V3 localmente: studies/liveness/README.md#try-it
- Reentrenar la continuación: studies/liveness/README.md#reproduce-the-continuation
- Experimento de procesador: studies/holdout/PROTOCOL.md
- Muestra de procesadores: studies/holdout/subjects.json
- Métodos congelados: studies/holdout/frozen.json
- Optimizador local: studies/holdout/dispatch.py
- Paper: paper/ordered.pdf
- LaTeX: paper/ordered.tex
- Ejemplo ejecutable de dos ediciones: studies/weave/example_pair.py
- Resultados SCR1: studies/microcode/results/scr1
- Estudio de ALU y registros emparejados: studies/latent/README.md y studies/latent/results/layout
- Trace-RTL-1B V2: studies/expert/SPARSE2.md
- V1 original: forge/SPARSE.md
- Decodificador contrafactual: studies/continuation/README.md
- Registro de ramas: studies/continuation/results/branches.json.gz
- Estudio de procesador independiente: studies/independent/PROTOCOL.md
- Experimentos de control: studies/steering/CONSTRUCTION.md
- Operaciones de palabra y expertos: studies/expert/results/word_ops
- Comparación RTL-OPT: studies/PUBLIC.md#repeated-openroad-measurements
- Escritor compacto en profundidad: studies/expert/DEPTH.md
- Pesos y trazas de cofactor: studies/expert/results/cofactor
- Pruebas de retroalimentación con tres semillas: studies/expert/FEEDBACK.md
- Construcción de red de control: studies/steering/README.md
- Experimento de trayectoria: studies/steering/results/paired.json
