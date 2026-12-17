# ionis-ai/ionis-v22-gamma

## Resumen

IONIS V22-gamma es una red neuronal pequena de regresion tabular disenada para predecir la relacion senal-ruido (SNR) de un trayecto de radio HF a partir de los cuadrantes de cuadricula de ambas estaciones, la banda, la hora y las condiciones solares y geomagneticas. Lo desarrolla Greg Beam (KI7MT) dentro del proyecto ionis-ai, y se publica junto con su dataset de entrenamiento (ionis-ai/ionis-signatures v1.0) para que las afirmaciones del autor sean verificables. El modelo tiene 205.621 parametros, ocupa 825 KB y se ejecuta en CPU.

Su relevancia es metodologica mas que de rendimiento: es un ejemplo de red "physics-constrained" con una capa determinista de anulacion fisica (physics override) aplicada despues de la red, y de evaluacion honesta que incluye resultados negativos en datos no vistos. La arquitectura, denominada IonisGate, usa un tronco de 256 unidades cuya salida alimenta compuertas aprendidas, mas un "sidecar" de 8 unidades ocultas dedicado a los terminos solares y geomagneticos.

El modelo predice la SNR esperada en desviaciones estandar respecto a la media WSPR de esa banda (0 sigma es un spot WSPR tipico; -2 sigma equivale aproximadamente a -31 dB, por debajo del umbral de decodificacion WSPR de -28 dB). No es un modelo de lenguaje ni un transformer generativo: es un regresor tabular de 17 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IonisGate: red neuronal feedforward con tronco de 256 unidades, compuertas aprendidas y sidecar de 8 unidades ocultas para terminos solares/geomagneticos; capa determinista de anulacion fisica post-red |
| Parametros totales | 205.621 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (regresion tabular con 17 entradas) |
| Tipos de cuantizacion | no disponible (pesos de 825 KB, ejecucion en CPU) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (el paquete ionis-validate incluye los pesos; SHA-256 publicado) |

## Arquitectura y entrenamiento

IonisGate es una red feedforward de 256 unidades de ancho cuyo output alimenta compuertas aprendidas; un componente "sidecar" separado de 8 unidades ocultas procesa los terminos de clima espacial (SFI y penalizacion Kp), forzando a la red a enrutar esas variables por un modulo que las codifica en lugar de absorberlas en el tronco. El entrenamiento usa perdida Huber (delta = 1.0), un termino de varianza de compuertas y un clamp de pesos a [0.5, 2.0] tras cada paso. El articulo "The Dialectical Engine" (doi:10.5281/zenodo.20982639) justifica cada una de estas decisiones.

Las 17 entradas se calculan a partir de cuadrantes, banda, hora y condiciones: distancia, logaritmo de frecuencia, hora (sin/cos), azimut (sin/cos), diferencia de latitud, latitud del punto medio del trayecto, estacion (sin/cos), latitud del vertice del trayecto, angulo de depresion solar en cada extremo, frecuencia x oscuridad en cada extremo, flujo solar (SFI) y una penalizacion de tormenta Kp. Los datos de entrenamiento son las firmas de propagacion IONIS (WSPR, firmas de DXpedicion basadas en RBN y logs de concurso), normalizadas por fuente y por banda.

La innovacion destacable es la capa de anulacion fisica: tras la red, un modulo determinista en numpy (`physics_override.py`) aplica reglas ionosfericas que fijan la prediccion a -2.0 sigma (trayecto cerrado). Reglas A y B: en 15 m y superiores (>= 21 MHz), el trayecto se cierra cuando ambos extremos estan pasados el crepusculo civil (sol por debajo de -6 grados) o cuando solo el transmisor esta pasado el crepusculo astronomico (por debajo de -18 grados). Regla C, en dos niveles: en 80 m y 160 m (<= 4 MHz), un trayecto de mas de 1.500 km se cierra si cualquiera de los extremos esta a la luz del dia; en 40 m y 60 m (4-7,5 MHz), solo si ambos lo estan.

## Capacidades

- Prediccion de SNR de trayectos HF (regresion tabular) a partir de 17 variables fisicas y operativas.
- Incorporacion de clima espacial: flujo solar (SFI) y penalizacion de tormenta geomagnetica (Kp) mediante el sidecar.
- Modelado de geometria del trayecto: distancia, azimut, latitud del punto medio y del vertice, diferencia de latitud.
- Modelado temporal y estacional: hora (codificada sin/cos), estacion (sin/cos), dia del ano y mes.
- Modelado de iluminacion solar: angulo de depresion solar en cada extremo y frecuencia x oscuridad.
- Restricciones fisicas deterministas via capa de anulacion (cierre de bandas altas de noche y absorcion de capa D en bandas bajas de dia).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: es un regresor numerico.

## Casos de uso

- Planificacion de contactos en radioaficion: antes de programar un QSO en 20 m entre dos cuadrantes, el operador introduce sus grids, banda, hora y condiciones (SFI, Kp) y obtiene la SNR esperada en sigma, lo que permite descartar bandas cerradas. La capa de anulacion garantiza que 15 m o superiores no se predigan abiertos de noche.
- Seleccion automatica de banda en estaciones remotas: un sistema de control de estacion puede consultar el modelo cada hora para elegir la banda con mayor SNR esperada, usando la ejecucion en CPU (825 KB) sin necesidad de GPU.
- Evaluacion de antenas y emplazamientos: comparando predicciones para el mismo trayecto con distintos cuadrantes o azimuts se puede estimar el impacto de la geometria del enlace antes de instalar hardware.
- Educacion y divulgacion de propagacion ionosferica: el modelo y su dataset publicado permiten reproducir y auditar cada prediccion, y la demo en navegador (Hugging Face Spaces) sirve para ilustrar conceptos de capa D, crepusculo y ciclo solar.
- Investigacion en modelos fisicamente informados: como caso de estudio de redes pequenas con restricciones fisicas deterministas post-red y de evaluacion con resultados negativos explicitos, util para metodologia de validacion.
- Integracion en herramientas de logging y concursos: el paquete ionis-validate expone CLI (`predict` y `test`) que puede invocarse desde scripts para anotar logs con la SNR esperada por trayecto.
- Filtrado previo de spots en pipelines de datos: como senal auxiliar para marcar spots WSPR/RBN anomalos comparando la SNR observada con la predicha (con las cautelas de la seccion de limitaciones).

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Rutas operador-grounded de KI7MT (17 puertas pass/fail) | 17/17 con la capa de anulacion; 16/17 sin ella |
| TST-900 banda x hora | 9/11 (falla aperturas de oscuridad mutua en 160 m y 80 m) |
| RMSE de validacion, split retenido de las fuentes de entrenamiento | 0,835 sigma |
| Correlacion de Pearson de validacion, mismo split | +0,459 |
| Firmas de PSK Reporter nunca usadas en entrenamiento (8.366.893 trayectos) | Pearson +0,021 con anulacion (+0,011 sin); RMSE 10,1 dB (9,5 dB sin) |
| 3Y0K Isla Bouvet, spots RBN (548 trayectos) | Pearson -0,05; RMSE 9,8 dB frente a 8,5 dB de predecir la media |
| Beneficio de SFI / coste de tormenta (controles del sidecar) | +0,48 sigma / 2,81 sigma |

Las pruebas de operador y TST-900 se generaron con `ionis-validate test` (4.0.4) en CPU el 2026-12-05. El split de validacion es un 20% aleatorio de la muestra de entrenamiento, de las mismas fuentes, estaciones y trayectos, por lo que mide ajuste y no generalizacion. En datos no vistos, el propio autor indica que las predicciones de SNR estan esencialmente descorrelacionadas con lo observado.

## Requisitos de hardware

- VRAM: no aplica; el modelo (825 KB, 205.621 parametros) se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere GPU.
- GPU de consumo: irrelevante, cabe en cualquier CPU.
- Despliegue: paquete `ionis-validate` 4.0.5 o posterior en PyPI (CLI `predict` y `test`), demo en navegador en Hugging Face Spaces; la capa de anulacion es numpy puro.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y arquitectura, la inferencia es de milisegundos en CPU.
- Nota de version: 4.0.4 y 4.0.5 incluyen los mismos pesos, pero 4.0.5 rechaza cuadrantes invalidos donde 4.0.4 sustituia silenciosamente por JJ00; se recomienda 4.0.5 o posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en datos no vistos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IONIS V22-gamma | 205.621 | no aplica (tabular) | Pearson +0,021 en PSK Reporter; 17/17 en pruebas de operador | cc-by-4.0 | Hugging Face, PyPI, demo web |
| VOACAP / ITURHFProp (modelos empiricos ITU-R P.533) | no aplica (modelos fisicos) | no aplica | no disponible en la informacion proporcionada | estandares ITU (uso libre) | software de referencia |
| WSPRnet / PSK Reporter (datos observados, no modelos) | no aplica | no aplica | referencia de verdad de campo | no disponible | servicios web |

No se dispone de resultados comparativos directos publicados frente a VOACAP o ITURHFProp en la informacion proporcionada; la comparativa con esos modelos empiricos es la referencia natural de la categoria, pero los numeros no estan disponibles.

## Limitaciones y advertencias

- Generalizacion muy limitada: en firmas de PSK Reporter no vistas, la correlacion de Pearson es +0,021 con la capa de anulacion y +0,011 sin ella; el autor afirma explicitamente que en datos no entrenados las predicciones estan esencialmente descorrelacionadas con lo observado.
- El test de PSK Reporter cambia a la vez la fuente y los trayectos, por lo que no separa ambos efectos; parte de la brecha se atribuye a la mezcla de decodificadores con escalas de SNR distintas (JTDX y WSJT-X).
- El test de Isla Bouvet (misma familia de fuente, region y periodo no vistos) da Pearson -0,05 y RMSE 9,8 dB frente a 8,5 dB de predecir la media: peor que la linea base.
- El split de validacion (RMSE 0,835 sigma, Pearson +0,459) proviene de las mismas fuentes, estaciones y trayectos que el entrenamiento; mide ajuste, no generalizacion.
- TST-900 falla en aperturas de oscuridad mutua en 160 m y 80 m (9/11).
- La salida esta normalizada por fuente y por banda respecto a la media WSPR; su interpretacion depende de las constantes de `config_v22.json` y no es directamente una SNR absoluta en dB.
- La capa de anulacion impone cierres duros (-2,0 sigma) que pueden enmascarar aperturas reales en condiciones anomalas.
- El campo `physics_override` de `ionis_v22_gamma_meta.json` describe una regla anterior de una sola condicion y se conserva como registro de entrenamiento; la regla vigente es la de 4.0.4 y posteriores.
- Licencia cc-by-4.0: permite uso comercial con atribucion, sin garantia; verificar los terminos exactos antes de produccion.
- No es un modelo de lenguaje: no admite prompts en texto libre ni razonamiento; la entrada debe construirse con las 17 variables del esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ionis-ai/ionis-v22-gamma
- Dataset de entrenamiento: https://huggingface.co/datasets/ionis-ai/ionis-signatures
- Paquete de inferencia en PyPI: https://pypi.org/project/ionis-validate/4.0.5/
- Codigo de inferencia en GitHub: https://github.com/IONIS-AI/ionis-validate
- Codigo de entrenamiento en GitHub: https://github.com/IONIS-AI/ionis-training
- Demo en navegador: https://huggingface.co/spaces/ionis-ai/path-prediction
- Articulo "The Dialectical Engine": https://doi.org/10.5281/zenodo.20982639
- Articulo "From Nanometers to Neurons": https://doi.org/10.5281/zenodo.21002576
- Sitio del proyecto: https://ionis-ai.com
