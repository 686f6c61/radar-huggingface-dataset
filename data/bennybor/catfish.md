# bennybor/catfish

## Resumen

Catfish es una red neuronal convolucional (CNN) pequena desarrollada por el usuario bennybor como ejemplo didactico para un aula. El modelo resuelve una tarea de clasificacion binaria de imagenes muy acotada: distinguir entre dibujos de gatos y de peces a partir de imagenes en escala de grises de 28x28 pixeles. No es un modelo de lenguaje ni un sistema de proposito general, sino una pieza de material educativo orientada a ilustrar el flujo completo de entrenamiento de una CNN en Google Colab.

La arquitectura es una CNN secuencial clasica con tres capas convolucionales, pooling global y una cabeza densa, entrenada sobre un conjunto de dibujos realizados por estudiantes. El modelo se distribuye en formato Keras y se publica con la etiqueta "education", lo que deja claro que su finalidad es pedagogica y no productiva.

Su relevancia es limitada fuera del ambito docente: con 124 descargas y ningun "like", su interes radica en servir como referencia de un pipeline de vision por computador minimo (aumento de datos, engrosado de trazos, regularizacion con dropout y ponderacion de clases) mas que en su rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (3 x Conv2D + global max pooling + Dense) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | Keras (libreria keras; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo recibe una imagen de 28x28 en escala de grises con trazos blancos (255) sobre fondo negro (0), aplanada en 784 pixeles fila a fila y normalizada dividiendo entre 255. El pipeline de entrenamiento aplica aumento de datos (desplazamiento, rotacion y zoom, solo durante el entrenamiento) seguido de un engrosado de trazos mediante un filtro maximo 3x3. A continuacion se suceden tres capas Conv2D con 32, 64 y 64 filtros respectivamente, cada una con max pooling, seguidas de un global max pooling, un Dropout de 0.3, una capa Dense de 64 unidades y una capa de salida Dense de 2 unidades con softmax (0 = gato, 1 = pez).

El entrenamiento se realizo en Google Colab con pesos de clase balanceados y parada temprana sobre la perdida de validacion, seleccionando la mejor epoca (40 de 50). No se especifica el numero de tokens ni composicion del dataset mas alla de que se trata de dibujos de estudiantes; tampoco se documenta el uso de RLHF, DPO ni tecnicas de alineacion, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion binaria de imagenes en escala de grises de 28x28 pixeles (gato frente a pez).
- Procesamiento de dibujos con trazos finos gracias al engrosado previo con filtro maximo 3x3.
- Robustez parcial a variaciones de posicion, rotacion y escala gracias al aumento de datos en entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Docencia de vision por computador: sirve como ejemplo completo y reproducible de una CNN entrenada en Colab, util para explicar aumento de datos, regularizacion y parada temprana en un curso introductorio.
- Demostracion interactiva en el aula: la app asociada en Hugging Face Spaces permite a los estudiantes dibujar y ver la prediccion en tiempo real, ilustrando el ciclo entrenamiento-despliegue.
- Prototipo de clasificador de garabatos: puede integrarse en una aplicacion ludica que reconozca dibujos simples de dos categorias, siempre aceptando su tasa de error del 17,6% en test.
- Ejercicio de evaluacion de modelos: util para practicar la interpretacion de metricas de validacion frente a test y el analisis de errores en dibujos atipicos.
- Base para experimentos de aumento de datos: permite comparar el efecto de distintas transformaciones (rotacion, zoom, engrosado) sobre la precision en un conjunto pequeno.
- Referencia de despliegue con Keras: sirve para probar pipelines de exportacion y servido de modelos Keras en entornos ligeros, dado su tamano minimo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test | 82,4% (74 dibujos no usados en entrenamiento) |
| Precision en validacion | 87,8% (74 dibujos, usados para elegir la epoca de parada) |
| Mejor epoca | 40 de 50 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo es una CNN minima con repo de 0.0 GB.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU para inferencia individual.
- Opciones de despliegue: Keras/TensorFlow nativo, exportacion a TensorFlow Lite o conversion a ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles; por el tamano de entrada (784 pixeles) se espera latencia de milisegundos en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Catfish (bennybor) | no disponible | 28x28x1 | 82,4% test | no disponible | Hugging Face |
| LeNet-5 (referencia clasica) | ~60 K | 32x32x1 | variable segun dataset | publica | multiple |
| CNN didactica tipo MNIST | ~100 K | 28x28x1 | variable | variable | multiple |

No se dispone de datos de benchmarks comparables publicados para este modelo concreto; la comparativa anterior es orientativa por categoria y tamano, no por resultados medidos.

## Limitaciones y advertencias

- Entrenado con un conjunto muy pequeno de dibujos de estudiantes; se esperan errores en dibujos atipicos, tal como reconoce el autor.
- Precision en test del 82,4%, insuficiente para aplicaciones donde el error tenga coste real.
- Sesgo probable hacia el estilo de trazo del conjunto de entrenamiento (estudiantes concretos), con posible degradacion ante otros estilos de dibujo.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe tratarse como no apto para produccion hasta aclararlo.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- No se documentan sesgos demograficos ni de otro tipo, pero al ser un dataset de aula no puede descartarse un sesgo de dominio.
- Riesgo de sobreajuste al conjunto de validacion, ya que la epoca se eligio con esos mismos 74 dibujos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bennybor/catfish
- Aplicacion de demostracion: https://huggingface.co/spaces/bennybor/catfish-app
