# CodeEliott/lsf-alphabet

## Resumen

Open LSF alphabet model (v0.1) es un clasificador de imagenes que reconoce las 26 letras del alfabeto de la Lengua de Signos Francesa (LSF) a partir de los puntos de la mano extraidos por MediaPipe. Lo desarrollan Eliott Montagnon y Leonardo (CentraleSupélec) y se publica bajo licencia Apache 2.0 en Hugging Face, con el codigo asociado en GitHub. Segun los autores, es el primer modelo abierto para el alfabeto LSF.

El modelo no opera sobre pixeles: consume 60 caracteristicas numericas derivadas de los 21 puntos de la mano de MediaPipe (los puntos 1 a 20 sin la muneca, con la coordenada x escalada por la relacion ancho/alto de la imagen y normalizada por la distancia 3D entre la muneca y el nudillo del dedo medio). Sobre esa entrada ejecuta una red neuronal pequena de 60 -> 128 -> 64 -> 26 con activaciones ReLU y salida softmax, empaquetada en un unico JSON de 129 KB que puede ejecutarse en el navegador.

Su relevancia es doble: por un lado, cubre un hueco poco atendido (reconocimiento del alfabeto dactilologico LSF en abierto, frente a la mayoria de trabajos centrados en ASL); por otro, su formato ultraligero y su integracion con MediaPipe lo hacen desplegable en tiempo real en cliente, sin enviar video a ningun servidor. Alimenta la aplicacion LSF Facile y una demo web publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully connected (MLP): 60 -> 128 -> 64 -> 26 con ReLU y softmax |
| Parametros totales | No disponible de forma explicita; el fichero de pesos `letters.json` ocupa 129 KB, lo que corresponde a decenas de miles de parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificacion de una unica muestra de 60 caracteristicas por inferencia) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en JSON en precision de coma flotante sin especificar |
| Idiomas soportados | Frances (etiquetas del alfabeto LSF, a-z) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`letters.json`, 129 KB) |
| Entrada | Vector de 60 numeros derivados de 21 landmarks de mano de MediaPipe (`features()` en `demo.js`) |
| Salida | Distribucion de probabilidad sobre las 26 letras a-z |
| Libreria | MediaPipe |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa de tres capas densas (60 neuronas de entrada, capas ocultas de 128 y 64 con ReLU, y 26 salidas con softmax) precedido de una etapa de estandarizacion de caracteristicas. El diseno es deliberadamente minimo para permitir inferencia en navegador y distribucion en un unico fichero JSON de 129 KB.

Los datos de entrenamiento proceden de los puntos de mano extraidos de 19 videos publicos de YouTube en los que personas deletrean el alfabeto LSF. Uno de los videos es CC BY (Laura Jauvert) y el resto se emplea bajo la excepcion de mineria de textos y datos de la UE (Directiva 2019/790, art. 4), excluyendo los canales que se oponen. Las letras se asignaron mediante un programa siguiendo el orden A-Z y se verificaron manualmente en los casos dudosos. Tras el tracking se eliminaron los videos y no se publican imagenes, videos, rostros ni puntos de mano. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste por preferencias.

La evaluacion se realizo sobre firmantes nunca vistos en entrenamiento, con cada letra revisada por una persona: 93% (118/127 letras) en 5 firmantes de YouTube mantenidos fuera del entrenamiento, 87% (45/52 intentos) con un firmante sordo grabado con la pagina webcam, y un 80% de referencia obtenido por coincidencia mas cercana con un unico firmante de referencia. Confusiones frecuentes: F/T, H/I, X/V, U/R, D/R y P con Q o Z. Las letras J y Z son dinamicas y el modelo solo ve una imagen estatica por inferencia.

## Capacidades

- Clasificacion de las 26 letras del alfabeto dactilologico LSF a partir de landmarks de mano de MediaPipe, con salida de probabilidad por letra.
- Inferencia en tiempo real en el navegador, sin enviar video ni imagenes al servidor.
- Entrada compacta de 60 caracteristicas normalizadas por la distancia entre muneca y nudillo del dedo medio, lo que aporta cierta invariancia a escala y a la relacion de aspecto de la imagen.
- Modelo abierto con codigo, lista de videos y creditos publicados (repositorio GitHub).
- No utiliza vision sobre pixeles ni modelos multimodales: solo procesa puntos clave de la mano.
- No incluye tool calling, function calling, capacidades de agente, razonamiento multi-paso, modo de razonamiento extendido ni procesamiento de audio o lenguaje natural.
- Soporte idiomatico limitado al alfabeto LSF (frances).

## Casos de uso

- Aplicaciones educativas de aprendizaje del alfabeto LSF: integracion del modelo en una web o app que capture la mano con la camara del usuario, extraiga los landmarks con MediaPipe y devuelva la letra reconocida con su probabilidad, como hace LSF Facile. Es adecuado porque la inferencia cabe en un JSON de 129 KB y se ejecuta en cliente sin latencia de red.
- Practica de deletreo dactilologico en tiempo real: el modelo permite corregir al aprendiz mientras forma una letra, siempre que la letra sea estatica y la mano se vea de frente.
- Investigacion en reconocimiento de lenguas de signos: sirve como linea base reproducible (93% en firmantes no vistos) para comparar nuevas tecnicas de clasificacion de landmarks, con datos y codigo abiertos.
- Accesibilidad web ligera: widgets que muestren la letra reconocida en pantalla para personas que se comunican mediante deletreo, sin necesidad de backend ni almacenamiento de video.
- Integracion en pipelines de MediaPipe existentes: al consumir el mismo formato de 21 landmarks, el modelo puede añadirse a aplicaciones que ya usan MediaPipe Hands sin cambiar la captura.
- Prototipado y docencia: su tamano minimo y su licencia Apache 2.0 facilitan su uso en cursos, talleres y pruebas de concepto que requieran privacidad (todo el procesamiento es local).

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| 5 firmantes de YouTube fuera de entrenamiento (118/127 letras) | 93% |
| Firmante sordo grabado con pagina webcam (45/52 intentos) | 87% |
| Linea base: coincidencia mas cercana con un firmante de referencia | 80% |

Confusiones principales registradas: F/T, H/I, X/V, U/R, D/R y P con Q o Z. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo pesa 129 KB en disco y su inferencia se ejecuta en CPU o GPU indistintamente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de portatil, telefonos y navegadores.
- Cabe en cualquier GPU consumer (y en GPUs integradas) sin restricciones de memoria.
- Opciones de despliegue: navegador (demo publica con JavaScript y MediaPipe), aplicacion web con MediaPipe Hands y carga del JSON; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles de forma cuantitativa en la informacion proporcionada; el autor indica que el reconocimiento es en tiempo real.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Open LSF alphabet (v0.1) | Alfabeto LSF (26 letras) | 60 features de 21 landmarks | Decenas de miles (JSON de 129 KB) | No aplica | 93% en firmantes no vistos | Apache 2.0 | Hugging Face, GitHub, demo web |
| Alternativas de alfabeto LSF en abierto | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | Los autores lo presentan como el primer modelo abierto de su tipo |
| Linea base del propio trabajo | Alfabeto LSF | Coincidencia con un firmante de referencia | No aplica | No aplica | 80% | - | Reproducible con el codigo publicado |

No se dispone de modelos comparables publicados en la informacion proporcionada para establecer una comparativa con alternativas de terceros.

## Limitaciones y advertencias

- Cobertura de datos limitada: 19 firmantes, mayoritariamente adultos filmados de frente. Ninos, iluminacion inusual y vistas laterales no se han probado.
- Solo reconoce el alfabeto dactilologico, una letra estatica por inferencia; no comprende signos LSF, frases ni expresiones faciales.
- Las letras dinamicas J y Z se ven comprometidas porque el modelo procesa una imagen aislada en lugar de una secuencia.
- Confusiones frecuentes documentadas: F/T, H/I, X/V, U/R, D/R y P con Q o Z.
- No se ha medido la tasa de aceptacion de letras mal formadas como correctas.
- Puede no reconocer variantes regionales del alfabeto LSF.
- Riesgo de alucinacion: en un clasificador de 26 clases, el riesgo se manifiesta como falsos positivos con alta probabilidad cuando la mano no forma una letra valida; conviene aplicar umbrales de confianza.
- No debe usarse para evaluar, certificar ni identificar personas.
- Origen de datos: 18 de los 19 videos se usaron bajo la excepcion de mineria de textos y datos de la UE, con opcion de retirada a peticion de los autores; conviene revisar implicaciones legales si se reutiliza el modelo en jurisdicciones fuera de la UE.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye como v0.1, sin garantias y con evaluacion limitada.

## Enlaces

- Hugging Face: https://huggingface.co/CodeEliott/lsf-alphabet
- Demo: https://codeeliott.github.io/lsf-alphabet/demo/
- Aplicacion: https://www.lsffacile.com
- Codigo, lista de datos y uso: https://github.com/CodeEliott/lsf-alphabet
- Cita: Montagnon, E. and Leonardo (2026). Open LSF alphabet model, v0.1. https://github.com/CodeEliott/lsf-alphabet
