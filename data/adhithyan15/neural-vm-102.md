# adhithyan15/neural-vm-102

## Resumen

neural-vm-102 es un modelo de regresion afin de una entrada y una salida publicado por el usuario adhithyan15 en Hugging Face. No es un modelo de lenguaje: aproxima una funcion sintetica conocida, `y = 0.125 * x + (-0.625)`, dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`. Acepta un escalar numerico finito `x` y devuelve un escalar finito `ŷ`.

Su relevancia es instrumental: sirve como caso de control para validar la serializacion de pesos en SafeTensors, el bucle de entrenamiento con SGD, la restauracion de checkpoints y la paridad numerica entre el motor VM y un calculo escalar directo. El modelo se entreno con 200 actualizaciones SGD a learning rate 0.065 sobre un dataset sintetico ordenado, y la ecuacion aprendida coincide con la generadora hasta el error de coma flotante.

El repositorio tiene un tamano de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y se publico el 30 de diciembre de 2026. No hay integracion con Transformers ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afin escalar (dos coeficientes: peso y sesgo) sobre Neural Graph VM |
| Parametros totales | 2 coeficientes numericos (el recuento de parametros del Hub no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada escalar; el script de ejemplo admite hasta 64 escalares finitos por invocacion) |
| Tipos de cuantizacion | no disponible; los pesos se almacenan en F64 SafeTensors |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

El modelo es una regresion lineal de una variable con dos parametros: `ŷ = weight * x + bias`. No emplea atencion, capas transformer ni estado recurrente. La model card indica que los pesos contienen dos coeficientes numericos y que el ejemplo de Python utiliza aritmetica escalar directa, sin capa de abstraccion de Transformers.

El entrenamiento se ejecuto en Python 3.12 a traves de las interfaces publicas de Neural VM: se compilo el grafo escalar de entrenamiento, se creo el estado de parametros y del optimizador, y se enviaron las filas de entrenamiento del dataset en el orden exacto, con un identificador de secuencia fijo y un cursor de muestras basado en cero. Cada paso evaluo la prediccion previa a la actualizacion y el error cuadratico, acumulo gradientes y aplico una actualizacion SGD. Se realizaron 200 actualizaciones con learning rate 0.065. La verificacion de determinismo consistio en restaurar el checkpoint del paso 53 y reproducir las filas restantes, obteniendo el mismo estado VM serializado. La salida congelada del forward de la VM coincidio con el calculo escalar con un error absoluto inferior a 1e-12.

## Capacidades

- Regresion escalar de una entrada y una salida sobre valores finitos.
- Aproximacion de la funcion sintetica `y = 0.125 * x - 0.625` con la ecuacion aprendida `ŷ = 0.12500000000000033 * x - 0.6249999999999991`.
- Procesamiento por lotes de hasta 64 escalares finitos por invocacion mediante `predict.py`, que devuelve el ID del modelo y predicciones en JSON.
- Verificacion numerica de paridad entre el motor VM y aritmetica escalar (tolerancia de 1e-12).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.
- No dispone de integracion con Transformers; la model card indica que esa integracion no esta probada.

## Casos de uso

- Pruebas de regresion numerica en CI: el modelo actua como referencia de salida conocida para comprobar que una modificacion del motor VM no altera el resultado del forward mas alla de 1e-12 de error absoluto.
- Validacion de serializacion SafeTensors en F64: cargar los pesos y comprobar que los dos coeficientes se recuperan con precision de doble coma flotante frente a la ecuacion generadora.
- Verificacion de determinismo de checkpoints: restaurar el estado del paso 53 y reproducir las filas restantes para confirmar que el estado VM final serializado es identico, tal como describe la model card.
- Pruebas de bucle de entrenamiento: usar las 200 actualizaciones SGD con learning rate 0.065 como caso de control para validar acumulacion de gradientes y actualizacion de parametros en un wrapper de otro lenguaje.
- Comprobacion de contratos de API en wrappers: cualquier lenguaje que exponga interfaces equivalentes de grafo, entrenamiento y estado de Neural VM puede ejecutar el flujo y comparar su salida con este checkpoint de referencia.
- Sanidad de pipelines de datos sinteticos: verificar que el cargador respeta el orden exacto de las filas y el cursor de muestras del dataset emparejado, comparando la MAE de validacion esperada de 9.02e-16 frente a la linea base de la media de entrenamiento (0.125).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE en validacion (4 entradas sinteticas) | 9.02056208e-16 |
| MAE de la linea base con la media de entrenamiento | 0.125 |
| Error absoluto del forward congelado de la VM frente a calculo escalar | inferior a 1e-12 |
| Reproducibilidad tras restaurar el checkpoint del paso 53 | estado VM final identico |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es un modelo de lenguaje. La model card indica explicitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo almacena dos coeficientes en F64 y el script de ejemplo usa aritmetica escalar, por lo que no requiere acelerador. El recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- GPU recomendadas: no disponible; no se requiere GPU segun la informacion disponible.
- Ejecucion en GPU de consumo: no aplica. El flujo descrito es Python 3.12 con la dependencia fijada en `requirements.txt` y ejecucion en CPU.
- Opciones de despliegue: script `predict.py` con Python 3.12 (`python -I -B predict.py -1.5 0.5 1.5`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y la integracion con Transformers no esta probada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-102 | 2 coeficientes | no aplica (escalar) | MAE 9.02e-16 en validacion sintetica | MIT | Hugging Face, repo de 0.0 GB |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada otros modelos de la misma categoria (regresores escalares de la suite Neural Graph VM) con los que establecer una comparativa. La referencia interna de comparacion es la linea base de la media de entrenamiento, con una MAE de 0.125.

## Limitaciones y advertencias

- Alcance estrictamente sintetico: la model card advierte de que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido. No debe usarse como regresor sobre datos reales.
- Entrada restringida a escalares finitos; el ejemplo admite como maximo 64 escalares por invocacion. Valores no finitos (NaN, infinito) quedan fuera del contrato descrito.
- Sesgos conocidos: no disponibles. Al tratarse de una funcion afin sintetica, no hay corpus de entrenamiento con sesgos sociales o linguisticos, pero tampoco hay evaluacion al respecto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo relevante es el error de extrapolacion fuera del rango de ajuste, que no se ha medido.
- Limitaciones de contexto e idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: MIT, permite uso comercial con atribucion segun el fichero `LICENSE`. La model card remite a el para la licencia y la atribucion.
- Integracion con Transformers no probada; el flujo solo se ha ejercitado en Python 3.12 y otros wrappers de lenguaje quedan fuera de la evaluacion.
- Estado del repositorio: 0 descargas y 0 likes, con un tamano de repo de 0.0 GB, lo que indica que no es un artefacto con uso productivo contrastado.
- El recuento de parametros del Hub no esta verificado y no debe interpretarse como indicador del tamano de los pesos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/adhithyan15/neural-vm-102)
- [Dataset emparejado](https://huggingface.co/datasets/adhithyan15/neural-vm-102/tree/770a6cc407613ad9575740aacd6363585b405abb)
- [Repositorio coding-adventures (revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9)](https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9)
