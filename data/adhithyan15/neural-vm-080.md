# adhithyan15/neural-vm-080

## Resumen

`neural-vm-080` es un modelo de regresión afín muy pequeño (dos coeficientes numéricos) publicado por el autor `adhithyan15` en Hugging Face. No es un modelo de lenguaje: aproxima una función sintética conocida, `y = -0.375 * x + (-1.125)`, dentro de la suite de pruebas `coding-adventures` Neural Graph VM. Acepta un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

Su relevancia es instrumental: sirve como caso de prueba controlado para validar grafos de entrenamiento, serialización de estado, checkpoints y precisión numérica de una implementación de Neural VM. El modelo no está destinado a inferencia sobre datos reales, sino a comprobaciones de regresión sintética y numérica.

El repositorio ocupa 0,0 GB y contiene pesos en SafeTensors en formato F64. El autor advierte explícitamente de que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (una entrada, una salida); no es un transformer |
| Parámetros totales | 2 coeficientes numéricos (peso y sesgo); alcance del recuento sin verificar |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; acepta hasta 64 entradas escalares finitas por ejecución |
| Tipos de cuantización | no disponible; pesos almacenados en F64 |
| Idiomas soportados | no disponible (modelo numérico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín de una sola variable: `ŷ = weight * x + bias`. Los pesos serializados contienen dos coeficientes numéricos. La ecuación aprendida es `ŷ = -0.3749999719433485 * x + (-1.1249998547770508)`, frente a la ecuación generadora `y = -0.375 * x + (-1.125)`.

El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se crearon los estados de parámetros y optimizador, y se enviaron las filas de entrenamiento en orden exacto con un ID de secuencia fijo y un cursor de muestra basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,035. Restaurar el checkpoint en el paso 48 y reproducir las filas restantes reprodujo el estado final serializado del VM. La salida forward congelada coincidió con el cálculo escalar con un error absoluto inferior a 1e-12.

En 4 entradas sintéticas de validación, el MAE fue 1,45222949e-07, frente a un MAE de 0,375 para la línea base de media constante del entrenamiento.

## Capacidades

- Regresión escalar de una entrada y una salida sobre valores numéricos finitos.
- Evaluación de hasta 64 entradas escalares por ejecución mediante el script de ejemplo.
- Lectura de pesos F64 en SafeTensors y devolución de predicciones en JSON con el ID del modelo.
- Verificación numérica de precisión frente a un cálculo escalar de referencia.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling ni capacidades de agente.
- No dispone de capacidades multilingües ni de modo de razonamiento.

## Casos de uso

- Validación de implementaciones de Neural VM: el modelo permite comprobar que un wrapper reproduce el grafo, el entrenamiento y las APIs de estado con el mismo contrato numérico, de cursor de muestra y de checkpoint.
- Pruebas de regresión numérica en CI: se pueden comparar las predicciones del modelo con la ecuación generadora para detectar desviaciones en precisión F64.
- Verificación de serialización y carga de SafeTensors: el repositorio sirve para comprobar que un pipeline lee correctamente dos coeficientes F64 y produce salidas coherentes.
- Reproducibilidad de checkpoints: restaurar el estado en el paso 48 y reejecutar las filas restantes permite validar que el entrenamiento es determinista.
- Pruebas de wrappers en otros lenguajes: cualquier implementación que exponga APIs equivalentes de grafo, entrenamiento y estado puede ejecutar el mismo flujo y compararse con los resultados de Python 3.12.
- Benchmark de línea base para regresores triviales: el MAE de 1,45222949e-07 frente al 0,375 de la media constante sirve como referencia mínima en experimentos de regresión sintética.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| MAE en 4 entradas sintéticas de validación | 1,45222949e-07 |
| MAE de la línea base de media constante | 0,375 |
| Error absoluto máximo del forward congelado frente a cálculo escalar | menos de 1e-12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son dos coeficientes F64.
- GPU recomendadas: no aplica; la inferencia es aritmética escalar y puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer, aunque no requiere GPU.
- Opciones de despliegue: script de Python con el ejemplo `predict.py`; la integración con Transformers no está probada. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento en despliegue no se ha medido.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada; el modelo es un caso de prueba sintético de dos coeficientes, no un modelo de lenguaje ni un regresor entrenado con datos reales.

## Limitaciones y advertencias

- Solo acepta entradas escalares finitas; el comportamiento con valores no finitos o fuera del dominio sintético no está documentado.
- El rendimiento en despliegue y la transferencia a observaciones reales no se han medido.
- La integración con Transformers no está probada.
- El entrenamiento y la validación se ejercieron únicamente con Python 3.12; otros wrappers de lenguaje quedaron fuera de la evaluación.
- El alcance del recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero el modelo no está pensado para producción sobre datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-080
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-080/tree/c82cb5a229c07a305472aeca38f6932c8e787c71
- Código fuente (coding-adventures, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
