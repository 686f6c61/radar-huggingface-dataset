# adhithyan15/neural-vm-126

## Resumen

neural-vm-126 es un modelo de regresión lineal escalar publicado por adhithyan15 en Hugging Face. No es un modelo de lenguaje: se trata de un regresor afín (una entrada, una salida) que aproxima una función objetivo sintética conocida, `y = 0.625 * x + 0.375`, dentro de la suite de pruebas de estrés Neural Graph VM del proyecto `coding-adventures`.

El modelo acepta un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`. Los pesos aprendidos reproducen los coeficientes de la ecuación generadora con precisión de coma flotante (`ŷ = 0.6249999999999999 * x + 0.3749999999999997`), lo que lo convierte en una prueba de humo para validar interfaces de grafos de cómputo, acumulación de gradientes y contratos de checkpoint.

Su relevancia es experimental y de ingeniería: sirve para verificar que una implementación del Neural VM compila el grafo, entrena con SGD de forma determinista y serializa el estado de forma reproducible. No tiene aplicación en tareas de lenguaje natural ni en predicción sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | regresor afín escalar (una entrada, una salida); no es un transformer |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de hasta 64 escalares finitos por script de ejemplo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo numérico, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín de un único input y un único output: `ŷ = weight * x + bias`, con dos coeficientes almacenados en un fichero SafeTensors de precisión F64. El script de ejemplo en Python 3.12 realiza aritmética escalar directa; la integración con Transformers no está probada.

El entrenamiento se ejecutó a través de las interfaces públicas de Neural VM: se compiló el grafo escalar de entrenamiento, se crearon los parámetros y el estado del optimizador y se enviaron las filas de entrenamiento en orden exacto con un ID de secuencia fijo y un cursor de muestras basado en cero. Se realizaron 200 actualizaciones con SGD y tasa de aprendizaje 0.065, evaluando la predicción previa a la actualización y el error cuadrático en cada paso, acumulando gradientes y aplicando una actualización. Restaurar el checkpoint en el paso 92 y reproducir las filas restantes reprodujo el estado final serializado. La salida congelada del forward de la VM coincidió con el cálculo escalar con un error absoluto inferior a 1e-12.

En 4 entradas sintéticas de validación, el MAE fue 2,49800181e-16, frente a un baseline de media constante con MAE de 0,625.

## Capacidades

- Regresión numérica escalar sobre una variable de entrada.
- Aproximación de una función afín sintética conocida con precisión de coma flotante.
- Procesamiento por lotes de hasta 64 escalares finitos mediante el script de ejemplo.
- Reproducibilidad determinista de entrenamiento y de checkpoint (replay desde el paso 92).
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Prueba de humo de un framework de grafos de cómputo: usar el modelo para verificar que la compilación del grafo, la acumulación de gradientes y la aplicación de SGD producen los coeficientes esperados con error inferior a 1e-12.
- Validación de serialización de checkpoints: restaurar el checkpoint en un paso intermedio (por ejemplo, el 92) y comprobar que el entrenamiento posterior reproduce byte a byte el estado final.
- Test de regresión numérica en CI: comparar la salida del modelo con la ecuación de referencia `y = 0.625 * x + 0.375` sobre un conjunto fijo de entradas y fallar la build si la desviación supera un umbral definido.
- Verificación de portabilidad entre lenguajes: implementar un wrapper equivalente en otro lenguaje que exponga las mismas APIs de grafo, entrenamiento y estado, y comprobar que el contrato numérico, de cursor de muestras y de checkpoint se mantiene.
- Benchmark de precisión de coma flotante F64: medir el error absoluto de la inferencia frente al cálculo escalar directo para detectar pérdidas de precisión en pipelines de carga de SafeTensors.
- Docencia o demostración de descenso de gradiente: ilustrar con un caso analíticamente conocido cómo 200 pasos de SGD con lr 0.065 convergen a los coeficientes exactos y comparar con el baseline de media constante (MAE 0,625 frente a 2,5e-16).

## Benchmarks y rendimiento

| Metrica | neural-vm-126 | Baseline media constante |
|---|---|---|
| MAE en 4 entradas sinteticas de validacion | 2,49800181e-16 | 0,625 |
| Error absoluto del forward congelado frente a calculo escalar | < 1e-12 | no aplica |
| Reproducibilidad tras restaurar checkpoint en paso 92 | replicada | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo consta de dos coeficientes F64 y se ejecuta con aritmética escalar en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo: el cálculo es trivial en CPU y en cualquier GPU consumer, aunque no se aprovecha aceleración.
- Opciones de despliegue: script `predict.py` con Python 3.12 y dependencias fijadas en `requirements.txt`; vLLM, llama.cpp, Ollama y TGI no son aplicables porque no hay modelo de lenguaje ni pesos en formato GGUF.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del cálculo (dos operaciones por escalar) son despreciables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-126 | 2 coeficientes | no aplica | regresion afin escalar sintetica | MIT | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican modelos comparables en la información proporcionada; se trata de un artefacto de prueba interno de la suite Neural Graph VM, no de un modelo publicado en una categoría estándar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo no procesa datos reales ni texto.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo solo es válido para la función afín sintética con la que fue entrenado y no generaliza a otras relaciones.
- Limitaciones de dominio: el rendimiento en despliegue y la transferencia a observaciones reales no se han medido, según la propia model card.
- Integración con Transformers no probada; el uso previsto es mediante el script de ejemplo o un wrapper equivalente.
- Restricciones de licencia: MIT permite uso comercial con atribución; debe conservarse el aviso de licencia y la atribución del proyecto `coding-adventures`.
- Caveat para producción: no usar como componente de predicción real ni como sustituto de un modelo de lenguaje; su valor es exclusivamente como prueba de regresión numérica y de contratos de entrenamiento.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-126
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-126/tree/c0a80aaa3bd14a9a643d724558431d1d165fd2c3
- Codigo fuente (coding-adventures, revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Paper, blog o demo: no disponibles
