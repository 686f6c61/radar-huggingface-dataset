# adhithyan15/neural-vm-135

## Resumen

neural-vm-135 es un modelo regresivo afín de una entrada y una salida publicado por adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una función sintética conocida, `y = 0.875 * x + 0.125`, dentro de la suite de pruebas "Neural Graph VM stress suite" del proyecto coding-adventures. Recibe un escalar numérico finito `x` y devuelve una estimación escalar finita `ŷ`.

El modelo se distribuye en formato SafeTensors (tipo F64) con dos coeficientes numéricos: un peso y un sesgo. Por tanto, no tiene arquitectura transformer, tokenizador, ventana de contexto ni capacidades de generación de texto, razonamiento o código. Su relevancia es exclusivamente como pieza de verificación de infraestructura: permite comprobar que una implementación del Neural VM (grafo, entrenamiento y persistencia de estado) reproduce exactamente una ecuación analítica conocida.

Los pesos se entrenaron mediante SGD determinista sobre filas sintéticas ordenadas y verificables: el autor documenta que restaurar el checkpoint en el paso 122 y reproducir las filas restantes regenera el estado final serializado. Esto convierte al modelo en un artefacto útil para validar replicabilidad numérica de un motor de entrenamiento, no para tareas de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afin escalar (una entrada, una salida); no es un transformer |
| Parametros totales | 2 coeficientes numericos (peso y sesgo); alcance del recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo escalar sin secuencia) |
| Tipos de cuantizacion | No disponible; pesos en precision F64 |
| Idiomas soportados | No disponibles (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afín de un único escalar: `ŷ = weight * x + bias`. Los pesos serializados contienen exclusivamente esos dos coeficientes. El autor indica que el ejemplo en Python utiliza aritmética escalar directa y que la integración con Transformers no está probada.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas del Neural VM: compilación del grafo escalar de entrenamiento, creación del estado de parámetros y del optimizador, y envío de las filas exactas de entrenamiento en orden, con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evalúa la predicción previa a la actualización y el error cuadrático, acumula gradientes y aplica una actualización SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0,08. El autor documenta que restaurar el checkpoint en el paso 122 y reproducir las filas restantes reproduce el estado final serializado del VM, y que la salida congelada del forward coincidió con el cálculo escalar dentro de un error absoluto de 1e-12.

La ecuación generadora es `y = 0.875 * x + 0.125` y la ecuación aprendida es `ŷ = 0.875 * x + 0.12500000000000006`. Sobre 4 entradas sintéticas de validación, el MAE fue 1,38777878e-17, frente a un MAE de 0,875 para la línea base de la media constante de entrenamiento. El dataset emparejado incluye el calendario de entrenamiento ordenado y las filas de validación separadas; `config.json` registra la identidad del dataset, los ajustes de entrenamiento, la revisión fuente, el hash de los pesos y el hash del checkpoint nativo.

## Capacidades

- Regresión numérica escalar de una sola variable: devuelve una estimación finita a partir de un escalar finito.
- Acepta hasta 64 entradas escalares finitas por ejecución mediante `predict.py`.
- Pensado para comprobaciones de regresión sintética y numérica en la suite `coding-adventures`.
- Proporciona un contrato de replicabilidad: misma secuencia de filas, mismo cursor de muestras y mismo checkpoint producen el mismo estado serializado.
- No procesa texto, no tiene tokenizador y no dispone de capacidades multimodales, tool calling, agentes, razonamiento multi-paso ni multilingües.

## Casos de uso

- Pruebas de repetibilidad de un motor de entrenamiento: se ejecuta el dataset ordenado con cursor fijo y se verifica que el estado serializado coincide con el guardado en el checkpoint 122 tras reanudar, usando el MAE de 1,39e-17 como umbral de aceptación.
- Verificación de wrappers en otros lenguajes: se implementa una API equivalente de grafo, entrenamiento y estado en el lenguaje objetivo y se compara su salida forward con la aritmética escalar dentro de 1e-12 de error absoluto.
- Regresión de aritmética en precisión flotante: el modelo sirve como oráculo para detectar cambios en el redondeo de operaciones `weight * x + bias` en F64 al actualizar runtime o compilador.
- Comparación frente a línea base trivial: se usa su MAE (1,39e-17) frente a la línea base de media constante (0,875) para validar que el pipeline de evaluación distingue correctamente un ajuste real de uno nulo.
- Integración continua de un VM numérico: el script `predict.py` con `python -I -B` y dependencias fijadas permite añadir una prueba rápida y determinista de carga de SafeTensors y de salida JSON de predicciones.
- Auditoría de hashes y procedencia: el hash de pesos y el hash del checkpoint nativo en `config.json` permiten comprobar que un artefacto desplegado corresponde a la revisión fuente `75d5b596eed6c4536eb0dde0c5e4b1456846c0b9` del repositorio.
- Material docente sobre reproducibilidad: el par dataset ordenado más checkpoint intermedio ejemplifica un experimento de entrenamiento íntegramente determinista y verificable paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos aportados por el autor son de validación sintética:

| Metrica | Valor |
|---|---|
| MAE en validacion (4 entradas sinteticas) | 1,38777878e-17 |
| MAE de la linea base (media constante de entrenamiento) | 0,875 |
| Error absoluto del forward congelado frente a calculo escalar | menor que 1e-12 |
| Actualizaciones SGD | 200 |
| Tasa de aprendizaje | 0,08 |

No hay mediciones de latencia ni de throughput, y el autor declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable. Los pesos contienen dos coeficientes en F64 y el repositorio ocupa 0,0 GB; no se infiere tamaño a partir del recuento de parámetros.
- GPU recomendadas: ninguna. La inferencia es aritmética escalar y funciona en CPU.
- Ejecución en GPU de consumo: no aplica como requisito; cualquier equipo con Python 3.12 y la dependencia fijada en `requirements.txt` es suficiente.
- Opciones de despliegue: el flujo documentado es `python -m pip install -r requirements.txt` seguido de `python -I -B predict.py -1.5 0.5 1.5`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y la integración con Transformers no está probada.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neural-vm-135 | Regresor afin escalar | 2 coeficientes F64 | No aplica | MAE 1,39e-17 en 4 entradas sinteticas | MIT | Hugging Face (0 descargas, 0 likes) |
| Otros modelos de la suite Neural Graph VM de coding-adventures | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de información sobre modelos alternativos de la misma categoría funcional (regresores escalares de verificación) en la búsqueda web proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera ni comprende texto, y no tiene ventana de contexto. Cualquier uso conversacional, de código o de razonamiento está fuera de su alcance.
- Dominio estrictamente sintético: la única función aproximada es `y = 0.875 * x + 0.125`. El autor indica que la transferencia a observaciones reales no se ha medido.
- Evaluación muy reducida: las métricas de validación proceden de 4 entradas sintéticas, sin conjunto de prueba amplio ni validación externa.
- Riesgo de uso indebido por nombre: la etiqueta "neural-vm" puede llevar a confundirlo con un modelo neuronal de propósito general; sus pesos son dos escalares serializados en F64.
- Entradas restringidas: solo escalares numéricos finitos y un máximo de 64 entradas por ejecución en el script de referencia.
- Integración no verificada: la integración con Transformers no está probada y la evaluación de wrappers en lenguajes distintos de Python 3.12 queda fuera del alcance declarado por el autor.
- Sin sesgos lingüísticos aplicables, pero también sin garantías de robustez numérica más allá del rango de entradas utilizado en entrenamiento y validación; no se documentan comportamientos con valores extremos, NaN o infinitos.
- Licencia MIT: permite uso comercial y modificación, con obligación de conservar el aviso de licencia y la atribución de `LICENSE`.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-135
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-135/tree/cc5e842e55d6ca97fcf13b90dc012624ef061694
- Repositorio fuente (coding-adventures, revision fijada): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Repositorio coding-adventures: https://github.com/adhithyan15/coding-adventures
