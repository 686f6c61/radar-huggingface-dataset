# MouadEl-ML/GADOM

## Resumen

GADOM es un modelo de operador neuronal (*neural operator*) condicionado por geometría que predice el número de Mach local en el campo fluido alrededor de perfiles alares NACA. Lo desarrolla el usuario MouadEl-ML y se publica en Hugging Face con licencia MIT. El problema que resuelve es la sustitución de simulaciones CFD costosas por una inferencia directa a partir de la geometría del perfil y las coordenadas de consulta.

El modelo es muy pequeño: 75.522 parámetros totales, incluidos los congelados, y está implementado en TensorFlow/Keras. No es un modelo de lenguaje, sino un operador neuronal específico de dinámica de fluidos computacional (CFD) para un benchmark NACA concreto (120 puntos de pared y 11.271 puntos de consulta por geometría).

Es relevante en el contexto de la IA científica porque demuestra que arquitecturas de atención sobre tokens aprendidos y *random Fourier features* pueden aproximar campos físicos con un coste computacional mínimo, si bien su alcance está limitado al régimen y la familia geométrica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal con codificador de pared (2 capas GELU de anchura 64), 8 tokens aprendidos, *query trunk* con random Fourier features congeladas (64, kernel length scale 1) y proyección GELU de anchura 64, atención query-to-token, decodificador MLP de 4 capas GELU de anchura 128 y salida lineal escalar |
| Parametros totales | 75.522 (incluidos los congelados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 120 puntos de pared y 11.271 de consulta por geometría) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `best.weights.h5` (TensorFlow/Keras); código en `model.py` |

## Arquitectura y entrenamiento

El modelo codifica la geometría de la pared mediante dos capas GELU de anchura 64 y agrega las características en 8 tokens aprendidos. La rama de consulta combina las coordenadas XY crudas normalizadas con 64 *random Fourier features* congeladas de Keras (kernel length scale 1) y una proyección GELU de anchura 64. Una atención query-to-token produce un vector de contexto que, concatenado con las características de consulta, alimenta un decodificador MLP de cuatro capas GELU de anchura 128 y una salida lineal escalar de Mach.

El entrenamiento utilizó 200 perfiles NACA fijos, semilla 27 y 1.000 épocas, con cuatro perfiles por actualización. La función objetivo combinó el error L2 relativo del campo absoluto, el error de diferencia por pares con signo (coeficiente 1) y el error de gradiente triangular físico (coeficiente 0,1). Se usó Adam con tasa de aprendizaje 0,0003 hasta la época 100 y después multiplicación por 0,995 en cada época. El *pairing* se aplica solo en entrenamiento; la inferencia recibe una geometría. El checkpoint se seleccionó en la época 563 por el mínimo error L2 relativo del campo completo de Mach.

## Capacidades

- Predicción del campo escalar de número de Mach local a partir de la geometría de un perfil NACA y de coordenadas XY de consulta.
- Inferencia sobre una geometría por llamada (el *pairing* solo se usa durante el entrenamiento).
- Salida vectorial de NumPy con una predicción de Mach por punto de consulta (11.271 puntos en el benchmark).
- Evaluación opcional si se aporta un vector `mach` de referencia en el NPZ de entrada.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, *tool calling*, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Predicción rápida de campos de Mach en estudios paramétricos de perfiles NACA: dado un conjunto de coordenadas de pared y de consulta, `predict.py` genera el campo de Mach en CPU sin ejecutar CFD.
- Sustitución de simulaciones CFD de barrido en fases tempranas de diseño: con 75.522 parámetros y pesos H5, la inferencia es muy ligera frente a una malla CFD tradicional, útil para cribar geometrías antes de simulaciones de alta fidelidad.
- Generación de datos sintéticos de campo fluido para entrenar o preentrenar otros modelos o para aumentar datos de entrenamiento con coste reducido.
- Prototipado académico en IA científica: el código independiente (`model.py`, `predict.py`, `best.weights.h5`) permite reproducir el benchmark en Python 3.10 con TensorFlow.
- Validación de metodologías de *neural operators*: la métrica de L2 relativo del campo completo (0,021864 en la selección de checkpoint) sirve como referencia de reproducibilidad para comparar otras arquitecturas.
- Integración en scripts de exploración de geometrías: el patrón de entrada NPZ con `case_ids`, `query_xy` y `wall_xy` encaja en pipelines de evaluación por lotes de casos.

## Benchmarks y rendimiento

Métricas reportadas por el autor en los ocho perfiles de selección de checkpoint (resultados de desarrollo; la puntuación final sobre test independiente queda pendiente):

| Métrica | Puntuación |
|---|---:|
| Error L2 relativo del campo completo de Mach | 0,021864 |
| Error L2 relativo en regiones de alto gradiente | 0,053679 |
| Error de cambio con signo | 0,029423 |
| Error de cambio con signo en regiones de alto gradiente | 0,065717 |

Las regiones de alto gradiente usan el percentil 90 de los gradientes de entrenamiento como corte. Las puntuaciones de cambio con signo comparan diferencias CFD predichas y de referencia en puntos físicos emparejados, normalizadas por la norma media de los dos campos de Mach de referencia. El checkpoint pasó la prueba de concordancia guardar/cargar con diferencia máxima cero en una geometría reservada, y la reconstrucción en CPU reprodujo la puntuación de selección dentro de 0,00001.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo tiene 75.522 parámetros, por lo que la inferencia es viable en CPU y en cualquier GPU consumer.
- GPU recomendadas: no aplica por tamaño; puede ejecutarse en CPU según la validación del propio checkpoint.
- Cabe en GPU consumer: sí, con enorme margen, aunque no se aportan requisitos de memoria explícitos.
- Opciones de despliegue: inferencia mediante `predict.py` en TensorFlow/Keras (Python 3.10 y `requirements.txt` suministrado). No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato `best.weights.h5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con otros modelos de la misma categoría (operadores neuronales para CFD sobre perfiles):

| Modelo | Parámetros | Contexto / puntos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GADOM (este modelo) | 75.522 | 120 puntos de pared y 11.271 de consulta por geometría | L2 relativo de campo completo 0,021864 en 8 geometrías de selección | MIT | Hugging Face (`MouadEl-ML/GADOM`) |
| Operadores neuronales alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas con otros modelos de este tipo.

## Limitaciones y advertencias

- El modelo es específico del benchmark NACA representado en sus datos de entrenamiento; el rendimiento en otros regímenes de flujo, familias geométricas o campos físicos no está establecido.
- Las puntuaciones reportadas son de selección de checkpoint en desarrollo; falta la puntuación final sobre test independiente.
- Los pesos de atención describen agregación interna de características y no deben interpretarse como atribución física directa; el decodificador no lineal impide una descomposición aditiva de Mach por token.
- La inferencia está pensada para una geometría por llamada; el *pairing* solo se usa en entrenamiento.
- No se documentan sesgos, riesgos de alucinación ni contexto multilingüe porque no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial sin restricciones más allá de la atribución y el aviso de licencia.
- Requiere Python 3.10 y el `requirements.txt` suministrado; la dependencia de TensorFlow/Keras limita alternativas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/MouadEl-ML/GADOM
- `model.py`, `best.weights.h5`, `config.json`, `checkpoint.json`, `export_check.json`, `predict.py`: incluidos en el repositorio de Hugging Face.
