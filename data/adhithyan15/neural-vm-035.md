# adhithyan15/neural-vm-035

## Resumen

`neural-vm-035` es un modelo de regresión afín de una entrada y una salida publicado por el usuario `adhithyan15` en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: es un regresor sintético de dos coeficientes (`y = weight * x + bias`) entrenado sobre un objetivo sintético conocido dentro de la suite de estrés «Neural Graph VM» del proyecto `coding-adventures`. Acepta un escalar numérico finito `x` y devuelve un escalar finito `ŷ`.

El interés práctico es el de un banco de pruebas determinista para validar interfaces de una máquina virtual neuronal: compilación de un grafo escalar, gestión de estado de parámetros y optimizador, reanudación exacta desde checkpoint y concordancia numérica entre la salida de la VM y el cálculo escalar. El autor informa de que la ecuación generadora era `y = -1.625 * x + 0.125` y la ecuación aprendida es `ŷ = -1.625 * x + 0.12499999999999996`.

Su relevancia es acotada: sirve para pruebas de regresión numérica y verificación de infraestructura, no para tareas de generación, razonamiento ni aplicación sobre datos reales. El propio autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido. El repositorio ocupa 0.0 GB y no registra descargas ni «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar de una entrada y una salida (dos coeficientes: peso y sesgo); no es un transformer ni un modelo de lenguaje |
| Parametros totales | No disponible (el alcance del recuento de parámetros no está verificado; no se infiere tamaño a partir de él) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; acepta hasta 64 entradas escalares finitas por ejecución del script de ejemplo |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en SafeTensors en F64 |
| Idiomas soportados | No disponibles (el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

Otros metadatos del repositorio: etiquetas `neural-vm`, `synthetic`, `regression`, `region:us`; pipeline no disponible; creado y actualizado el 2026-12-30; tamaño del repositorio 0.0 GB.

## Arquitectura y entrenamiento

La arquitectura es un modelo afín escalar con dos parámetros numéricos. El autor entrenó el grafo escalar mediante las interfaces públicas de Neural VM bajo Python 3.12: compilación del grafo de entrenamiento, creación del estado de parámetros y del optimizador, y envío de las filas de entrenamiento en el orden exacto del dataset con un identificador de secuencia fijo y un cursor de muestras basado en cero. En cada paso se evaluó la predicción previa a la actualización y el error cuadrático, se acumularon gradientes y se aplicó una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0.08.

La reproducibilidad se verificó restaurando el checkpoint del paso 144 y repitiendo las filas restantes, lo que reprodujo el estado final serializado de la VM; la salida congelada de la VM coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En 4 entradas de validación sintéticas el MAE fue 0, frente a un MAE de 1.625 para la línea base constante consistente en la media de entrenamiento. El archivo `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión de origen, el hash de pesos y el hash del checkpoint nativo. Las pruebas se limitaron a Python 3.12; no se evaluaron envoltorios en otros lenguajes.

## Capacidades

- Regresión sintética escalar de una entrada y una salida: dada una `x` finita, devuelve `ŷ = weight * x + bias`.
- Verificación numérica de precisión: la salida de la VM congelada coincide con la aritmética escalar dentro de 1e-12 de error absoluto.
- Reanudación determinista desde checkpoint: restaurar el estado del paso 144 y reproducir las filas restantes regenera el estado final serializado.
- Ejecución por lotes de entrada acotada: el script de ejemplo admite hasta 64 entradas escalares finitas y devuelve el ID del modelo junto con las predicciones en JSON.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio ni capacidades multilingües.
- No dispone de soporte de tool calling, function calling ni comportamiento de agente.
- No hay integración con Transformers probada; el ejemplo en Python utiliza aritmética escalar directa.

## Casos de uso

- Comprobación de regresión numérica en CI: ejecutar `predict.py` con un conjunto fijo de escalares y comparar la salida con `-1.625 * x + 0.125` usando una tolerancia de 1e-12 permite detectar regresiones en el pipeline de serialización o de carga de SafeTensors.
- Validación de la capa de carga de pesos: cargar los dos coeficientes desde SafeTensors F64 y verificar que el peso y el sesgo coinciden con los valores esperados, como prueba de humo de un lector de modelos propio.
- Verificación de la interfaz de grafos de Neural VM: compilar el grafo escalar, entrenar 200 pasos con SGD y tasa 0.08 sobre el dataset emparejado para comprobar que una implementación alternativa del motor reproduce la misma trayectoria.
- Prueba de determinismo y reanudación: restaurar el checkpoint del paso 144, reproducir las filas restantes con el mismo cursor de muestras y comparar el estado serializado con el hash registrado en `config.json`.
- Integración de extremo a extremo en un pipeline de publicación de modelos: usar el repositorio, el dataset emparejado y los hashes de `config.json` como caso mínimo para validar publicación, versionado y trazabilidad de artefactos.
- Escritura de envoltorios en otros lenguajes: servir de referencia numérica para implementar las API de grafo, entrenamiento y estado en otro lenguaje y comprobar la equivalencia de resultados frente a Python 3.12.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MAE en 4 entradas de validación sintéticas | 0 |
| MAE de la línea base constante (media de entrenamiento) | 1.625 |
| Ecuación generadora | `y = -1.625 * x + 0.125` |
| Ecuación aprendida | `ŷ = -1.625 * x + 0.12499999999999996` |
| Error absoluto entre la salida congelada de la VM y el cálculo escalar | <= 1e-12 |
| Actualizaciones de entrenamiento | 200, SGD, tasa de aprendizaje 0.08 |
| Reproducción desde checkpoint | Restauración en el paso 144 con repetición de las filas restantes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es 0.0 GB y el modelo consta de dos coeficientes numéricos en F64; el alcance del recuento de parámetros no está verificado y no se infiere tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible; el ejemplo de referencia se ejecuta en CPU con Python 3.12 y las dependencias fijadas en `requirements.txt`, mediante `python -I -B predict.py -1.5 0.5 1.5`.
- Encaje en GPU de consumo: no procede para un modelo de dos parámetros escalares; la información disponible no especifica requisitos de acelerador.
- Opciones de despliegue: script de inferencia propio (`predict.py`) con carga de SafeTensors F64. La integración con Transformers no está probada. No hay información sobre vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría. Como referencia interna del propio repositorio, la línea base de media constante obtiene un MAE de 1.625 frente al MAE 0 del modelo en las 4 entradas de validación sintéticas.

## Limitaciones y advertencias

- Ámbito funcional mínimo: es un regresor afín de dos coeficientes; no genera texto, no razona y no procesa lenguaje natural ni datos no numéricos.
- Dominio sintético: la ecuación objetivo es conocida y fue definida artificialmente; no hay evidencia de transferencia a observaciones reales, según el propio autor.
- Validación reducida: los resultados de MAE 0 corresponden a 4 entradas de validación sintéticas; no hay conjunto de prueba independiente ni métricas en producción.
- Ausencia de mediciones de despliegue: el rendimiento en despliegue y la transferencia a datos reales no han sido medidos.
- Integración no verificada: la compatibilidad con Transformers no está probada y el ejemplo utiliza aritmética escalar directa.
- Entradas acotadas: el script de ejemplo admite hasta 64 escalares finitos por ejecución; el comportamiento con entradas no finitas no se documenta.
- Entorno de entrenamiento restringido: las pruebas se realizaron en Python 3.12; los envoltorios en otros lenguajes quedaron fuera de la evaluación.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; el autor remite al archivo `LICENSE` del repositorio.
- Sesgos conocidos: no disponibles; al no entrenarse con datos del mundo real, no se documentan sesgos de corpus.
- Riesgo de alucinación: no aplica en el sentido habitual, ya que el modelo no produce lenguaje; la salida es una estimación numérica fuera de dominio si la entrada se aleja del intervalo de entrenamiento (no documentado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-035
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-035/tree/932ece788634ed0f768b2fb57ebe2d37b477e987
- Código fuente (coding-adventures, revisión 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
