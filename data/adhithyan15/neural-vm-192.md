# adhithyan15/neural-vm-192

## Resumen
neural-vm-192 es un modelo de regresión afín (una entrada, una salida) publicado por adhithyan15 bajo licencia MIT. Aproxima una función sintética conocida, `y = 2.375 * x + (-0.625)`, del conjunto de pruebas Neural Graph VM del proyecto `coding-adventures`. No es una red neuronal convencional ni un modelo de lenguaje: sus pesos son dos coeficientes numéricos almacenados en formato SafeTensors F64, y la inferencia consiste en evaluar `y = weight * x + bias`.

Su relevancia es de plumbing y verificación: sirve para validar interfaces de Neural VM, contratos de entrenamiento determinista (cursor de muestras, checkpoints, estado del optimizador) y comprobaciones numéricas de regresión, no para tareas de lenguaje. El autor advierte explícitamente de que el rendimiento de despliegue y la transferencia a observaciones reales no se han medido. Tras 200 actualizaciones SGD con learning rate 0.035, el MAE de validación sobre 4 entradas sintéticas es 1,19804959e-07, frente a 2,375 del baseline de media constante.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín (una entrada, una salida); sin Transformer, MoE ni SSM |
| Parametros totales | 2 coeficientes numéricos (peso y sesgo); recuento de parámetros sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; hasta 64 escalares finitos por invocación según `predict.py` |
| Tipos de cuantizacion | No disponible; pesos en F64 SafeTensors |
| Idiomas soportados | No disponible (no hay procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento
El modelo es un grafo de Neural VM con dos parámetros que implementa la ecuación afín `ŷ = w·x + b`. La versión aprendida es `ŷ = 2.3750000126796444 * x + (-0.624999880195041)`, prácticamente idéntica a la función generadora `y = 2.375 * x + (-0.625)`. No hay capas de attention, tokenizador ni vocabulario: el script de ejemplo emplea aritmética escalar directa y la integración con Transformers está sin probar.

El entrenamiento se ejecutó con Python 3.12 a través de interfaces públicas de Neural VM: compilación del grafo escalar, creación de estado de parámetros y optimizador, y envío de las filas de entrenamiento en el orden exacto del dataset con un ID de secuencia fijo y cursor de muestras desde cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó un SGD (learning rate 0.035) durante 200 actualizaciones. Restaurar el checkpoint en el paso 107 y reproducir las filas restantes reprodujo el estado final serializado del VM, y la salida congelada del forward coincidió con el cálculo escalar en menos de 1e-12 de error absoluto. El dataset emparejado contiene el calendario de entrenamiento ordenado y las filas de validación separadas; `config.json` registra identidad del dataset, ajustes de entrenamiento, revisión de origen y hashes de pesos y de checkpoint nativo.

## Capacidades
- Regresión numérica afín de un escalar finito de entrada a un escalar finito de salida.
- Evaluación de hasta 64 entradas escalares finitas por invocación mediante el ejemplo `predict.py`.
- Salida en JSON con el ID del modelo y las predicciones `y = weight * x + bias`.
- Verificación de contratos de Neural VM: cursor de muestras, IDs de secuencia fijos y reproducibilidad de checkpoints.
- Comprobaciones de regresión numérica frente a una función objetivo conocida.
- Sin capacidades de generación de texto, razonamiento, código, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso
- Pruebas de integración de Neural VM: usar el modelo como caso de referencia para comprobar que un wrapper de otro lenguaje reproduce el grafo, el entrenamiento y el contrato de estado con los mismos resultados numéricos.
- Validación de pipelines de checkpoint: restaurar el estado en el paso 107 y reproducir las filas restantes para verificar que el reentrenamiento determinista da el mismo estado serializado y los mismos hashes.
- Comprobación de precisión numérica: comparar el forward congelado del VM con la aritmética escalar `w·x + b` y exigir un error absoluto inferior a 1e-12.
- Test de regresión en CI: fijar las predicciones esperadas para entradas como -1.5, 0.5 y 1.5 y detectar cambios accidentales en el runtime de Neural VM.
- Benchmark mínimo de arranque y carga: medir tiempos de carga de SafeTensors F64 y de ejecución de un grafo de dos parámetros en un entorno Python 3.12 con dependencias fijadas.
- Docencia y depuración de SGD: inspeccionar cómo evolucionan dos coeficientes con learning rate 0.035 durante 200 pasos y cómo se comporta el baseline de media constante (MAE 2.375) frente al modelo ajustado (MAE 1,19804959e-07 en 4 entradas de validación).
- Sanity check de serialización: comprobar que los pesos F64 se leen y escriben sin pérdida y que `config.json` mantiene la identidad del dataset y los hashes esperados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

| Metrica | Valor |
|---|---|
| MAE en validación (4 entradas sintéticas) | 1,19804959e-07 |
| MAE del baseline de media constante en entrenamiento | 2,375 |
| Error absoluto del forward congelado frente a cálculo escalar | < 1e-12 |
| Actualizaciones de entrenamiento | 200 (SGD, learning rate 0.035) |
| Reproducibilidad desde checkpoint | Verificada restaurando el paso 107 |

## Requisitos de hardware
- VRAM: no aplica; el modelo almacena dos coeficientes F64 y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: ninguna; cualquier CPU con Python 3.12 y la dependencia fijada en `requirements.txt` es suficiente.
- Cabe en cualquier equipo, incluidos entornos sin acelerador.
- Opciones de despliegue: script `predict.py` incluido; integración con vLLM, llama.cpp, Ollama o TGI no disponible ni aplicable.
- Latencia y throughput: no medidos por el autor; el despliegue no está evaluado ("Deployment performance and transfer to real observations are unmeasured").

## Comparativa con modelos similares
No disponible: no se han identificado en la información proporcionada modelos comparables de la misma categoría (regresores afines sintéticos para suites de Neural VM).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-192 | 2 coeficientes | No aplica | MAE 1,19804959e-07 (validación sintética) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo acepta escalares numéricos finitos; no procesa texto, imágenes ni audio.
- El alcance del recuento de parámetros no está verificado y el tamaño del repositorio figura como 0.0 GB; no se deben inferir tamaño de pesos ni requisitos de VRAM a partir de esos metadatos.
- El rendimiento de despliegue y la transferencia a observaciones reales no se han medido: el modelo solo está validado sobre la función sintética conocida.
- La validación se limita a 4 entradas sintéticas, por lo que las métricas tienen un alcance muy reducido.
- La integración con Transformers no está probada; el uso previsto es aritmética escalar directa desde `predict.py`.
- Solo se ejerció Python 3.12; los wrappers de otros lenguajes quedaron fuera de la evaluación, aunque el autor describe el contrato que deberían cumplir.
- Riesgo de sesgo y de alucinación no aplicable en el sentido habitual, pero cualquier entrada fuera del dominio sintético de entrenamiento produce extrapolación lineal sin garantías.
- La licencia MIT permite uso comercial y modificación siempre que se conserve el aviso de copyright y atribución; consulte `LICENSE` para los términos exactos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-192
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-192/tree/f91ac4493f730ea8bf4892c0b1fe0c391b9cd7da
- Código fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
