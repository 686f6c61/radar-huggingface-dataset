# GZRrui/tasco-orin-models

## Resumen

TASCO Jetson AGX Orin encoder models es un repositorio de exportaciones ONNX del codificador satelital del proyecto TASCO, publicado por el usuario GZRrui. No se trata de un modelo de lenguaje generativo, sino de un conjunto de grafos de inferencia para el encoder de un sistema de comunicaciones por satelite, empaquetados especificamente para su despliegue y evaluacion de rendimiento en placas NVIDIA Jetson AGX Orin mediante TensorRT. El repositorio contiene 15 archivos ONNX en total: 9 con inicializacion aleatoria (prefijo `random_g0__`) y 6 con pesos entrenados (prefijo `trained_b16__`).

El interes practico del repositorio es acotado y muy especifico: sirve como material reproducible para medir latencia y throughput de un encoder de vision sobre hardware embebido de NVIDIA, y para validar la fidelidad numerica de la exportacion ONNX frente a la implementacion original en PyTorch. Los grafos con pesos aleatorios permiten aislar el coste estructural (forma del grafo, operadores) del coste asociado a los valores concretos de los pesos, mientras que los seis grafos entrenados permiten repetir las mediciones con los mejores checkpoints de las configuraciones B1-B3 y E1-E3.

No hay informacion publica sobre el numero de parametros, la longitud de contexto (no aplica, al no ser un modelo de lenguaje), los idiomas soportados ni la licencia. El tamano total del repositorio es de 0,2 GB, coherente con exportaciones ONNX de un encoder de vision de dimensiones moderadas y precision FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision para comunicaciones satelitales (TASCO); estructura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Exportacion en FP32 (ONNX opset 17); se recomienda construir motores TensorRT en FP16 sobre la placa objetivo |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 17); motores TensorRT generados en el dispositivo |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Entrada | Tensor `image`, FP32, forma `[1, 4, 640, 640]`, orden de canales B/G/R/NIR, normalizado a `[0, 1]` |
| Salida | Tensor `symbols`, 8.192 simbolos complejos por imagen |
| Numero de archivos ONNX | 15 (9 con inicializacion aleatoria, 6 entrenados) |
| Checkpoints entrenados | B1-B3 y E1-E3, batch 16, semilla 42 |
| Hardware objetivo | NVIDIA Jetson AGX Orin (batch uno) |
| Verificacion de integridad | `SHA256SUMS-random_g0.txt` y `SHA256SUMS-trained_b16.txt` |
| Metadatos | `models.json` con formas de entrada/salida y procedencia de checkpoints |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como el encoder satelital de TASCO, exportado a ONNX para su ejecucion en Jetson AGX Orin con batch uno. La entrada es una imagen de cuatro canales (B, G, R y NIR) de 640x640 pixeles en FP32 normalizada a `[0, 1]`, lo que indica un pipeline de teledeteccion multiespectral que combina las bandas visibles con infrarrojo cercano. La salida son 8.192 simbolos complejos por imagen, lo que sugiere que el encoder forma parte de una cadena de comunicacion o de un esquema de representacion simbolica sobre imagenes satelitales, no de un clasificador o detector convencional.

El repositorio no documenta la arquitectura interna del encoder (numero de capas, tipo de bloques, mecanismos de atencion o convoluciones), el volumen de datos de entrenamiento ni si se emplearon tecnicas de ajuste como RLHF o DPO; ninguno de estos datos aparece en la model card. Si se menciona de forma explicita una variante denominada RepMixer, asociada al grafo entrenado E1, lo que apunta a un bloque de mezcla de representaciones reparametrizable. El autor advierte que, tras el plegado y la cuantizacion de ese grafo, el exportador registro una diferencia absoluta maxima de aproximadamente 0,0149 en los simbolos transmitidos sobre un ejemplo sintetico, por lo que recomienda comparar las salidas de PyTorch y TensorRT sobre entradas representativas antes de validar la calidad de la tarea.

## Capacidades

- Extraccion de caracteristicas a partir de imagenes satelitales multiespectrales de cuatro canales (B, G, R, NIR) a 640x640.
- Generacion de 8.192 simbolos complejos por imagen como salida del encoder.
- Inferencia en batch uno optimizada para hardware embebido NVIDIA Jetson AGX Orin.
- Exportacion ONNX compatible con la construccion de motores TensorRT en FP16 sobre la placa objetivo.
- Grafos con inicializacion aleatoria para inspeccionar la estructura del encoder y medir el rendimiento estructural de TensorRT sin depender de los pesos.
- Grafos con pesos entrenados (B1-B3, E1-E3) para repetir las mediciones de la placa con checkpoints reales.
- Verificacion de integridad mediante sumas SHA256 y metadatos de formas en `models.json`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni generacion de texto: no es un modelo de lenguaje.
- No se documentan capacidades multilingues, de vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de rendimiento en placa: construir motores TensorRT FP16 a partir de los ONNX y ejecutar `run_bench.sh` sobre la Jetson AGX Orin para obtener latencia y throughput del encoder con batch uno, usando los grafos `random_g0__` para medir el coste estructural del grafo.
- Reproduccion de mediciones con pesos entrenados: emplear los seis grafos `trained_b16__` (B1-B3 y E1-E3, batch 16, semilla 42) para repetir las mediciones de la placa con los mejores checkpoints y comparar frente a las cifras obtenidas con inicializacion aleatoria.
- Validacion de fidelidad de la exportacion: comparar las salidas de PyTorch y de TensorRT sobre entradas representativas, prestando especial atencion al grafo E1 RepMixer, donde el autor reporta una diferencia absoluta maxima de aproximadamente 0,0149 tras el plegado y la cuantizacion.
- Integracion en un pipeline de comunicaciones satelitales: usar el encoder como etapa de codificacion que transforma una imagen multiespectral en 8.192 simbolos complejos, dentro de una cadena de transmision o representacion sobre enlace.
- Prototipado en edge computing: desplegar el encoder en una Jetson AGX Orin para procesar imagenes de 640x640 con cuatro bandas en escenarios de teledeteccion donde no se dispone de conectividad a centros de datos.
- Verificacion de artefactos en CI: descargar el repositorio con `hf download`, validar las sumas SHA256 de ambos conjuntos y comprobar las formas de entrada y salida declaradas en `models.json` antes de incorporar los grafos a un pipeline automatizado.
- Analisis de sensibilidad a la cuantizacion: comparar la salida FP32 del ONNX con la salida FP16 del motor TensorRT para cuantificar la degradacion numerica introducida por la cuantizacion en los simbolos de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el proposito de benchmarking sobre Jetson AGX Orin y menciona la existencia de un script `run_bench.sh`, pero no incluye cifras de latencia, throughput ni comparaciones numericas. El unico dato cuantitativo de rendimiento es la diferencia absoluta maxima de aproximadamente 0,0149 en simbolos transmitidos para el grafo E1 RepMixer tras el plegado y la cuantizacion, medida sobre un unico ejemplo sintetico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB en FP32 y el hardware objetivo declarado es una Jetson AGX Orin, con memoria unificada compartida entre CPU y GPU.
- GPU recomendadas: NVIDIA Jetson AGX Orin es el objetivo declarado. No se documentan otras GPU compatibles, aunque al ser ONNX opset 17 y TensorRT, los grafos son desplegables en otras GPU NVIDIA previa construccion del motor correspondiente.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del repositorio (0,2 GB) sugiere que la huella de memoria es reducida, pero no se especifica el consumo real de VRAM durante la inferencia.
- Opciones de despliegue: TensorRT sobre Jetson AGX Orin (flujo principal documentado); el script `run_bench.sh` admite un archivo ONNX individual o un directorio, en cuyo caso los grafos G0 y entrenados deben colocarse en carpetas separadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica modelos comparables de la misma categoria (encoders de vision para comunicaciones satelitales exportados a ONNX/TensorRT para Jetson), ni ofrece datos de rendimiento que permitan establecer una comparacion con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse con benchmarks como MMLU, HumanEval o GSM8K.
- La licencia no esta especificada en la informacion disponible, por lo que no puede confirmarse si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Los nueve grafos con prefijo `random_g0__` contienen pesos de inicializacion aleatoria y no producen resultados funcionales; solo sirven para inspeccionar la estructura y medir rendimiento.
- El grafo E1 RepMixer presenta una desviacion de aproximadamente 0,0149 en simbolos tras el plegado y la cuantizacion sobre un unico ejemplo sintetico; esta cifra no garantiza el comportamiento en entradas reales y exige validacion adicional.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni procedencia de los datos, por lo que no es posible evaluar riesgos de sesgo en las representaciones aprendidas.
- No se detalla el numero de parametros, la arquitectura interna ni el regimen de entrenamiento, lo que limita la reproducibilidad y la auditoria tecnica del modelo.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- El uso esta ligado a un hardware concreto (Jetson AGX Orin); trasladar los motores a otras plataformas requiere reconstruirlos y revalidar la precision numerica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GZRrui/tasco-orin-models
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados al modelo.
