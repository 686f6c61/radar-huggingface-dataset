# jrubiosainz/microduck-tug-cup5-g20p2-6cdfb90d

## Resumen

Microduck-tug-cup5-g20p2-6cdfb90d es una política de control para robótica simulada, publicada por el usuario jrubiosainz en Hugging Face como entrada para la competición Microduck Arena Tug of War. No es un modelo de lenguaje: es una política neuronal exportada a ONNX (1.045.628 bytes) que controla un agente en un entorno de simulación de tiro de cuerda, evaluada con el evaluador oficial de la arena. Su relevancia es acotada pero concreta: demuestra una metodología de sustitución de red de respaldo (fallback) preservando el comportamiento bit a bit en las semillas de evaluación públicas.

La construcción es un injerto (merge) sobre la política CY09 (tug-cup4-c3r09-e59d79fc, nunca publicada), a la que se le reemplaza la red de respaldo por g20p2: la red de suraj-phanindra/microduck-tug-hc10-aifund modificada con once términos de ruido gaussiano relativo sembrado, procedentes de una búsqueda con estrategia evolutiva. El grafo, la desviación típica del normalizador y todas las tablas de consulta se conservan de CY09, de modo que en las cinco semillas públicas el agente reproduce exactamente las trayectorias y puntuaciones de CY09; g20p2 solo actúa cuando ninguna fila de tabla coincide.

El resultado declarado es una puntuación de 168,9796233177185 (representación hexadecimal 0x1.51f5913000000p+7) con cinco victorias de pozo (pit_won), replicada bit a bit en dos ejecuciones independientes con el runner-5 x86 oficial. La ficha describe una política de simulación sin licencia declarada, sin idiomas y sin datos de benchmarks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para robótica simulada, exportada como grafo ONNX (topología concreta no disponible; el grafo se hereda de CY09) |
| Parametros totales | no disponible (pesos de la red de respaldo g20p2 derivados de microduck-tug-hc10-aifund; recuento no publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones del entorno de simulación) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (política de control, no procesa lenguaje natural) |
| Licencia | no disponible; el autor declara explícitamente que no se afirma ninguna licencia global ("No blanket licence is asserted") y que los modelos upstream no declaran licencia en Hugging Face |
| Formato de pesos | ONNX (política de 1.045.628 bytes, SHA-256 6cdfb90d344d22ae299b85ac8bf9b0e2ba5f4ee999d23cb1e21c611d699dbad4) |

## Arquitectura y entrenamiento

La política combina dos capas de decisión. La primera es un conjunto de tablas de consulta heredadas de CY09 que resuelven la mayoría de estados del entorno; la segunda es una red neuronal de respaldo que solo se invoca cuando ninguna fila de tabla coincide con la observación actual. La red de respaldo g20p2 es la de suraj-phanindra/microduck-tug-hc10-aifund (a su vez un finetune de SSH111111/microduck-tug-p10) con once términos de ruido gaussiano relativo sembrado aplicados sobre pesos y sesgos: el primero es el hijo sembrado H-020-53 (sigma 0,02 en cada peso y sesgo, y 0,02 de desviación típica del normalizador sobre la media de entrada, semilla 11629738896694812701); los otros diez son pasos de una búsqueda con estrategia evolutiva propia (carril f6b). El ruido acumulado supone entre un 9,9 % y un 12,0 % de RMS por tensor.

La selección de g20p2 se hizo mediante enfrentamientos directos contra tug-hc10-aifund y entradas públicas fijadas de Tug. El grafo, la desviación típica del normalizador y todas las tablas de consulta son los de CY09, lo que garantiza que en las cinco semillas públicas el agente siga las trayectorias de CY09 y puntúe exactamente igual; la red solo interviene en estados no cubiertos por tabla. La receta, las comprobaciones de trasplante y las pruebas x86 están documentadas en G20P2-lineage.json y NOTICE. No se documentan datos de entrenamiento supervisado, número de tokens ni fases de RLHF/DPO, por no tratarse de un modelo de lenguaje.

## Capacidades

- Control de agente en el entorno de simulación Microduck Arena Tug of War (tira de cuerda), con política ONNX ejecutable en el runner-5 x86 oficial.
- Reproducción determinista bit a bit de las trayectorias de CY09 en las cinco semillas públicas de evaluación.
- Decisión por tabla de consulta con red de respaldo para estados no vistos.
- Generalización limitada a estados fuera de tabla mediante la red g20p2, ajustada por búsqueda evolutiva.
- Evaluación con el evaluador oficial de la arena, con puntuaciones registradas por semilla.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modos de razonamiento extendido: es una política de control, no un modelo generativo.

## Casos de uso

- Evaluación reproducible en competición: la política puede ejecutarse con el runner-5 x86 oficial y el evaluador de la arena para verificar la puntuación declarada (168,9796233177185) y las cinco victorias de pozo, gracias a la reproducibilidad bit a bit documentada.
- Investigación en estrategias evolutivas: sirve como caso de estudio de búsqueda evolutiva aplicada a redes de respaldo en políticas de control, con receta y linaje documentados en G20P2-lineage.json.
- Estudio de injerto de redes (network transplant): el parcheo de una red de respaldo conservando grafo y tablas permite analizar cómo aislar el efecto de una red concreta sobre el comportamiento global.
- Verificación de integridad de artefactos: el SHA-256 de la política y los recibos de replay (x86-replay-receipt.json) permiten auditar que el binario evaluado es exactamente el publicado.
- Docencia en sistemas de decisión híbridos tabla-red: ilustra el patrón de tabla de consulta con fallback neuronal y sus garantías de equivalencia en estados cubiertos.
- Replicación de resultados de competición: las cinco puntuaciones por semilla publicadas permiten contrastar implementaciones del evaluador o del runner entre plataformas.

## Benchmarks y rendimiento

Resultados declarados por el autor con el evaluador oficial (runner-5 x86, dos procesos independientes, idénticos bit a bit):

| Semilla | Esta entrada | tug-cup4-dy09-fd78fe25 (tabla pública) | GinDuck Tug Norris (tabla pública) |
|---|---|---|---|
| 1 | 169,04528737068176 | 169,04528737068176 | 169,04293298721313 |
| 2 | 169,0845549106598 | 169,0845549106598 | 169,0845549106598 |
| 3 | 168,75625848770142 | 168,75625848770142 | 168,7562346458435 |
| 4 | 169,4619357585907 | 169,4619357585907 | 169,4589078426361 |
| 5 | 168,55008006095886 | 168,55008006095886 | 168,54861974716187 |

Puntuación agregada declarada: 168,9796233177185 (0x1.51f5913000000p+7), con cinco pit_won. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible, por no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es una política ONNX de 1.045.628 bytes, por lo que la huella de memoria es mínima y no se publican requisitos específicos.
- GPU recomendadas: no disponible; la evaluación oficial se realizó con el runner-5 x86, sin que se documente uso de GPU.
- Cabe en cualquier GPU de consumo y presumiblemente en CPU; no se detalla compatibilidad con modelos concretos.
- Opciones de despliegue: runner-5 x86 oficial de Microduck Arena con el evaluador de la competición; el formato ONNX permite en principio otros runtimes ONNX, aunque no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación agregada declarada | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-tug-cup5-g20p2-6cdfb90d (esta entrada) | Política ONNX con tabla + red de respaldo | 168,9796233177185 | no disponible (sin licencia global) | Pública en Hugging Face; 0 descargas, 0 likes |
| jrubiosainz/microduck-tug-cup4-dy09-fd78fe25 | Política Tug (tabla pública) | Mismas cinco puntuaciones por semilla que esta entrada | no disponible | Pública |
| GinDuck/microduck-tug-norris-p10c | Política Tug (upstream de la cadena) | Ligeramente inferior por semilla (p. ej. 169,04293298721313 en semilla 1) | no disponible | Pública |
| suraj-phanindra/microduck-tug-hc10-aifund | Red de respaldo upstream | no disponible | no disponible | Pública |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no hay evidencia de validez en hardware físico.
- Sin licencia: el autor no afirma ninguna licencia global y los modelos upstream (SSH111111/microduck-tug-p10 y suraj-phanindra/microduck-tug-hc10-aifund) tampoco declaran licencia en Hugging Face, lo que impide un uso comercial con garantías jurídicas.
- Riesgo de sobreajuste a las semillas públicas: el diseño garantiza reproducir CY09 bit a bit en las cinco semillas de la tabla; el rendimiento fuera de ellas depende de la red g20p2, evaluada solo mediante enfrentamientos directos y búsqueda evolutiva.
- Trazabilidad compleja: la cadena de dependencias incluye múltiples entradas y ficheros heredados (CY09-*, TN1-*, H9-*, P10G-*, S4-*, N3G53-*, G003-table-patch.json), lo que dificulta la auditoría independiente.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta; no hay validación externa publicada.
- Sin datos de sesgo, alucinación o cobertura idiomática aplicables: no es un modelo de lenguaje, por lo que esas categorías no son pertinentes; las limitaciones relevantes son de generalización en el entorno de simulación y de licencia.
- Fecha de creación registrada en 2026-12-04, posterior a la fecha habitual de consulta; conviene verificar la vigencia del artefacto antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-6cdfb90d
- Red de respaldo upstream: https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund
- Upstream de la cadena: https://huggingface.co/SSH111111/microduck-tug-p10
- Copia pública de la misma red: https://huggingface.co/rumezhak/microduck-tug-cup4-hc10-copy
- Ficheros de linaje y avisos citados en la model card: G20P2-lineage.json, NOTICE, x86-replay-receipt.json (incluidos en el repositorio del modelo)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
