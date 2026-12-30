# adhithyan15/neural-vm-095

## Resumen

neural-vm-095 es un regresor afín (lineal) de una sola entrada y una sola salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: es un artefacto mínimo de dos coeficientes numéricos que aproxima la función sintética `y = -0.125 * x + 0.125` dentro de la suite de pruebas `coding-adventures` Neural Graph VM. Su propósito es servir como caso de prueba reproducible de regresión sintética y de validación numérica de las interfaces de entrenamiento y serialización de Neural VM.

El modelo recibe un escalar finito `x` y devuelve un escalar finito `ŷ`. La ecuación aprendida (`ŷ = -0.125 * x + 0.12499999999999999`) coincide con la generadora hasta el límite de precisión de punto flotante de doble precisión. El repositorio pesa 0,0 GB y almacena los pesos en SafeTensors en formato F64.

Su relevancia es metodológica, no de capacidad: documenta un contrato de entrenamiento determinista (filas ordenadas exactas, cursor de muestras, restauración de checkpoint y reproducción bit a bit del estado final) que puede servir de referencia para validar implementaciones alternativas de Neural VM en otros lenguajes. No está pensado para tareas de lenguaje, visión ni despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín de una entrada y una salida (y = weight * x + bias); no es un transformer ni un MoE |
| Parametros totales | 2 coeficientes numericos (peso y sesgo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; acepta hasta 64 entradas escalares finitas por ejecucion |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en F64 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín escalar de dos parámetros: un peso y un sesgo. El script de inferencia no usa una pila de capas ni atención; según la model card, el ejemplo en Python emplea aritmética escalar directa para calcular `y = weight * x + bias`. Los pesos se leen desde un fichero SafeTensors en F64.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas de Neural VM: compilación del grafo escalar de entrenamiento, creación del estado de parámetros y del optimizador, y envío de las filas de entrenamiento del dataset en su orden exacto con un identificador de secuencia fijo y un cursor de muestras base cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,08. La restauración del checkpoint en el paso 57 y la reproducción de las filas restantes reprodujeron el estado final serializado de la VM, y la salida forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación, el MAE fue 6,9388939e-18, frente a un MAE de 0,125 para la línea base consistente en la media de entrenamiento constante.

## Capacidades

- Regresión numérica escalar de una variable: aproxima una función afín conocida sobre entradas finitas.
- Inferencia por lotes de hasta 64 escalares finitos en una sola ejecución del script.
- Validación numérica reproducible: contrato determinista de orden de filas, cursor de muestras y restauración de checkpoint.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje).
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Prueba de regresión numérica en CI: insertar este modelo en la batería de tests para comprobar que una implementación de Neural VM produce exactamente los mismos coeficientes y predicciones que la referencia.
- Validación de serialización SafeTensors en F64: verificar que el cargador lee correctamente dos tensores escalares de doble precisión y que el redondeo coincide con la ecuación esperada.
- Comprobación de determinismo de entrenamiento: reproducir las 200 actualizaciones SGD con tasa 0,08 desde el dataset emparejado y confirmar que el estado final coincide bit a bit.
- Test de restauración de checkpoint: reanudar desde el paso 57 y comprobar que las filas restantes reproducen el estado serializado final.
- Referencia de comparación de línea base: usar el MAE de 6,9388939e-18 frente al 0,125 del predictor por media constante como cota inferior en experimentos de regresión sintética.
- Validación de contratos de cursor de muestras: emplear el orden exacto de filas y el cursor base cero para detectar desalineaciones en wrappers de Neural VM en otros lenguajes.
- Prueba de robustez de entrada: alimentar valores escalares finitos en el límite de 64 por ejecución para verificar el manejo de lotes y el rechazo de entradas no finitas si el wrapper lo implementa.

## Benchmarks y rendimiento

| Metrica | neural-vm-095 | Linea base (media constante) |
|---|---|---|
| MAE en 4 entradas sinteticas de validacion | 6,9388939e-18 | 0,125 |
| Error absoluto del forward congelado frente a calculo escalar | <= 1e-12 | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: despreciable; el fichero de pesos contiene dos escalares en F64 sobre un repositorio de 0,0 GB.
- GPU recomendadas: no relevante; la inferencia se ejecuta en CPU con aritmética escalar.
- Cabe en cualquier GPU consumer y en equipos sin GPU.
- Opciones de despliegue: script `predict.py` con Python 3.12 y la dependencia fijada en `requirements.txt`; la integración con Transformers está declarada como no probada.
- Latencia y throughput: no disponibles; el cuello de botella es la carga del proceso Python, no el cálculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-095 | 2 coeficientes | No aplica (hasta 64 escalares por ejecucion) | Regresion afin escalar sintetica | MIT | Hugging Face, 0 descargas, 0 likes |
| Linea base de media constante | 1 coeficiente | No aplica | Regresion constante | No disponible | Referencia interna del propio test |
| Regresor lineal OLS generico | 2 coeficientes | No aplica | Regresion lineal | No disponible | Implementaciones multiples |

No se dispone de otros modelos comparables de la misma suite Neural VM en la información proporcionada.

## Limitaciones y advertencias

- Solo admite una variable de entrada y una de salida; no modela relaciones no lineales ni multidimensionales.
- El rendimiento de despliegue y la transferencia a observaciones reales están declarados como no medidos por el autor.
- Las cifras de validación proceden de 4 entradas sintéticas, una muestra demasiado pequeña para inferir generalización.
- Los sesgos conocidos no están documentados; al tratarse de una función sintética sin datos reales, el riesgo de sesgo estadístico es no disponible.
- Riesgo de alucinación: no aplica en sentido de lenguaje, pero el modelo extrapola linealmente sin garantías fuera del rango de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; debe conservarse el aviso de copyright y la licencia.
- La integración con Transformers no está probada y el pipeline no está declarado.
- No dispone de idiomas ni de ventana de contexto en el sentido habitual; cualquier uso como modelo de texto es un error de categoría.
- La documentación indica Python 3.12 como entorno evaluado; otros wrappers de lenguaje quedaron fuera de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-095
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-095/tree/1a419de7b87db9f58dce73c54844e91d7a501b88
- Repositorio fuente coding-adventures (commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
