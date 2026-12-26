# GayunLam/handscape-encoders

## Resumen

Handscape encoders es un conjunto de tres codificadores de entrada preentrenados en simulacion para el seguimiento de la pose y la forma de un objeto durante la manipulacion diestra dentro de la mano (in-hand manipulation). Lo publica el usuario GayunLam en Hugging Face como pesos sueltos de PyTorch en formato safetensors, sin codigo de carga publico todavia y sin licencia concedida.

El paquete incluye un codificador de morfologia de la mano con su decodificador de distancia con signo (7,72 M de parametros), un codificador táctil con su decodificador de deformacion (3,42 M) y un codificador de nube de puntos del objeto (4,15 M). El codificador de nube recibe dos nubes de 2.048 puntos en el marco de la palma y devuelve 128 tokens de 256 numeros con centro, normal, desplazamiento en milimetros y error esperado.

Su relevancia actual es acotada pero tecnica: aborda un problema concreto de robotica (estimar el giro de un objeto a partir de tacto y profundidad cuando la oclusion impide verlo) con resultados publicados en simulacion y con fotos RGB-D reales de HOPE, y documenta de forma inusualmente honesta donde falla, como en giros grandes, cristales y espejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores de entrada con decodificadores asociados (detalles de red no disponibles); salida del codificador de nube: 128 tokens de 256 numeros |
| Parametros totales | 7,72 M (morph) + 3,42 M (tactile) + 4,15 M (cloud) = 15,29 M en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: dos nubes de 2.048 puntos en cloud) |
| Tipos de cuantizacion | no disponible (los pesos se publican en float32) |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | no disponible (no se concede licencia de los pesos; parte de los datos de entrenamiento es no comercial) |
| Formato de pesos | safetensors con state dicts planos de PyTorch en float32 (morph.safetensors, tactile.safetensors, cloud.safetensors) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de las redes: solo indica que los archivos contienen state dicts planos de PyTorch y que el codigo que los carga no es publico. Lo que si se detalla es la interfaz de entrada y salida del codificador de nube: dos nubes de 2.048 puntos cada una en milimetros, en el marco de la palma. La primera es el objeto conocido hasta el momento en su pose anterior (12 numeros por punto: posicion, normal, confianza, RGB en 0-1, confianza del color y bandera de color); la segunda es lo que ve la camara ahora (10 numeros: posicion, normal, RGB y bandera de color), con una mascara opcional de puntos que no estan junto a un salto de profundidad. La salida son 128 tokens de 256 numeros con centro, normal, cuanto se ha movido esa parte del objeto (mm) y el error esperado (mm).

Los datos de preentrenamiento son distintos por modulo. El de morfologia se entreno 30.000 pasos con 11 manos reales y 1.024 manos procedimentales. El táctil, 100.000 pasos con movimientos grabados de 4 manos, contactos de la mano consigo misma incluidos y sensores virtuales aleatorizados. El de nube, 100.000 pasos con unos 11.000 objetos y vistas renderizadas con ruido de profundidad simulado y oclusion. Las fuentes citadas incluyen modelos de fabricante de manos, dex-urdf, SPIDER con grabaciones y objetos de HOT3D, DexYCB / YCB, HRDexDB, OakInk, Dexonomy (DGN_5k con formas de ShapeNet y objetos de Objaverse), Google Scanned Objects, WM-Craftnet, HORA, revo3-hora-mjlab, SAM 3D Objects, SAM 3.1 y Poly Haven.

Existe una version anterior de estos pesos: tactile.safetensors y cloud.safetensors sustituyen a los anteriores (el cloud antiguo tenia 3,86 M de parametros y entradas distintas, incompatibles con el actual), mientras que morph.safetensors no ha cambiado. El conjunto anterior sigue accesible con `revision="encoders-v1"`.

## Capacidades

- Codificacion de morfologia de mano: dado un modelo de mano, devuelve una representacion con su decodificador de distancia con signo (error de 0,49 mm dentro de los 5 mm de la superficie).
- Codificacion táctil: estima la deformacion a partir de lecturas táctiles, con IoU de contacto para un umbral de 0,1 mm.
- Seguimiento de pose y forma por nube de puntos: a partir de la nube previa del objeto y la observacion actual de profundidad, predice 128 tokens con desplazamientos en mm y su incertidumbre.
- Estimacion de la transformacion rigida: la pose se obtiene ajustando el movimiento rigido que mejor encaja con los 128 desplazamientos.
- Mascara opcional de puntos no adyacentes a saltos de profundidad (filtrado de bordes de oclusion).
- No es un modelo de lenguaje: sin generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Seguimiento de objetos durante la manipulacion dentro de la mano en simulacion: el codificador de nube actualiza la pose del objeto en cada paso usando la nube previa y la nueva observacion, lo que permite entrenar politicas de manipulacion diestra con realimentacion de estado.
- Estimacion de pose con camaras RGB-D reales: en fotos de HOPE (28 objetos, sin mano en escena) reduce el error de rotacion de 5,7/8,8 grados (mantener la pose anterior) a 3,0/6,1 grados en giros de 1 a 10 grados, y de 20,2/27,6 a 4,4/14,8 en giros de 10 a 30 grados.
- Fusion de tacto con vision para regiones ocultas: el codificador táctil detecta contacto y deformacion donde la camara no ve, con IoU de 0,875 en Sharpa Wave y 0,828 en Revo3 sobre movimientos reservados.
- Modelado de manos heterogeneas: el codificador de morfologia generaliza a 32 manos procedimentales no vistas con el mismo error de 0,49 mm que en las 11 manos de entrenamiento, util para transferir entre morfologias.
- Generacion de representaciones de forma para planificacion de agarre: la nube de objeto con normales y confianza por punto sirve como entrada a planificadores que necesitan una superficie implicita o explicita de la pieza.
- Preentrenamiento de encoders reutilizables en pipelines de robotica: los tres modulos se cargan como state dicts en float32 dentro de un modelo PyTorch propio, con pesos de apenas decenas de megabytes (0,1 GB el repo completo), adecuados para inferencia en GPU de consumo.

## Benchmarks y rendimiento

| Modulo | Prueba | Resultado |
|---|---|---|
| morph | Error de distancia con signo a 5 mm de la superficie | 0,49 mm en las 11 manos de entrenamiento y en 32 manos procedimentales no vistas |
| tactile | IoU de contacto (umbral 0,1 mm), movimientos reservados | Sharpa Wave 0,875; XHAND1 0,782; Allegro con XELA uSkin 0,487; Revo3 0,828 |
| tactile | Mismo umbral sobre lecturas en bruto | 0,845; 0,597; 0,393; 0,802 respectivamente |

Codificador de nube: error mediano / percentil 90 de la nueva pose en objetos fuera del entrenamiento.

| Prueba | Giro real (grados) | Error de rotacion (grados) | Mantener pose (grados) | Error de posicion (mm) | Mantener pose (mm) |
|---|---|---|---|---|---|
| Agarre simulado, 17 objetos | < 10 | 1,9 / 5,5 | 2,5 / 7,2 | 6,4 / 15,0 | 17,2 / 50,7 |
| | 10-30 | 6,0 / 17,8 | 15,0 / 24,3 | 9,4 / 31,4 | 37,9 / 107,3 |
| | >= 30 | 28,3 / 65,6 | 43,1 / 66,8 | 13,4 / 134,0 | 80,4 / 232,4 |
| Rotacion en mano simulada, 25 objetos | < 10 | 2,1 / 6,3 | 1,8 / 7,1 | 1,7 / 6,0 | 0,9 / 4,2 |
| | 10-30 | 9,6 / 20,4 | 15,8 / 25,3 | 4,2 / 8,7 | 8,7 / 18,0 |
| | >= 30 | 29,2 / 53,5 | 41,3 / 59,8 | 5,8 / 12,9 | 17,2 / 37,5 |
| Fotos RGB-D reales (HOPE), 28 objetos | 1-10 | 3,0 / 6,1 | 5,7 / 8,8 | 3,7 / 8,8 | 10,2 / 17,4 |
| | 10-30 | 4,4 / 14,8 | 20,2 / 27,6 | 3,6 / 9,2 | 10,1 / 17,8 |

En las pruebas simuladas, la nube del objeto es una forma estimada a partir de la primera imagen y los errores se miden en la vista de la camara; a ello se suma el error de calibracion simulado entre camara y mano (mediana de 9,8 mm en agarres y 5,0 mm en rotacion en mano). Vidrio y espejos quedan fuera de la tabla.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; el conjunto completo pesa 15,29 M de parametros en float32, es decir, unos 61 MB de pesos, mas las activaciones de entrada (dos nubes de 2.048 puntos con 10-12 campos por punto y 128 tokens de 256 numeros en la salida).
- GPU recomendadas: no hay recomendacion publicada; por tamano, cualquier GPU con segmento de memoria suficiente para activaciones de pocas decenas de megabytes deberia ejecutarlo.
- GPU de consumo: cabe en cualquier GPU de consumo moderna, aunque el autor maqueta no publica mediciones.
- Opciones de despliegue: inferencia directa con PyTorch cargando los archivos con `huggingface_hub` y `safetensors.torch.load_file`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, ni codigo de carga publico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la model card no cita modelos comparables de seguimiento de pose o codificacion táctil, y no hay informacion adicional que permita construir una tabla de alternativas.

## Limitaciones y advertencias

- No se concede licencia de los pesos; el autor remite a los terminos de las fuentes de los datos.
- Parte del entrenamiento usa datos no comerciales: el codificador de morfologia se entreno con, entre otros, un modelo de mano MANO (CC-BY-NC); ShapeNet admite unicamente investigacion y educacion no comerciales; HOT3D, DexYCB, HRDexDB, OakInk y Dexonomy tambien estan bajo licencias no comerciales.
- Giro subestimado en giros grandes: para giros reales de 30 grados o mas responde 20 grados (agarres) y 21 grados (en mano), frente a medianas reales de 43 y 41 grados.
- Vidrio y espejos: apenas detecta su giro; para giros reales de 10-30 grados (medianas de 15 y 17 grados) responde 5 grados en agarres y 1,5 grados en mano.
- Giros en mano por debajo de 10 grados: mantener la pose anterior tiene un error mediano de rotacion menor.
- Ningun codificador se ha evaluado sobre una mano robotica real; los codificadores de morfologia y tacto no se han probado con datos de sensores reales.
- Los resultados de tacto en simulacion reservan solo contactos con el objeto, sin contactos de la mano consigo misma.
- Las pruebas simuladas de nube usan una forma estimada de la primera imagen y la calibracion camara-mano simulada se suma al error reportado.
- El codigo que carga los pesos no es publico todavia, por lo que la integracion exige reimplementar la red.
- Las versiones anteriores de cloud y tactile son incompatibles con las actuales en cuanto a entradas; hay que fijar la revision (`encoders-v1` si se quiere la version previa).
- Riesgo de alucinacion, sesgos sociales y limitaciones idiomaticas no aplican en el sentido habitual, al tratarse de un modelo de robotica sin generacion de lenguaje; no se han publicado analisis de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/GayunLam/handscape-encoders
- Revision anterior de los codificadores (encoders-v1): https://huggingface.co/GayunLam/handscape-encoders/tree/encoders-v1
- Modelo de mano MANO (CC-BY-NC): no disponible en la informacion proporcionada
- Delimitacion de datos de entrenamiento (HOT3D, DexYCB, HRDexDB, OakInk, Dexonomy, HOPE): no disponible en los enlaces proporcionados
