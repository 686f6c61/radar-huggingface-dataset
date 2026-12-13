# Ahmedethfw/AFNN

## Resumen

AFNN (Adaptive Fractal Neural Network) es un experimento de arquitectura presentado por Ahmed Al-Amin (usuario Ahmedethfw en Hugging Face) que propone una red neuronal convolucional de estructura fractal, recursiva y con capacidad de crecimiento durante el entrenamiento. A diferencia de los enfoques convencionales, donde la topologia se fija a priori, AFNN parte de un bloque recursivo minimo y anade ramas cuando la red deja de mejorar, aprendiendo ademas los pesos de combinacion de cada fusion mediante logits y softmax.

El modelo se evalua sobre una tarea de clasificacion de imagenes con 94 clases y 57.812 imagenes, que actua como banco de pruebas de la arquitectura mas que como objetivo final. No se trata de un modelo de lenguaje ni de un modelo fundacional: no hay pesos publicados, el repositorio ocupa 0,0 GB y la model card es fundamentalmente una descripcion de diseno e implementacion.

Su relevancia actual es acotada y de caracter exploratorio: plantea si una estructura autosimilar con crecimiento controlado puede formar representaciones utiles sin depender de un diseno fijo de gran escala. La informacion disponible no incluye resultados cuantitativos de benchmarks, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN fractal recursiva con fusiones ponderadas aprendidas y crecimiento adaptativo de ramas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos: 0,0 GB) |

## Arquitectura y entrenamiento

La unidad basica es un `FractalBlock` definido recursivamente: un bloque de profundidad *d* con *b* ramas combina un `ConvBlock` con *b-1* copias de un `FractalBlock` de profundidad *d-1*, cada una con sus propios pesos. El caso base (profundidad 0) es un `ConvBlock` formado por dos convoluciones 3x3 con normalizacion y activacion. Un bloque de profundidad 2 y 3 ramas produce 7 `ConvBlock` y 3 nodos de fusion. Cada fusion mantiene un logit aprendible por rama y combina las salidas con `out = sum_i softmax(logits)_i * branch_i(x)`, de modo que la regla de combinacion no la fija el disenador sino el entrenamiento.

La red completa encadena una convolucion de entrada (stem), una etapa con `FractalBlock` de *c* canales, una convolucion con stride 2, una segunda etapa con `FractalBlock` de 2*c* canales, un pooling global promedio y una capa lineal de clasificacion. Matematicamente, todas las ramas leen la misma entrada y las fusiones son combinaciones convexas anidadas, lo que da lugar a una suma ponderada sobre los caminos de la estructura. El entrenamiento comienza con una red pequena y anade ramas solo cuando la mejora se estanca, lo que constituye la innovacion central frente a FractalNet (Larsson, Maire y Shakhnarovich, 2016), que usa media aritmetica y drop-path con estructura fija. No se detalla en la informacion disponible el numero de tokens o imagenes vistas, la composicion del dataset mas alla del recuento, ni si se empleo RLHF, DPO o tecnicas de ajuste equivalents (no aplicables a este tipo de modelo).

## Capacidades

- Clasificacion de imagenes en 94 clases sobre un conjunto de 57.812 imagenes.
- Formacion de representaciones visuales mediante bloques convolucionales recursivos.
- Aprendizaje de la regla de fusion entre ramas a traves de logits y softmax.
- Crecimiento adaptativo de capacidad: incorporacion de ramas durante el entrenamiento cuando la red deja de mejorar.
- Interfaz grafica de usuario incluida en el repositorio (`docs/images/gui.png`).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Investigacion en arquitecturas neuronales: AFNN sirve como banco de pruebas para estudiar si la autosimilitud estructural y el crecimiento controlado mejoran la generalizacion frente a topologias fijas, comparando curvas de aprendizaje con y sin expansion de ramas.
- Experimentos de neuroevolucion y crecimiento de redes: el mecanismo de adicion de ramas al estancarse la mejora puede reutilizarse como politica de expansion en trabajos sobre arquitecturas que crecen durante el entrenamiento.
- Docencia en vision por computador: la implementacion incluye mapa de codigo, tests y una GUI, lo que facilita explicar convoluciones, normalizacion, fusiones ponderadas y entrenamiento por descenso de gradiente sobre un caso real.
- Clasificacion de imagenes en dominios acotados: con 94 clases y cerca de 58.000 imagenes, el pipeline es aplicable a tareas de clasificacion cerrada donde no se requiere un modelo fundacional, siempre que se entrene desde cero con los datos propios.
- Estudio de reglas de combinacion aprendidas: los logits por rama permiten analizar que caminos de la estructura fractal se priorizan, util para trabajos sobre interpretabilidad de topologias.
- Prototipado de sistemas de vision con restricciones de diseno: al partir de una red pequena que crece solo si es necesario, encaja en escenarios donde se quiere evitar fijar de antemano el ancho y la profundidad.
- Reproduccion de resultados academicos: la descripcion del bloque recursivo y de la ecuacion de fusion permite reimplementar la arquitectura en otros frameworks para comparaciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de precision como indicadores de progreso de la arquitectura, pero no se incluyen valores numericos en los datos proporcionados, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no publicarse pesos ni numero de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la model card senala que el entrenamiento fue lento en el hardware empleado, sin especificar el equipo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el proyecto se distribuye como codigo con GUI e instrucciones de instalacion propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AFNN | no disponible | no aplica | CNN fractal recursiva con fusion aprendida y crecimiento | no disponible | Repositorio de codigo, sin pesos (0,0 GB) |
| FractalNet (2016) | no disponible en la informacion | no aplica | CNN fractal con fusion por media y drop-path, estructura fija | no disponible | Referencia academica |
| ResNet | no disponible en la informacion | no aplica | CNN con atajos residuales, estructura fija | no disponible | Ampliamente disponible |
| Inception | no disponible en la informacion | no aplica | Bloques multi-rama concatenados, estructura fija | no disponible | Ampliamente disponible |

La comparacion se limita a la familia de arquitecturas convolucionales de referencia citadas en la propia model card; no se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio ocupa 0,0 GB, por lo que no es posible la inferencia directa sin entrenar el modelo desde cero.
- Ausencia de licencia explicita: no se puede asumir permiso para uso comercial ni para redistribucion; es necesario contactar con el autor.
- No se especifican los idiomas soportados ni metadatos de pipeline, lo que impide integrarlo en flujos estandar de Hugging Face.
- El alcance es experimental y acotado a clasificacion de imagenes en 94 clases; no es un modelo de proposito general.
- No se documentan sesgos del dataset ni su procedencia, lo que impide evaluar riesgos de representacion o equidad.
- Riesgo de alucinacion no aplicable al no ser un modelo generativo, pero si existe riesgo de sobreajuste y de conclusiones erroneas si se extrapolan las cifras de precision a otros dominios.
- El crecimiento de ramas puede incrementar el coste computacional de forma no trivial; no se publican mediciones de tiempo ni de memoria.
- La validacion es limitada: un unico conjunto de datos y ausencia de comparaciones cuantitativas con lineas base dificultan extraer conclusiones generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahmedethfw/AFNN
- Contacto del autor: ahmedahmedalmin23@gmail.com
- Referencia citada en la model card: FractalNet, Larsson, Maire y Shakhnarovich (2016); no se proporciona URL en la informacion disponible.
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
