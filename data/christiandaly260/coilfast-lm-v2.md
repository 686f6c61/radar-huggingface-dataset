# christiandaly260/coilfast-lm-v2

## Resumen

coilfast-lm-v2 es un modelo ONNX desarrollado por christiandaly260 para el benchmark CoilStellaration, centrado en el diseno de bobinas de stellarator para reactores de fusion. No es un modelo de lenguaje generativo al uso: se trata de un modelo residual de tipo MLP (ResMLP) que propone un conjunto de bobinas y, dentro del mismo grafo ONNX, aplica hasta 10 pasos de refinamiento Levenberg-Marquardt para ajustar formas y corrientes de las bobinas. El objetivo es resolver la tarea de diseno de bobinas del track `fixed_shape` del benchmark, produciendo disenos que cumplan restricciones geometricas y de campo magnetico.

La arquitectura combina una red ResMLP de anchura 512 y profundidad 4, entrenada sobre objetivos de imitacion refinados y sobre 18.049 fronteras de plasma adicionales del dataset publico ConStellaration, con un bucle de optimizacion numerico embebido en el grafo. La propuesta inicial tarda unos 0,3 ms y el diseno completo unos 115 ms de media en 2 hilos de CPU, lo que lo hace adecuado para entornos sin GPU. La version v2 sustituye a coilfast-lm, con una red de arranque mejor y 10 pasos de refinamiento en lugar de 8.

El modelo es relevante para la comunidad de fusion por su enfoque hibrido entre aprendizaje y optimizacion numerica dentro de un unico artefacto ONNX desplegable, y por sus resultados locales en el benchmark: 75,9% de factibilidad estricta y una puntuacion media S de 0,949 sobre 1.591 disenos de validacion. Su licencia MIT y su reducido tamano (repo de 0,0 GB) facilitan su integracion en pipelines de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP (red residual MLP) con bucle de refinamiento Levenberg-Marquardt embebido en grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La red es un ResMLP de anchura 512 y profundidad 4 que predice los 225 coeficientes de Fourier y las 5 corrientes que definen un conjunto de bobinas. Se entreno sobre objetivos de imitacion refinados y sobre 18.049 fronteras de plasma adicionales del dataset publico ConStellaration, excluyendo toda frontera del split de evaluacion de CoilStellaration y sus casi duplicados. La model card remite a la ficha de coilfast v2 para los detalles de entrenamiento, filtrado y sesgo del filtro de requisitos.

El refinamiento embebido en el grafo aplica hasta 10 pasos de Levenberg-Marquardt sobre las salidas estandarizadas de la red. Cada residuo es una funcion hinge sobre un requisito, con margenes del 10% en ambas distancias, 5% en curvatura y 40% en error de campo. El error de campo se evalua en 16 puntos poloidales sobre media vuelta por 32 puntos toroidales sobre un periodo de campo, con 64 puntos de cuadratura por bobina; las distancias bobina-bobina y la curvatura usan 128 puntos por bobina, y la distancia bobina-plasma 48x48 puntos de superficie por periodo de campo. Los jacobianos estan escritos a mano y el error de campo se linealiza en los 128 peores puntos. Las ecuaciones normales amortiguadas se resuelven por gradiente conjugado, aceptando un paso solo si baja el coste residual completo. El bucle se detiene cuando el diseno supera todas las comprobaciones internas con margenes del 2% en geometria y 10% en error de campo.

## Capacidades

- Propuesta de conjuntos de bobinas para stellarators en el track `fixed_shape` del benchmark CoilStellaration.
- Refinamiento numerico interno de formas y corrientes de bobina mediante hasta 10 pasos de Levenberg-Marquardt.
- Verificacion de requisitos geometricos y de campo magnetico dentro del propio grafo ONNX.
- Parada temprana automatica cuando el diseno cumple todas las comprobaciones internas.
- Inferencia en CPU: unos 0,3 ms para la propuesta inicial y unos 115-116 ms por diseno completo en 2 hilos.
- Ejecucion como artefacto ONNX portable, sin dependencia de frameworks de deep learning en produccion.
- No soporta tool calling, agentes, razonamiento multi-paso generico ni capacidades multilingues, por no ser un modelo de lenguaje.

## Casos de uso

- Generacion rapida de candidatos de bobinas en exploracion de diseno: el modelo produce un coilset refinado en unos 115 ms en CPU, lo que permite barrer cientos de fronteras de plasma en minutos para filtrar candidatos antes de simulaciones de mayor fidelidad.
- Prefiltrado en pipelines de optimizacion de stellarators: al devolver disenos que ya pasan comprobaciones internas con margenes definidos, se puede reducir el numero de casos que llegan a un scorer exacto mas costoso.
- Evaluacion comparativa de metodos de diseno: sirve como linea base reproducible en el track `fixed_shape` de CoilStellaration, con metricas de factibilidad estricta y puntuacion S medibles.
- Despliegue en entornos sin GPU: al ser un unico artefacto ONNX que corre en 2 hilos de CPU, se puede integrar en servidores modestos o en estaciones de trabajo de laboratorio.
- Prototipado de herramientas de diseno asistido: la salida estructurada (225 coeficientes de Fourier y 5 corrientes) se puede postprocesar para visualizacion o para inicializar optimizadores externos.
- Investigacion en hibridos aprendizaje-optimizacion: el modelo ejemplifica la incorporacion de un solver numerico dentro de un grafo ONNX, util como referencia para disenar arquitecturas similares en otros dominios de ingenieria.
- Generacion de datos sinteticos de partida: los disenos propuestos y refinados pueden servir como puntos de arranque para estudios de sensibilidad o para aumentar datasets de entrenamiento de modelos posteriores.

## Benchmarks y rendimiento

Resultados locales del autor sobre 1.591 disenos (246 fronteras de plasma) reservados del split `train`, medidos con su propio checker (no oficiales). El step count y la parada temprana se ajustaron sobre otros 600 disenos reservados.

| Modelo | Factibilidad estricta | S media | Tiempo medio (2 hilos) |
|---|---|---|---|
| coilfast-lm (anterior, 8 pasos) | 71,3% | 0,927 | 115 ms |
| coilfast-lm-v2 (10 pasos) | 75,9% | 0,949 | 116 ms |

Sobre los 146 disenos que no comparten frontera con el conjunto de ajuste y no se usaron para elegir el checkpoint, la factibilidad estricta es del 74,7% (71,9% para coilfast-lm). Por estratos de requisito, aproximadamente 62% son ajustados, 70% medios y 95% holgados. Con mas pasos: 77,3% a 12 pasos (123 ms), 78,4% a 14 (130 ms) y 79,1% a 16 (136 ms). El modelo no ha sido puntuado en el split de evaluacion oficial.

## Requisitos de hardware

- Inferencia en CPU: unos 115-116 ms por diseno en 2 hilos, segun el autor.
- VRAM estimada: no aplica; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en cualquier equipo consumer: el repo ocupa 0,0 GB y el modelo es un ResMLP de anchura 512 y profundidad 4.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 8-9 disenos por segundo en 2 hilos de CPU, segun el tiempo medio declarado.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de refinamiento | Factibilidad estricta (local) | S media | Licencia | Formato |
|---|---|---|---|---|---|---|
| coilfast-lm-v2 | ResMLP + LM en grafo | 10 | 75,9% | 0,949 | MIT | ONNX |
| coilfast-lm | ResMLP + LM en grafo | 8 | 71,3% | 0,927 | MIT | ONNX |
| coilfast v2 (red base) | ResMLP | no aplica (solo propuesta) | no disponible | no disponible | MIT | no disponible |

No se dispone de informacion sobre otras alternativas publicas comparables en el track `fixed_shape` de CoilStellaration.

## Limitaciones y advertencias

- En los disenos de comprobacion reservados, el 38% de los fallos del modelo (144 de 383) pasan la comprobacion interna del grafo pero fallan la comprobacion exacta; el 85% de esos fallos se deben al error de campo, porque la rejilla de 16x32 cae entre picos.
- Los resultados presentados son locales y no oficiales; el modelo no ha sido puntuado en el split de evaluacion.
- Solo soporta el track `fixed_shape`; no cubre otros tracks del benchmark.
- El autor declara que se consultaron puntuaciones de evaluacion durante el desarrollo temprano de la red y que se conocian resultados publicos de entradas anteriores y de otros participantes; un experimento previo de refinamiento solo de corrientes se puntuo una vez en evaluacion, y una comprobacion de consistencia ONNX frente a JAX uso las entradas de 200 filas de evaluacion sin calcular puntuaciones.
- La rejilla de error de campo es una aproximacion; rejillas mas finas se probaron y se descartaron por lentitud.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues ni de vision.
- No se documentan sesgos de datos mas alla del sesgo del filtro de requisitos mencionado en la ficha de coilfast v2.
- La licencia MIT permite uso comercial, pero la idoneidad fisica de los disenos generados debe validarse con simulaciones de mayor fidelidad antes de cualquier aplicacion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christiandaly260/coilfast-lm-v2
- Version anterior: https://huggingface.co/christiandaly260/coilfast-lm
- Benchmark CoilStellaration: https://github.com/proximafusion/coilstellaration
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset ConStellaration: https://huggingface.co/datasets/proxima-fusion/constellaration
