# ishruq/hatekhori-bdsl47

## Resumen

Hatekhori BdSL47 es un conjunto de dos clasificadores ligeros que reconocen senas estaticas de una sola mano del alfabeto dactilologico de la lengua de signos bangladesi (BdSL). El modelo lo desarrolla el autor independiente ishruq y alimenta Hatekhori, una aplicacion web gratuita que ensena el alfabeto BdSL con correccion en tiempo real y ejecucion en el dispositivo. No es un modelo de lenguaje: es un clasificador tabular que opera sobre caracteristicas geometricas extraidas de la mano.

Tecnicamente, cada clasificador es un perceptron multicapa (MLP) de 178 caracteristicas de entrada y una capa de salida de C clases (37 letras o 10 digitos). El primer modelo reconoce las senas de letras (BdSL47 Sign 00-36) y el segundo los digitos (Sign 37-46). Los pesos ocupan entre 320 y 335 KB en float32 y entre 85 y 90 KB en ONNX int8, lo que permite inferencia totalmente local en navegador.

Su relevancia radica en el enfoque de evaluacion: validacion leave-one-signer-out con grupos de firmantes retenidos por edad y genero, lo que da estimaciones mas realistas de rendimiento ante personas nuevas que los splits aleatorios habituales. Ademas, la extraccion de caracteristicas esta documentada y verificada con un test de vectores dorados entre las implementaciones Python y TypeScript.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 178 → 256 → 128 → C, ReLU, dropout 0.3 |
| Parametros totales | no disponible (pesos ~335 KB float32 letras, ~320 KB digitos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular de una sola muestra) |
| Tipos de cuantizacion | float32 y ONNX int8 |
| Idiomas soportados | bn (bengali; etiquetas de las clases) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (int8 y float32), .bin con pesos float32 crudos y .json de descripcion |

## Arquitectura y entrenamiento

Cada modelo es un perceptron multicapa con dos capas ocultas (256 y 128 unidades), activacion ReLU y dropout de 0.3, entrenado con AdamW (lr 1e-3, weight decay 1e-4), schedule coseno, label smoothing de 0.05, 40 epocas y batch de 512. La entrada son 178 caracteristicas derivadas de los 21 landmarks de mano de MediaPipe: 63 coordenadas en un marco de palma, 9 componentes de ejes, 15 angulos articulares normalizados por pi, 20 direcciones unitarias de huesos, 16 distancias de la punta del pulgar a los landmarks 5-20, 5 distancias de punta de dedo al centro de la palma y 10 distancias por pares entre puntas de dedos. La estandarizacion esta integrada en el propio modelo ONNX.

Los datos provienen del dataset BdSL47 (Rayeed et al., Data in Brief 51, 2023; CC BY 4.0), con 47.212 imagenes y 10 firmantes por subconjunto. Los landmarks se reextrageron con MediaPipe 1.2.3, detectando manos en el 99,7 % de las imagenes. La aumentacion incluye rotacion 3D de ±20 grados sobre cada eje y ruido gaussiano en los landmarks con sigma del 2 % de la longitud de la palma. El entrenamiento completo se ejecuto en la capa gratuita de Kaggle (CPU) en unos 37 minutos. La version v2 corrige el espejado erroneo de manos izquierdas y el uso de caracteristicas en marco de camara de la v1 (82,9 % en letras).

## Capacidades

- Clasificacion de 37 senas estaticas de letras del alfabeto BdSL (Sign 00-36, caracteres অ a ঁ).
- Clasificacion de 10 senas de digitos (Sign 37-46, ০ a ৯).
- Inferencia en dispositivo con ONNX Runtime, sin dependencia de servidor.
- Extraccion de caracteristicas reproducible en Python y TypeScript, con test de equivalencia.
- Salida de probabilidades calibradas (ECE de 0,031 en letras y 0,045 en digitos).
- Top-3 de predicciones para tolerar ambiguedad entre signos con la misma forma de mano.
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales mas alla de la entrada de landmarks.

## Casos de uso

- Aplicacion educativa de aprendizaje del alfabeto BdSL: Hatekhori usa los modelos para dar correccion en tiempo real mientras el usuario practica cada letra, aprovechando la inferencia local y el bajo tamano de los pesos.
- Practica de digitos en contextos de aula: el clasificador de digitos alcanza 99,7 % de accuracy con firmantes no vistos, lo que permite ejercicios de refuerzo sin supervision constante del docente.
- Sistemas de accesibilidad en navegador: al ejecutarse en ONNX int8 (~85-90 KB), puede integrarse en paginas web o extensiones que traduzcan senas estaticas a texto sin enviar video a un servidor.
- Investigacion en vision por computador para lenguas de signos: sirve como linea base reproducible para comparar tecnicas de extraccion de landmarks o aumentacion geometrica.
- Prototipado de interfaces de entrada alternativas: el modelo puede alimentar un teclado virtual de senas para personas con discapacidad auditiva en entornos controlados.
- Evaluacion de pipelines de MediaPipe en produccion: el par de modelos y su test de vectores dorados permiten verificar que una actualizacion de la version de MediaPipe no rompe la extraccion de caracteristicas.

## Benchmarks y rendimiento

Evaluacion leave-one-signer-out, con firmantes no vistos en test y grupos de edad/genero retenidos juntos:

| Modelo | Accuracy | Macro-F1 | Top-3 | ECE | Baseline regresion logistica |
|---|---|---|---|---|---|
| Letras (37 clases) | 85,3 % (folds 79,5 %-90,7 %) | 85,2 % | 97,4 % | 0,031 | 80,5 % |
| Digitos (10 clases) | 99,7 % | 99,7 % | 100,0 % | 0,045 | 99,3 % |

El articulo del dataset BdSL47 reporta 97,8 % de F1 con un split aleatorio, donde los mismos firmantes aparecen en entrenamiento y test; los numeros de esta ficha corresponden a lo que cabe esperar con una persona nueva.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un MLP de menos de 1 MB que se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU de movil, portatil o navegador.
- Cabe en cualquier GPU de consumo y en entornos sin GPU (incluido el navegador con ONNX Runtime Web).
- Opciones de despliegue: ONNX Runtime (Python, JavaScript, Web), integracion con MediaPipe Hand Landmarker 1.2.3 para la extraccion de landmarks.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo y la naturaleza de la tarea, la inferencia es del orden de microsegundos a milisegundos en CPU, dominada por la extraccion de landmarks de MediaPipe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hatekhori BdSL47 (este) | MLP <1 MB | no aplica | 85,3 % letras, 99,7 % digitos (LOSO) | CC BY 4.0 | Hugging Face |
| Baseline regresion logistica del mismo autor | no disponible | no aplica | 80,5 % letras, 99,3 % digitos | no disponible | en el repositorio fuente |
| Modelos de reconocimiento de lengua de signos basados en video | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros modelos publicos de BdSL en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre 47 senas estaticas de una mano: no reconoce palabras, movimiento ni senas a dos manos.
- Algunas letras bangladesies comparten la misma forma de mano; য, র, ড়, ঢ়, য়, ৎ y ঃ no tienen sena en BdSL47.
- Entrenado con 10 firmantes adolescentes y adultos por subconjunto (edades 14-62); la precision puede caer con ninos, iluminacion inusual o manos parcialmente visibles.
- No apto para traduccion de lengua de signos ni para comunicacion de alto riesgo (medico, legal, emergencias).
- Riesgo de confusion entre clases con ECE de 0,031-0,045 y folds de letras que bajan hasta 79,5 %.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar el dataset BdSL47.
- Depende de la version exacta de MediaPipe (1.2.3) y del preprocesado documentado; cambios en la extraccion de landmarks degradan el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishruq/hatekhori-bdsl47
- Aplicacion Hatekhori: https://hatekhori-q4g6.vercel.app
- Repositorio fuente: https://github.com/ishruq1317/hatekhori
- Dataset BdSL47: https://doi.org/10.17632/pbb3w3f92y.3
- Articulo del dataset: Rayeed et al., Data in Brief 51 (2023) 109799, https://doi.org/10.1016/j.dib.2023.109799
