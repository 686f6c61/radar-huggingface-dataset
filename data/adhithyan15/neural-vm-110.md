# adhithyan15/neural-vm-110

## Resumen

`adhithyan15/neural-vm-110` es un modelo de regresion afin de una entrada y una salida, publicado por el usuario adhithyan15 dentro de la suite de pruebas sinteticas `coding-adventures` Neural Graph VM. No es un modelo de lenguaje: recibe un escalar numerico finito `x` y devuelve una estimacion escalar `y = weight * x + bias`, con dos unicos coeficientes numericos almacenados en formato SafeTensors (F64).

El modelo se ha entrenado para aproximar una funcion objetivo sintetica conocida, `y = 0.375 * x - 1.125`, mediante una interfaz publica de Neural VM que compila un grafo escalar de entrenamiento y aplica 200 actualizaciones SGD con tasa de aprendizaje 0.065. Los coeficientes aprendidos (`0.3750000000000003` y `-1.1249999999999984`) coinciden con la ecuacion generadora hasta precision de coma flotante.

Su relevancia es acotada pero clara: sirve como prueba de referencia para validar implementaciones de neural graphs, serializacion de estados, reanudacion desde checkpoints y reproducibilidad numerica entre lenguajes. Las metricas de despliegue y la transferencia a observaciones reales no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afin escalar, grafo Neural VM de una entrada y una salida |
| Parametros totales | 2 coeficientes numericos (peso y sesgo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; maximo de 64 entradas escalares finitas por inferencia) |
| Tipos de cuantizacion | no disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor afin de dos parametros, `y = weight * x + bias`, compilado como grafo escalar dentro de la interfaz publica Neural VM. El entrenamiento utilizo Python 3.12 y ejecuto 200 actualizaciones SGD con tasa de aprendizaje 0.065 sobre las filas ordenadas exactas del dataset sintetico, con un identificador de secuencia fijo y un cursor de muestra basado en cero. En cada paso se evaluaba la prediccion previa a la actualizacion y el error cuadratico, se acumulaban gradientes y se aplicaba una unica actualizacion SGD.

La validacion incluyo la restauracion del checkpoint en el paso 66 y la reproduccion de las filas restantes, obteniendo el mismo estado serializado final de la VM. La salida congelada del forward coincidio con el calculo escalar dentro de un error absoluto de 1e-12. Sobre 4 entradas sinteticas de validacion, el MAE fue 1,52655666e-15, frente a 0,375 de la linea base constante (media de entrenamiento). El dataset emparejado, `config.json` (identidad del dataset, ajustes de entrenamiento, revision de origen, hash de pesos y hash del checkpoint nativo) y el codigo fuente estan enlazados en la seccion final.

## Capacidades

- Regresion sintetica afin escalar sobre un unico valor numerico finito de entrada.
- Prediccion determinista de `y = 0.375 * x - 1.125` con error de redondeo en coma flotante.
- Procesamiento por lotes de hasta 64 entradas escalares finitas por llamada mediante `predict.py`.
- Carga de pesos F64 en SafeTensors y ejecucion autonoma en Python 3.12 con dependencias fijadas.
- Reproduccion de estado desde checkpoint (paso 66 verificado) y comparacion contra linea base constante.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Validacion de implementaciones de grafos Neural VM: una implementacion de una API equivalente (grafo, entrenamiento y estado) puede comparar su salida escalar contra `y = 0.375 * x - 1.125` con tolerancia de 1e-12, como se hizo en la validacion del autor.
- Pruebas de serializacion y reanudacion de checkpoints: el par estado-en-paso-66 y estado-final permite verificar que un wrapper recupera e itera exactamente el mismo estado numerico.
- Comprobacion de reproducibilidad entre lenguajes: cualquier wrapper que exponga un contrato numerico, de cursor de muestra y de checkpoint equivalentes puede ejecutar el mismo flujo de 200 pasos SGD con lr 0.065.
- Pruebas de regresion numerica en pipelines de datos sinteticos: sustituir una funcion lineal conocida para detectar errores de redondeo o de carga de pesos F64.
- Smoke test de integracion SafeTensors: un repositorio de 2 coeficientes y lectura F64 sirve para comprobar codigo de carga de tensores en entornos de CI.
- Linea base trivial en experimentos de regresion: el MAE de 1,52655666e-15 frente al 0,375 del predictor constante establece un limite inferior de error para comparar otros modelos sobre el mismo dataset.

## Benchmarks y rendimiento

| Metrica | neural-vm-110 | Linea base constante (media de entrenamiento) |
|---|---|---|
| MAE en validacion (4 entradas sinteticas) | 1,52655666e-15 | 0,375 |
| Error absoluto del forward congelado frente a calculo escalar | <= 1e-12 | no aplica |
| Actualizaciones SGD | 200 (lr 0,065) | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible; el modelo no es aplicable a dichas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable. El repositorio ocupa 0,0 GB (sin redondear, 2 coeficientes F64) y cabe en CPU.
- GPU recomendadas: no aplica; cualquier CPU con Python 3.12 y dependencias fijadas es suficiente.
- Cabe en cualquier GPU consumer porque no requiere GPU.
- Opciones de despliegue: el script `predict.py` del autor (`python -I -B predict.py -1.5 0.5 1.5`). La integracion con Transformers no esta probada. No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput: no disponibles; con dos operaciones escalares por entrada, el coste dominante es el arranque del interprete de Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-vm-110 | 2 coeficientes F64 | no aplica (max. 64 entradas) | Regresion afin escalar | MIT | Hugging Face, 0 descargas, 0 likes |
| Predictor constante (media de entrenamiento) | 1 coeficiente | no aplica | Regresion constante | no aplica | Linea base del mismo dataset |
| Modelos comparables de la suite Neural VM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen otros modelos publicados en la misma categoria; la unica alternativa comparable documentada en la informacion disponible es la linea base constante.

## Limitaciones y advertencias

- Dominio estrictamente sintetico: la model card declara explicitamente que el rendimiento en despliegue y la transferencia a observaciones reales no se han medido.
- Entrada restringida: solo escalares numericos finitos; maximo de 64 entradas por inferencia. No procesa texto, imagenes ni secuencias.
- Sin sesgos linguisticos conocidos por no ser un modelo de lenguaje, pero tampoco hay evaluacion de robustez numerica fuera del rango de entrenamiento.
- Riesgo de alucinacion no aplicable; el modelo unicamente aplica una transformacion afin.
- Licencia MIT: permite uso comercial y modificacion, con obligacion de incluir el aviso de copyright y atribucion segun el archivo `LICENSE`.
- La integracion con Transformers no esta probada; solo el script `predict.py` y el contrato de la API Neural VM estan verificados en Python 3.12.
- El alcance del recuento de parametros no esta verificado por la plataforma; las cifras de parametros proceden de la model card y de la descripcion del propio autor.
- Los demas wrappers de lenguaje declarados por el autor quedan fuera de la evaluacion realizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-110
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-110/tree/375d892ffd351a534d04f60cd89eb58b923af483
- Codigo fuente (coding-adventures, revision 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
- Licencia: archivo `LICENSE` en el repositorio del modelo (MIT)
