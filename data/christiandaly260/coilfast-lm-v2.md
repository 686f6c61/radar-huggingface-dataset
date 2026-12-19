# christiandaly260/coilfast-lm-v2

## Resumen

coilfast-lm v2 es un modelo ONNX desarrollado por el usuario christiandaly260 para el benchmark CoilStellaration, orientado al diseno de bobinas de stellarators en el ambito de la fusion nuclear. No es un modelo de lenguaje en sentido estricto, pese a su nombre: es una red neuronal residual (ResMLP) que propone un conjunto de bobinas y, dentro del mismo grafo computacional, aplica hasta 10 pasos de Levenberg-Marquardt para refinar la geometria y las corrientes hasta cumplir las restricciones fisicas del diseno.

El modelo aborda un problema de optimizacion inversa en fisica de plasmas: encontrar configuraciones de bobinas que satisfagan simultaneamente restricciones de distancia bobina-bobina, distancia bobina-plasma, curvatura y error de campo magnetico. Su relevancia radica en la velocidad: propone una solucion en unos 0,3 ms y completa la refinacion en aproximadamente 115 ms de media usando 2 hilos de CPU, lo que permite evaluar miles de disenos en tiempos muy reducidos frente a optimizadores clasicos.

La arquitectura es un ResMLP de anchura 512 y profundidad 4, entrenado con objetivos de imitacion refinados y 18.049 fronteras de plasma adicionales del dataset publico ConStellaration. El modelo se distribuye en formato ONNX bajo licencia MIT y solo soporta la pista `fixed_shape` del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP (red residual multicapa) de anchura 512 y profundidad 4, con bucle de refinamiento Levenberg-Marquardt de hasta 10 pasos integrado en el grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de optimizacion geometrica, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo combina dos componentes en un unico grafo ONNX. Primero, una red ResMLP de anchura 512 y profundidad 4 que propone un conjunto de bobinas representado por 225 coeficientes de Fourier y 5 corrientes, en aproximadamente 0,3 ms. Segundo, un bucle de refinamiento Levenberg-Marquardt de hasta 10 iteraciones que ajusta esas variables dentro del mismo grafo: cada residuo es un hinge sobre uno de los requisitos del benchmark, con margenes del 10% en ambas distancias, 5% en curvatura y 40% en error de campo. El error de campo se evalua con 16 puntos poloidales sobre media vuelta por 32 puntos toroidales sobre un periodo de campo, con 64 puntos de cuadratura por bobina; las distancias bobina-bobina y la curvatura usan 128 puntos por bobina, y la distancia bobina-plasma usa 48 x 48 puntos de superficie por periodo de campo.

Los jacobianos estan escritos a mano y el error de campo se linealiza en los 128 puntos peores. Las ecuaciones normales amortiguadas se resuelven por gradiente conjugado y cada paso se acepta solo si el coste residual completo disminuye. El bucle termina anticipadamente cuando el diseno supera todas las comprobaciones internas con margenes del 2% en geometria y 10% en error de campo. El entrenamiento de la red se realizo sobre objetivos de imitacion refinados y 18.049 fronteras de plasma adicionales del dataset publico ConStellaration, excluyendo toda frontera del split de evaluacion de CoilStellaration y sus casi-duplicados.

## Capacidades

- Propuesta rapida de conjuntos de bobinas para stellarators: genera 225 coeficientes de Fourier y 5 corrientes en unos 0,3 ms.
- Refinamiento iterativo integrado en el grafo ONNX mediante hasta 10 pasos de Levenberg-Marquardt con parada temprana.
- Cumplimiento de restricciones fisicas del benchmark CoilStellaration: distancia bobina-bobina, distancia bobina-plasma, curvatura y error de campo magnetico.
- Evaluacion interna de factibilidad estricta con margenes configurables (2% en geometria, 10% en error de campo).
- Ejecucion en CPU: aproximadamente 115 ms por diseno con 2 hilos.
- Soporte exclusivo de la pista `fixed_shape` del benchmark.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Exploracion masiva de disenos de bobinas: el modelo permite evaluar miles de configuraciones por hora en CPU, lo que facilita filtrar rapidamente candidatos antes de aplicar optimizadores costosos o simulaciones de elementos finitos.
- Generacion de semillas para optimizadores clasicos: la propuesta de la red (0,3 ms) sirve como punto de partida para optimizadores globales o locales mas lentos, reduciendo el numero de iteraciones necesarias para converger.
- Integracion en pipelines de diseno de stellarators: al distribuirse como ONNX, puede incrustarse en flujos de trabajo en Python, C++ o entornos de inferencia sin dependencias de frameworks de aprendizaje profundo.
- Evaluacion rapida de fronteras de plasma: dado un contorno de plasma, el modelo devuelve un conjunto de bobinas factible o casi factible en decenas de milisegundos, util para estudios parametricos de sensibilidad.
- Filtrado previo en busquedas de arquitectura de bobinas: con una tasa de factibilidad estricta del 74,7% en disenos no vistos, sirve como primera etapa de un embudo de seleccion antes de verificaciones exactas.
- Prototipado en entornos con recursos limitados: su ejecucion en 2 hilos de CPU y su formato ONNX lo hacen adecuado para estaciones de trabajo sin GPU dedicada.
- Benchmarking reproducible: al estar integrado en el ecosistema CoilStellaration, permite comparar metodos de optimizacion de bobinas bajo una metrica comun.

## Benchmarks y rendimiento

Los resultados siguientes son puntuaciones locales calculadas con el verificador del autor, que coincidio con el scorer oficial en todas las comprobaciones de una muestra de 72 casos. No son cifras oficiales. Se evaluaron sobre 1.591 disenos (246 fronteras de plasma) reservados del split `train`.

| Modelo | Factibilidad estricta | S medio | Tiempo medio (2 hilos) |
|---|---|---|---|
| coilfast-lm (anterior, 8 pasos) | 71,3% | 0,927 | 115 ms |
| coilfast-lm v2 (10 pasos) | 75,9% | 0,949 | 116 ms |

En los 146 disenos que no comparten frontera con el conjunto de ajuste y no se usaron para elegir el checkpoint de la red, la factibilidad estricta es del 74,7% (71,9% para coilfast-lm). Estratificado por terciles del requisito, las tasas son aproximadamente 62% en el estrato estricto, 70% en el medio y 95% en el laxo.

Seleccion del numero de pasos sobre 600 disenos de ajuste (2 hilos):

| Configuracion | Factibilidad estricta | Tiempo medio |
|---|---|---|
| coilfast-lm (anterior, 8 pasos): limite de tiempo | 75,2% | 130 ms |
| 8 pasos | 78,8% | 117 ms |
| 10 pasos (elegido) | 80,3% | 127 ms |
| 12 pasos | 82,7% | 136 ms |
| 14 pasos | 83,7% | 144 ms |
| 16 pasos | 84,2% | 147 ms |

## Requisitos de hardware

- Inferencia en CPU: aproximadamente 115 ms por diseno con 2 hilos, segun el autor.
- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en CPU y su tamano de repositorio es de 0,0 GB.
- GPU recomendadas: no disponible; no se publican requisitos ni aceleraciones en GPU.
- Cabe en GPU consumer: no disponible, aunque por su naturaleza ONNX y su ejecucion en CPU no requiere GPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 0,3 ms para la propuesta de la red y unos 115 ms de media para el diseno completo con refinamiento en 2 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coilfast-lm v2 | no disponible (ResMLP 512x4) | no aplica | 75,9% factibilidad estricta, S medio 0,949, 116 ms | MIT | ONNX en Hugging Face |
| coilfast-lm (anterior, 8 pasos) | no disponible (misma red base) | no aplica | 71,3% factibilidad estricta, S medio 0,927, 115 ms | MIT | ONNX en Hugging Face |
| coilfast v2 (red base) | no disponible (ResMLP 512x4) | no aplica | no disponible como modelo completo de refinamiento | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En los disenos de comprobacion reservados, el 38% de los fallos del modelo (144 de 383) superan la comprobacion interna del grafo pero fallan la comprobacion exacta; el 85% de esos fallos se deben al error de campo, porque la rejilla de 16 x 32 cae entre picos.
- La rejilla de evaluacion del error de campo es mas gruesa que la del verificador oficial, lo que provoca falsos positivos en la factibilidad interna.
- Solo soporta la pista `fixed_shape` del benchmark CoilStellaration.
- Las puntuaciones publicadas son locales y no oficiales; el modelo no ha sido puntuado en el split de evaluacion.
- Divulgacion del autor: se consultaron puntuaciones de evaluacion durante el desarrollo temprano de la red, se conocian resultados publicos de entradas propias y ajenas, y una comprobacion de consistencia ONNX frente a JAX uso las entradas de 200 filas de evaluacion sin calcular puntuaciones.
- El ajuste del numero de pasos y de la parada temprana se realizo sobre disenos reservados que comparten 201 fronteras con el conjunto de comprobacion, por lo que las cifras de ese conjunto pueden estar ligeramente optimistas.
- La regla de seleccion de 10 pasos no fue ciega a los candidatos, ya que estos se habian medido previamente sobre los mismos disenos de ajuste.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, razonamiento simbolico ni capacidades multilingues.
- La licencia MIT permite uso comercial, pero el modelo depende de los datasets CoilStellaration y ConStellaration, cuyas condiciones deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christiandaly260/coilfast-lm-v2
- Modelo anterior coilfast-lm: https://huggingface.co/christiandaly260/coilfast-lm
- Repositorio del benchmark CoilStellaration: https://github.com/proximafusion/coilstellaration
- Dataset proxima-fusion/coilstellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset proxima-fusion/constellaration: https://huggingface.co/datasets/proxima-fusion/constellaration
