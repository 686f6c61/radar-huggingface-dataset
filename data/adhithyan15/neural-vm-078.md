# adhithyan15/neural-vm-078

## Resumen

neural-vm-078 es un regresor afín sintético de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: su única función es aproximar una ecuación lineal conocida (`y = -0.625 * x + 0.875`) dentro de la suite de estrés Neural Graph VM del proyecto coding-adventures. Recibe un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

El modelo entrena una regresión lineal de dos coeficientes (peso y sesgo) mediante 200 pasos de descenso de gradiente estocástico con tasa de aprendizaje 0.065, usando filas sintéticas en orden exacto. Los coeficientes aprendidos reproducen la ecuación generadora con error dentro de 1e-12, y la MAE en cuatro entradas de validación sintética es de 8.8817842e-16, frente a una línea base de media constante con MAE de 0.625.

Su relevancia es exclusivamente de ingeniería y verificación: sirve como caso reproducible para validar contratos de cargadores de pesos SafeTensors en formato F64, APIs de grafos de entrenamiento, reanudación de checkpoints y determinismo numérico entre ejecuciones. No tiene capacidades de lenguaje, visión ni razonamiento general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor lineal afín (no es un transformer; etiquetado como neural-vm en el repo) |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo). El alcance del recuento de parámetros del repo no está verificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el script de predicción acepta hasta 64 entradas escalares por ejecución) |
| Tipos de cuantizacion | No disponible (los pesos se publican en F64 SafeTensors) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La "arquitectura" es una función afín escalar `ŷ = weight * x + bias`. El repositorio la describe como un modelo Neural VM generado a través de las interfaces públicas del proyecto coding-adventures: se compiló un grafo de entrenamiento escalar, se crearon el estado de parámetros y del optimizador, y se enviaron las filas de entrenamiento en su orden exacto con un identificador de secuencia fijo y un cursor de muestras basado en cero.

El entrenamiento consistió en 200 actualizaciones SGD con tasa 0.065. En cada paso se evaluaba la predicción previa a la actualización y el error cuadrático, se acumulaban gradientes y se aplicaba una actualización. La reanudación desde el checkpoint en el paso 137, reproduciendo las mismas filas restantes, reprodujo exactamente el estado final serializado. La salida de forward congelada coincidió con el cálculo escalar dentro de 1e-12 de error absoluto. La evaluación se hizo solo con Python 3.12; los wrappers en otros lenguajes quedaron fuera del alcance. En cuatro entradas de validación sintética la MAE fue 8.8817842e-16, frente a una línea base de media constante con MAE de 0.625.

## Capacidades

- Regresión lineal escalar sobre entradas numéricas finitas: `ŷ = -0.625 * x + 0.875`.
- Procesamiento por lotes de hasta 64 valores escalares por invocación según el ejemplo `predict.py`.
- Carga de pesos F64 en SafeTensors mediante aritmética escalar directa en Python.
- Verificación de determinismo y de reproducibilidad de checkpoints en la suite Neural VM.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Pruebas de humo de cargadores SafeTensors: validar que un cargador lee correctamente tensores F64 de dos elementos y devuelve predicciones numéricas exactas en pipelines de CI.
- Verificación de contratos de reanudación de checkpoints: reanudar desde el paso 137 con las filas restantes y comparar el estado final con el serializado para detectar regresiones en APIs de entrenamiento.
- Comprobación de determinismo numérico: ejecutar `predict.py` con entradas fijas y comparar con el cálculo escalar esperado dentro de 1e-12 en distintas máquinas o versiones de intérpretes.
- Benchmark de sobrecarga mínima: medir el coste de arranque y ejecución de un pipeline completo de carga y predicción con dos coeficientes, útil como línea base de latencia.
- Ejercicio didáctico de SGD: inspeccionar el historial de 200 actualizaciones con tasa 0.065 para ilustrar convergencia de un modelo afín.
- Validación de errores de entrada: comprobar que el script rechaza entradas no finitas o lotes mayores de 64 escalares, definiendo el comportamiento esperado en wrappers de otros lenguajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son la MAE en validación sintética y la línea base:

| Metrica | neural-vm-078 | Linea base (media constante) |
|---|---|---|
| MAE en 4 entradas de validacion sintetica | 8.8817842e-16 | 0.625 |
| Error absoluto del forward congelado frente al calculo escalar | <= 1e-12 | No aplica |
| Coeficientes | -0.6249999999999999 y 0.8749999999999991 | No aplica |

## Requisitos de hardware

- VRAM estimada: despreciable. Los pesos son dos coeficientes F64; el modelo cabe en CPU y en cualquier GPU.
- GPU recomendadas: no aplica. No requiere GPU para inferencia ni para el entrenamiento documentado.
- Cabida en GPU de consumo: sí, en cualquier GPU (incluidas RTX 4090, RTX 3060) y también en CPU.
- Opciones de despliegue: el repositorio usa un script `predict.py` con Python 3.12 y dependencias fijadas en `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la integración con Transformers está declarada como no probada.
- Latencia y throughput: no disponibles. El peso del repositorio es de 0.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-078 | 2 coeficientes | No disponible (hasta 64 entradas escalares por lote) | MAE 8.8817842e-16 en validación sintética | MIT | Hugging Face |
| Regresor lineal estándar (p. ej. sklearn LinearRegression) | 2 coeficientes | No aplica | Exacto en ajuste lineal | BSD-3-Clause | Amplia |
| Baseline de media constante | 1 parámetro | No aplica | MAE 0.625 en el mismo conjunto de validación | No aplica | No aplica |

No se han encontrado otros modelos comparables dentro de la información disponible.

## Limitaciones y advertencias

- Solo acepta valores numéricos finitos; no procesa texto, imágenes ni datos estructurados.
- El límite documentado es de 64 entradas escalares por invocación en el script de ejemplo; no hay configuración de contexto.
- La transferencia a observaciones reales no está medida; el rendimiento fuera de la distribución sintética es desconocido.
- El rendimiento de despliegue no está medido y la integración con Transformers está declarada como no probada.
- El alcance del recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El entrenamiento y la validación se ejecutaron únicamente con Python 3.12; otros wrappers de lenguaje no se evaluaron.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero cualquier entrada fuera del dominio escalar produce salidas sin garantía.
- La licencia MIT permite uso comercial y modificación con atribución; consulte `LICENSE` en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-078
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-078/tree/c4149e32b3a9a7a20e822b6f7c4d8d19c6083029
- Repositorio fuente (coding-adventures, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
