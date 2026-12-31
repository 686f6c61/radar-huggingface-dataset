# adhithyan15/neural-vm-156

## Resumen

`neural-vm-156` es un modelo de regresión afín de una entrada y una salida publicado por adhithyan15 en Hugging Face. No es una red neuronal de propósito general ni un modelo de lenguaje: aproxima una función sintética conocida, `y = 1.375 * x + 0.375`, dentro de la batería de pruebas Neural Graph VM del proyecto `coding-adventures`. Acepta un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

Su interes no está en las capacidades de generación, sino en su valor como prueba reproducible de un flujo de entrenamiento completo: grafo escalar compilado, estado de optimizador, actualización SGD con tasa de aprendizaje 0,035 durante 200 pasos, checkpoint reanudable y verificación de que el estado serializado reproduce el resultado. El modelo deja constancia de esa trazabilidad mediante hashes de pesos, checkpoint nativo y revisión del código fuente.

Es, por tanto, un artefacto de validación numérica y de infraestructura de entrenamiento, no un componente listo para producción. La propia model card advierte de que el rendimiento de despliegue y la transferencia a observaciones reales no se han medido. El repositorio ocupa 0,0 GB según Hugging Face, sin descargas ni likes registrados, y la etiqueta de alcance del recuento de parámetros aparece sin verificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo afín escalar de una entrada y una salida (regresión lineal), ejecutado sobre el grafo Neural Graph VM |
| Parámetros totales | Dos coeficientes numéricos (peso y sesgo); el recuento no está verificado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada escalar, hasta 64 valores por invocación del script de ejemplo |
| Tipos de cuantización | No disponible; los pesos se almacenan en SafeTensors F64 |
| Idiomas soportados | No disponibles; solo entrada y salida numéricas |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es una regresión afín escalar: `ŷ = w * x + b`. Los pesos serializados contienen dos coeficientes, con valores aprendidos `1,3749999971212952` para el peso y `0,37499997280030783` para el sesgo, frente a la ecuación generadora `1,375` y `0,375`. El modelo se ejecuta sobre las interfaces públicas de Neural VM: se compila el grafo escalar de entrenamiento, se crea el estado de parámetros y de optimizador y se envían las filas de entrenamiento en su orden exacto con un identificador de secuencia fijo y un cursor de muestra basado en cero.

El entrenamiento consistió en 200 actualizaciones con SGD y tasa de aprendizaje 0,035. En cada paso se evaluaba la predicción previa a la actualización y el error cuadrático, se acumulaban gradientes y se aplicaba una actualización. Se restauró el checkpoint en el paso 110 y se reprodujeron las filas restantes, obteniendo el mismo estado VM serializado final. La salida congelada del forward coincidió con el cálculo escalar con un error absoluto inferior a 1e-12. El proceso se ejecutó con Python 3.12; otros wrappers de lenguaje quedaron fuera de la evaluación. En 4 entradas sintéticas de validación se obtuvo un MAE de 2,71996922e-08, frente a un MAE de 1,375 para la línea base constante de la media de entrenamiento.

## Capacidades

- Regresión escalar de una entrada y una salida: devuelve `ŷ = peso * x + sesgo` para valores finitos de `x`.
- Procesamiento por lotes reducido: el script de ejemplo admite hasta 64 escalares finitos por invocación.
- Verificación numérica reproducible: pesos F64 y concordancia con el cálculo escalar por debajo de 1e-12 de error absoluto.
- Reanudación desde checkpoint: el flujo de entrenamiento reproduce el estado serializado al restaurar el paso 110.
- Serialización y trazabilidad: `config.json` registra identidad del dataset, hiperparámetros, revisión de origen, hash de pesos y hash del checkpoint nativo.
- No dispone de generación de texto, razonamiento simbólico general, código, matemáticas complejas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Pruebas de regresión numérica en CI: introducir un conjunto fijo de escalares y comprobar que la salida coincide con `1.375 * x + 0.375` dentro de una tolerancia definida. Es adecuado porque el error observado en validación es de 2,7e-08.
- Validación de implementaciones de Neural VM: envolver el grafo, las APIs de entrenamiento y de estado en otro lenguaje y comprobar que un wrapper equivalente reproduce el checkpoint y las predicciones. La model card describe explícitamente este contrato de cursor de muestra y checkpoint.
- Verificación de serialización SafeTensors F64: cargar los dos coeficientes y confirmar que la precisión en doble precisión se conserva tras ida y vuelta, útil para depurar pipelines de lectura de pesos.
- Prueba de reanudación de entrenamiento: repetir las 200 actualizaciones desde el paso 110 con las mismas filas ordenadas y comparar el estado final serializado; es un caso de prueba de determinismo del optimizador.
- Referencia de línea base en experimentos sintéticos: servir como suelo de error frente a modelos más complejos sobre el mismo conjunto generado por la ecuación conocida, con el baseline constante de MAE 1,375 como contrapunto.
- Docencia y ejemplos mínimos de descenso de gradiente: ilustrar el ciclo de compilación de grafo, acumulación de gradientes y actualización SGD con una función objetivo analíticamente conocida.
- Comprobación de integración de script de predicción: ejecutar `predict.py` con un lote pequeño de escalares y validar el formato JSON de salida antes de integrarlo en un pipeline mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. La model card solo reporta métricas del propio problema sintético:

| Métrica | neural-vm-156 | Línea base constante (media de entrenamiento) |
|---|---|---|
| MAE en 4 entradas sintéticas de validación | 2,71996922e-08 | 1,375 |
| Error absoluto del forward congelado frente al cálculo escalar | < 1e-12 | No aplica |
| Pasos de entrenamiento | 200 (SGD, lr 0,035) | No aplica |

No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación de modelos de lenguaje, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo consta de dos coeficientes en F64 y la model card indica que el rendimiento de despliegue no se ha medido.
- GPU recomendadas: no disponible; no se documenta uso de GPU. El flujo de ejemplo se ejecutó con Python 3.12 y cálculo escalar directo.
- ¿Cabe en GPU de consumo? No disponible como dato medido. Por tamaño de pesos (dos escalares en doble precisión), el cómputo cabe en CPU y en cualquier GPU, pero no hay mediciones publicadas.
- Opciones de despliegue: script `predict.py` incluido en el repositorio, con dependencias fijadas en `requirements.txt`. La integración con Transformers está declarada como no probada. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. El artefacto es una regresión afín escalar de dos coeficientes sobre un grafo Neural VM, sin equivalentes públicos comparables identificados en la información proporcionada. No hay datos de parámetros, contexto ni rendimiento de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Dominio estrictamente sintético: aproxima una función afín conocida y no debe utilizarse con observaciones reales; la transferencia a datos reales no está medida.
- Entrada restringida: solo admite escalares numéricos finitos; no procesa texto, imágenes, audio ni secuencias.
- Sin capacidades de modelo de lenguaje: no genera texto, no razona ni soporta tool calling, agentes o multilingüismo.
- Integración no verificada: el soporte con Transformers está declarado como no probado y el ejemplo usa aritmética escalar directa.
- Evaluación mínima: la métrica de validación se calcula sobre 4 entradas, insuficiente para caracterizar comportamiento fuera del rango de entrenamiento.
- Sin datos de sesgo ni de alucinación: al ser numérico y determinista, no aplican sesgos lingüísticos, pero tampoco hay análisis de extrapolación fuera de la distribución sintética.
- Licencia MIT: permite uso comercial, redistribución y modificación con atribución; no consta ninguna restricción adicional más allá de la incluida en el fichero LICENSE del repositorio.
- Advertencia de recuento de parámetros: el número de parámetros de Hugging Face figura sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Repositorio vacío en la práctica: 0,0 GB y sin descargas ni likes; conviene comprobar la disponibilidad real de ficheros antes de usarlo como dependencia en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/adhithyan15/neural-vm-156)
- [Dataset emparejado](https://huggingface.co/datasets/adhithyan15/neural-vm-156/tree/7099876121b11f8d4c353c1b37aebb835e7b8a06)
- [Repositorio fuente coding-adventures](https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9)
