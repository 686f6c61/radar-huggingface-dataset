# adhithyan15/neural-vm-028

## Resumen
`neural-vm-028` es un regresor afín sintético de una entrada y una salida, diseñado por el autor `adhithyan15` dentro de la suite de estrés `coding-adventures Neural Graph VM`. No es un modelo de lenguaje ni una red neuronal convencional: aprende dos coeficientes escalares (`weight` y `bias`) que aproximan la función `y = -1.875 * x + 0.875` y devuelve estimaciones escalares finitas para una entrada numérica `x`.

El modelo resuelve un problema muy acotado: validar la tubería de entrenamiento, serialización y reconstrucción de estado de una implementación de máquina virtual neuronal (Neural VM) sobre un caso de regresión trivial pero verificable. Su relevancia es exclusivamente metodológica: permite comprobar que el flujo (grafo escalar, SGD, checkpoint, pesos SafeTensors en F64) reproduce resultados de forma exacta.

Al tratarse de un artefacto sintético y de tamaño mínimo (dos coeficientes), no tiene uso fuera de pruebas numéricas y de integración. No hay arquitectura de lenguaje, contexto, ni idiomas asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (grafo Neural VM); no es un transformer ni una red profunda |
| Parametros totales | 2 coeficientes escalares (peso y sesgo) en F64; el recuento de parámetros del repo no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; acepta hasta 64 entradas escalares finitas por invocación |
| Tipos de cuantizacion | No disponible; pesos en F64 SafeTensors |
| Idiomas soportados | No aplica (modelo numérico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento
El modelo es un grafo escalar mínimo con dos parámetros entrenables que implementan `ŷ = weight * x + bias`. No hay capas de atención, embeddings, tokenización ni mecanismos de contexto. La inferencia se realiza con aritmética escalar directa; el autor indica que la integración con Transformers no está probada.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas de Neural VM: compilación del grafo escalar, creación de estado de parámetros y optimizador, y presentación de las filas del dataset en orden exacto con un cursor de muestra basado en cero. Se realizaron 200 actualizaciones SGD con tasa de aprendizaje 0.035, evaluando predicción y error cuadrático antes de cada actualización. El autor verificó la reproducibilidad restaurando el checkpoint en el paso 148 y reproduciendo el estado final serializado. La salida forward de la VM congelada coincide con el cálculo escalar dentro de 1e-12 de error absoluto.

La función objetivo es `y = -1.875 * x + 0.875` y la ecuación aprendida es `ŷ = -1.8749999935752653 * x + 0.8749998910196475`. Sobre 4 entradas de validación sintéticas, el MAE fue 1.08980352e-07, frente a 1.875 del baseline de media constante.

## Capacidades
- Regresión escalar numérica (una entrada, una salida finita).
- Evaluación por lotes de hasta 64 escalares finitos por invocación.
- Verificación numérica reproducible a partir de checkpoints (contrato de cursor de muestra y estado VM).
- Serialización y carga de pesos en SafeTensors F64.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling ni agentes.
- No tiene capacidades multilingües ni modo de razonamiento.

## Casos de uso
- **Pruebas de integración de Neural VM:** comprobar que un wrapper en otro lenguaje (fuera de Python 3.12) reproduce las APIs de grafo, entrenamiento y estado y respeta el contrato numérico del checkpoint.
- **Validación de serialización SafeTensors en F64:** verificar que los pesos se escriben y leen sin pérdida apreciable comparando la ecuación aprendida con la objetivo a 1e-12.
- **Chequeo de reproducibilidad de checkpoints:** restaurar el paso 148 y comparar el estado final con el serializado tras 200 actualizaciones SGD.
- **Baseline de regresión sintética:** usar el MAE de 1.08980352e-07 como referencia frente al baseline de media constante (1.875) en pipelines de evaluación.
- **Banco de pruebas de inferencia escalar por lotes:** ejecutar `predict.py` con hasta 64 entradas para testear el formateo JSON de salida (`weight * x + bias`).
- **Prueba de regresión en CI:** detectar cambios que alteren el contrato numérico del modelo o del wrapper de la VM comparando predicciones frente a la ecuación objetivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico reportado es de validación sintética:

| Metrica | Valor |
|---|---|
| MAE en 4 entradas sintéticas de validación | 1.08980352e-07 |
| MAE del baseline de media constante | 1.875 |
| Error absoluto forward VM vs cálculo escalar | ≤ 1e-12 |
| Actualizaciones de entrenamiento | 200 (SGD, lr 0.035) |

## Requisitos de hardware
- VRAM: no disponible; el modelo tiene dos coeficientes escalares y no requiere GPU.
- GPU recomendadas: no aplica; ejecutable en CPU.
- Cabe en cualquier consumer GPU, y también en CPU sin requisitos significativos.
- Despliegue: script `predict.py` con Python 3.12 y dependencias fijadas en `requirements.txt`; carga SafeTensors F64. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la inferencia es aritmética escalar directa.

## Comparativa con modelos similares
No disponible. No se han identificado modelos comparables en la información proporcionada; el artefacto es un regresor escalar sintético para una suite de pruebas interna, sin equivalentes públicos referenciados.

## Limitaciones y advertencias
- Modelo sintético: aproxima una función lineal conocida, no datos reales; el autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no están medidos.
- Sin capacidades de lenguaje, visión ni agentes; no apto para tareas generativas.
- Integración con Transformers no probada.
- Solo se ejercitó Python 3.12; otros wrappers de lenguaje quedan fuera de la evaluación.
- Licencia MIT: permite uso comercial con atribución, según el archivo `LICENSE` del repositorio.
- Riesgo de alucinación: no aplica en sentido generativo, pero las predicciones solo son fiables dentro del dominio de entradas escalares finitas y del rango sintético empleado.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces
- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-028
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-028/tree/a2b6f3b2fe36130242a29c88ff34009311b6e323
- Repositorio fuente (commit `75d5b596eed6c4536eb0dde0c5e4b1456846c0b9`): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
