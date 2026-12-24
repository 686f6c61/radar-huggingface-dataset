# mmf-code/narx-coursework

## Resumen

`mmf-code/narx-coursework` es un modelo de identificación de sistemas NARX (regresión tabular) publicado por el usuario mmf-code en Hugging Face. Se trata de un perceptrón multicapa (MLP) de 673 parámetros que predice el siguiente valor de salida `y(k)` de un sistema no lineal a partir de tres entradas: `u(k)`, `u(k-1)` y `y(k-1)`. Fue entrenado en mayo de 2025 para un curso de ingeniería de control y revisado en diciembre de 2026 por su propio autor.

Su interés no reside en la capacidad predictiva, sino en su valor didáctico sobre evaluación de modelos: el autor demuestra que una métrica aparentemente excelente (R² de 0,980 a un paso) puede ser engañosa, ya que una regresión lineal con las mismas entradas obtiene el mismo resultado y una estrategia trivial de persistencia (repetir la salida anterior) alcanza 0,979. En ejecución libre (free run), donde el modelo se retroalimenta con sus propias predicciones, el R² cae a 0,60 frente al 0,94 de la regresión lineal.

Es relevante ahora como ejemplo público y reproducible de buenas prácticas de evaluación: separación por secuencias, pérdida multi-paso y publicación obligatoria de la línea base de persistencia. No está destinado a control real de ningún sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) NARX: 3 entradas, capas ocultas de 32 y 16 con ReLU, 1 salida |
| Parametros totales | 673 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana fija de 3 entradas: `u(k)`, `u(k-1)`, `y(k-1)`) |
| Tipos de cuantizacion | No disponible (pesos en precision estandar de PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, con configuracion en `config.json` y codigo Python en `narx.py` |

## Arquitectura y entrenamiento

El modelo es un MLP con tres entradas escalares (`u(k)`, `u(k-1)` y `y(k-1)`), dos capas ocultas de 32 y 16 neuronas con activacion ReLU y una unica salida. Implementa una estructura NARX clásica de identificación de sistemas: la salida en el instante `k` se estima a partir de las entradas actual y anterior y de la salida anterior.

El entrenamiento se realizo con el optimizador Adam y parada temprana sobre datos estandarizados, a partir del dataset `mmf-code/narx-one-step`. El script original no guardaba los escaladores; el autor los reconstruye en el repositorio a partir del mismo split con semilla y los almacena en `config.json` para garantizar la reproducibilidad. El objetivo de entrenamiento es prediccion a un paso (one step ahead), lo que constituye uno de los puntos criticos senalados por el propio autor como causa de la brecha entre el rendimiento aparente y el real.

## Capacidades

- Prediccion a un paso (`model.predict`) de la siguiente salida de un sistema no lineal a partir de tres variables escalares.
- Simulacion en ejecucion libre (`model.simulate`) alimentando el modelo con sus propias salidas previas sobre una secuencia de entradas.
- Regresion tabular sobre series temporales de sistemas de control.
- No dispone de generacion de texto, codigo, razonamiento, vision, tool calling ni capacidades multilingues: es un modelo numerico especializado.
- Carga y uso mediante `snapshot_download` de `huggingface_hub` y el modulo `narx.py` incluido en el repositorio.

## Casos de uso

- Material docente para evaluacion de modelos: ilustra como una metrica de un solo paso (R² 0,980) puede enmascarar un rendimiento pobre en simulacion libre (R² 0,60) frente a una regresion lineal (R² 0,94).
- Referencia para benchmarks de control: sirve como linea base minima y como advertencia de que la persistencia (repetir `y(k-1)`) obtiene R² 0,979, por lo que cualquier modelo NARX debe superarla claramente.
- Practicas de identificacion de sistemas: permite reproducir el flujo completo de entrenamiento, estandarizacion y evaluacion con los escaladores almacenados en `config.json`.
- Ilustracion de particionado por secuencia: el autor senala que la ejecucion libre se midio sobre las 11 secuencias grabadas, incluidas filas de entrenamiento, lo que sobrestima ambos modelos; usar el repositorio para ensenar por que hay que dividir por secuencia.
- Ejemplo de perdida multi-paso: errores acumulados en ejecucion libre lo convierten en un caso de estudio para entrenar con perdida multi-paso en lugar de un solo paso.
- Uso como plantilla de codigo: el par de funciones `predict` y `simulate` en `narx.py` es reutilizable para prototipos de simuladores de sistemas no lineales en un contexto academico.
- No se recomienda su uso en control de sistemas reales, tal como indica explicitamente el autor.

## Benchmarks y rendimiento

| Modelo | R² one step ahead (validacion) | R² free run |
|---|---|---|
| mmf-code/narx-coursework | 0,980 | 0,60 |
| Regresion lineal, mismas entradas | 0,980 | 0,94 |
| Repetir la salida anterior (persistencia) | 0,979 | No aplica |

Notas de medicion: la metrica one step ahead entrega al modelo la salida anterior verdadera; dado que el sistema se mueve despacio, copiar `y(k-1)` ya obtiene un resultado casi perfecto. La ejecucion libre retroalimenta al modelo con su propia salida y se midio sobre las 11 secuencias grabadas, que incluyen filas de entrenamiento, por lo que favorece a ambos modelos comparados.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo tiene 673 parametros y pesa menos de 1 MB en el formato safetensors del repositorio (tamano del repo: 0,0 GB).
- GPU recomendadas: no requiere GPU; ejecuta en CPU sin apreciarse diferencia por la escala del modelo.
- Cab en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: inferencia directa en Python con PyTorch y `huggingface_hub.snapshot_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un MLP tabular).
- Latencia y throughput: no disponibles; por el numero de parametros, la inferencia es de microsegundos por consulta en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entradas | Rendimiento | Licencia |
|---|---|---|---|---|---|
| mmf-code/narx-coursework | MLP NARX | 673 | 3 entradas (`u(k)`, `u(k-1)`, `y(k-1)`) | R² one step 0,980; free run 0,60 | MIT |
| Regresion lineal (mismas entradas) | Modelo lineal | No disponible | 3 entradas | R² one step 0,980; free run 0,94 | No aplica |
| Persistencia (`y(k-1)`) | Linea base trivial | 0 | 1 entrada | R² one step 0,979 | No aplica |

No se dispone de informacion sobre otros modelos NARX de referencia comparables en el material proporcionado.

## Limitaciones y advertencias

- Inadecuado para control real de sistemas: el propio autor lo declara explicitamente ("Not suitable for controlling anything real").
- R² de ejecucion libre de 0,60, inferior al de una regresion lineal simple (0,94) con las mismas entradas: el sistema subyacente es predominantemente lineal.
- La metrica one step ahead sobrestima el rendimiento porque el sistema evoluciona lentamente y la persistencia casi acierta.
- La evaluacion en ejecucion libre se realizo sobre las 11 secuencias grabadas incluyendo filas de entrenamiento, con riesgo de fuga de datos y sobrestimacion de ambos modelos.
- Particao y entrenamiento sin separar por secuencia y con perdida de un solo paso: los errores se acumulan en simulacion.
- Sesgos potenciales: no disponibles; no se documentan sesgos sociales ni linguisticos por tratarse de un modelo numerico de juguete.
- Riesgo de alucinacion: no aplica al no generar texto, pero si existe riesgo de extrapolacion erronea fuera del dominio de las secuencias de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, manteniendo el aviso de copyright.
- El uso principal del repositorio es academico y experimental; no hay soporte ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mmf-code/narx-coursework
- Dataset asociado: https://huggingface.co/datasets/mmf-code/narx-one-step
- Paper, blog, repositorio adicional o demo: no disponibles en la informacion proporcionada.
