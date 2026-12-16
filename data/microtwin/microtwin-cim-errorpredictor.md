# MicroTwin/MicroTwin-CIM-ErrorPredictor

## Resumen

MicroTwin-CIM-ErrorPredictor es un modelo numerico de regresion tabular desarrollado por MicroTwin que estima el error medio relativo de una multiplicacion de matrices ejecutada sobre una matriz analogica de computacion en memoria (compute-in-memory, CIM), comparando dos politicas de rango del convertidor analogico-digital (ADC): reutilizar el rango calibrado a 64 filas o recalibrar a la altura de tile elegida. El modelo responde a una pregunta de diseno de hardware: al activar mas filas en una matriz CIM analogica, conviene recalibrar el ADC o mantener el rango anterior.

Se trata de un surrogate model muy pequeno implementado en NumPy (un array de coeficientes de 5 x 6 cargado con pickle deshabilitado), entrenado con datos sinteticos generados por un simulador propio. No es un modelo de lenguaje ni una red neuronal profunda: es un ajuste de cinco regresiones cuadraticas por minimos cuadrados sobre variables normalizadas (filas activas, resolucion del ADC, variacion de programacion y politica de rango).

Su relevancia es acotada pero concreta: permite explorar rapidamente el compromiso entre clipping y error de cuantizacion en aceleradores analogicos de inferencia, sin necesidad de ejecutar el simulador completo. El autor advierte explicitamente de que todos los resultados provienen de cargas de trabajo sinteticas y de que el modelo no ha sido validado frente a silicio medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Surrogate model tabular: cinco regresiones cuadraticas por minimos cuadrados sobre variables normalizadas |
| Parametros totales | Matriz de coeficientes de 5 x 6 (30 valores numericos); no disponible el numero de parametros en sentido estricto |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular sin contexto) |
| Tipos de cuantizacion | No disponible (los coeficientes se almacenan en `model.npz` en NumPy) |
| Idiomas soportados | Ingles (documentacion y etiquetas) |
| Licencia | No disponible |
| Formato de pesos | `model.npz` (NumPy, array de 5 x 6 cargado con pickle deshabilitado) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de transformer ni de red neuronal profunda. Consiste en un ajuste de cinco regresiones cuadraticas por minimos cuadrados sobre las variables de entrada normalizadas: numero de filas activas por tile (64, 128 o 256 en una matriz de pesos fija de 256 x 64), resolucion simetrica con signo del ADC (4 a 8 bits), desviacion estandar de programacion por dispositivo como porcentaje del swing de conductancia (0 a 5%) y politica de rango (`reuse64` o `retune`). La salida es el error relativo medio estimado en porcentaje, definido como 100 x ||Y - XW||_F / ||XW||_F, donde XW es el producto matricial ideal e Y el resultado digitalizado y acumulado.

Los datos de entrenamiento son 6.400 ejecuciones simuladas que cubren 100 configuraciones y 64 semillas (100-163), con profundidades de 4, 5, 6 y 8 bits y variaciones de 0%, 1%, 2%, 4% y 5%. El simulador genera pesos a partir de enteros uniformes de -7 a 7 divididos entre 7 y entradas a partir de enteros uniformes de -127 a 127 divididos entre 127; los pares de conductancia diferencial cubren niveles nominales de 0,1 a 0,9, los desplazamientos gaussianos de programacion permanecen fijos por carga de trabajo y las conductancias resultantes se recortan a [0, 1]. La calibracion del rango usa el percentil 99,9 de las sumas parciales absolutas sobre 128 vectores de calibracion, y cada ejecucion evalua 256 vectores de test. La conversion sigue una resta diferencial, usa un codigo cero exacto y redondea empates al par antes de la acumulacion digital.

El conjunto de test contiene 6.600 simulaciones en 275 configuraciones con 24 semillas nuevas (500-523) por configuracion, incluyendo profundidades de bits de 4 a 8 y variaciones de 0% a 5% en pasos de 0,5 puntos porcentuales; el entrenamiento excluyo 7 bits y seis de esos niveles de variacion.

## Capacidades

- Prediccion del error relativo medio de una multiplicacion de matrices en una matriz CIM analogica para dos politicas de rango del ADC (`reuse64` y `retune`).
- Evaluacion de configuraciones con 64, 128 o 256 filas activas, resoluciones de 4 a 8 bits y variacion de programacion de 0% a 5%.
- Comparacion directa entre politicas para una misma configuracion, lo que permite decidir si la recalibracion reduce o aumenta el error.
- Ejecucion en CPU con dependencia unica de NumPy, sin GPU ni frameworks de deep learning.
- Interfaz programatica mediante la clase `Predictor` (`estimate(rows, bits, sigma_pct, policy)`) y linea de comandos (`predict.py --rows --bits --sigma-pct`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo tabular de proposito unico.

## Casos de uso

- Exploracion de diseno de aceleradores CIM: evaluar en milisegundos si conviene recalibrar el ADC al aumentar el numero de filas activas de un tile, antes de lanzar simulaciones completas o campanas de medida en silicio.
- Optimizacion de resolucion del ADC: recorrer el espacio de 4 a 8 bits para una altura de tile y una variacion de programacion dadas y localizar el punto donde la recalibracion deja de compensar el error de redondeo.
- Analisis de sensibilidad a la variacion de programacion: cuantificar como cambia el error predicho al pasar de 0% a 5% de desviacion estandar con `sigma_pct`, para fijar tolerancias de fabricacion.
- Generacion de curvas de compromiso clipping versus cuantizacion: construir tablas y graficas de error frente a bits y filas para documentar decisiones de arquitectura en informes tecnicos.
- Filtrado previo en pipelines de barrido: usar el predictor como primera etapa para descartar configuraciones con error predicho alto y reservar el simulador completo para las candidatas.
- Docencia y prototipado de computacion en memoria analogica: ilustrar con un modelo ejecutable en CPU y sin dependencias pesadas el efecto de la calibracion de rango en el error de una matriz CIM.
- Integracion en herramientas de evaluacion de hardware: el modelo se carga con NumPy y pickle deshabilitado, por lo que puede incrustarse en scripts de analisis sin infraestructura de inferencia.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la evaluacion del propio predictor frente a simulaciones, no a benchmarks de modelos de lenguaje.

| Configuracion | Rango del ADC | Error predicho | Error medio simulado |
|---|---|---:|---:|
| 256 filas, 6 bits | Reutilizar rango de 64 filas | 18,24% | 18,03% |
| 256 filas, 6 bits | Recalibrar | 5,63% | 5,66% |
| 128 filas, 4 bits | Reutilizar rango de 64 filas | 12,37% | 12,35% |
| 128 filas, 4 bits | Recalibrar | 14,35% | 14,42% |

Ambos ejemplos usan una desviacion estandar de programacion del 2% del swing nominal de conductancia y cada media simulada cubre 24 semillas reservadas.

| Subconjunto de test | Configuraciones | MAE frente a medias (pp) | MAE frente a ejecuciones individuales (pp) | Punto de entrenamiento mas cercano (pp) |
|---|---:|---:|---:|---:|
| Todas las configuraciones | 275 | 0,068 | 0,213 | 0,463 |
| Configuraciones de entrenamiento, semillas nuevas | 100 | 0,071 | 0,221 | 0,071 |
| Configuraciones excluidas del entrenamiento | 175 | 0,066 | 0,209 | 0,687 |
| Profundidad de bits y variacion no vistas | 30 | 0,057 | 0,196 | 0,706 |

El percentil 95 de las desviaciones absolutas individuales es de 0,769 puntos porcentuales. La linea base utiliza la profundidad de bits y el nivel de variacion de entrenamiento mas cercanos para la misma altura de tile y politica, resolviendo empates hacia abajo.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU con NumPy.
- GPU recomendadas: ninguna; no requiere aceleracion grafica.
- Cabe en cualquier GPU consumer y en cualquier CPU, dado que los pesos son una matriz de 5 x 6 valores numericos.
- Opciones de despliegue: ejecucion directa con `python predict.py` o importacion de la clase `Predictor` desde `predict.py`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; al tratarse de una evaluacion de regresiones cuadraticas sobre 30 coeficientes, el coste por consulta es despreciable frente a cualquier simulacion completa.
- Dependencias: unicamente NumPy (`python -m pip install numpy`).

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. El modelo es un surrogate tabular de proposito muy especifico (prediccion de error en matrices CIM analogicas) y no se dispone de alternativas equivalentes con las que contrastar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroTwin-CIM-ErrorPredictor | Matriz de coeficientes 5 x 6 | No aplica | MAE de 0,068 pp frente a medias de configuracion | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Todos los resultados provienen de cargas de trabajo sinteticas; el modelo no ha sido validado frente a silicio medido, por lo que sus predicciones no deben tomarse como caracterizacion de hardware real.
- La licencia no esta disponible en la informacion proporcionada, lo que impide confirmar las condiciones de uso comercial; conviene contactar con el autor antes de integrarlo en un producto.
- El dominio de entrada esta restringido a valores discretos: `rows` en {64, 128, 256}, `bits` en {4, 5, 6, 7, 8} y `sigma_pct` en [0, 5]; no hay informacion sobre el comportamiento fuera de ese rango.
- El entrenamiento excluyo la profundidad de 7 bits y seis niveles de variacion, de modo que esas configuraciones se predicen por interpolacion o extrapolacion del ajuste cuadratico.
- El modelo estima la media del error relativo por configuracion; la variacion entre cargas de trabajo individuales es mayor (MAE de 0,213 pp frente a ejecuciones individuales y percentil 95 de 0,769 pp).
- La arquitectura asume una matriz de pesos fija de 256 x 64 y un esquema de calibracion concreto (percentil 99,9 sobre 128 vectores, 256 vectores de test); no se ha documentado su validez para otras geometrias o esquemas de calibracion.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural; la unica via de uso es la interfaz numerica documentada.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de extrapolacion incorrecta si se introducen entradas fuera del dominio soportado.

## Enlaces

- Hugging Face: https://huggingface.co/MicroTwin/MicroTwin-CIM-ErrorPredictor
- Archivos del modelo: https://huggingface.co/MicroTwin/MicroTwin-CIM-ErrorPredictor/tree/main/MicroTwin-CIM-ErrorPredictor
- Script de prediccion: https://huggingface.co/MicroTwin/MicroTwin-CIM-ErrorPredictor/blob/main/MicroTwin-CIM-ErrorPredictor/predict.py
- Configuracion: https://huggingface.co/MicroTwin/MicroTwin-CIM-ErrorPredictor/blob/main/MicroTwin-CIM-ErrorPredictor/config.json
- Pesos: https://huggingface.co/MicroTwin/MicroTwin-CIM-ErrorPredictor/blob/main/MicroTwin-CIM-ErrorPredictor/model.npz
- Resultados de evaluacion: https://huggingface.co/MicroTwin/MicroTwin-CIM-ErrorPredictor/blob/main/MicroTwin-CIM-ErrorPredictor/evaluation.json
- Simulador MicroTwin: https://microtwin.us.com/simulator/
- Benchmarks: https://microtwin.us.com/benchmarks/
