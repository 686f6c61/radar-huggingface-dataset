# adhithyan15/neural-vm-085

## Resumen

neural-vm-085 es un regresor afín de una entrada y una salida publicado por adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una función objetivo sintética y conocida (`y = -0.375 · x + 0.125`) dentro de la suite de pruebas de estrés Neural Graph VM del proyecto `coding-adventures`. Acepta un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

Su relevancia es exclusivamente de verificación: sirve como caso de control reproducible para comprobar que una implementación de Neural VM (grafo de entrenamiento, gestión de estado del optimizador, cursor de muestras y contrato de checkpoint) reproduce resultados numéricos de forma determinista. El modelo almacena únicamente dos coeficientes (peso y sesgo) en SafeTensors con precisión F64, por lo que no debe interpretarse como un modelo con arquitectura transformer ni con parámetros en el sentido habitual de los LLM.

El entrenamiento se realizó con 200 actualizaciones SGD (learning rate 0.05) sobre filas sintéticas ordenadas y un checkpoint restaurado en el paso 133 que reprodujo el estado final serializado. La validación sobre 4 entradas sintéticas arrojó un MAE de 9,50572954e-12 frente a 0,375 del baseline de media constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar de una entrada y una salida (no es un transformer; aproxima `y = weight * x + bias`) |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo) en F64; el recuento de parámetros del repo no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; acepta hasta 64 entradas escalares finitas por invocación del script de ejemplo |
| Tipos de cuantizacion | No disponible (pesos en F64 SafeTensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo numérico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín de un solo input y un solo output, implementado como grafo escalar dentro de las interfaces públicas de Neural VM. El objetivo sintético es `y = -0.375 * x + 0.125` y la ecuación aprendida es `ŷ = -0.3750000000028083 * x + 0.12499999999049427`, con una diferencia respecto a los coeficientes objetivo del orden de 1e-12.

El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas de Neural VM: compilación del grafo escalar de entrenamiento, creación del estado de parámetros y del optimizador, y envío de las filas de entrenamiento en su orden exacto con un ID de secuencia fijo y cursor de muestras base cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD, con 200 actualizaciones y learning rate 0.05. Restaurar el checkpoint en el paso 133 y reproducir las filas restantes reprodujo el estado final serializado del VM. La salida forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. No se documenta uso de RLHF, DPO ni datos reales.

## Capacidades

- Regresión escalar sintética: dado un `x` finito, devuelve `ŷ = weight * x + bias` con precisión F64.
- Verificación numérica de implementaciones de Neural VM: permite comprobar forward, acumulación de gradientes, pasos SGD y restauración de checkpoints.
- Reproducibilidad determinista del estado serializado tras restaurar el checkpoint del paso 133.
- Procesamiento por lotes de hasta 64 entradas escalares finitas mediante el script `predict.py`.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Pruebas de regresión numérica en CI: ejecutar el modelo sobre las 4 entradas de validación sintética y comparar el MAE (9,50572954e-12) con un umbral fijo para detectar regresiones en el código de Neural VM.
- Validación de contrato de checkpoint: entrenar 133 pasos, serializar el estado, restaurar y completar los 67 pasos restantes para verificar que el estado final coincide bit a bit con el serializado de referencia.
- Verificación de wrappers en otros lenguajes: cualquier wrapper que exponga APIs equivalentes de grafo, entrenamiento y estado de Neural VM puede usar este modelo como caso de prueba de paridad numérica frente a la implementación de referencia en Python 3.12.
- Comprobación de precisión F64 en pipelines de SafeTensors: cargar los dos coeficientes y contrastar la lectura frente al cálculo escalar directo, con tolerancia de 1e-12.
- Benchmark de baseline frente a modelos entrenados: usar el baseline de media constante (MAE 0,375) y este regresor (MAE 9,50572954e-12) como cotas inferior y superior en experimentos de regresión sintética.
- Suite de estrés de Neural Graph VM: ejecutar el modelo como uno de los casos de la suite `coding-adventures` para validar el orden exacto de filas, el cursor de muestras y la gestión de IDs de secuencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE en validación (4 entradas sintéticas) | 9,50572954e-12 |
| MAE del baseline de media constante | 0,375 |
| Error absoluto máximo del forward congelado frente a cálculo escalar | 1e-12 |
| Diferencia del coeficiente de peso aprendido frente al objetivo | ≈ 2,8e-12 |
| Diferencia del sesgo aprendido frente al objetivo | ≈ 9,5e-12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra; los pesos son dos escalares F64, por lo que la huella de memoria es despreciable (el tamaño del repositorio se reporta como 0.0 GB).
- GPU recomendadas: no aplica; el modelo funciona en CPU con Python 3.12 y la dependencia fijada en `requirements.txt`.
- Cabe en cualquier GPU consumer y en CPU sin requisitos relevantes.
- Opciones de despliegue: el script `predict.py` incluido (`python -I -B predict.py -1.5 0.5 1.5`); la integración con Transformers no está probada; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados de la misma categoría (regresores afines escalares de dos coeficientes para suites de verificación de máquinas virtuales de grafos neuronales) en la información proporcionada.

## Limitaciones y advertencias

- Modelo sintético de juguete: aproxima una única función lineal conocida; no generaliza a datos reales, distribuciones distintas ni entradas fuera del dominio escalar finito.
- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgo y el entrenamiento es puramente sintético.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero el modelo no valida la semántica de las entradas; solo comprueba que sean escalares finitos.
- Limitaciones de contexto e idioma: el modelo no procesa texto ni tiene ventana de contexto; el límite de 64 entradas escalares corresponde al script de ejemplo, no a una restricción de arquitectura documentada.
- Restricciones de licencia: MIT, con atribución según el archivo `LICENSE`; no se documentan restricciones adicionales para uso comercial.
- Caveats para producción: el autor declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido; los wrappers en lenguajes distintos de Python 3.12 quedaron fuera de la evaluación; la integración con Transformers no está probada; el recuento de parámetros del repo no está verificado.
- No debe usarse como estimador de VRAM ni de tamaño de pesos a partir del recuento de parámetros del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-085
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-085/tree/12965bd0621be658d62a5da1a3e16ce5a662fdcc
- Repositorio fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
