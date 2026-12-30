# adhithyan15/neural-vm-014

## Resumen

neural-vm-014 es un regresor afín de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una función sintética conocida, `y = -2.125 * x + (-0.125)`, dentro de la suite de pruebas de estrés Neural Graph VM del proyecto `coding-adventures`. Acepta un escalar numérico finito `x` y devuelve un escalar finito `ŷ` calculado como `ŷ = weight * x + bias`.

Su relevancia es exclusivamente instrumental: sirve como caso de regresión numérica y comprobación de flujos de entrenamiento, serialización y checkpoint en una máquina virtual de grafos neuronales. El modelo almacena dos coeficientes numéricos en SafeTensors (F64) y su ciclo de entrenamiento consistió en 200 actualizaciones SGD sobre un conjunto sintético ordenado.

No hay evidencia de capacidades de generación de texto, razonamiento, código ni multilingüismo. El propio autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (una entrada, una salida); modelo lineal de dos coeficientes |
| Parámetros totales | Dos coeficientes numéricos (peso y sesgo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; acepta hasta 64 escalares finitos por invocación |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo numérico) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín escalar de dos parámetros: un peso y un sesgo. La ecuación generadora es `y = -2.125 * x + (-0.125)` y la ecuación aprendida es `ŷ = -2.1250000000000004 * x + (-0.12499999999999956)`. Los pesos se serializan en SafeTensors en precisión F64 y el ejemplo de Python realiza aritmética escalar directa; la integración con Transformers no está probada.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se crearon el estado de parámetros y del optimizador y se enviaron las filas ordenadas exactas del dataset con un ID de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,065. Restaurar el checkpoint en el paso 156 y reproducir las filas restantes reprodujo el estado final serializado de la VM. La salida congelada de la VM coincidió con el cálculo escalar con un error absoluto inferior a 1e-12.

## Capacidades

- Regresión numérica escalar de una entrada y una salida.
- Aproximación de una función afín sintética conocida.
- Procesamiento de hasta 64 escalares finitos por invocación mediante el script de ejemplo.
- Comprobación de contratos de checkpoint y reproducibilidad de estados de la VM.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio ni capacidades multilingües.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Verificación de regresiones numéricas en CI: el modelo devuelve `ŷ = weight * x + bias` con un error absoluto inferior a 1e-12 frente al cálculo escalar, por lo que puede usarse como prueba de referencia en pipelines de integración continua del proyecto Neural VM.
- Validación de serialización SafeTensors en F64: cargar los dos coeficientes y comprobar que la precisión de doble precisión se preserva tras el ciclo de guardado y carga.
- Prueba de reproducibilidad de checkpoints: restaurar el estado en el paso 156 y reproducir las filas restantes del dataset para confirmar que el estado final coincide bit a bit con el serializado.
- Benchmark de infraestructura de entrenamiento: ejecutar las 200 actualizaciones SGD con tasa 0,065 sobre las filas ordenadas del dataset para medir el coste de compilación y ejecución de grafos escalares en Neural VM.
- Docencia y demostración de SGD: el caso permite ilustrar descenso de gradiente, acumulación de gradientes y actualización de parámetros con un objetivo analítico conocido.
- Comprobación de cursores de muestras y contratos de API: usar un ID de secuencia fijo y un cursor basado en cero para validar que un wrapper de otro lenguaje respeta el orden exacto del dataset.
- Generación automática de casos de prueba sintéticos: partir de la ecuación generadora conocida y comparar con las predicciones del modelo en un rango de valores finitos.

## Benchmarks y rendimiento

| Métrica | neural-vm-014 | Línea base (media constante de entrenamiento) |
|---|---|---|
| MAE en validación (4 entradas sintéticas) | 6,66133815e-16 | 2,125 |
| Error absoluto frente al cálculo escalar de la VM congelada | Inferior a 1e-12 | No disponible |
| Reproducción tras restaurar checkpoint en paso 156 | Reproducida | No aplica |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas anteriores. El rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Requisitos de hardware

- VRAM estimada: despreciable; el modelo consta de dos coeficientes F64 (menos de 16 bytes de pesos).
- GPU recomendadas: no es necesaria GPU; el cálculo es aritmética escalar directa en CPU.
- Cabe en cualquier GPU de consumo y en CPU sin requisitos específicos.
- Opciones de despliegue: el autor proporciona `predict.py` para Python 3.12 con dependencias fijadas en `requirements.txt`; la integración con vLLM, llama.cpp, Ollama o TGI no está disponible ni tiene sentido para este modelo.
- Latencia y throughput: no disponibles; la ejecución se limita a evaluar `y = weight * x + bias` sobre hasta 64 escalares por invocación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-014 | Regresor afín sintético | 2 coeficientes | No aplica (hasta 64 escalares) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican modelos comparables documentados en la información disponible; la suite Neural Graph VM de `coding-adventures` constituye el contexto de referencia.

## Limitaciones y advertencias

- El modelo únicamente aproxima la función sintética `y = -2.125 * x + (-0.125)` y no generaliza a datos reales; la transferencia a observaciones reales no se ha medido.
- Acepta un máximo de 64 escalares finitos por invocación y solo entradas numéricas finitas.
- La integración con Transformers no está probada.
- Se requiere Python 3.12 con las dependencias fijadas para ejecutar el ejemplo de predicción.
- El alcance del recuento de parámetros no está verificado en el repositorio, que ocupa 0.0 GB.
- No se han publicado datos sobre sesgos, alucinación, idiomas ni rendimiento en producción.
- La licencia MIT permite uso comercial, pero la utilidad real del artefacto fuera de la suite de pruebas es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-014
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-014/tree/08c68946ec20ddfd767bde3cbff676a4500e1df1
- Repositorio fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
