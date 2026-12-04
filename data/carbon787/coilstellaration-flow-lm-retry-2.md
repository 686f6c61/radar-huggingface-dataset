# Carbon787/coilstellaration-flow-lm-retry-2

## Resumen

Carbon787/coilstellaration-flow-lm-retry-2 es un modelo especializado en el diseno de bobinas magneticas (coils) para reactores de fusion de tipo stellarator. No es un modelo de lenguaje general: es un generador condicionado de propuestas de bobinas que combina un flujo condicional (conditional flow matching) de 3.915.494 parametros con un bucle de resolucion Levenberg-Marquardt (LM) y un comprobador fisico de viabilidad. Dado un contorno de plasma simetrico con tres periodos de campo, produce cinco bobinas base expresadas como coeficientes de Fourier cartesianos en modos -6 a +6 y cinco corrientes relativas.

El modelo lo desarrolla el usuario Carbon787 y se distribuye como grafo ONNX de forma fija bajo licencia MIT. Su interes actual reside en que automatiza una parte critica del diseno de stellarators (la obtencion de geometrias de bobina que satisfagan restricciones fisicas de holgura, curvatura y error de campo normal) mediante un pipeline hibrido de generacion neuronal mas optimizacion numerica, con hasta tres intentos de arranque.

La arquitectura no es un transformer de lenguaje pese a la etiqueta "lm" del modelo base: el componente aprendido es un flujo condicional de ~3,9 M de parametros, y el "LM" del nombre se refiere a Levenberg-Marquardt, no a un language model. El contexto, los idiomas y los parametros activos no aplican en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo condicional (conditional flow matching) con bucle Levenberg-Marquardt y comprobador fisico; exportado como grafo ONNX de forma fija |
| Parametros totales | 3.915.494 (componente de flujo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: contorno de plasma y requisitos; no hay contexto textual) |
| Tipos de cuantizacion | no disponible (pesos exportados como ONNX) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Modelo base | a-hernandez/coilstellaration-net-lm (MIT) |
| Dataset de entrenamiento | proxima-fusion/coilstellaration |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El nucleo aprendido es un flujo condicional de 3.915.494 parametros entrenado desde cero sobre 41.719 ejemplos de entrenamiento. La validacion sobre 2.229 ejemplos del lado de entrenamiento selecciono el checkpoint EMA en el paso 9.000. El flujo propone coeficientes de Fourier de las bobinas; despues, un solucionador Levenberg-Marquardt ajusta la geometria y un comprobador fisico denso evalua holgura bobina-bobina, holgura bobina-plasma, curvatura maxima y error de campo normal usando unicamente el contorno y los requisitos aportados.

El grafo admite hasta tres arranques. Cada arranque usa 16 pasos de Euler del mismo flujo condicional. La primera resolucion LM permite 241 iteraciones y cada reintento permite 181. Tras cada resolucion, el comprobador calcula una relacion normalizada de peor caso; si el mejor punto final supera 1.00 se lanza una nueva resolucion. El modelo conserva el menor ratio de peor caso y, en caso de empate, favorece el punto final mas temprano. Los dos primeros arranques son identicos a la entrada de un solo reintento congelada; cada arranque adicional toma el siguiente sorteo gaussiano de 230 dimensiones del mismo flujo PCG64 de NumPy con semilla 61704, y el flujo adicional solo se ejecuta cuando fallan los dos arranques previos. El umbral de reintento se selecciono previamente sobre 48 contornos distintos del lado de entrenamiento.

## Capacidades

- Generacion de cinco bobinas base para un contorno de plasma simetrico de tres periodos de campo.
- Salida de coeficientes de Fourier cartesianos en modos -6 a +6 y cinco corrientes relativas.
- Resolucion numerica Levenberg-Marquardt con presupuestos de iteraciones definidos (241 en el primer intento, 181 en reintentos).
- Verificacion fisica integrada: holgura bobina-bobina, holgura bobina-plasma, curvatura maxima y error de campo normal.
- Reintento condicionado por umbral (hasta tres arranques) con seleccion del mejor endpoint por ratio normalizado de peor caso.
- Determinismo mediante flujo PCG64 con semilla fija (61704).
- No soporta tool calling, agentes, razonamiento multi-paso textual, vision ni audio.

## Casos de uso

- Exploracion de diseno de stellarators: dado un contorno de plasma candidato, generar rapidamente un conjunto de cinco bobinas base que sirva como punto de partida para optimizacion posterior, gracias a la combinacion de flujo condicional y resolucion LM.
- Filtrado automatico de contornos: ejecutar el modelo sobre lotes de contornos y descartar los que no alcanzan el umbral de viabilidad fisica, usando el ratio normalizado de peor caso como criterio de admision.
- Generacion de inicializaciones para codigos de optimizacion de mayor fidelidad: las bobinas propuestas pueden alimentar herramientas como DESC u otros solucionadores de equilibrio, reduciendo el coste de arranque en frio.
- Validacion de requisitos de ingenieria: el comprobador interno evalua holguras y curvatura, lo que permite prefiltrar geometrias fisicamente inviables antes de simulaciones caras.
- Investigacion en metodos generativos para fisica de plasmas: el modelo sirve como referencia reproducible (semilla fija, ONNX) para comparar flujos condicionales frente a inicializadores neuronales clasicos.
- Despliegue en pipelines ONNX de bajo coste: al ser un grafo de forma fija de ~3,9 M de parametros, puede integrarse en entornos de inferencia ligeros sin infraestructura de GPU de gran escala.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Contornos de validacion (48 del lado de entrenamiento) | 48/48 coinciden exactamente con los conjuntos de bobinas de un solo reintento |
| Casos que requirieron el primer reintento | 3 de 48 |
| Casos que requirieron arranques adicionales | 0 de 48 |
| Puntuacion DESC independiente | 48/48 aprobaciones estrictas, puntuacion media 1.000 |

No se han publicado en la informacion disponible resultados de benchmarks oficiales comparativos (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con ~3,9 M de parametros el componente de flujo es muy pequeno, pero el coste dominante es el bucle LM y el comprobador fisico, no los pesos.
- GPU recomendadas: no disponible; por tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia poder alojar los pesos, aunque el tiempo de ejecucion dependera del numero de iteraciones LM.
- Cabida en GPU consumer: probable por tamano de pesos; no confirmado en la informacion.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| coilstellaration-flow-lm-retry-2 (este) | 3.915.494 (flujo) | Flujo condicional + LM, hasta 3 arranques | MIT | ONNX en Hugging Face |
| Carbon787/coilstellaration-flow-lm-two-start | no disponible | Flujo condicional + LM, un reintento | MIT (segun referencia) | Hugging Face |
| a-hernandez/coilstellaration-net-lm | no disponible | Inicializador neuronal + reinicio circular + LM | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes mas alla de la equivalencia declarada con la entrada de un solo reintento sobre los 48 contornos de validacion.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo aplica a contornos de plasma simetricos de tres periodos de campo; no es un modelo de proposito general.
- La validacion se realizo sobre datos del lado de entrenamiento (48 contornos), no sobre un conjunto de test independiente; el rendimiento en produccion puede diferir.
- El umbral de reintento se selecciono sobre datos de entrenamiento, lo que introduce riesgo de sobreajuste en la calibracion.
- Dependencia de un comprobador fisico y de un solucionador LM concretos; cambios en estos componentes alteran el comportamiento.
- No hay informacion sobre sesgos, alucinacion en sentido linguistico ni cobertura multilingue, ya que no es un modelo de lenguaje.
- Restricciones de licencia: MIT permite uso comercial, pero se debe conservar la atribucion a a-hernandez/coilstellaration-net-lm y a los autores de CoilStellaration (dataset y software de puntuacion).
- El repositorio figura con 0.0 GB y 0 descargas; conviene verificar la integridad de los artefactos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-flow-lm-retry-2
- Entrada de un solo reintento: https://huggingface.co/Carbon787/coilstellaration-flow-lm-two-start/tree/4208089699d46ef501aab244f618b810e4fd5c53
- Modelo base: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
