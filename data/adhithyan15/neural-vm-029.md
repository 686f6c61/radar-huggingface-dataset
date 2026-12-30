# adhithyan15/neural-vm-029

## Resumen

neural-vm-029 es un regresor afín de una entrada y una salida publicado por adhithyan15 dentro de la suite de pruebas de estrés `coding-adventures` Neural Graph VM. No es un modelo de lenguaje ni una red neuronal profunda en sentido habitual: aprende dos coeficientes numéricos (peso y sesgo) que aproximan una función sintética conocida, `y = -1.875 * x + 1.125`. Su relevancia es exclusivamente instrumental: sirve como caso de verificación reproducible de un flujo completo de entrenamiento, checkpoint y estado numérico.

La model card documenta que el entrenamiento se ejecutó con Python 3.12 sobre las interfaces públicas de Neural VM, con 200 actualizaciones SGD de tasa 0.05 y reproducción exacta al restaurar el checkpoint en el paso 42. El resultado aprendido (`ŷ = -1.8750000000069382 * x + 1.1249999999564986`) coincide con la ecuación generadora hasta la precisión numérica esperada.

No dispone de pipeline declarado, no tiene descargas ni likes, y el tamaño del repositorio reportado es de 0.0 GB. Se trata, por tanto, de un artefacto de validación técnica, no de un modelo utilizable en producción para tareas de lenguaje, visión o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (y = weight * x + bias); no es un transformer ni un modelo de lenguaje |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo); el alcance del recuento de parámetros no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada escalar única; el script de ejemplo admite hasta 64 entradas escalares finitas por invocación) |
| Tipos de cuantizacion | No disponible (pesos almacenados en F64 SafeTensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un modelo afín de un único escalar de entrada y un único escalar de salida. Los pesos serializados contienen exactamente dos coeficientes numéricos y el ejemplo en Python realiza aritmética escalar directa, sin integración con Transformers (la model card indica que dicha integración no está probada). El modelo no emplea mecanismos de atención, capas recurrentes ni estado secuencial más allá de los dos parámetros.

El entrenamiento se llevó a cabo con Python 3.12 sobre las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se creó el estado de parámetros y de optimizador, y se enviaron las filas ordenadas exactas del dataset con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD con tasa de aprendizaje 0.05 durante 200 pasos. La restauración del checkpoint en el paso 42 y la repetición de las filas restantes reprodujo el estado final serializado. La salida del forward congelado coincidió con el cálculo escalar en un error absoluto inferior a 1e-12.

En 4 entradas sintéticas de validación se obtuvo un MAE de 4.3501508e-11, frente a un MAE de 1.875 de la línea base consistente en la media constante de entrenamiento. El dataset emparejado contiene el calendario exacto de entrenamiento y las filas de validación; `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de pesos y el hash del checkpoint nativo.

## Capacidades

- Regresión escalar sintética de una entrada y una salida: dada una entrada scalar finita `x`, devuelve un escalar finito `ŷ = -1.875 * x + 1.125`.
- Verificación numérica de reproducibilidad de pipelines de entrenamiento y checkpoint.
- Validación de contratos de estado entre lenguajes mediante wrappers que expongan APIs equivalentes de grafo, entrenamiento y estado.
- Procesamiento por lotes de hasta 64 entradas escalares finitas por invocación mediante el script de ejemplo.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, capacidades agénticas ni multilingüismo.

## Casos de uso

- Verificación de reproducibilidad de entrenamientos: comparar el estado serializado tras 200 pasos SGD con el obtenido al restaurar el checkpoint del paso 42 y repetir las filas restantes, validando E = 0 exacto entre ambas rutas.
- Pruebas de contrato de checkpoints nativos: comprobar que el hash del checkpoint nativo y el hash de pesos registrados en `config.json` permanecen estables tras cambios en el wrapper.
- Validación de wrappers en otros lenguajes: implementar un wrapper con APIs equivalentes de grafo, entrenamiento y estado y comprobar que reproduce el mismo marco numérico y el mismo cursor de muestras.
- Prueba de tolerancia numérica: ejecutar el forward congelado y contrastar la salida con la aritmética escalar dentro de una tolerancia de 1e-12 para detectar regresiones de precisión en operaciones de coma flotante.
- Verificación de protocolo de muestreo: comprobar que el orden exacto de las filas del dataset emparejado, el identificador de secuencia fijo y el cursor basado en cero se respetan en la carga de datos.
- Benchmark escalar de optimización: comparar 200 actualizaciones SGD a tasa 0.05 frente a líneas base como la media constante de entrenamiento (MAE 1.875) para validar la convergencia del grafo de entrenamiento.
- Regresión numérica en pipelines de CI: usar la función aprendida como oráculo de referencia sintético para detectar alteraciones en operaciones de multiplicación y suma en entornos nuevos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE en validacion sintetica (4 entradas) | 4.3501508e-11 |
| MAE de la linea base (media constante de entrenamiento) | 1.875 |
| Error absoluto del forward congelado frente a calculo escalar | < 1e-12 |
| Actualizaciones de entrenamiento | 200 (SGD, tasa de aprendizaje 0.05) |
| Reproduccion desde checkpoint del paso 42 | Identica al estado final serializado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar, ya que el modelo no realiza tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada: despreciable. Los pesos ocupan dos escalares F64 (16 bytes en total) y el ejemplo en Python ejecuta aritmética escalar directa.
- GPU recomendadas: no aplica. No requiere aceleración por hardware; cualquier CPU es suficiente.
- Compatibilidad con consumer GPU: no aplica, pero el modelo cabe sin esfuerzo en cualquier dispositivo con CPU, incluidos entornos sin GPU.
- Opciones de despliegue: script Python 3.12 con dependencias fijadas (`predict.py`), ejecutado con `python -I -B`. No está soportado vLLM, llama.cpp, Ollama ni TGI, y la integración con Transformers no está probada.
- Latencia y throughput: no disponibles (el rendimiento en despliegue y la transferencia a observaciones reales se describen como no medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| neural-vm-029 | 2 coeficientes (peso y sesgo) | Entrada escalar unica (hasta 64 por invocacion en el ejemplo) | MIT | Repositorio Hugging Face, 0 descargas, 0 likes |
| Linea base de media constante | 1 coeficiente | Entrada escalar unica | No disponible | Referencia interna del propio experimento (MAE 1.875) |

No se dispone de otros modelos comparables publicados en la misma categoria de regresores escalares de la suite Neural Graph VM.

## Limitaciones y advertencias

- El modelo carece de capacidades de lenguaje, visión, razonamiento o generación; solo aproxima una función afín escalar.
- El rendimiento en despliegue y la transferibilidad a observaciones reales no están medidos; la model card lo indica explícitamente.
- La calidad fuera de entradas escalares finitas no está documentada; el ejemplo limita la entrada a un máximo de 64 escalares finitos por invocación.
- La integración con Transformers no está probada; el uso supone ejecutar el script de ejemplo con Python 3.12 y las dependencias fijadas.
- La evaluación de otros lenguajes fuera de Python 3.12 no se ha realizado; los wrappers alternativos solo se han validado en la documentación conceptual.
- El alcance del recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se dispone de información sobre sesgos, idiomas o pipeline al no aplicarse estas dimensiones al modelo.
- La licencia MIT permite uso comercial sin restricciones adicionales declaradas, aunque el autor remite a `LICENSE` para atribución.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-029
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-029/tree/caf5fe38b54505b70d05f4ee1aadb8334b2236ee
- Repositorio fuente: https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
