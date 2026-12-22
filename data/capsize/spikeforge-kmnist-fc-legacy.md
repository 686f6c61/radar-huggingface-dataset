# capsize/spikeforge-kmnist-fc-legacy

## Resumen

`capsize/spikeforge-kmnist-fc-legacy` es un checkpoint de red neuronal de impulsos (SNN, spiking neural network) de referencia publicado por el proyecto SpikeForge, desarrollado por Capsize. Resuelve una tarea acotada de clasificacion de imagenes sobre el dataset Kuzushiji-MNIST (KMNIST), compuesto por caracteres cursivos japoneses de 28x28 pixeles en escala de grises y 10 clases. El modelo emplea la topologia `fc_legacy` (perceptron completamente conectado en su variante legacy) implementada con el framework `snntorch` sobre PyTorch.

Su relevancia es la de servir como linea base reproducible y verificable dentro del ecosistema SpikeForge: pesos pequenos (414 369 bytes), entrenamiento en CPU con hiperparametros estandar (3 epocas, 25 pasos temporales, semilla 0) y una puntuacion declarada de 70,79 % de accuracy sobre las 10 000 muestras de validacion de KMNIST. No es un modelo de proposito general ni un intento de alcanzar el estado del arte, sino una referencia para validar pipelines neuromorficos y formatos de intercambio como NIR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN), topologia `fc_legacy` (completamente conectada), implementada en `snntorch` sobre PyTorch |
| Parametros totales | no disponible (tamano del fichero de pesos: 414 369 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por pasos temporales; 25 time steps en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause (pesos); datos de entrenamiento bajo CC-BY-SA-4.0 |
| Formato de pesos | PyTorch (`kmnist-fc-legacy.pt`), SHA-256 `7287a785ab11336b9e8e2370ae92ee8caf6fa60ae61e4cd40b66925ee876f605` |

## Arquitectura y entrenamiento

El modelo es una SNN de topologia `fc_legacy`, es decir, una red de capas completamente conectadas en la que las neuronas emiten impulsos binarios a lo largo de un eje temporal discreto. La implementacion se apoya en `snntorch`, libreria de SNN sobre PyTorch, y el checkpoint se distribuye a traves de la libreria `spikeforge` y del hub del proyecto. El entrenamiento se realizo sobre el split completo de entrenamiento de KMNIST durante 3 epocas, con 25 pasos temporales, semilla 0 y en CPU, lo que indica un coste computacional muy bajo y una configuracion de referencia sin ajuste fino de hiperparametros.

No se documenta en la informacion disponible el numero de capas, el numero de neuronas por capa, el modelo de neurona concreto (por ejemplo LIF o variantes), la codificacion de entrada empleada ni la funcion de perdida. Tampoco se reportan datos sobre regularizacion, optimizador o tasa de aprendizaje. La reproducibilidad se garantiza mediante el script `scripts/train_reference_models.py --only kmnist-fc-legacy` del repositorio del proyecto.

## Capacidades

- Clasificacion de imagenes en escala de grises de 28x28 pixeles pertenecientes a las 10 clases de KMNIST (caracteres cursivos japoneses).
- Inferencia con procesamiento temporal por impulsos (25 pasos temporales en la configuracion de entrenamiento).
- Exportacion e interoperabilidad con el formato NIR (Neural Intermediate Representation), segun las etiquetas del repositorio.
- Integracion con el ecosistema SpikeForge (`spikeforge`, `spikeforge-hub`) para inspeccion y despliegue.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Linea base de investigacion en SNN: el checkpoint sirve para comparar nuevas topologias o esquemas de codificacion de impulsos contra una referencia conocida (70,79 % en KMNIST) con hiperparametros fijos y reproducibles.
- Validacion de pipelines neuromorficos: al estar exportado en NIR y entrenado con `snntorch`, permite comprobar que una cadena de conversion y despliegue (por ejemplo hacia hardware neuromorfico o simuladores) produce las mismas predicciones que el modelo original.
- Pruebas de regresion en herramientas SpikeForge: el comando `spikeforge-hub inspect reference/kmnist-fc-legacy` y el SHA-256 publicado permiten verificar la integridad y el comportamiento de la libreria en entornos de CI.
- Docencia y formacion en redes de impulsos: su tamano reducido (menos de 0,5 MB) y su entrenamiento en CPU lo hacen adecuado para demostrar el funcionamiento de una SNN en un portatil sin GPU.
- Prototipado de clasificacion de caracteres japoneses: como punto de partida para experimentos de reconocimiento de texto historico Kuzushiji, antes de escalar a modelos mayores o a datos propios.
- Evaluacion comparativa de eficiencia energetica: al ser una SNN de referencia, permite medir consumo y latencia en simuladores o hardware neuromorfico frente a una CNN equivalente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|---|
| Clasificacion de imagenes | KMNIST | Accuracy | 70,79 % | 10 000 (held-out) | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (414 369 bytes); el consumo real depende del runtime de PyTorch y de los tensores de activacion, pero es del orden de decenas de MB en CPU.
- GPU recomendadas: no requiere GPU; el entrenamiento de referencia se realizo en CPU.
- Cabe en cualquier GPU de consumo y tambien en CPU sin aceleracion dedicada.
- Opciones de despliegue: `spikeforge` y `spikeforge-hub` (inspeccion y carga del checkpoint), `snntorch` sobre PyTorch, y exportacion a NIR para simuladores o hardware neuromorfico.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y los 25 pasos temporales, se espera una inferencia del orden de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos SNN equivalentes sobre KMNIST (por ejemplo, otras topologias de referencia del mismo hub o redes convolucionales de impulso). La unica referencia cuantitativa disponible es la propia puntuacion del modelo (70,79 % de accuracy en KMNIST).

| Modelo | Parametros | Contexto | Accuracy KMNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `capsize/spikeforge-kmnist-fc-legacy` | no disponible (414 369 bytes de pesos) | no aplica | 70,79 % | BSD-3-Clause | Hugging Face y hub de SpikeForge |
| Alternativas SNN sobre KMNIST | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor indica que es una configuracion de referencia con hiperparametros estandar y no un intento ajustado de alcanzar el estado del arte; el 70,79 % queda por debajo de lo que logran CNN convencionales en KMNIST.
- La metrica declarada no esta verificada de forma independiente (`verified: false` en el model-index).
- Modelo de dominio muy restringido: solo clasifica las 10 clases de KMNIST; no generaliza a otras tareas de vision ni a texto.
- No se documentan sesgos especificos, pero el dataset KMNIST procede de documentos historicos japoneses, por lo que la distribucion de clases y estilos esta sesgada hacia ese corpus.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de clasificaciones erroneas con confianza alta en entradas fuera de distribucion.
- Restricciones de licencia: los pesos son BSD-3-Clause, permisiva para uso comercial con atribucion; los datos de entrenamiento (KMNIST) estan bajo CC-BY-SA-4.0, lo que impone obligaciones de atribucion y comparticion si se redistribuyen datos derivados.
- El repositorio figura con 0,0 GB y 0 descargas en el momento de la consulta, lo que sugiere un uso muy limitado y poca validacion por parte de la comunidad.
- No hay informacion sobre cuantizacion, latencia ni despliegue en produccion, por lo que no se recomienda su uso directo en sistemas criticos sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/capsize/spikeforge-kmnist-fc-legacy
- Sitio del proyecto SpikeForge: https://spikeforge.net/
- Hub de SpikeForge: https://spikeforge.net/hub/
- Repositorio GitHub: https://github.com/Capsize-Games/spikeforge
- KMNIST (atribucion del dataset): CODH, adaptado de Kuzushiji Dataset (NIJL y otros), doi:10.20676/00000341
