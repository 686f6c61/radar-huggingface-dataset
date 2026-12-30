# hafeedtech/xor-mlx

## Resumen

`hafeedtech/xor-mlx` es una red neuronal minima (nueve parametros) que aprende la funcion logica XOR, entrenada con MLX y publicada como material didactico del articulo "From the perceptron to XOR" de hafeed.tech. No es un modelo de lenguaje: resuelve un unico problema, la clasificacion de la tabla de verdad XOR con cuatro entradas discretas, y lo hace reproduciendo la conocida limitacion del perceptron simple.

La arquitectura es un perceptron multicapa de dos entradas, dos neuronas ocultas con activacion tanh y una salida con sigmoide. El repositorio contiene exclusivamente los pesos en formato safetensors (sin cuantizacion), exportados con nombres y formas compatibles con PyTorch, por lo que se puede leer desde MLX y desde PyTorch indistintamente.

Su relevancia es pedagogica: ilustra de forma verificable por que hace falta una capa oculta para resolver un problema no linealmente separable, y sirve como ejemplo minimo de entrenamiento e inferencia con MLX en Apple Silicon. El tamano del repositorio publicado es de 0,0 GB y la model card advierte explicitamente de que se trata de un modelo de ensenanza con cuatro entradas y nada mas que aprender.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP): 2 entradas, 2 neuronas ocultas con tanh, 1 salida con sigmoide |
| Parametros totales | 9 (segun la model card: "XOR, in nine parameters"); el recuento de parametros del campo de metadatos de Hugging Face no esta verificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se publican en precision de entrenamiento (float32) en safetensors |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (libreria: mlx) |

Tensores declarados en la model card: `hidden.weight`, `hidden.bias`, `output.weight`, `output.bias`, con los mismos nombres y formas en el repositorio gemelo `hafeedtech/xor-pytorch`.

## Arquitectura y entrenamiento

Red feedforward de tres capas logicas: capa de entrada de dos neuronas, una capa oculta de dos neuronas con activacion tanh y una capa de salida de una neurona con activacion sigmoide. El calculo publicado es `h = tanh(x @ hidden.weight.T + hidden.bias)` y `p = sigmoid(h @ output.weight.T + output.bias)`. Con 9 parametros en total, es una de las configuraciones minimas capaces de representar XOR, dado que dos neuronas ocultas permiten separar las dos clases con dos hiperplanos.

El entrenamiento se realizo sobre la tabla de verdad completa en cada paso (4 ejemplos), durante 1000 epocas de descenso de gradiente, con tasa de aprendizaje 0,5 y funcion de perdida de entropia cruzada binaria. La perdida desciende de 0,695 a 0,008. Los pesos iniciales se generan con semilla 0, y la model card documenta que aproximadamente una de cada tres inicializaciones no aprende XOR con solo dos neuronas ocultas, una observacion relevante por la sensibilidad a la inicializacion en redes tan pequenas. No se emplea RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Computo de la funcion logica XOR sobre entradas binarias: la model card publica 0,010 para (0,0), 0,994 para (0,1) y (1,0), y 0,011 para (1,1).
- Clasificacion binaria de cuatro patrones discretos mediante umbral en 0,5 sobre la salida sigmoide.
- Exportacion de pesos interoperable entre MLX y PyTorch, con nombres y formas de tensor identicos en ambos repositorios.
- Ejecucion de inferencia en formato safetensors con `mlx.core` (carga con `mx.load`).
- Demonstracion interactiva en navegador en un Space de Hugging Face donde se pueden cambiar entradas, leer pesos y reentrenar la red desde otra inicializacion.
- No soporta generacion de texto, razonamiento, codigo, matematicas generales, vision, audio, tool calling, agentes, capacidades multilingues ni modo de pensamiento.

## Casos de uso

- Docencia de redes neuronales: uso como ejemplo minimo ejecutable para explicar por que el perceptron de una sola capa no resuelve problemas no linealmente separables y por que una capa oculta de dos neuronas si lo consigue.
- Practica de MLX en Apple Silicon: el modelo sirve como primer proyecto para aprender el flujo `hf_hub_download` + `mx.load` + operaciones `mx.tanh`, `mx.sigmoid` y multiplicacion matricial en hardware Apple.
- Validacion de interoperabilidad de formatos: al compartir nombres y formas de tensor con `hafeedtech/xor-pytorch`, permite comprobar que un mismo archivo safetensors se carga y produce la misma salida en dos frameworks distintos.
- Prueba de infraestructura de descarga y artefactos: con un repositorio de 0,0 GB, es util para verificar pipelines de descarga desde Hugging Face Hub, cache local y rutas de carga en entornos CI sin consumo significativo de ancho de banda.
- Material para talleres de reentrenamiento: el Space permite modificar la semilla y volver a entrenar, lo que ilustra empiricamente la afirmacion de que cerca de una de cada tres inicializaciones falla en converger con dos neuronas ocultas.
- Referencia base en articulos y notas tecnicas: util como caso de juguete citado junto a explicaciones derivadas de la misma arquitectura, al estilo de las implementaciones clasicas de XOR con dos neuronas ocultas y funcion de perdida de entropia cruzada binaria.

## Benchmarks y rendimiento

Los unicos datos numericos disponibles son la perdida de entrenamiento y las salidas del modelo sobre la tabla de verdad, no hay benchmarks estandar como MMLU, HumanEval o GSM8K aplicables a este modelo.

| Metrica | Valor |
|---|---|
| Perdida inicial (epoca 1) | 0,695 |
| Perdida final (epoca 1000) | 0,008 |
| Salida para (0, 0) | 0,010 (objetivo 0) |
| Salida para (0, 1) | 0,994 (objetivo 1) |
| Salida para (1, 0) | 0,994 (objetivo 1) |
| Salida para (1, 1) | 0,011 (objetivo 0) |
| Tasa de inicializaciones que convergen | Aproximadamente 2 de cada 3 con semilla no fija y dos neuronas ocultas |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. El modelo tiene 9 parametros (4 tensores) y el repositorio ocupa 0,0 GB, por lo que cabe en memoria CPU o en un buffer minimo de MLX.
- GPU recomendadas: no requiere GPU. Funciona en CPU de cualquier arquitectura y en GPU integrada de Apple Silicon via MLX (Metal).
- Cabe en cualquier consumer GPU y en cualquier CPU contemporanea; el cuello de botella es el arranque del runtime de MLX, no el modelo.
- Opciones de despliegue: `mlx.core` en Python (unico backend documentado), lectura directa de safetensors desde PyTorch, y el Space interactivo de Hugging Face para uso en navegador. No hay indicacion de soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no se publican mediciones. Con 9 parametros y una batalla de 4 ejemplos, la inferencia se completa en microsegundos una vez cargado el archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Formato y libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hafeedtech/xor-mlx | 9 | XOR binario | safetensors, MLX | agpl-3.0 | Hugging Face, repositorio de 0,0 GB |
| hafeedtech/xor-pytorch | 9 (mismos tensores) | XOR binario | safetensors, PyTorch | no disponible en la informacion proporcionada | Hugging Face |
| Perceptron simple de una capa | 3 | Clasificacion lineal; no resuelve XOR | no aplicable | no aplicable | Ejercicio academico |

La comparativa relevante es interna al propio proyecto: `xor-mlx` y `xor-pytorch` comparten arquitectura, nombres y formas de tensor, y difieren en la libreria de entrenamiento y carga. Frente a un perceptron simple, la capa oculta con tanh es la diferencia que permite separar las clases de XOR.

## Limitaciones y advertencias

- Modelo de ensenanza, no de produccion: la model card indica explicitamente que "conoce cuatro entradas y no hay nada mas que saber", y que las salidas para entradas fuera de la tabla de verdad, como (0,5, 0,5), carecen de significado.
- Sin generalizacion evaluada: se entreno y comprobo sobre exactamente la misma tabla de verdad, sin conjunto de validacion ni de prueba independiente.
- Sensibilidad a la inicializacion: con solo dos neuronas ocultas, cerca de una de cada tres inicializaciones no converge a la solucion XOR, segun la model card; el resultado publicado depende de la semilla 0.
- Sin modelo de lenguaje: no ofrece generacion de texto, contexto, multilingue, tool calling ni agentes; cualquier evaluacion con benchmarks estandar de LLM no aplica.
- Sin cuantizacion publicada: no se ofrecen variantes GGUF, 4-bit ni similares; los pesos son de precision de entrenamiento.
- Licencia AGPL-3.0: es una licencia copyleft fuerte con obligaciones de liberar el codigo fuente correspondiente en casos de uso en red; conviene revisar los requisitos antes de integrarlo en un producto, aunque el modelo por si mismo no se distribuye como servicio de valor anadido.
- Sesgos: no hay datos sobre sesgos en la informacion disponible, dado que el dominio se limita a cuatro patrones binarios y no se utilizan datos del mundo real.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos, pero cualquier prediccion sobre entradas continuas o fuera de rango es arbitraria y no debe interpretarse como salida valida.
- Metadatos incompletos: el pipeline no esta declarado, los idiomas no estan disponibles y el campo de recuento de parametros aparece sin verificar; el dato de "nueve parametros" procede de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hafeedtech/xor-mlx
- Modelo gemelo en PyTorch: https://huggingface.co/hafeedtech/xor-pytorch
- Demo interactivo (Space): https://huggingface.co/spaces/hafeedtech/xor
- Articulo explicativo: https://hafeed.tech/writing/from-the-perceptron-to-xor/
- Codigo fuente: https://github.com/hafeedtech/hafeed.tech/tree/main/packages/xor
