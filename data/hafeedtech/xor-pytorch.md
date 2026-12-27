# hafeedtech/xor-pytorch

## Resumen

`hafeedtech/xor-pytorch` es un perceptron multicapa minimo entrenado en PyTorch para resolver la funcion logica XOR. Se trata de una red de nueve parametros: dos entradas, dos neuronas ocultas con activacion tanh y una neurona de salida con sigmoide. El autor lo publica como material didactico asociado a un articulo de su blog que explica el entrenamiento linea por linea.

No es un modelo de lenguaje ni un modelo fundacional: no tiene tokenizador, no procesa texto y su dominio se limita a las cuatro combinaciones binarias de la tabla de verdad de XOR. Su relevancia es pedagogica, ya que XOR es el ejemplo canonico de problema no separable linealmente que un perceptron simple no puede resolver y que una capa oculta de dos neuronas si puede aprenderse.

El repositorio ocupa 0,0 GB e incluye un unico archivo de pesos en formato safetensors con cuatro tensores. Existe una version equivalente entrenada con MLX (`hafeedtech/xor-mlx`) cuyos tensores comparten nombres y formas, de modo que ambos entornos de ejecucion pueden cargar el archivo del otro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP): 2 entradas, 2 neuronas ocultas con tanh, 1 salida con sigmoide |
| Parametros totales | 9 (segun la model card; el recuento del Hub figura como no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 segun el ejemplo de uso |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La red es un MLP de dos capas: `hidden.weight` (forma 2x2) y `hidden.bias` (2) para la capa oculta con tanh, y `output.weight` (1x2) y `output.bias` (1) para la salida con sigmoide. El total de parametros es 9, coherente con el titulo de la model card ("XOR, in nine parameters").

El entrenamiento utilizo la tabla de verdad completa de XOR (4 ejemplos) en cada paso, durante 1000 epocas de descenso de gradiente con tasa de aprendizaje 0,5 y entropia cruzada binaria como funcion de perdida. La perdida paso de 0,695 a 0,008. Los pesos iniciales se generaron con semilla 0; el autor advierte de que aproximadamente uno de cada tres inicios aleatorios no aprende XOR con solo dos neuronas ocultas. No se mencionan tecnicas como RLHF, DPO ni decodificacion especulativa, que no aplican a este tipo de modelo. Las salidas documentadas sobre la tabla de verdad son 0,010 para (0,0), 0,994 para (0,1) y (1,0), y 0,011 para (1,1).

## Capacidades

- Evaluacion de la funcion logica XOR sobre entradas binarias (0/1).
- Clasificacion binaria con salida probabilistica en el rango (0,1) mediante sigmoide.
- Inferencia en PyTorch y en MLX gracias a la compatibilidad de nombres y formas de los tensores.
- No soporta generacion de texto, razonamiento, codigo, matematicas generales, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia de redes neuronales: ilustrar por que un perceptron simple no resuelve XOR y como una capa oculta de dos neuronas lo consigue. El modelo y su articulo asociado permiten reproducir el entrenamiento completo en pocas lineas.
- Verificacion de un entorno de PyTorch o de un cargador de safetensors: con 9 parametros y un archivo diminuto, es una prueba rapida de que la descarga, la carga de tensores y las operaciones matriciales funcionan.
- Prueba de interoperabilidad entre frameworks: al compartir nombres y formas con `hafeedtech/xor-mlx`, sirve para validar ida y vuelta de pesos entre PyTorch y MLX.
- Ejemplo minimo en tutoriales de despliegue de modelos del Hub: descarga con `hf_hub_download`, carga con `safetensors.torch.load_file` y ejecucion en CPU sin dependencias de GPU.
- Test unitario de pipelines de CI que verifican el acceso al Hub y la lectura de safetensors, usando un repositorio de tamano despreciable.
- Demostracion de separabilidad lineal: comparar las cuatro salidas del modelo con las de un perceptron de una sola capa sobre la misma tabla de verdad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la tabla de salidas del modelo sobre la tabla de verdad de XOR: 0,010, 0,994, 0,994 y 0,011 para (0,0), (0,1), (1,0) y (1,1) respectivamente, frente a los valores objetivo 0, 1, 1 y 0.

## Requisitos de hardware

- VRAM estimada: practicamente nula; 9 parametros en float32 ocupan 36 bytes, mas el espacio de trabajo de PyTorch.
- GPU recomendadas: no se requiere GPU; es ejecutable en CPU en cualquier maquina.
- Cabe en cualquier GPU de consumo y tambien en CPU sin aceleracion.
- Opciones de despliegue: PyTorch (`torch`) y safetensors; MLX para Apple Silicon. No aplican vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: no disponible; con 4 entradas el coste por inferencia es despreciable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hafeedtech/xor-pytorch | 9 (MLP 2-2-1) | no aplica | Resuelve XOR; perdida final 0,008 | AGPL-3.0 | Hugging Face |
| hafeedtech/xor-mlx | 9 (mismos tensores) | no aplica | Misma red entrenada con MLX | no disponible | Hugging Face |
| Perceptron simple de una capa | no disponible | no aplica | No resuelve XOR (no separable linealmente) | no disponible | no disponible |

No hay datos de rendimiento comparables mas alla de la tabla de salidas sobre la tabla de verdad de XOR.

## Limitaciones y advertencias

- Modelo puramente didactico: solo conoce las cuatro entradas de la tabla de verdad y fue entrenado y comprobado sobre esos mismos datos, sin conjunto de validacion independiente.
- Las respuestas a entradas fuera del dominio binario, como (0,5, 0,5), no tienen significado; el autor lo advierte explicamente.
- Sesgos conocidos: no disponibles; el modelo no procesa datos del mundo real.
- Riesgo de alucinacion en el sentido de generalizacion indebida: cualquier uso fuera de la tabla de verdad produce salidas sin garantia.
- Entrenamiento no determinista en la practica: con dos neuronas ocultas, alrededor de uno de cada tres inicios nunca aprende XOR.
- Licencia AGPL-3.0: es copyleft; su uso en obras derivadas o servicios en red puede obligar a liberar el codigo correspondiente. Conviene revisarlo antes de integrarlo en proyectos de produccion.
- No apto para produccion como modelo de lenguaje, clasificador general ni componente de sistemas conversacionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hafeedtech/xor-pytorch
- Version en MLX: https://huggingface.co/hafeedtech/xor-mlx
- Articulo explicativo: https://hafeed.tech/writing/from-the-perceptron-to-xor/
- Codigo en GitHub: https://github.com/hafeedtech/hafeed.tech/tree/main/packages/xor
