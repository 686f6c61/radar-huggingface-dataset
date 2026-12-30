# adhithyan15/neural-vm-128

## Resumen

neural-vm-128 es un modelo extremadamente pequeno de regresion affine de una entrada y una salida, publicado por adhithyan15 bajo licencia MIT. No es un modelo de lenguaje ni una red neuronal profunda en el sentido habitual: es un caso de prueba sintetico de la suite Neural Graph VM de `coding-adventures`, disenado para verificar el correcto funcionamiento de operaciones de entrenamiento, serializacion de estado y evaluacion numerica dentro de una maquina virtual de grafos neuronales.

El modelo aprende una funcion lineal sencilla: `y = 0.625 * x + 0.875`. Tras 200 actualizaciones SGD con tasa de aprendizaje 0.035, los coeficientes aprendidos (`0.6250000070425545 * x + 0.874999880539685`) reproducen la funcion objetivo dentro de tolerancias numericas muy estrictas. El modelo consta de dos coeficientes escalares almacenados en formato SafeTensors F64 y no guarda relacion con arquitecturas transformer, MoE o SSM.

Su relevancia es exclusivamente metodologica: sirve como prueba de regresion reproducible para validar implementaciones de frameworks de entrenamiento numerico, verificando que las operaciones de grafo, el cursor de muestras, la acumulacion de gradientes y el checkpointing se comportan de forma determinista (se reprodujo el estado final reanudando desde el paso 126).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor affine escalar (no transformer); un peso y un sesgo |
| Parametros totales | 2 coeficientes escalares |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada escalar unica) |
| Tipos de cuantizacion | No disponible (pesos en F64 SafeTensors) |
| Idiomas soportados | No disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64) |

## Arquitectura y entrenamiento

La arquitectura es un regresor affine de un unico escalar de entrada y un unico escalar de salida, con dos parametros entrenables (peso y sesgo). No incorpora capas ocultas, atencion, recurrencia ni componentes de mezcla de expertos. El calculo de inferencia se realiza mediante aritmetica escalar directa (`y = weight * x + bias`), y la integracion con `transformers` no ha sido probada.

El entrenamiento se ejecuto en Python 3.12 a traves de las interfaces publicas de Neural VM: compilacion del grafo escalar, creacion del estado de parametros y optimizador, y envio de las filas de entrenamiento sinteticas en orden exacto con identificador de secuencia fijo y cursor de muestras base cero. Cada paso evaluo la prediccion previa a la actualizacion y el error cuadratico, acumulo gradientes y aplico una actualizacion SGD. Se realizaron 200 actualizaciones con tasa de aprendizaje 0.035. La reanudacion desde el checkpoint del paso 126 reprodujo el estado final serializado, y la salida forward congelada coincidio con el calculo escalar dentro de un error absoluto de 1e-12. En 4 entradas sinteticas de validacion, el MAE fue 1,19460315e-07 frente a un MAE de linea base por media constante de 0,625.

## Capacidades

- Regresion escalar affine de una entrada y una salida para entradas numericas finitas (hasta 64 valores por invocacion en el script de ejemplo).
- Calculo exacto de `y = weight * x + bias` con los coeficientes aprendidos.
- Pruebas de regresion numerica y validacion de pipelines de entrenamiento deterministas.
- Verificacion de contratos de checkpointing y reanudacion de estado en Neural VM.
- No soporta generacion de texto, codigo, matematicas simbolicamente, vision, audio, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Pruebas unitarias de frameworks de entrenamiento: el modelo permite comprobar que una implementacion de descenso de gradiente, acumulacion y checkpointing reproduce coeficientes esperados con precision de 1e-12, sirviendo como caso de referencia en CI.
- Validacion de serializacion SafeTensors F64: util para verificar que las herramientas de lectura y escritura de tensores preservan completamente la precision de dos escalares.
- Verificacion de reproductibilidad de checkpoints: reanudar desde el paso 126 y comparar el estado final permite auditar el cursor de muestras y la determinacion de la secuencia de entrenamiento.
- Deteccion de regresiones en wrappers de otros lenguajes: cualquier wrapper que exponga APIs equivalentes de grafo, entrenamiento y estado puede contrastarse frente a este modelo de referencia.
- Calibracion de pipelines de evaluacion: con MAE de 1,19460315e-07 frente a una linea base de 0,625, resulta util como sanity check de metricas de regresion antes de pasar a modelos reales.
- Demostracion docente de ajuste lineal: el modelo ilustra de forma reproducible el proceso de entrenamiento SGD con tasa 0.035 y 200 pasos sobre una funcion objetivo conocida.
- Prueba de integracion de la suite Neural Graph VM: forma parte del conjunto de estres del proyecto `coding-adventures` para validar operaciones del grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion proporcionados son de validacion sintetica:

| Metrica | Valor |
|---|---|
| MAE en 4 entradas sinteticas de validacion | 1,19460315e-07 |
| MAE de linea base (media constante de entrenamiento) | 0,625 |
| Error absoluto entre salida congelada y calculo escalar | < 1e-12 |
| Ecuacion generadora | y = 0.625 * x + 0.875 |
| Ecuacion aprendida | y = 0.6250000070425545 * x + 0.874999880539685 |

## Requisitos de hardware

- VRAM estimada: practicamente nula; los pesos son dos coeficientes F64 (16 bytes), por lo que la inferencia funciona en CPU sin GPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en cualquier GPU consumer, aunque no es necesario usar GPU.
- Opciones de despliegue: script Python 3.12 con dependencias fijadas (`predict.py`); no se contempla vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma oficial; al tratarse de dos multiplicaciones escalares, el coste dominante es el arranque del interprete Python.

## Comparativa con modelos similares

No disponible. No hay modelos comparables dentro de la categoria de regresores affine sinteticos de un parametro en el contexto de la suite Neural Graph VM; el modelo no es equiparable a LLMs ni a modelos de vision.

## Limitaciones y advertencias

- El modelo solo acepta entradas escalares finitas; no procesa texto, imagenes ni estructuras complejas.
- No ha sido validado en datos reales: el rendimiento de despliegue y la transferencia a observaciones reales no se han medido, segun la propia model card.
- Integracion con `transformers` sin probar; solo se documenta el uso mediante el script Python 3.12.
- Los wrappers de lenguajes distintos de Python 3.12 quedan fuera de la evaluacion realizada.
- El alcance del recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No dispone de sesgos linguisticos ni de alucinacion en el sentido habitual, pero si puede producir salidas no finitas si se le pasan entradas no validas.
- La licencia MIT permite uso comercial y modificacion con atribucion; no obstante, no existe soporte ni mantenimiento declarado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de comunidad y de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-128
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-128/tree/8ce2d19d772800e182c1ea44aabc583e646f8925
- Repositorio fuente (coding-adventures): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
