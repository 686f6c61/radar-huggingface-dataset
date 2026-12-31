# adhithyan15/neural-vm-159

## Resumen
`neural-vm-159` es un modelo de regresión afín muy pequeño desarrollado por el usuario de Hugging Face `adhithyan15` dentro del proyecto `coding-adventures`. No es un modelo de lenguaje: es un regresor escalar de una entrada y una salida que aproxima una función sintética conocida, `y = 1.375 * x + 1.125`, mediante el framework Neural Graph VM del propio autor. Su propósito es servir de prueba de estrés y validación numérica de ese runtime, no resolver tareas de texto ni de visión.

El modelo aprende dos coeficientes (peso y sesgo) ajustados con descenso de gradiente estocástico sobre un conjunto de datos sintético ordenado. Se publica en formato SafeTensors con precisión F64 y licencia MIT. Su interés es acotado: es una pieza de ingeniería de verificación reproducible (checkpoint y dataset indexados por revisión) que demuestra que el runtime Neural VM reproduce el cálculo escalar con un error absoluto inferior a 1e-12 y un MAE de 1,665e-16 sobre cuatro entradas de validación sintéticas.

No es relevante como alternativa a LLM ni a modelos de regresión reales: la propia model card indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (Neural Graph VM); una entrada, una salida |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo); el recuento de parámetros del repo no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; admite hasta 64 entradas escalares finitas por invocación |
| Tipos de cuantizacion | No disponible; los pesos se publican en F64 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento
La arquitectura es un grafo de cómputo escalar compilado mediante las interfaces públicas de Neural Graph VM: una operación afín `ŷ = w * x + b` con dos parámetros entrenables. El entrenamiento se ejecutó en Python 3.12 sobre las filas ordenadas exactas del dataset sintético emparejado, con un identificador de secuencia fijo y un cursor de muestra basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD; se realizaron 200 actualizaciones con tasa de aprendizaje 0,08.

La reproducibilidad se verificó restaurando el checkpoint en el paso 161 y replicando las filas restantes hasta obtener el mismo estado serializado final. La salida congelada del VM coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. El checkpoint final serializa `ŷ = 1.375 * x + 1.1249999999999998`, frente a la ecuación generadora `y = 1.375 * x + 1.125`. En cuatro entradas sintéticas de validación el MAE fue 1,66533454e-16, frente a un MAE de 1,375 para la línea base constante (media de entrenamiento).

## Capacidades
- Regresión numérica escalar de una variable sobre una función afín sintética conocida.
- Evaluación de comprobaciones de regresión numérica y de estrés del runtime Neural VM.
- Inferencia por lotes de hasta 64 escalares finitos en una sola invocación mediante el script `predict.py`.
- Reproducción determinista del estado del VM a partir de un checkpoint y del cursor de muestra.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio ni tool calling.
- No dispone de modo de razonamiento ni etiquetas think.
- No hay capacidades multilingües: la entrada es un escalar numérico.

## Casos de uso
- Verificación de regresión numérica de un runtime: usar el par modelo/dataset como prueba de referencia para comprobar que una implementación de Neural VM reproduce `y = 1.375 * x + 1.125` con error menor que 1e-12.
- Validación de portabilidad entre lenguajes: cualquier wrapper que exponga APIs equivalentes de grafo, entrenamiento y estado puede ejecutar el mismo flujo y comparar el estado serializado final con el checkpoint publicado.
- Pruebas de determinismo de entrenamiento: reproducir las 200 actualizaciones SGD con lr 0,08 y el orden exacto del dataset para detectar desviaciones en el acumulador de gradientes o en el cursor de muestras.
- Comprobación de serialización SafeTensors en F64: cargar los dos coeficientes y validar que la lectura y escritura de pesos en doble precisión no introduce pérdida apreciable.
- Test de integración en CI: incluir `predict.py` con entradas conocidas (`-1.5`, `0.5`, `1.5`) como paso rápido de humo que verifica el entorno Python 3.12 y las dependencias fijadas.
- Material didáctico sobre ajuste por SGD: ilustrar la convergencia de un modelo de dos parámetros y comparar el MAE frente a la línea base constante (1,375).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son los de la validación sintética del autor:

| Metrica | Valor |
|---|---|
| MAE en validacion sintetica (4 entradas) | 1,66533454e-16 |
| MAE de la linea base constante (media de entrenamiento) | 1,375 |
| Error absoluto frente al calculo escalar (forward congelado) | < 1e-12 |
| Perdida reportada | No disponible |

## Requisitos de hardware
- VRAM estimada: despreciable; el modelo consta de dos escalares F64 y el repositorio ocupa 0,0 GB. No se infiere tamaño de pesos ni VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: ninguna; la ejecución de referencia es en CPU con Python 3.12.
- Cabe en cualquier GPU de consumo y también en CPU sin requisitos apreciables.
- Opciones de despliegue: script `predict.py` del repositorio (con `requirements.txt` fijado). No consta integración con vLLM, llama.cpp, Ollama ni TGI, y la model card indica que la integración con Transformers no está probada.
- Latencia y throughput: no disponibles; no se han medido y el autor señala explícitamente que el rendimiento en despliegue queda sin medir.

## Comparativa con modelos similares
No disponible. No se han encontrado modelos comparables de la misma categoría (regresores escalares sintéticos empaquetados en SafeTensors para pruebas de runtime) en la información proporcionada. Los modelos de regresión tabular convencionales (regresión lineal, árboles, etc.) no son equiparables como artefactos de verificación de un runtime concreto.

## Limitaciones y advertencias
- Solo acepta entradas escalares finitas (hasta 64 por invocación) y devuelve un escalar; no procesa texto, imágenes ni datos estructurados.
- El modelo está sobreajustado a una función afín sintética concreta; no generaliza a otras formas funcionales ni a datos reales.
- El rendimiento en despliegue y la transferencia a observaciones reales no se han medido, según la propia model card.
- La integración con Transformers no está probada; el uso previsto es a través de `predict.py` o de un wrapper que exponga APIs equivalentes de Neural VM.
- Otros lenguajes distintos de Python 3.12 no se evaluaron; la portabilidad se plantea como hipótesis, no como resultado verificado.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar tamaño de pesos ni memoria.
- Licencia MIT: permite uso comercial con atribución, según el archivo `LICENSE` del repositorio.
- No se han documentado sesgos ni riesgo de alucinación en el sentido habitual, al no tratarse de un modelo generativo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-159
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-159/tree/55985ad6c1cde49932737104743281ea18759b18
- Repositorio fuente (coding-adventures, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Script de inferencia: `predict.py` del repositorio del modelo
- Configuración con identidad del dataset, hiperparámetros y hashes: `config.json` del repositorio del modelo
