# Carbon787/coilstellaration-flow-lm-retry-3

## Resumen

Coilstellaration-flow-lm-retry-3 es un modelo especializado en el diseno de bobinas magneticas para reactores de fusion de tipo stellarator. Lo desarrolla el usuario Carbon787 y se publica bajo licencia MIT. No es un modelo de lenguaje general: es un generador de propuestas geometricas que combina un flujo condicional (conditional flow matching) entrenado desde cero con un bucle de resolución Levenberg-Marquardt (LM) y un comprobador fisico de frontera, todo empaquetado como un grafo ONNX de forma fija.

El modelo recibe una frontera de plasma simetrica con tres periodos de campo y devuelve cinco bobinas base expresadas como coeficientes de Fourier cartesianos en los modos -6 a +6, junto con cinco corrientes relativas. El flujo condicional propone geometrias iniciales y el bucle LM las refina; tras cada refinamiento, una comprobacion densa mide holgura bobina-bobina, holgura bobina-plasma, curvatura maxima y error de campo normal. Si el peor ratio normalizado supera 1,00, se lanza un nuevo arranque, hasta un maximo de cuatro.

La relevancia es acotada pero concreta: se trata de un artefacto de investigacion para el benchmark CoilStellaration, orientado a la comunidad de optimizacion de geometrias de fusion. El flujo tiene 3.915.494 parametros, se entreno desde cero sobre 41.719 ejemplos y se selecciono el checkpoint EMA en el paso 9.000. Su interes esta en la integracion de propuestas generativas con verificacion fisica determinista dentro de un unico grafo exportable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo condicional (conditional flow matching) con bucle Levenberg-Marquardt y comprobador fisico, exportado como grafo ONNX de forma fija |
| Parametros totales | 3.915.494 (solo el flujo condicional) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de frontera de plasma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Dimension de entrada | Frontera de plasma simetrica de 3 periodos de campo |
| Dimension de salida | 5 bobinas base en coeficientes de Fourier (modos -6 a +6) y 5 corrientes relativas |
| Arranques maximos | 4 (16 pasos Euler por arranque) |
| Iteraciones LM | 241 en el primer solve, 181 en cada reintento |
| Semilla del generador | NumPy PCG64 con semilla 61704 |
| Modelo base | a-hernandez/coilstellaration-net-lm |
| Dataset | proxima-fusion/coilstellaration |

## Arquitectura y entrenamiento

El componente aprendido es un flujo condicional de 3.915.494 parametros entrenado desde cero sobre 41.719 ejemplos del dataset CoilStellaration. La validacion se hizo sobre 2.229 ejemplos del lado de entrenamiento y selecciono el checkpoint EMA en el paso 9.000. El modelo no genera texto ni tokens: transforma una frontera de plasma en propuestas de bobinas mediante integracion de un flujo condicional con 16 pasos Euler por arranque.

Sobre esa base generativa se monta un pipeline determinista. Cada arranque parte de un sorteo gaussiano de 230 dimensiones tomado de un flujo PCG64 con semilla 61704; los dos primeros arranques son identicos a la entrada de un solo reintento ya congelada, y cada arranque adicional consume el siguiente sorteo del mismo flujo. Tras cada arranque se ejecuta un solve LM (241 iteraciones la primera vez, 181 en los reintentos) y una comprobacion densa de holgura bobina-bobina, holgura bobina-plasma, curvatura maxima y error de campo normal. Si el mejor punto final supera un ratio normalizado de 1,00, se lanza otro arranque; se conserva el de menor peor ratio y, en empate, el mas temprano. Los bucles LM y el comprobador fisico se adaptan del modelo MIT coilstellaration-net-lm de a-hernandez, sustituyendo el inicializador neuronal y el reinicio circular originales por propuestas de flujo condicional.

## Capacidades

- Generacion de cinco bobinas base para una frontera de plasma simetrica de tres periodos de campo.
- Salida de coeficientes de Fourier cartesianos en los modos -6 a +6 y de cinco corrientes relativas.
- Refinamiento iterativo mediante Levenberg-Marquardt con presupuesto de iteraciones fijo.
- Verificacion fisica interna: holgura bobina-bobina, holgura bobina-plasma, curvatura maxima y error de campo normal.
- Reintento adaptativo hasta cuatro arranques cuando el peor ratio normalizado supera 1,00.
- Ejecucion como grafo ONNX de forma fija, apto para despliegue determinista.
- No soporta tool calling, agentes, razonamiento multi-turno ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Generacion de geometrias iniciales para optimizacion de stellarators: el modelo produce cinco bobinas base en una sola pasada, que sirven como punto de partida para solvers de optimizacion magnetica de mayor coste.
- Evaluacion comparativa en el benchmark CoilStellaration: al ser una variante congelada con presupuesto de reintentos fijo, permite medir de forma reproducible el efecto de aumentar el numero de arranques.
- Prototipado rapido de configuraciones de bobinas: la salida en coeficientes de Fourier se puede cargar directamente en herramientas de analisis de campo para explorar variantes sin resolver el problema desde cero.
- Investigacion en flujos condicionales aplicados a fisica: el modelo sirve como caso de estudio de integracion de un generador generativo con un verificador fisico determinista en un unico grafo.
- Despliegue en pipelines ONNX: al ser un grafo de forma fija, se puede integrar en entornos de inferencia ONNX Runtime sin dependencias de frameworks de deep learning pesados.
- Filtrado previo en busquedas de diseno: el comprobador interno descarta propuestas que no cumplen holguras y curvatura, reduciendo el numero de candidatos que llegan a un solver externo como DESC.
- Reproduccion de experimentos: la semilla fija del generador y los presupuestos de iteraciones documentados permiten reproducir exactamente las salidas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Casos de validacion (48 fronteras del lado de entrenamiento) | 3 necesitaron el primer reintento; ninguno necesito arranques adicionales |
| Coincidencia con los coilsets de un solo reintento | 48/48 exactos |
| Puntuacion independiente con DESC | 48/48 aprobados estrictos, puntuacion media 1.000 |
| Evaluacion oficial del benchmark | pendiente; cada variante congelada se evalua por separado |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 3.915.494 parametros en el flujo condicional, el modelo es muy pequeno; el coste dominante es el bucle LM y la comprobacion densa, no el peso del flujo.
- GPU recomendadas: no disponible. Cualquier GPU capaz de ejecutar ONNX Runtime sirve; no se documentan requisitos especificos.
- Ajuste en GPU de consumo: previsiblemente si, dado el tamano del flujo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del coste del solve LM y de las comprobaciones fisicas, no documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Reintentos | Licencia | Formato |
|---|---|---|---|---|---|
| Carbon787/coilstellaration-flow-lm-retry-3 | 3.915.494 (flujo) | Flujo condicional + LM + verificador | Hasta 4 arranques | MIT | ONNX |
| Carbon787/coilstellaration-flow-lm-two-start | no disponible | Flujo condicional + LM (variante de dos arranques) | 2 arranques | MIT | ONNX |
| a-hernandez/coilstellaration-net-lm | no disponible | Inicializador neuronal + reinicio circular + LM | no disponible | MIT | no disponible |

La comparativa se limita a las variantes del mismo linaje, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo genera bobinas para fronteras de plasma simetricas de tres periodos de campo; no es reutilizable fuera de ese contexto.
- Entrenamiento y seleccion realizados exclusivamente con datos del lado de entrenamiento; el rendimiento en fronteras fuera de distribucion no esta caracterizado.
- La validacion con DESC se hizo sobre 48 fronteras del lado de entrenamiento, no sobre el conjunto oficial de evaluacion.
- El umbral de reintento (ratio normalizado 1,00) se selecciono previamente sobre 48 fronteras del lado de entrenamiento, lo que puede introducir sobreajuste al umbral.
- Los presupuestos de reintento se fijaron antes de la evaluacion oficial de las variantes, lo que limita el ajuste posterior.
- El modelo depende de un generador pseudoaleatorio con semilla fija; la variabilidad entre ejecuciones es nula por diseno, lo que reduce la diversidad de propuestas.
- No hay informacion sobre sesgos, alucinacion en sentido linguistico ni restricciones de idioma, ya que no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificacion con atribucion; el modelo base a-hernandez/coilstellaration-net-lm tambien es MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-flow-lm-retry-3
- Variante de un solo reintento: https://huggingface.co/Carbon787/coilstellaration-flow-lm-two-start/tree/4208089699d46ef501aab244f618b810e4fd5c53
- Modelo base (coilstellaration-net-lm): https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
