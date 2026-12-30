# hafeedtech/xor-pytorch

## Resumen

`hafeedtech/xor-pytorch` es un perceptron multicapa minimo de nueve parametros publicado por hafeedtech como material didactico para acompanar un articulo de su blog sobre la transicion del perceptron a la resolucion del problema XOR. No es un modelo de lenguaje: no genera texto, no procesa lenguaje natural y no tiene ventana de contexto. Su unica funcion es aproximar la tabla de verdad de la puerta logica XOR, un problema historicamente no separable linealmente y que sirve para ilustrar por que una capa oculta resulta imprescindible.

La red tiene dos entradas, dos neuronas ocultas con activacion tanh y una neurona de salida con activacion sigmoide. Los pesos se distribuyen en un unico fichero `model.safetensors` con cuatro tensores (`hidden.weight`, `hidden.bias`, `output.weight`, `output.bias`), y el repositorio existe en dos variantes de framework, PyTorch y MLX, con nombres y formas de tensor identicos para que ambas librerias puedan leer el fichero de la otra.

Su relevancia es exclusivamente pedagogica y de utilidad practica muy acotada: sirve como ejemplo reproducible de entrenamiento completo, como banco de pruebas trivial de carga de ficheros safetensors desde el Hub y como caso de interoperabilidad entre frameworks. Con 37 descargas y 0 likes en el momento de la consulta, no existe evidencia de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) de 2 capas: 2 entradas, 2 neuronas ocultas con tanh, 1 salida con sigmoide |
| Parametros totales | 9 (6 en `hidden`, 2 en `output`, 1 sesgo de salida; recuento segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: no es un modelo de lenguaje ni procesa secuencias |
| Tipos de cuantizacion | No disponible; los pesos se publican y consumen en float32 |
| Idiomas soportados | No disponible (no gestiona lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`model.safetensors`), con la libreria PyTorch |

## Arquitectura y entrenamiento

La arquitectura es un MLP de dos capas sin normalizacion, dropout ni mecanismos de atencion: una proyeccion lineal de 2 a 2 dimensiones con sesgo, activacion tanh, y una proyeccion lineal de 2 a 1 con sesgo, activacion sigmoide. Con dos neuronas ocultas el modelo tiene capacidad suficiente para resolver XOR, aunque la model card advierte de que la inicializacion importa: con semilla 0, aproximadamente una de cada tres inicializaciones no aprende la funcion.

El entrenamiento es puramente de gradiente descendente sobre la tabla de verdad completa (4 ejemplos, la misma en cada paso), durante 1000 epocas, con tasa de aprendizaje 0.5 y funcion de perdida de entropia cruzada binaria. La perdida pasa de 0.695 a 0.008. No hay datos masivos, ni dataset de lenguaje, ni fases de preentrenamiento, ajuste supervisado a gran escala, RLHF o DPO. No se menciona ningun mecanismo de decodificacion especulativa, atencion lineal ni innovacion tecnica al margen de la interoperabilidad de pesos entre PyTorch y MLX.

## Capacidades

- Aproximacion de la puerta logica XOR sobre entradas binarias: la model card reporta 0.010 para (0,0), 0.994 para (0,1), 0.994 para (1,0) y 0.011 para (1,1).
- Inferencia numerica directa: dos operaciones matriciales con sesgo y dos activaciones, ejecutables en cualquier entorno con PyTorch.
- Carga de pesos desde el Hub mediante `huggingface_hub` y `safetensors`, con nombres de tensor compartidos con la variante MLX (`hafeedtech/xor-mlx`).
- Entrenamiento reproducible desde cero: la model card indica semilla 0, 1000 epocas, tasa 0.5 y entropia cruzada binaria.
- Interoperabilidad de ficheros de pesos entre frameworks (PyTorch y MLX leen el mismo `model.safetensors`).
- No dispone de generacion de texto, razonamiento simbolico general, codigo, matematicas, vision, audio, tool calling, function calling, capacidades de agente, modo de razonamiento extendido ni soporte multilingue. Cualquier capacidad distinta de aproximar XOR queda fuera del alcance del modelo.

## Casos de uso

- Material didactico en cursos de redes neuronales: el modelo permite mostrar en clase por que un perceptron simple no puede resolver XOR y como dos neuronas ocultas con tanh si lo consiguen, cargando los pesos publicados y reproduciendo las predicciones de la tabla de forma inmediata.
- Articulo tecnico paso a paso: sirve como acompanamiento ejecutable de la entrada del blog de hafeedtech sobre la transicion del perceptron a XOR, ya que la propia model card enlaza el codigo linea a linea publicado en GitHub.
- Prueba de humo en pipelines de carga de safetensors: con cuatro tensores pequenos y nombres conocidos, es un candidato adecuado para verificar que un script descarga, valida y ejecuta ficheros safetensors antes de pasar a modelos de mayor tamano.
- Demostracion de interoperabilidad entre frameworks: al compartir nombres y formas de tensor con `hafeedtech/xor-mlx`, permite comprobar que el mismo fichero de pesos produce las mismas salidas en PyTorch y en MLX.
- Demo interactivo en navegador: la Spaces `hafeedtech/xor` permite cambiar entradas, leer los pesos y reiniciar el entrenamiento desde otra inicializacion, util como ejemplo de interfaz educativa de bajo coste.
- Ejercicio de sensitividad a la inicializacion: reproducir el entrenamiento variando la semilla permite ilustrar el fenomeno que describe la model card, en la que una de cada tres inicializaciones no aprende XOR con solo dos neuronas ocultas.
- Prueba de infraestructura de evaluacion: por su coste computacional practicamente nulo, puede usarse como modelo de referencia en tests unitarios de servidores de inferencia o de scripts de evaluacion que necesitan una salida determinista y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen metricas tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo. La unica medida publicada es la bondad de ajuste sobre la tabla de verdad XOR:

| Entrada (x1, x2) | Objetivo XOR | Salida del modelo |
|---|---|---|
| (0, 0) | 0 | 0.010 |
| (0, 1) | 1 | 0.994 |
| (1, 0) | 1 | 0.994 |
| (1, 1) | 0 | 0.011 |

| Metrica de entrenamiento | Valor |
|---|---|
| Perdida inicial | 0.695 |
| Perdida final | 0.008 |
| Epocas | 1000 |
| Tasa de aprendizaje | 0.5 |
| Funcion de perdida | Entropia cruzada binaria |
| Tasa de exito segun inicializacion | Aproximadamente 2 de cada 3 semillas (con dos neuronas ocultas) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB. Nueve parametros en float32 ocupan decenas de bytes; el consumo dominante es el propio runtime de PyTorch.
- GPU recomendadas: ninguna en particular. El modelo cabe y se ejecuta de forma indistinta en CPU, en cualquier GPU consumer (por ejemplo, RTX 4090) o en GPU de centro de datos (A100, H100), sin que el hardware suponga diferencia apreciable.
- Cabe en cualquier GPU consumer, incluidos portatiles con graficas integradas; el cuello de botella es la importacion de PyTorch, no el modelo.
- Opciones de despliegue: ejecucion directa con PyTorch y safetensors, tal como muestra la model card. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje y no aplicables a una red de este tipo.
- Latencia y throughput: no disponibles de forma publicada. Cualquier medicion vendria dominada por el lanzamiento de las operaciones de PyTorch y no por el calculo del modelo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento en XOR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `hafeedtech/xor-pytorch` | MLP 2-2-1 (tanh, sigmoide) | 9 | No aplica | Salidas 0.010 / 0.994 / 0.994 / 0.011 | AGPL-3.0 | Hugging Face, PyTorch safetensors |
| `hafeedtech/xor-mlx` | MLP 2-2-1 equiva lente (mismos nombres de tensor) | 9 | No aplica | No disponible en la informacion proporcionada | No disponible | Hugging Face, variante MLX |
| Perceptron simple | Una capa lineal | No disponible | No aplica | No puede resolver XOR | No aplica | Implementacion de referencia |
| Redes de mas neuronas ocultas | MLP mayor | No disponible | No aplica | Resuelve XOR con mayor margen de inicializacion | No aplica | Implementacion de referencia |

## Limitaciones y advertencias

- Modelo exclusivamente didactico: la propia model card indica que conoce cuatro entradas y que se entreno y comprobo sobre la misma tabla de verdad, por lo que no hay evaluacion fuera de muestra.
- Extrapolacion sin sentido: las respuestas a entradas fuera del dominio binario, como (0.5, 0.5), no tienen interpretacion.
- Sensibilidad a la inicializacion: con dos neuronas ocultas, alrededor de una de cada tres inicializaciones no converge a la solucion XOR, segun la model card.
- Alucinacion: no aplica en el sentido habitual, pero conviene advertir de que cualquier salida del modelo fuera de las cuatro combinaciones binarias es un artefacto de la interpolacion de una red de 9 parametros, no un resultado fiable.
- Sin capacidades linguisticas ni de contexto: no dispone de ventana de contexto, tokenizador ni soporte multilingue.
- Licencia AGPL-3.0: impone obligaciones de copyleft, incluido el deber de ofrecer el codigo fuente a los usuarios de servicios en red derivados. Conviene revisarla antes de reutilizar los pesos o el codigo en productos propietarios.
- Uso en produccion: no recomendado para ninguna tarea de inferencia real. Su valor reside en la docencia, la demostracion y las pruebas de infraestructura.
- Repositorio de tamano 0.0 GB y baja adopcion (37 descargas, 0 likes): no hay comunidad que valide mantenimiento o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/hafeedtech/xor-pytorch
- Variante en MLX: https://huggingface.co/hafeedtech/xor-mlx
- Demo en el navegador: https://huggingface.co/spaces/hafeedtech/xor
- Articulo asociado: https://hafeed.tech/writing/from-the-perceptron-to-xor/
- Codigo fuente: https://github.com/hafeedtech/hafeed.tech/tree/main/packages/xor
