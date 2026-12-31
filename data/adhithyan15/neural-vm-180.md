# adhithyan15/neural-vm-180

## Resumen

neural-vm-180 es un modelo de regresión afín de una entrada y una salida publicado por adhithyan15 en Hugging Face. No es un modelo de lenguaje: aprende la función sintética `y = 2.125 * x - 1.125` dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`, y produce una estimación escalar `ŷ` a partir de un escalar finito `x`. Su interés es fundamentalmente de validación numérica: sirve para comprobar que el grafo de entrenamiento, el estado del optimizador y la serialización de pesos del VM se comportan de forma reproducible.

El repositorio es mínimo: los pesos contienen dos coeficientes numéricos en SafeTensors (F64) y el autor indica que la integración con Transformers no está probada. El entrenamiento consistió en 200 actualizaciones SGD con tasa de aprendizaje 0.035 sobre un conjunto sintético ordenado, y la validación reporta un MAE de 2.11904935e-07 frente a un baseline de 2.125.

Es relevante ahora únicamente como artefacto de referencia para pipelines de regresión sintética y comprobaciones de reproducibilidad de checkpoints, no como componente de aplicaciones de propósito general. La licencia MIT facilita su reutilización y verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín de una entrada y una salida (dos coeficientes: peso y sesgo) |
| Parametros totales | 2 coeficientes numericos; el recuento del Hub no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no procesa secuencias de texto) |
| Tipos de cuantizacion | No disponible; pesos almacenados en F64 |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

El modelo es un regresor afín escalar: `ŷ = weight * x + bias`. Los coeficientes aprendidos son `2.125000040939411` y `-1.1249997880950648`, que aproximan la ecuación generadora `y = 2.125 * x + (-1.125)`. No hay capas de atención, embeddings ni tokenizador; la predicción se realiza mediante aritmética escalar directa en el ejemplo de Python proporcionado.

El entrenamiento se ejecutó con Python 3.12 a través de las interfaces públicas de Neural VM: se compiló el grafo de entrenamiento escalar, se crearon los estados de parámetros y optimizador, y se enviaron las filas de entrenamiento del dataset en su orden exacto con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD; se realizaron 200 actualizaciones con tasa de aprendizaje 0.035. El autor verificó que restaurar el checkpoint en el paso 149 y reproducir las filas restantes regenera el estado final serializado del VM, y que la salida forward congelada coincide con el cálculo escalar con un error absoluto inferior a 1e-12.

## Capacidades

- Regresión escalar de una entrada y una salida sobre valores numéricos finitos.
- Acepta hasta 64 entradas escalares finitas por script de predicción y devuelve el identificador del modelo y predicciones en JSON.
- Validación numérica y comprobaciones de reproducibilidad de checkpoints dentro de la suite Neural Graph VM.
- No ofrece generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Validación de pipelines de entrenamiento en Neural VM: el modelo permite comprobar que un wrapper reproduce el grafo escalar, el estado del optimizador y los coeficientes serializados con la tolerancia declarada de 1e-12 en forward.
- Comprobación de reproducibilidad de checkpoints: reanudar desde el paso 149 y reenviar las filas restantes debe regenerar los mismos pesos, lo que sirve como prueba de regresión ante cambios en el runtime.
- Pruebas de serialización en SafeTensors F64: verificar que las herramientas de carga y escritura preservan dos coeficientes flotantes sin pérdida de precisión relevante.
- Integración continua numérica: incluir el script `predict.py` en CI para detectar regresiones en operaciones de punto flotante o en el manejo de cursores de muestras tras actualizaciones de dependencias.
- Referencia de baseline en experimentos sintéticos: comparar regresores propios frente al MAE de validación de 2.11904935e-07 sobre las cuatro entradas de validación del dataset emparejado.
- Docencia y depuración de SGD: el caso de 200 pasos con tasa 0.035 sobre una función lineal conocida permite ilustrar convergencia, acumulación de gradientes y restauración de estado.
- Prueba de contrato de API entre lenguajes: el autor señala que cualquier lenguaje puede ejecutar el flujo mediante un wrapper que exponga los mismos grafos y contratos de estado; este modelo sirve como caso de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la validación del ajuste sintético:

| Metrica | Valor |
|---|---|
| MAE en 4 entradas sinteticas de validacion | 2.11904935e-07 |
| MAE del baseline constante (media de entrenamiento) | 2.125 |

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; los pesos son dos coeficientes F64 y la predicción es aritmética escalar.
- GPU recomendadas: no aplica; se ejecuta en CPU sin requisito específico.
- Cabe en cualquier GPU de consumo y en entornos sin GPU.
- Opciones de despliegue: script de Python 3.12 con `predict.py` y dependencias fijadas; no hay integración probada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el cálculo por entrada es una multiplicación y una suma en punto flotante de doble precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-180 | 2 coeficientes | No aplica | MAE 2.11904935e-07 en 4 entradas sinteticas | MIT | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo aproxima una función lineal sintética concreta (`y = 2.125 * x - 1.125`); fuera de ese dominio no hay garantía de validez.
- El autor indica explícitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto ni soporte multilingüe.
- Acepta únicamente entradas escalares finitas y como máximo 64 por invocación en el script de ejemplo.
- La integración con Transformers no está probada; el uso previsto es aritmética escalar directa.
- Las métricas de validación se calculan sobre 4 entradas sintéticas, una muestra demasiado pequeña para extrapolar comportamiento.
- El campo de parámetros del Hub no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual, al no generar texto; el riesgo es de uso indebido del regresor fuera de su rango de entrenamiento.
- Eliminación de dependencias: el script asume Python 3.12 y dependencias fijadas; cambios de versión pueden alterar el comportamiento numérico.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; el archivo `LICENSE` del repositorio detalla los términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-180
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-180/tree/f77570cffb7329135acf49d556868ce1f90edd5d
- Repositorio fuente (coding-adventures, revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
