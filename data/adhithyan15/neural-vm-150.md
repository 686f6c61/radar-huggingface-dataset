# adhithyan15/neural-vm-150

## Resumen

neural-vm-150 es un modelo de regresión afín de una entrada y una salida publicado por adhithyan15 en Hugging Face. No es un modelo de lenguaje ni una red neuronal de gran escala: es un artefacto experimental que aproxima una función sintética conocida, `y = 1.375 * x - 1.125`, dentro de la suite de pruebas Neural Graph VM del proyecto coding-adventures. Recibe un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

Su interés no radica en capacidades generativas, ya que carece por completo de ellas, sino en servir como caso de prueba determinista para validar infraestructura de entrenamiento y serialización: el repositorio demuestra un flujo completo de compilado de grafo, entrenamiento con SGD durante 200 actualizaciones, checkpoint y restauración con reproducibilidad numérica verificada. El modelo almacena únicamente dos coeficientes en formato SafeTensors F64 y su integración con Transformers no ha sido probada.

Con 0 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de desarrollo de código abierto bajo licencia MIT, útil para pruebas de regresión numérica y como referencia de contrato de interfaces Neural VM, no para despliegues de producción generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín de una entrada y una salida (dos coeficientes numéricos); no es un transformer |
| Parámetros totales | No disponible de forma verificada; la model card indica que los pesos contienen dos coeficientes numéricos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; acepta hasta 64 escalares finitos como entradas independientes, no como secuencia contextual |
| Tipos de cuantización | No disponible; pesos en F64 SafeTensors |
| Idiomas soportados | No disponibles (el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín escalar con dos parámetros: peso y sesgo. La ecuación generadora de los datos sintéticos es `y = 1.375 * x + (-1.125)` y la ecuación aprendida es `ŷ = 1.375 * x + (-1.1249999999999991)`, con una diferencia en el sesgo del orden de 1e-15 respecto al valor objetivo. El modelo se ejecuta mediante aritmética escalar directa en el ejemplo de Python proporcionado, sin pila de Transformers.

El entrenamiento se realizó con Python 3.12 sobre las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se crearon el estado de parámetros y del optimizador y se enviaron las filas de entrenamiento del dataset en su orden exacto, con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se ejecutaron 200 actualizaciones con tasa de aprendizaje 0,065. La restauración del checkpoint en el paso 131 y la reproducción de las filas restantes reprodujo el estado final serializado de la VM, y la salida forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. El dataset emparejado contiene el calendario de entrenamiento ordenado y las filas de validación separadas; `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de pesos y el hash del checkpoint nativo.

## Capacidades

- Regresión escalar de una entrada y una salida: aproxima `ŷ = weight * x + bias` para valores finitos de `x`.
- Procesamiento por lotes de hasta 64 escalares finitos en una sola invocación del script de predicción.
- Verificación numérica de precisión: el forward congelado coincide con el cálculo escalar dentro de 1e-12 de error absoluto.
- Reproducibilidad de entrenamiento: restauración de checkpoint y reproducción determinista del estado final.
- Integración con Python 3.12 mediante un script de predicción con dependencias fijadas.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Pruebas de regresión numérica en pipelines de ML: el modelo sirve como oráculo determinista con ecuación conocida para comprobar que una implementación de inferencia produce el resultado esperado dentro de tolerancias de 1e-12.
- Validación de infraestructura de entrenamiento: reproducir las 200 actualizaciones SGD con tasa 0,065 y comprobar que la restauración del checkpoint en el paso 131 regenera el estado final serializado.
- Verificación de serialización SafeTensors F64: comprobar que el ciclo de escritura y lectura de pesos preserva los dos coeficientes con precisión de doble precisión.
- Conformidad de interfaces Neural VM: cualquier wrapper en otro lenguaje puede validarse frente a este modelo para asegurar que expone APIs equivalentes de grafo, entrenamiento y estado respetando el contrato numérico, de cursor de muestras y de checkpoint.
- Calibración de métricas de error: con MAE de 8,8817842e-16 frente a una línea base de media de entrenamiento con MAE de 1,375, sirve para contrastar implementaciones de MAE y comprobar que detectan diferencias de precisión.
- Docencia y demostración de descenso de gradiente: el caso permite ilustrar convergencia de SGD en un problema de dos parámetros con solución analítica conocida y error medible.

## Benchmarks y rendimiento

Los únicos datos publicados son de validación interna sobre 4 entradas sintéticas:

| Métrica | neural-vm-150 | Línea base (media de entrenamiento) |
|---|---|---|
| MAE en validación (4 entradas sintéticas) | 8,8817842e-16 | 1,375 |
| Error absoluto del forward congelado frente a cálculo escalar | <= 1e-12 | No aplica |
| Reproducibilidad tras restaurar checkpoint en paso 131 | Estado final idéntico | No aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no son aplicables a un regresor escalar.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; los pesos son dos coeficientes en F64 (16 bytes) y la inferencia es aritmética escalar en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU con Python 3.12 es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: script Python `predict.py` con dependencias fijadas en `requirements.txt`; la integración con Transformers no ha sido probada; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma medida; por la naturaleza del cálculo (dos operaciones por escalar, hasta 64 escalares por invocación) el coste dominante será el arranque del intérprete de Python.
- El tamaño del repositorio es de 0,0 GB y el recuento de parámetros no está verificado.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresores afines sintéticos publicados como artefactos de prueba de una VM numérica). Como referencia interna del propio repositorio, la línea base de media constante de entrenamiento obtiene un MAE de 1,375 frente al 8,8817842e-16 del modelo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no procesa código ni lenguaje natural y no tiene capacidades multimodales.
- Solo acepta escalares numéricos finitos; el comportamiento con valores no finitos (NaN, infinito) no está documentado.
- El límite de 64 entradas por invocación es una restricción del script de predicción, no una ventana de contexto.
- El rendimiento de despliegue y la transferencia a observaciones reales no han sido medidos; el modelo solo está validado frente a una función sintética conocida.
- La validación se realizó sobre 4 entradas sintéticas, una muestra demasiado pequeña para inferir generalización fuera del dominio sintético.
- La integración con Transformers no ha sido probada; el uso previsto es aritmética escalar directa en Python 3.12.
- Los wrappers en lenguajes distintos de Python quedaron fuera de la evaluación; solo se ejercitó Python 3.12.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución según el archivo `LICENSE` del repositorio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero cualquier uso fuera de la ecuación afín aprendida producirá errores no acotados por la validación publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-150
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-150/tree/be62491aa37105d98aac1020defeceb753c47442
- Código fuente (coding-adventures, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
