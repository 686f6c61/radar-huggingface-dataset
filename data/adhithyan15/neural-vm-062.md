# adhithyan15/neural-vm-062

## Resumen

neural-vm-062 es un modelo de regresión afín muy pequeño desarrollado por adhithyan15 dentro de la suite de pruebas de estrés Neural Graph VM del proyecto `coding-adventures`. No es un modelo de lenguaje: se trata de un regresor escalar de una entrada y una salida que aproxima una función sintética conocida, `y = -0.875 * x + (-0.625)`, a partir de observaciones generadas por ese mismo generador.

El objetivo es validar la infraestructura de entrenamiento e inferencia del Neural Graph VM: compilar un grafo escalar, ejecutar descenso de gradiente estocástico (SGD) durante 200 pasos con tasa de aprendizaje 0.065, serializar el estado y comprobar la reproducibilidad al restaurar el checkpoint en el paso 111. El resultado aprendido reproduce los coeficientes con una precisión de aproximadamente 16 dígitos significativos.

Es relevante únicamente como prueba de integración y verificación numérica de frameworks, no como componente de sistemas de producción. El propio autor advierte de que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (dos coeficientes: peso y sesgo); no es un transformer ni un MoE |
| Parametros totales | Dos coeficientes numéricos (peso y sesgo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; acepta hasta 64 entradas escalares finitas por invocación |
| Tipos de cuantizacion | No disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | No disponible (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un grafo computacional escalar de dos parámetros que implementa `ŷ = weight * x + bias`. El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas del Neural VM: compilación del grafo de entrenamiento escalar, creación del estado de parámetros y optimizador, y envío de las filas exactas y ordenadas del conjunto de datos con un identificador de secuencia fijo y un cursor de muestra basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD, durante 200 pasos con tasa de aprendizaje 0.065.

La ecuación generadora es `y = -0.875 * x + (-0.625)` y la ecuación aprendida es `ŷ = -0.8749999999999998 * x + (-0.6249999999999997)`. Restaurar el checkpoint en el paso 111 y reproducir las filas restantes reprodujo el estado final serializado de la VM. La salida de la pasada congelada del VM coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación, el MAE fue 4,16333634e-16, frente a un MAE de 0,875 para la línea base de media constante del entrenamiento.

## Capacidades

- Regresión escalar de una entrada y una salida: acepta hasta 64 valores numéricos finitos y devuelve una estimación escalar finita por cada uno.
- Aproximación de una función afín sintética con precisión de doble precisión (F64).
- Ejecución mediante el script `predict.py`, que lee SafeTensors F64 y devuelve el ID del modelo y predicciones JSON de `y = weight * x + bias`.
- Verificación numérica reproducible: restauración de checkpoints y comparación de estados.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio ni llamada a herramientas.
- No dispone de capacidades multilingües ni de agentes.

## Casos de uso

- Prueba de integración del framework Neural VM: compilar el grafo, entrenar 200 pasos SGD y comprobar que la ecuación aprendida coincide con la generadora dentro de 1e-12 de error absoluto.
- Verificación de reproducibilidad de checkpoints: restaurar el estado en el paso 111 y confirmar que reproducir las filas restantes produce exactamente el estado serializado final.
- Regresión numérica de referencia en CI: usar el MAE de 4,16e-16 sobre las 4 filas de validación como umbral regresivo para detectar cambios en el numérico del framework.
- Validación de serialización SafeTensors F64: comprobar que los dos coeficientes se escriben, leen y evalúan con precisión de doble precisión.
- Prueba de paridad entre lenguajes: usar el contrato de API (grafo, entrenamiento y estado de la VM) para validar wrappers equivalentes en distintos lenguajes frente a la ejecución de referencia en Python 3.12.
- Evaluación de la línea base frente a un modelo constante: comparar el MAE del regresor (4,16e-16) con el de la media del conjunto de entrenamiento (0,875) como test de que el bucle de entrenamiento aprende algo no trivial.
- Banco de pruebas para curvas de aprendizaje: variar la tasa de aprendizaje (0,065 en la ejecución de referencia) o el número de pasos y medir el MAE de validación.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MAE en validacion (4 entradas sinteticas) | 4,16333634e-16 |
| MAE de la linea base (media constante del entrenamiento) | 0,875 |
| Error absoluto de la salida congelada frente al calculo escalar | Menor que 1e-12 |
| Reproducibilidad al restaurar checkpoint en el paso 111 | Reproducida exactamente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no son de aplicacion a un regresor escalar.

## Requisitos de hardware

- No se proporcionan estimaciones de VRAM en la informacion disponible; el modelo consta de dos coeficientes F64 y no infiero tamaño de pesos a partir del recuento de parámetros.
- Ejecuta en CPU: el script `predict.py` usa aritmética escalar directa y Python 3.12.
- GPU recomendadas: no disponible; no se requiere acelerador.
- Opciones de despliegue: script `predict.py` con `requirements.txt` fijado; la integración con Transformers no está probada. No hay indicios de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-062 | Dos coeficientes (afín escalar) | No aplica (hasta 64 entradas) | MAE 4,16e-16 en 4 filas sintéticas | MIT | Hugging Face (0 descargas) |
| Baseline de media constante | Un coeficiente | No aplica | MAE 0,875 en el mismo conjunto | No disponible | Referencia del propio autor |
| Otros modelos Neural VM de la suite | No disponible | No disponible | No disponible | MIT (según atribución del autor) | Repositorio `coding-adventures` |
| Regresor afín convencional (scikit-learn, NumPy) | Dos coeficientes | No aplica | No disponible en esta información | Distintas según implementación | Amplia |

No dispongo de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo modela una función afín sintética de una variable; no generaliza a distribuciones reales y el autor declara que la transferencia a observaciones reales no se ha medido.
- El rendimiento en despliegue no está medido: no hay cifras de latencia ni throughput.
- La integración con Transformers está sin probar; el uso documentado es el script `predict.py`.
- Acepta como máximo 64 entradas escalares finitas por invocación; los valores no finitos y fuera de rango no están contemplados en la documentación.
- No hay datos sobre sesgos, idiomas ni riesgo de alucinación porque el modelo no procesa lenguaje natural.
- Licencia MIT: permite uso comercial con atribución según el archivo `LICENSE` del repositorio.
- El tamaño del repositorio es 0,0 GB y el modelo no tiene descargas ni likes; no existe validación independiente de los resultados.
- El alcance del recuento de parámetros no está verificado y no debe inferirse tamaño ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-062
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-062/tree/5aee29b71b190662eeaad5fbbcbb8d7ac9ce4712
- Repositorio fuente (commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
