# adhithyan15/neural-vm-054

## Resumen
`neural-vm-054` es un modelo de regresión afín de un único escalar de entrada y un único escalar de salida, publicado por adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima un objetivo sintético conocido dentro del conjunto de pruebas de estrés Neural Graph VM del proyecto `coding-adventures`. Su función es puramente numérica: recibe un escalar finito `x` y devuelve una estimación escalar finita `ŷ`.

El modelo se almacena en SafeTensors con dos coeficientes numéricos y se carga como F64. Su interés es el de una pieza de verificación reproducible para pipelines de training/inferencia de bajo nivel: demuestra la trazabilidad de un entrenamiento con 200 actualizaciones SGD, checkpoint y replay deterministas. No aporta capacidades generativas, de visión, de diálogo ni de razonamiento.

La relevancia actual es limitada y acotada a validación sintética: permite comprobar consistencia numérica y reproducibilidad de una pila de VM/Graph sin depender de grandes modelos. Las métricas de esfuerzo en producción y la transferencia a observaciones reales no están medidas por el autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de regresión afín de un escalar por entrada y salida (`y = weight * x + bias`); no es un transformer ni un modelo de lenguaje |
| Parametros totales | Dos coeficientes numéricos (peso y sesgo); recuento de parámetros no verificado por Hugging Face |
| Parametros activos | No aplica; no es MoE |
| Longitud de contexto | No aplica; entrada de un único valor escalar, hasta 64 entradas escalares finitas por script de inferencia |
| Tipos de cuantizacion | No disponible; los pesos se leen como F64 SafeTensors |
| Idiomas soportados | No disponibles; no es un modelo de lenguaje |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento
La arquitectura es un regresor afín de un único input y output: `y = weight * x + bias`. El objetivo sintético de entrenamiento es `y = -1.125 * x + (-0.125)`, y la ecuación aprendida es `ŷ = -1.125 * x + (-0.12500000000000014)`. El repositorio contiene dos coeficientes numéricos y la inferencia del ejemplo de Python usa aritmética escalar directa; la integración con Transformers está sin probar.

El entrenamiento se realizó desde Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se creó el estado de parámetros y optimizador y se enviaron las filas ordenadas exactas del dataset con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con learning rate 0,065. La restauración del checkpoint en el paso 98 y el replay de las filas restantes reprodujeron el estado final serializado de la VM. La salida de la VM congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12.

En 4 entradas sintéticas de validación, el MAE fue 1,66533454e-16, frente a un MAE de línea base con la media constante de entrenamiento de 1,125. El dataset emparejado contiene el calendario de entrenamiento ordenado exacto y filas de validación separadas. `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de pesos y el hash del checkpoint nativo.

## Capacidades
- Regresión numérica escalar de una entrada y una salida: calcula `ŷ = weight * x + bias` para valores escalares finitos.
- Validación sintética de pipelines de entrenamiento, checkpointing y replay determinista.
- Comprobación de consistencia numérica frente a un cálculo escalar de referencia (tolerancia 1e-12 en la evaluación reportada).
- Procesamiento de hasta 64 entradas escalares finitas mediante el script de inferencia incluido.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión ni audio.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües porque no procesa lenguaje natural.

## Casos de uso
- Pruebas de regresión numérica en CI: ejecutar el modelo sobre entradas escalares fijas y comparar la salida con el cálculo de referencia para detectar derivas de precisión en la pila de VM.
- Validación de reproducibilidad de entrenamiento: restaurar el checkpoint en el paso 98, replicar las filas restantes con el mismo cursor de muestras y comprobar que el estado serializado coincide.
- Verificación de interoperabilidad de wrappers: ejecutar el mismo workflow desde distintos lenguajes y comprobar que se respeta el contrato de grafo, entrenamiento y estado de Neural VM.
- Test de humo de carga de SafeTensors F64: comprobar que el pipeline de lectura de pesos devuelve los dos coeficientes y que la aritmética escalar produce resultados finitos.
- Benchmark de precisión frente a línea base: comparar el MAE del modelo (1,66533454e-16) con el de una línea base de media constante (1,125) sobre las 4 entradas de validación.
- Generación de datasets sintéticos controlados: usar la ecuación conocida `y = -1.125 * x + (-0.125)` como referencia para crear casos de prueba numéricos con error medible.
- Comprobación de límites de entrada: alimentar hasta 64 escalares finitos y verificar el comportamiento con valores grandes o muy pequeños dentro del rango F64.

## Benchmarks y rendimiento
| Metrica | Resultado |
|---|---|
| MAE en 4 entradas sintéticas de validación | 1,66533454e-16 |
| MAE de línea base (media constante de entrenamiento) | 1,125 |
| Error absoluto máximo frente a cálculo escalar (VM congelada) | 1e-12 |
| Actualizaciones de entrenamiento | 200 |
| Learning rate | 0,065 |
| Consistencia de replay desde el paso 98 | Reprodujo el estado final serializado de la VM |

No se han publicado resultados de benchmarks de lenguaje, razonamiento o código; el modelo no pertenece a esa categoría.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; el modelo contiene dos coeficientes y la aritmética es escalar en CPU.
- GPU recomendadas: no aplica; no se requiere GPU. El ejemplo de carga y predicción se ejecuta en Python 3.12 con SafeTensors F64.
- Cabe en cualquier hardware consumer y en CPU; el repositorio indica un tamaño de 0,0 GB.
- Opciones de despliegue: script Python `predict.py` incluido; vLLM, llama.cpp, Ollama y TGI no son aplicables porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. La ejecución procesa hasta 64 entradas escalares por invocación y devuelve el ID del modelo y predicciones JSON.
- Dependencias: Python 3.12 y el fichero `requirements.txt` con la dependencia fijada.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresores afines escalares de una VM sintética).

## Limitaciones y advertencias
- Alcance estrictamente sintético: el propio autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no están medidos.
- Solo admite un escalar finito de entrada; no procesa texto, imágenes, audio ni secuencias.
- El tag `regression` y la ecuación aprendida fijan el comportamiento a la función objetivo; no hay capacidad de generalización fuera de ese dominio.
- La integración con Transformers no está probada; el uso previsto es mediante el script de Python o un wrapper equivalente.
- El contrato de entrenamiento depende de un orden exacto de filas, un identificador de secuencia fijo y un cursor de muestras basado en cero; alterarlos invalida la reproducibilidad del checkpoint.
- Los demás wrappers de lenguaje distintos de Python 3.12 quedan fuera de la evaluación reportada.
- El recuento de parámetros de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La licencia MIT permite uso comercial con atribución según el fichero `LICENSE`, pero el modelo no está destinado a tareas de producción con datos reales.
- Riesgo de alucinación no aplicable: no genera texto; el riesgo relevante es error numérico fuera del rango F64 o con entradas no finitas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-054
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-054/tree/6170b41c3cee53e3126a1538bac163d96de65b76
- Código fuente (coding-adventures, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
