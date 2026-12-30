# adhithyan15/neural-vm-075

## Resumen

`neural-vm-075` es un artefacto experimental de regresión escalar publicado por el usuario `adhithyan15` en Hugging Face. No es un modelo de lenguaje: es un regresor afín de una entrada y una salida (`ŷ = w · x + b`) entrenado sobre una diana sintética definida por la ecuación `y = -0.625 · x + 0.125`, dentro de la suite de estrés Neural Graph VM del proyecto `coding-adventures`. Su función es verificar que la implementación de la máquina virtual de grafos numéricos aprende, serializa y restaura correctamente un grafo de entrenamiento trivial.

El interés es, por tanto, de ingeniería y de validación de infraestructura, no de capacidad generativa. El modelo demuestra que un flujo completo de compilación de grafo, acumulación de gradientes, actualización SGD y checkpointing reproduce resultados de forma determinista: restaurar el checkpoint en el paso 86 y reproducir las filas restantes regenera exactamente el estado final serializado.

Se publica el 30 de diciembre de 2026 con licencia MIT, pesos en SafeTensors en precisión F64 y un `config.json` que documenta la identidad del dataset, los hiperparámetros, el hash de los pesos y el hash del checkpoint nativo. El repositorio ocupa 0,0 GB y no registra descargas ni "likes".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (grafo numérico Neural VM de una entrada y una salida); no es un transformer ni un modelo de lenguaje |
| Parámetros totales | Dos coeficientes numéricos (peso y sesgo) en F64 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; acepta hasta 64 entradas escalares finitas por invocación |
| Tipos de cuantización | No disponible; los pesos se distribuyen en F64 SafeTensors |
| Idiomas soportados | No aplica (modelo numérico); el campo de idiomas no está declarado |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un grafo de cómputo mínimo con una única operación afín: una entrada escalar `x` produce `ŷ = weight · x + bias`. El autor indica que el grafo fue compilado mediante las interfaces públicas de Neural VM desde Python 3.12, creando el estado de parámetros y del optimizador. El entrenamiento recorre las filas ordenadas del dataset con un identificador de secuencia fijo y un cursor de muestras basado en cero; en cada paso se evalúa la predicción previa a la actualización, se calcula el error cuadrático, se acumulan gradientes y se aplica una actualización SGD. Se ejecutaron 200 actualizaciones con tasa de aprendizaje 0,08.

La reproducibilidad es una innovación central del artefacto: restaurar el checkpoint en el paso 86 y reproducir las mismas filas restantes devuelve el estado final serializado de la VM. La salida del forward congelado coincide con el cálculo escalar directo dentro de un error absoluto de 1e-12. La ecuación generadora es `y = -0.625 · x + 0.125` y la ecuación aprendida es `ŷ = -0.625 · x + 0.12499999999999996`. En 4 entradas sintéticas de validación, el MAE fue de 2,77555756e-17, frente a un MAE de 0,625 para la línea base constante basada en la media de entrenamiento. El autor señala que solo se ejercitó el flujo en Python 3.12 y que otros wrappers de lenguaje quedaron fuera de la evaluación.

## Capacidades

- Regresión escalar de una entrada y una salida mediante una operación afín.
- Acepta hasta 64 entradas escalares finitas por invocación y devuelve predicciones JSON junto con el identificador del modelo.
- Cálculo determinista en F64 con coincidencia de 1e-12 frente a la aritmética escalar directa.
- Reanudación exacta de entrenamiento desde checkpoint con cursor de muestras.
- No dispone de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.
- La integración con Transformers no está probada; el ejemplo incluido usa aritmética escalar directa en Python.

## Casos de uso

- Validación de regresores de referencia en pipelines de integración continua: se compara la salida del modelo con `-0.625 · x + 0.125` para detectar regresiones numéricas en la capa de ejecución de grafos.
- Pruebas de reanudación y checkpointing en infraestructura de entrenamiento: se restaura el estado en el paso 86 y se verifica que el estado final serializado coincide bit a bit con el original.
- Comprobación de paridad numérica entre lenguajes: cualquier wrapper que exponga las mismas APIs de grafo, entrenamiento y estado puede reproducir el flujo y compararse frente a la ejecución de referencia en Python 3.12.
- Test de sanidad de precisión: la coincidencia dentro de 1e-12 frente al cálculo escalar sirve para verificar que un backend no introduce pérdida de precisión en operaciones básicas.
- Benchmark trivial de línea base: el MAE de 2,78e-17 frente al 0,625 de la línea base constante cuantifica cuánto aporta un modelo mínimo frente a predecir la media.
- Verificación de contratos de serialización SafeTensors en F64: el archivo contiene exactamente dos coeficientes, lo que permite comprobar que un lector de pesos los decodifica sin alteraciones.

## Benchmarks y rendimiento

Los únicos datos publicados son de validación sobre datos sintéticos, no comparables con benchmarks de modelos de lenguaje.

| Métrica | neural-vm-075 | Línea base constante (media de entrenamiento) |
|---|---|---|
| MAE en validación (4 entradas sintéticas) | 2,77555756e-17 | 0,625 |
| Error absoluto máximo frente a aritmética escalar | 1e-12 | No disponible |
| Coeficiente aprendido (peso) | -0,625 | No aplica |
| Coeficiente aprendido (sesgo) | 0,12499999999999996 | No aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma significativa; el repositorio ocupa 0,0 GB y los pesos son dos valores F64, por lo que cabe en cualquier dispositivo con memoria despreciable.
- GPU recomendadas: no aplica; la inferencia es aritmética escalar y puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo y también en entornos sin GPU.
- Opciones de despliegue: script propio `predict.py` con Python 3.12 y dependencias fijadas en `requirements.txt`; la integración con vLLM, llama.cpp, Ollama o TGI no se ha probado ni tiene sentido para este artefacto.
- Latencia y throughput: no disponibles; la carga lee SafeTensors F64 y resuelve la ecuación directamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-075 | 2 coeficientes F64 | Hasta 64 entradas escalares por llamada | MAE 2,78e-17 en validación sintética | MIT | Hugging Face |
| Línea base constante (media de entrenamiento) | 1 constante | No aplica | MAE 0,625 en el mismo conjunto | No disponible | Implementación trivial |
| Otros modelos `neural-vm-*` de `adhithyan15` | No disponible | No disponible | No disponible | No disponible | No consultados |

No se conocen otros modelos comparables de la misma categoría (regresores escalares de referencia para validación de infraestructura) en la información disponible.

## Limitaciones y advertencias

- Solo aproxima una relación lineal escalar unidimensional; no extrapola a relaciones no lineales ni a datos reales.
- El rendimiento en despliegue y la transferencia a observaciones reales están explícitamente sin medir.
- El autor advierte que la integración con Transformers no está probada y que el único entorno ejercitado es Python 3.12.
- No acepta más de 64 entradas escalares finitas por invocación ni entradas no finitas (NaN o infinito).
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- No hay datos de sesgos, alucinación o cobertura de idiomas porque el artefacto no es un modelo de lenguaje; estas categorías no son aplicables.
- La licencia MIT permite uso comercial sin restricciones, siempre que se conserve la atribución y el aviso de licencia.
- En producción, solo tiene sentido como prueba de regresión; no debe usarse como componente predictivo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-075
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-075/tree/97cfba4e7ec6528a68603ea5a70c07a622f423de
- Repositorio fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
