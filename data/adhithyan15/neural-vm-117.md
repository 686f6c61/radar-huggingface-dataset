# adhithyan15/neural-vm-117

## Resumen

`neural-vm-117` es un modelo de regresión afín de una entrada y una salida publicado por el usuario `adhithyan15` en Hugging Face. Su objetivo no es el procesamiento de lenguaje natural, sino aproximar una función sintética conocida (`y = 0.375 * x + 0.625`) dentro de la suite de pruebas `Neural Graph VM` del proyecto `coding-adventures`. Recibe un escalar numérico finito `x` y devuelve un escalar finito `ŷ`.

El modelo se entrenó con 200 actualizaciones SGD (learning rate 0,05) sobre filas sintéticas ordenadas y alcanzó una MAE de 1,41937295e-11 en cuatro entradas de validación sintéticas, frente a una MAE de 0,375 de la línea base constante (media de entrenamiento). Los coeficientes aprendidos (`0.3749999999958067` y `0.6249999999858062`) coinciden con la ecuación generadora hasta aproximadamente 11-14 dígitos decimales.

Es relevante únicamente como pieza de verificación numérica y de contrato de checkpoint: no es un LLM, no procesa texto ni dispone de contexto, y el propio autor indica que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido. El repositorio ocupa 0,0 GB y el recuento de parámetros no está verificado; según la model card, los pesos contienen dos coeficientes numéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (una entrada, una salida); no es un transformer |
| Parametros totales | 2 coeficientes numéricos según la model card (recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor lineal afín de un único escalar: `ŷ = weight * x + bias`. El autor indica que los pesos contienen dos coeficientes numéricos y que el ejemplo en Python emplea aritmética escalar directa; la integración con Transformers no está probada. No hay capas de atención, embeddings, tokenizador ni ventana de contexto.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas de `Neural VM`: se compiló el grafo escalar de entrenamiento, se crearon el estado de parámetros y del optimizador y se enviaron las filas de entrenamiento en su orden exacto con un ID de secuencia fijo y un cursor de muestra base cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD; se realizaron 200 actualizaciones con learning rate 0,05. Restaurar el checkpoint en el paso 62 y reproducir las filas restantes reprodujo el estado final serializado. La salida forward congelada coincidió con el cálculo escalar dentro de un error absoluto de 1e-12. En cuatro entradas de validación sintéticas la MAE fue 1,41937295e-11, frente a 0,375 de la línea base constante.

## Capacidades

- Regresión escalar sintética: aproxima `y = 0.375 * x + 0.625` a partir de un único escalar finito `x`.
- Procesamiento por lotes de hasta 64 entradas escalares finitas mediante el script `predict.py`, que devuelve el ID del modelo y predicciones JSON de `y = weight * x + bias`.
- Verificación numérica de contrato: reproduce el estado serializado al restaurar checkpoints y coincide con el cálculo escalar dentro de 1e-12.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Pruebas de humo de pipelines de serialización: cargar los SafeTensors F64, ejecutar `predict.py` con valores como `-1.5`, `0.5` y `1.5` y comprobar que la salida coincide con `0.375 * x + 0.625` dentro de 1e-12, lo que valida el contrato de pesos y el wrapper de inferencia.
- Verificación de contratos de checkpoint en un VM de entrenamiento: restaurar el estado del paso 62 y reproducir las filas restantes para comprobar que el replay determinista genera el mismo estado final serializado.
- Integración continua de wrappers de Neural VM en otros lenguajes: usar este modelo como caso de referencia con grafos, API de entrenamiento y API de estado equivalentes, manteniendo el contrato numérico, de cursor de muestra y de checkpoint.
- Docencia y demostraciones de descenso de gradiente: ilustrar 200 actualizaciones SGD con learning rate 0,05 sobre un objetivo afín conocido y comparar la MAE final (1,4e-11) con la línea base constante (0,375).
- Validación de precisión numérica de formatos de almacenamiento: comparar la lectura de SafeTensors F64 frente a aritmética escalar directa y detectar pérdidas de precisión por conversión a float32.
- Benchmark de infraestructura de bajo nivel: como el modelo es un grafo escalar mínimo, sirve para medir sobrecarga de carga, compilación de grafo y ejecución en un entorno Neural VM sin el ruido de un modelo grande.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MAE en validación (4 entradas sintéticas) | 1,41937295e-11 |
| MAE de la línea base constante (media de entrenamiento) | 0,375 |
| Error absoluto forward congelado frente a cálculo escalar | < 1e-12 |
| Coeficiente aprendido (peso) | 0,3749999999958067 (objetivo 0,375) |
| Coeficiente aprendido (sesgo) | 0,6249999999858062 (objetivo 0,625) |

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra tarea de lenguaje, y el autor declara que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Requisitos de hardware

- VRAM estimada: no disponible; el recuento de parámetros no está verificado y el tamaño del repositorio es de 0,0 GB. Según la model card, los pesos contienen dos coeficientes numéricos en F64, por lo que la huella en memoria es despreciable, pero no se ofrece una cifra oficial.
- GPU recomendadas: no disponible; el autor no publica requisitos de GPU. El modelo puede ejecutarse en CPU con aritmética escalar.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo y también en CPU, dado el tamaño declarado de los pesos; no hay mediciones publicadas.
- Opciones de despliegue: el flujo documentado es `python -I -B predict.py` con Python 3.12 y las dependencias fijadas en `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la integración con Transformers está sin probar.
- Latencia y throughput: no disponibles. No se han publicado mediciones de latencia ni de rendimiento en despliegue.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresores escalares sintéticos empaquetados como SafeTensors para una suite de pruebas de Neural VM).

## Limitaciones y advertencias

- El modelo solo acepta escalares numéricos finitos; no procesa texto, imágenes ni audio. No tiene tokenizador ni ventana de contexto.
- La model card limita el uso a regresión sintética y comprobaciones de regresión numérica; el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.
- El entrenamiento se validó únicamente con Python 3.12; otros wrappers de lenguaje quedaron fuera de la evaluación.
- La integración con Transformers no está probada y los pesos deben interpretarse con aritmética escalar directa.
- El recuento de parámetros no está verificado y el tamaño del repositorio figura como 0,0 GB, por lo que no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de esos metadatos.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo extrapola linealmente y no está validado fuera del rango de las filas sintéticas de entrenamiento y validación.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; debe conservarse el archivo `LICENSE` y la atribución del proyecto `coding-adventures`.
- El checkpoint está acoplado a un contrato concreto de grafo, cursor de muestra y estado del VM; cambiar ese contrato puede invalidar la reproducibilidad del replay.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-117
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-117/tree/242f401166f1ebf0e8eec7d8b4d911ba72d9f29a
- Código fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
