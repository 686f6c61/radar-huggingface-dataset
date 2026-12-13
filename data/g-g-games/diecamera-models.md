# G-G-Games/diecamera-models

## Resumen

dieCamera dice readers es una coleccion de cuatro modelos ONNX publicados por G-G-Games que resuelven una tarea muy concreta: leer dados poliedricos fisicos a partir de un fotograma de webcam, identificando que dados hay sobre la mesa y que cara ha quedado hacia arriba. No es un modelo de lenguaje ni un modelo generativo: son detectores y clasificadores de vision por computador pensados para ejecutarse en local, sin conexion, sobre CPU o cualquier GPU con DirectML (DX12), con un coste de aproximadamente 50-100 ms por fotograma.

El sistema se compone de dos detectores YOLOv8 (`dice-shape` para localizar y tipar cada dado, `dice-value-glyph` para localizar el numeral de la cara superior), un clasificador ConvNeXt (`dice-value`) que lee ese numeral en 21 clases ("0" a "20") y un YOLOv8-cls (`dice-value-cls`) que clasifica directamente el recorte completo del dado en 60 clases de tipo y cara. Los pesos se entrenaron sobre el dataset `G-G-Games/diecamera-dice` y constituyen el lector local de la aplicacion dieCamera, orientada a partidas de rol de mesa (TTRPG).

Su relevancia es acotada pero clara: demuestra un pipeline de vision completamente offline y de baja latencia para un dominio muy especifico, con decisiones de diseno honestas sobre limites de precision (por ejemplo, la ambiguedad conocida entre 6 y 9 en un d10) y una licencia AGPL-3.0 que condiciona su uso en servicios de red. El repositorio ocupa 1 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (deteccion y clasificacion) y ConvNeXt (clasificacion), exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision por computador) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; las clases de salida son numerales "0" a "20") |
| Licencia | AGPL-3.0, con licencia comercial separada disponible bajo solicitud a G-G-Games |
| Formato de pesos | ONNX, acompanado de ficheros `.classes.json` con el orden de salida |

Componentes y tamanos:

| Fichero | Tarea | Tamano |
|---|---|---|
| `dice-shape.onnx` | Detector YOLOv8: localiza cada dado y clasifica su tipo | 43 MB |
| `dice-value-glyph.onnx` | Detector YOLOv8: localiza el numeral de la cara superior | 43 MB |
| `dice-value.onnx` | Clasificador ConvNeXt: lee el numeral, 21 clases ("0".."20") | 106 MB |
| `dice-value-cls.onnx` | YOLOv8-cls: lee el recorte completo del dado, 60 clases | 20 MB |

## Arquitectura y entrenamiento

El pipeline combina deteccion de objetos y clasificacion de imagen. `dice-shape` es un detector YOLOv8 que opera sobre entradas RGB de 640x640 con letterboxing, formato NCHW y valores normalizados entre 0 y 1, con salida estandar YOLOv8 seguida de NMS. Sobre esa base existen dos caminos alternativos para leer la cara: el de tres pasadas (`dice-shape` → `dice-value-glyph` → `dice-value`), que localiza el numeral en el fotograma completo y clasifica un recorte ajustado con un ConvNeXt, y el de dos pasadas (`dice-shape` → `dice-value-cls`), que clasifica el recorte del dado entero como una de 60 clases (tipo, cara) sin localizacion intermedia.

En el camino de tres pasadas, el argmax se restringe al rango legal del tipo de dado, de modo que un d8 nunca puede devolver "15", y la confianza reportada es un softmax calculado solo sobre las clases dentro de rango. El recorte debe reproducir exactamente la receta de entrenamiento: caja del detector mas un margen de 0,1, redimensionado por estiramiento a 224x224 y normalizacion ImageNet. La model card advierte que desviarse de esa receta reintrodujo un fallo de domain shift que llevo a un modelo de valor del 97 % en imagenes web al 17,5 % en el montaje real.

Los datos de entrenamiento provienen del dataset `G-G-Games/diecamera-dice`, capturado con un conjunto reducido de webcams sobre una bandeja pequena. La model card no documenta el numero de tokens ni de imagenes, la composicion exacta del dataset ni si hubo etapas de ajuste fino especificas. `dice-value-cls` se entreno a 224 px en lugar de reescalar los recortes a 128, lo que segun el autor aporto +0,12 de exactitud por si solo.

## Capacidades

- Deteccion de dados poliedricos en un fotograma de webcam, con clasificacion de tipo por instancia.
- Localizacion del numeral de la cara superior de cada dado.
- Lectura del valor de la cara mediante clasificacion de 21 clases ("0" a "20"), con restriccion al rango legal del tipo de dado.
- Clasificacion alternativa del dado completo en 60 clases (tipo, cara) mediante `dice-value-cls`.
- Inferencia completamente offline en CPU o GPU DX12 mediante DirectML, con latencia de 50-100 ms por fotograma.
- Exportacion ONNX ejecutable con `onnxruntime`; el pipeline completo (letterboxing, NMS, emparejamiento glifo-dado, restriccion de rango y normalizacion ImageNet) esta implementado en TypeScript en el repositorio de dieCamera.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingues: es un sistema puramente visual y de dominio cerrado.

## Casos de uso

- Asistente de partidas de rol de mesa: el lector identifica los dados tirados sobre la bandeja y sus resultados, de modo que una aplicacion puede registrar automaticamente las tiradas sin que el jugador las introduzca a mano. La latencia de 50-100 ms permite realimentacion casi inmediata.
- Digitalizacion de tiradas en herramientas de VTT: integrado en una aplicacion de escritorio o web, el pipeline puede capturar el resultado de una tirada fisica y sincronizarlo con una ficha de personaje o un registro de campaña.
- Verificacion de reglas en juegos de mesa: al conocer tipo y cara de cada dado, un motor de reglas puede validar tiradas (por ejemplo, descartar un resultado fuera del rango del dado) antes de mostrarlo al usuario.
- Accesibilidad: conversion de tiradas fisicas en texto o voz para jugadores con dificultades visuales o motoras, usando el lector como entrada y un sintetizador como salida.
- Prototipado de vision embebida: el conjunto de modelos sirve como ejemplo realista de pipeline YOLOv8 + ConvNeXt en ONNX con preprocesado estricto, util para equipos que quieran replicar el flujo en otros dominios de deteccion cerrada.
- Investigacion sobre calibracion y limites de deteccion: la documentacion de fallos (6 frente a 9 en d10, caida de precision por debajo de 140 px por cara) lo convierte en un caso de estudio util para medir el efecto del dominio de captura en modelos especializados.
- Herramienta de arbitraje en torneos: con una webcam fija sobre la bandeja, el lector puede servir como registro objetivo de las tiradas, siempre con confirmacion humana del resultado.

## Benchmarks y rendimiento

Datos reportados por los autores en sus propias particiones de validacion:

| Modelo | Metrica | Resultado |
|---|---|---|
| `dice-shape` | mAP50 en validacion de tres dominios (v2) | 0,886 |
| `dice-value` (tres pasadas) | Exactitud por tipo, validacion cruzada: d8 | 0,88 |
| `dice-value` (tres pasadas) | Exactitud por tipo, validacion cruzada: d10 | 0,72 |
| `dice-value` (tres pasadas) | Exactitud por tipo, validacion cruzada: d12 | 0,75 |
| `dice-value` (tres pasadas) | Exactitud por tipo, validacion cruzada: d20 | 0,55 |
| `dice-value-cls` (dos pasadas) | Top-1 de cara en recortes reservados | 0,411 |

Comparacion directa sobre fotogramas identicos del corpus de entrenamiento:

| Conjunto de fotogramas | Tres pasadas | Dos pasadas |
|---|---:|---:|
| Corpus completo (563 dados) | 0,490 | 0,480 |
| 30 fotogramas mas recientes, 5 MP nitidos (113 dados) | 0,575 | 0,699 |

La deteccion de tipo de dado es identica en ambos caminos (0,961 sobre los mismos fotogramas), ya que ambos parten de `dice-shape`. La model card advierte explicitamente de que esta tabla no debe interpretarse como un veredicto: las particiones no se registraron y el modelo de dos pasadas se reentreno despues de que existieran la mayoria de esos fotogramas recientes, por lo que su 0,699 incorpora parte de recall. Solo cinco fotogramas del corpus son posteriores a su entrenamiento y no existe una particion de validacion compartida y limpia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los tamanos de los ficheros (43 MB, 43 MB, 106 MB y 20 MB) sugieren un consumo moderado, pero no se documenta la huella en memoria en ejecucion.
- Ejecucion en CPU: soportada y documentada, con 50-100 ms por fotograma en el pipeline completo.
- GPU: cualquier GPU compatible con DirectML (DX12) es soportada segun la model card; no se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: previsiblemente viable en GPUs de consumo por el tamano de los pesos, aunque no se aportan mediciones especificas.
- Opciones de despliegue: `onnxruntime` (Python o JavaScript/TypeScript); el pipeline de referencia esta implementado en TypeScript en el repositorio de dieCamera.
- Latencia y throughput: aproximadamente 50-100 ms por fotograma en CPU o GPU DX12; no se documenta throughput en imagenes por segundo ni latencia desglosada por modelo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un conjunto de modelos especializados en lectura de dados poliedricos fisicos, un nicho sin alternativas publicas documentadas en la informacion disponible. Como referencia interna, la comparacion relevante es entre los dos pipelines del propio repositorio:

| Criterio | Tres pasadas (`dice-shape` + `dice-value-glyph` + `dice-value`) | Dos pasadas (`dice-shape` + `dice-value-cls`) |
|---|---|---|
| Numero de modelos | 3 | 2 |
| Tamano total de pesos | 192 MB | 63 MB |
| Coste por fotograma | Mayor (una llamada adicional y localizacion de glifo) | Menor |
| Restriccion al rango del dado | Si, mediante filtro sobre el argmax | No documentada |
| Exactitud reportada por el autor | d8 0,88; d10 0,72; d12 0,75; d20 0,55 | Top-1 0,411 |
| Comparacion directa en corpus | 0,490 (corpus completo); 0,575 (30 fotogramas recientes) | 0,480 (corpus completo); 0,699 (30 fotogramas recientes) |

## Limitaciones y advertencias

- Modelos especializados en un montaje concreto: entrenados con un numero reducido de webcams sobre una bandeja pequena; la precision cae bruscamente con iluminacion, fondos o conjuntos de dados no familiares.
- Dependencia critica de la resolucion: el mejor predictor de exito es el numero de pixeles por cara de dado; el montaje de referencia lee bien con unos 270 px por dado y mal con unos 140 px.
- Fallo conocido: la confusion entre 6 y 9 en un d10, ambigua en muchos conjuntos de dados reales y no resoluble solo con pixeles.
- Sensibilidad al preprocesado: el recorte debe coincidir exactamente con la receta de entrenamiento (caja del detector mas margen de 0,1, estirado a 224x224, normalizacion ImageNet); desviarse reintroduce un domain shift severo (del 97 % al 17,5 % en un caso documentado).
- La lista de clases (`.classes.json`) es obligatoria: los indices de salida no tienen significado sin ella.
- Las cifras de exactitud proceden de particiones del propio autor y no existe una validacion compartida y limpia entre los dos pipelines; la comparacion directa sobre el corpus de entrenamiento esta contaminada por solapamiento temporal.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de falsos positivos y clasificaciones erroneas con alta confianza aparente; la aplicacion de referencia nunca muestra una cara sin confirmacion humana.
- Licencia AGPL-3.0: el uso, incluido como parte de un servicio alojado o accesible por red, obliga a liberar el codigo fuente correspondiente de la obra derivada bajo los mismos terminos. Para uso comercial cerrado se requiere una licencia comercial separada de G-G-Games.
- No apta para uso autonomo: los autores la describen como un lector rapido y corregible, no como un sistema de lectura precisa sin supervision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/G-G-Games/diecamera-models
- Dataset de entrenamiento: https://huggingface.co/datasets/G-G-Games/diecamera-dice
- Repositorio de dieCamera: https://github.com/eschatus/diecamera
- Implementacion del pipeline en TypeScript: https://github.com/eschatus/diecamera/tree/main/src/readers/local
- Pull request del lector de tres pasadas: https://github.com/eschatus/diecamera/pull/6
- Perfil de Triveni Gandhi: https://github.com/trivenigandhi
