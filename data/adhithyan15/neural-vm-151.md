# adhithyan15/neural-vm-151

## Resumen

`neural-vm-151` es un modelo de regresión afín de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una función objetivo sintética conocida, `y = 1.375 * x + (-0.875)`, dentro de la suite de estrés Neural Graph VM del proyecto `coding-adventures`. Recibe un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

El modelo se entrenó con 200 actualizaciones SGD (tasa de aprendizaje 0,08) sobre filas sintéticas ordenadas, y sus dos coeficientes se serializaron en F64 SafeTensors. Su relevancia es como pieza de verificación numérica y de infraestructura de entrenamiento/inferencia (contrato de checkpoint, cursor de muestras y reproducibilidad), no como componente de aplicaciones de IA generativa.

La información disponible no incluye arquitectura de red neuronal convencional, número de parámetros en el sentido habitual de los transformers ni resultados de benchmarks estándar. Transformers no está probado con este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (dos coeficientes: peso y sesgo) sobre Neural VM |
| Parametros totales | No disponible (el repositorio declara dos coeficientes numéricos; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; acepta hasta 64 entradas escalares finitas por ejecución según la model card |
| Tipos de cuantizacion | No disponible; pesos en F64 SafeTensors |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

El modelo implementa una regresión lineal univariante: `ŷ = 1.375 * x + (-0.8749999999999999)`, que reproduce la ecuación generadora `y = 1.375 * x + (-0.875)`. El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se creó el estado de parámetros y optimizador y se enviaron las filas sintéticas exactas en orden con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD; se realizaron 200 actualizaciones con tasa de aprendizaje 0,08.

La verificación de reproducibilidad consistió en restaurar el checkpoint en el paso 148 y reproducir las filas restantes, obteniendo el mismo estado serializado final. La salida forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sintéticas de validación, el MAE fue de 2,77555756e-17, frente a un MAE de 1,375 para la línea base de media constante de entrenamiento. La model card indica que la transferencia a observaciones reales y el rendimiento en despliegue no se han medido.

## Capacidades

- Regresión escalar univariante sobre entradas numéricas finitas: produce `ŷ = peso * x + sesgo`.
- Acepta hasta 64 entradas escalares finitas por ejecución mediante el script de ejemplo.
- Lectura de pesos F64 en SafeTensors y salida de predicciones en JSON con el identificador del modelo.
- Verificación numérica y comprobaciones de regresión sintética dentro de la suite Neural Graph VM.
- Reproducibilidad de entrenamiento: el contrato de cursor de muestras, checkpoint y estado del VM permite replicar el estado final.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Comprobación de regresión numérica en CI: ejecutar `predict.py` con un conjunto fijo de escalares y comparar las salidas con la ecuación esperada dentro de una tolerancia, por ejemplo 1e-12, para detectar cambios en la serialización o en el entorno de ejecución.
- Validación de wrappers de Neural VM en otros lenguajes: usar el modelo y su dataset emparejado como referencia para comprobar que una implementación alternativa de las APIs de grafo, entrenamiento y estado respeta el contrato numérico y de cursor de muestras.
- Pruebas de interoperabilidad de SafeTensors F64: verificar que un pipeline de carga lee correctamente pesos de doble precisión y devuelve predicciones coherentes con la aritmética escalar directa.
- Reproducción de experimentos de entrenamiento: restaurar el checkpoint del paso 148 y reproducir las filas restantes para confirmar que el estado serializado final coincide, útil como prueba de determinismo en infraestructura de training.
- Calibración de métricas de evaluación: emplear el MAE de 2,77555756e-17 frente a la línea base de 1,375 como caso de prueba para validar el cálculo de métricas y la gestión de conjuntos de validación separados.
- Docencia y demostración de descenso de gradiente: ilustrar con un caso de dos parámetros el ciclo de predicción, error cuadrático, acumulación de gradientes y actualización SGD con una tasa de aprendizaje concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de evaluación son los de la model card:

| Metrica | Valor |
|---|---|
| MAE en validación (4 entradas sintéticas) | 2,77555756e-17 |
| MAE de la línea base de media constante de entrenamiento | 1,375 |
| Error absoluto frente al cálculo escalar (forward congelado) | <= 1e-12 |
| Actualizaciones de entrenamiento | 200 |
| Tasa de aprendizaje | 0,08 |
| Checkpoint verificado | Paso 148 |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son dos coeficientes en F64, por lo que la inferencia es viable en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU; cualquier CPU capaz de ejecutar Python 3.12 es suficiente.
- Cabe en cualquier GPU consumer (y en entornos sin GPU), dado el tamaño declarado del repositorio.
- Opciones de despliegue: el script `predict.py` incluido, con Python 3.12 y la dependencia fijada en `requirements.txt`. No hay integración probada con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un regresor escalar.
- Latencia y throughput: no disponibles; la model card no publica mediciones de despliegue.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresores afines sintéticos sobre Neural VM).

## Limitaciones y advertencias

- Modelo puramente sintético: aproxima una única función afín conocida; no generaliza a datos reales ni a funciones no lineales.
- La transferencia a observaciones reales y el rendimiento en despliegue no se han medido.
- La integración con Transformers no está probada.
- Los wrappers en lenguajes distintos de Python 3.12 quedan fuera de la evaluación realizada; solo se ejercitó Python 3.12.
- Entrada restringida a escalares numéricos finitos, con un máximo de 64 por ejecución según la model card; no hay gestión de contexto lingüístico.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el modelo no procesa texto.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright y la atribución según el archivo `LICENSE`.
- Los datos de parámetros y de tamaño de pesos no están verificados; no deben inferirse capacidades de cómputo a partir del recuento de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-151
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-151/tree/e783d42c16266a68f655b6dbffbfec994a5b48ca
- Repositorio fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
