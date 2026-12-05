# Carbon787/coilstellaration-per-coil-cvae8-huber-lm10-retry-5

## Resumen

Coilstellaration per-coil CVAE8 es un modelo generativo condicional desarrollado por Carbon787 para el diseno de bobinas de reactores de fusion stellarator. Se trata de un VAE condicional (CVAE) que predice coeficientes de Fourier e intensidades de corriente para cada bobina a partir de la frontera de plasma, los requisitos de ingenieria, la periodicidad de campo y el numero de bobinas. El modelo emplea una representacion por bobina (per-coil) liberada por Proxima Fusion junto con su dataset de entrenamiento y benchmark de evaluacion.

El modelo se publica como artefacto ONNX y va acompanado de un solver de refinamiento basado en Levenberg-Marquardt que intenta hasta seis coilsets aprendidos con semillas PCG64 fijas, aplicando como maximo diez actualizaciones LM por arranque (sesenta en total). La busqueda se detiene cuando la peor relacion de restriccion estimada es menor o igual a uno. Es relevante porque aborda un problema inverso de ingenieria de fusion con restricciones fisicas duras (error de campo, curvatura y dos holguras) mediante un modelo generativo compacto y un refinamiento numerico acotado.

La arquitectura es un VAE condicional con decodificador compartido que asigna a cada ranura de bobina una latente independiente de ocho dimensiones con distribucion normal estandar a temperatura uno. El refinamiento opera sobre los modos armonicos de -6 a +6 y normaliza las corrientes activas a media absoluta unitaria. El checkpoint liberado corresponde al entrenamiento con umbral Huber de una unidad estandarizada y peso KL de dos, seleccionado en la iteracion 43.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE condicional (CVAE) con decodificador compartido y latente por bobina de 8 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo condicionado, no LM de texto) |
| Tipos de cuantizacion | no disponible (artefacto ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Dimension latente por bobina | 8 |
| Modos armonicos de refinamiento | -6 a +6 |
| Dataset de entrenamiento | proxima-fusion/coilstellaration (145.164 disenos variables) |
| Checkpoint | 43.000 (seleccion por energia de validacion) |

## Arquitectura y entrenamiento

El modelo es un VAE condicional cuyo decodificador compartido recibe como condicionamiento la frontera de plasma, los requisitos de ingenieria, la periodicidad de campo y el numero de bobinas, y produce coeficientes de Fourier e intensidades de corriente por bobina. Cada ranura de bobina dispone de una latente independiente de ocho dimensiones muestreada de una normal estandar a temperatura uno. El refinamiento posterior emplea los modos -6 a +6 y escala las corrientes activas a media absoluta unitaria.

El entrenamiento se realizo sobre 145.164 disenos de forma variable del dataset proxima-fusion/coilstellaration, con umbral Huber de una unidad estandarizada y peso KL de dos. La seleccion de checkpoint se hizo por energia de validacion, resultando la iteracion 43.000, y la seleccion de hiperparametros uso un panel de desarrollo de 51 casos sobre fronteras del lado de entrenamiento. El solver Levenberg-Marquardt y las comprobaciones densas de frontera derivan del CoilStellaration Net LM con licencia MIT.

El procedimiento de inferencia encadena hasta seis arranques con semillas PCG64 fijas (87032, 93417, 93418, 93419, 93420 y 93421). Cada arranque aplica como maximo diez actualizaciones LM y una comprobacion densa de error de campo, curvatura y dos holguras. La busqueda se detiene en cuanto la peor relacion de restriccion estimada es menor o igual a uno; si los seis arranques fallan, se devuelve el punto final con la relacion mas pequena, favoreciendo el arranque mas temprano en caso de empate.

## Capacidades

- Generacion de coilsets completos: predice coeficientes de Fourier e intensidades de corriente por bobina condicionados a la frontera de plasma y los requisitos de ingenieria.
- Manejo de forma fija y variable: la misma red cubre ambas pistas de evaluacion (fixed-shape y variable-shape).
- Condicionamiento multiple: incorpora periodicidad de campo, numero de bobinas y requisitos de ingenieria como entradas.
- Refinamiento numerico integrado: acopla el muestreo latente con un solver Levenberg-Marquardt acotado a diez actualizaciones por arranque.
- Busqueda multiarranque determinista: hasta seis coilsets con semillas PCG64 fijas y criterio de parada basado en la peor relacion de restriccion.
- Evaluacion de restricciones fisicas: comprobacion densa de error de campo, curvatura y dos holguras.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo especifico de diseno de bobinas.

## Casos de uso

- Diseno de bobinas para stellarators: el modelo genera coilsets candidatos a partir de una frontera de plasma dada, sirviendo como paso inicial en el diseno inverso de configuraciones de fusion.
- Exploracion de espacio de diseno: al muestrear latentes independientes por bobina, permite generar variantes de coilsets bajo las mismas condiciones de plasma y requisitos.
- Verificacion de factibilidad de ingenieria: la comprobacion densa de error de campo, curvatura y holguras permite descartar rapidamente configuraciones que violan restricciones fisicas.
- Generacion de puntos de partida para optimizacion: los coilsets producidos pueden alimentar optimizadores de mayor fidelidad como inicializacion, reduciendo el coste de busqueda.
- Estudio de sensibilidad a la periodicidad y numero de bobinas: al condicionar sobre estos parametros, se pueden comparar familias de configuraciones manteniendo el resto de condiciones.
- Benchmarking de metodos de diseno inverso: el modelo sirve como referencia reproducible sobre el benchmark de scoring de Proxima Fusion, con semillas y criterios de parada fijos.
- Prototipado en pipelines ONNX: al publicarse como ONNX, puede integrarse en flujos de inferencia existentes sin dependencias de frameworks de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un panel de desarrollo de 51 casos y un benchmark de scoring de Proxima Fusion, pero no se proporcionan cifras de rendimiento (error de campo, curvatura, holguras ni tasas de exito) en la informacion accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se distribuye como ONNX y el tamano del repo figura como 0.0 GB, por lo que la huella es reducida.
- GPU recomendadas: no disponible; al ser un modelo compacto de inferencia ONNX, cabe previsiblemente en GPU de consumo, aunque no se especifica.
- Cabe en consumer GPU: probablemente si, dado el tamano declarado del artefacto, pero no confirmado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime; el refinamiento Levenberg-Marquardt y las comprobaciones densas requieren el solver asociado (derivado de CoilStellaration Net LM).
- Latencia y throughput: no disponibles; el coste dominante es el solver LM (hasta sesenta actualizaciones por caso) y las comprobaciones densas de frontera.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Carbon787/coilstellaration-per-coil-cvae8-huber-lm10-retry-5 | CVAE condicional + solver LM | no disponible | no aplica | MIT | ONNX |
| a-hernandez/coilstellaration-net-lm | Red + LM (base del solver) | no disponible | no aplica | MIT | no disponible |
| Carbon787/coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1 | CVAE condicional (variante con un reintento) | no disponible | no aplica | MIT | no disponible |

La comparativa se limita a variantes del mismo linaje, ya que no se dispone de datos de rendimiento ni de especificaciones de modelos alternativos de diseno de bobinas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un modelo de lenguaje ni un modelo multimodal; cualquier uso fuera del diseno de bobinas de stellarator carece de sentido.
- Sin datos de rendimiento publicados: no se reportan tasas de exito, errores de campo ni violaciones de restricciones, lo que impide evaluar su calidad frente a alternativas.
- Dependencia del solver: el resultado final depende del refinamiento Levenberg-Marquardt y de las comprobaciones densas; el modelo por si solo no garantiza coilsets factibles.
- Criterio de parada heuristico: si los seis arranques fallan la comprobacion, se devuelve el punto con la peor relacion de restriccion mas pequena, que puede seguir violando restricciones.
- Determinismo limitado a las semillas fijas: la reproducibilidad depende de las semillas PCG64 especificadas y de la version del solver.
- Sin informacion sobre sesgos: no disponible; al no tratar datos humanos, los sesgos sociales no aplican, pero si pueden existir sesgos de cobertura del dataset de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero el solver derivado y los datos de Proxima Fusion deben respetar sus propias licencias y terminos.
- Fecha de creacion futura (2026-12-05): conviene verificar la integridad y procedencia del artefacto antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-per-coil-cvae8-huber-lm10-retry-5
- Checkpoint de origen (one-retry): https://huggingface.co/Carbon787/coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1/tree/4c8a7768a6a6594ba42539054bc1eb9f440a10ab
- CoilStellaration Net LM (solver base): https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset: proxima-fusion/coilstellaration (referenciado en la model card, sin URL directa en la informacion disponible)
