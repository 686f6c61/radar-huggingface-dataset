# adhithyan15/neural-vm-172

## Resumen

neural-vm-172 es un modelo de regresión afín de una entrada y una salida publicado por adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una función sintética conocida, `y = 1.875 * x + (-0.625)`, dentro de la suite de pruebas "Neural Graph VM stress suite" del proyecto `coding-adventures`. Acepta un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

El repositorio contiene únicamente dos coeficientes numéricos en formato SafeTensors (tipo F64) y un script `predict.py` que realiza aritmética escalar directa. Su relevancia es exclusivamente como banco de pruebas de infraestructura de entrenamiento e inferencia (grafos de cómputo, gestión de estado del optimizador, checkpoints y reproducibilidad), no como componente de aplicaciones reales.

La licencia es MIT, el tamaño del repo es de 0,0 GB y no se declaran idiomas ni pipeline de Hugging Face. La model card indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afin escalar (una entrada, una salida); no es un transformer |
| Parametros totales | 2 coeficientes numericos (peso y sesgo); recuento de parametros sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de un unico escalar; hasta 64 entradas por invocacion del script) |
| Tipos de cuantizacion | No disponible; pesos en F64 SafeTensors |
| Idiomas soportados | No disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

El modelo es una regresión lineal unidimensional: `ŷ = weight * x + bias`. La ecuación generadora del dataset es `y = 1.875 * x + (-0.625)` y la ecuación aprendida es `ŷ = 1.875000013261129 * x + (-0.6249998891843832)`. Los pesos se almacenan como dos coeficientes numéricos en SafeTensors de precisión F64 y la inferencia de ejemplo se realiza con aritmética escalar directa en Python; la integración con Transformers no está probada.

El entrenamiento se ejecutó en Python 3.12 a través de interfaces públicas de Neural VM: compilación del grafo escalar, creación del estado de parámetros y del optimizador, y envío de las filas de entrenamiento en orden exacto con un identificador de secuencia fijo y un cursor de muestra basado en cero. Se realizaron 200 actualizaciones con SGD y tasa de aprendizaje 0,035, evaluando en cada paso la predicción previa a la actualización y el error cuadrático, acumulando gradientes y aplicando una actualización. La restauración del checkpoint en el paso 136 y la repetición de las filas restantes reprodujo el estado final serializado de la VM. La salida congelada de la VM coincidió con el cálculo escalar dentro de un error absoluto de 1e-12.

## Capacidades

- Regresión sintética escalar: aproxima la función afín `y = 1.875 * x - 0.625` para entradas numéricas finitas.
- Inferencia por lotes pequeña: el script `predict.py` acepta hasta 64 entradas escalares finitas por invocación y devuelve el ID del modelo y predicciones en JSON.
- Verificación numérica: sirve como comprobación de regresión numérica frente a una referencia analítica.
- Reproducibilidad de entrenamiento: permite restaurar checkpoints y reproducir el estado final del entrenamiento.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso

- Pruebas de regresión numérica en CI: usar el modelo como referencia para verificar que un pipeline de inferencia devuelve valores coherentes con `1.875 * x - 0.625` dentro de tolerancias definidas (por ejemplo, 1e-12 en error absoluto).
- Validación de infraestructura de entrenamiento: comprobar que un wrapper en otro lenguaje expone correctamente las APIs de grafo, entrenamiento y estado de Neural VM, reproduciendo el checkpoint del paso 136 y las 64 actualizaciones restantes.
- Verificación de serialización SafeTensors F64: confirmar que la carga de pesos de doble precisión no introduce pérdida de precisión en el pipeline de lectura.
- Test de contrato de entrada y salida: validar que el sistema rechaza o gestiona correctamente entradas no finitas y lotes superiores a 64 escalares.
- Benchmark mínimo de latencia de arranque: medir el coste de carga de un modelo de dos coeficientes para comparar con modelos mayores en pruebas de arranque en frío.
- Documentación de referencia del proyecto `coding-adventures`: servir como ejemplo reproducible de entrenamiento con SGD (200 pasos, learning rate 0,035) y de comparación frente a la línea base de la media de entrenamiento (MAE 1,875).

## Benchmarks y rendimiento

| Metrica | neural-vm-172 | Linea base (media de entrenamiento) |
|---|---|---|
| MAE en validacion (4 entradas sinteticas) | 1.10815617e-07 | 1.875 |
| Error absoluto frente a calculo escalar (salida congelada de la VM) | <= 1e-12 | No aplica |
| Ecuacion aprendida | 1.875000013261129 * x - 0.6249998891843832 | No aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no tiene capacidades de lenguaje.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; los pesos son dos escalares F64 (16 bytes) y el script usa aritmética escalar directa.
- GPU recomendadas: no se requiere GPU; cualquier CPU con Python 3.12 es suficiente.
- Cabe en cualquier GPU de consumo y también en entornos sin GPU.
- Opciones de despliegue: el script `predict.py` incluido con Python 3.12 y las dependencias fijadas en `requirements.txt`. No hay integración probada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han medido en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-172 | 2 coeficientes F64 | No aplica (escalar) | MAE 1,108e-07 en 4 entradas sinteticas | MIT | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la misma categoría (regresores escalares sintéticos de la suite Neural Graph VM).

## Limitaciones y advertencias

- Ámbito estrictamente sintético: aproxima una única función afín conocida; no generaliza a datos reales ni a funciones no lineales.
- El rendimiento en despliegue y la transferencia a observaciones reales no se han medido, según la propia model card.
- La evaluación se limita a 4 entradas de validación sintéticas; la evidencia estadística es mínima.
- La integración con Transformers no está probada y no hay pipeline declarado en Hugging Face.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No hay sesgos lingüísticos ni de contenido porque el modelo no procesa texto, pero tampoco ofrece ninguna capacidad de razonamiento o generación.
- Solo se ha ejercitado con Python 3.12; los wrappers en otros lenguajes quedan fuera de la evaluación realizada por el autor.
- La licencia MIT permite uso comercial, pero el uso práctico queda limitado a pruebas de infraestructura y regresión numérica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-172
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-172/tree/08579b40a59fdedf69800502f8bd4c2289f98732
- Repositorio fuente (commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
