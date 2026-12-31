# adhithyan15/neural-vm-164

## Resumen

`neural-vm-164` es un modelo de regresión afín de una entrada y una salida publicado por adhithyan15 dentro de la suite de estrés `coding-adventures` Neural Graph VM. No es un modelo de lenguaje: aproxima una función sintética conocida, `y = 1.625 * x + (-0.125)`, a partir de escalares numéricos finitos, devolviendo una estimación escalar `ŷ`.

El modelo se distribuye como un repositorio mínimo con pesos en SafeTensors (precisión F64) que contienen dos coeficientes numéricos: peso y sesgo. El entrenamiento se realizó mediante 200 actualizaciones SGD con tasa de aprendizaje 0,035 sobre un conjunto sintético ordenado, alcanzando un error absoluto medio de 7,457e-09 en 4 entradas de validación frente y una línea base de la media de entrenamiento con MAE 1,625.

Su relevancia es limitada fuera del ámbito de pruebas: sirve como caso de control reproducible para validar interfaces de compilación de grafos, gestión de estado del optimizador, reanudación desde checkpoint y serialización de pesos en un VM numérico. No está pensado para inferencia en lenguaje natural ni para datos reales; el propio autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (dos parámetros: peso y sesgo); no es una red neuronal profunda ni un transformer |
| Parámetros totales | 2 coeficientes numéricos (el repositorio no publica un recuento formal) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta hasta 64 escalares finitos por invocación según el script de ejemplo) |
| Tipos de cuantización | No disponible; los pesos se almacenan en F64 SafeTensors |
| Idiomas soportados | No disponible (modelo numérico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín de una dimensión: `ŷ = w * x + b`. Los pesos serializados contienen exactamente dos coeficientes, con valores aprendidos `w = 1,6249999995603672` y `b = -0,12499999254272771`, frente a la ecuación generadora `y = 1,625 * x + (-0,125)`. El modelo no emplea atención, capas convolucionales ni mecanismos de mezcla; el cálculo en la inferencia de ejemplo es aritmética escalar directa.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas de Neural VM: compilación del grafo escalar de entrenamiento, creación del estado de parámetros y del optimizador, y envío de las filas de entrenamiento en su orden exacto con un identificador de secuencia fijo y un cursor de muestra basado en cero. En cada paso se evaluó la predicción previa a la actualización y el error cuadrático, se acumularon gradientes y se aplicó una actualización SGD. Fueron 200 actualizaciones con tasa de aprendizaje 0,035. Se verificó que restaurar el checkpoint en el paso 123 y reproducir las filas restantes genera el mismo estado final serializado, y que la salida congelada del forward coincide con el cálculo escalar en menos de 1e-12 de error absoluto. El dataset de entrenamiento y validación está enlazado en el repositorio (fila `datasets/adhithyan15/neural-vm-164`), y `config.json` registra identidad del dataset, hiperparámetros, revisión de origen, hash de pesos y hash del checkpoint nativo.

## Capacidades

- Regresión numérica escalar de una entrada y una salida para funciones afines sintéticas.
- Evaluación determinista por lotes de hasta 64 escalares finitos en el script de ejemplo.
- Comprobaciones de regresión numérica y de reproducibilidad de checkpoints en el VM Neural Graph.
- Reproducción exacta del estado serializado tras restaurar un checkpoint intermedio.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión ni audio.
- No dispone de tool calling, function calling, agentes ni cadenas de razonamiento en varios pasos.
- No dispone de capacidades multilingües ni de modo de pensamiento.

## Casos de uso

- Validación de pipelines de entrenamiento en un VM numérico: se usa como caso de control con ecuación objetivo conocida para verificar que la compilación de grafos, la acumulación de gradientes y las actualizaciones SGD producen el resultado esperado.
- Pruebas de reanudación desde checkpoint: el contrato documentado (restaurar en el paso 123 y reproducir las filas restantes genera el mismo estado) permite comprobar la persistencia del cursor de muestras y del estado del optimizador.
- Comprobación de serialización SafeTensors F64: el modelo sirve para verificar que un loader lee y escribe dos coeficientes con pérdida despreciable (diferencia frente a la ecuación objetivo inferior a 1e-9).
- Test de regresión numérica en CI: comparar la salida de `ŷ = w * x + b` con la ecuación generadora en un rango acotado de `x` permite detectar cambios no intencionados en wrappers de carga o en la aritmética escalar.
- Verificación de wrappers multi-lenguaje: el autor indica que el flujo puede replicarse en cualquier lenguaje que exponga APIs equivalentes de grafo, entrenamiento y estado; el modelo actúa como referencia de paridad numérica entre implementaciones.
- Prueba de contrato de inferencia por lotes: el límite de 64 escalares finitos y la devolución conjunta del ID del modelo con las predicciones en JSON permiten validar el formato de respuesta de un endpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica registrada es de validación numérica: MAE de 7,45727219e-09 sobre 4 entradas sintéticas, frente a MAE 1,625 de la línea base constante basada en la media de entrenamiento. La salida del forward congelado frente al cálculo escalar difiere en menos de 1e-12 en error absoluto.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son dos valores F64, por lo que el cálculo se ejecuta en CPU sin requisitos apreciables.
- GPU recomendadas: no aplica; el script de ejemplo realiza aritmética escalar directa.
- Cabe en cualquier GPU consumer y, de hecho, en CPU; no existe ventaja medible en aceleración por GPU para este modelo.
- Opciones de despliegue: el flujo documentado es `python -I -B predict.py` con Python 3.12 y `requirements.txt`; la integración con Transformers no está probada. No hay indicios de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones de rendimiento en despliegue. El cuello de botella relevante es la carga del SafeTensors F64 y la validación de los escalares de entrada, no el cálculo.

## Comparativa con modelos similares

No disponible. El repositorio no referencia alternativas de la misma categoría y la información proporcionada no incluye modelos comparables.

## Limitaciones y advertencias

- Solo modela una función afín de una dimensión; cualquier entrada fuera del dominio sintético para el que se entrenó queda sin validar.
- El autor indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.
- Las entradas deben ser escalares numéricos finitos; el script de ejemplo fija un máximo de 64 valores por invocación.
- Validación extremadamente reducida: 4 entradas sintéticas, lo que no permite estimar comportamiento fuera de la distribución objetivo.
- No dispone de tokenizador, capacidades lingüísticas ni de generación; no debe usarse en tareas de texto.
- La integración con Transformers está sin probar; el flujo documentado depende de Python 3.12 y de los wrappers de Neural VM.
- La licencia MIT permite uso comercial y modificación, con la única obligación de mantener el aviso de copyright y la atribución indicada en `LICENSE`.
- No procede evaluar sesgos sociales ni alucinación semántica, aunque se debe asumir error numérico acotado por la precisión F64 del formato de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-164
- Dataset aparejado (entrenamiento y validación): https://huggingface.co/datasets/adhithyan15/neural-vm-164/tree/5c5646c0765e02a72982fb24cda6e81e336e5342
- Código fuente (commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
