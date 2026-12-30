# aeghub/arabic-grade-digits

## Resumen

Arabic grade digits es un clasificador de imágenes muy pequeno (129.000 pesos, 0,5 MB en ONNX) desarrollado por aeghub para leer una casilla de una tabla de calificaciones manuscrita. Concretamente, identifica un numero escrito en digitos arabe-índicos (٠١٢٣٤٥٦٧٨٩), la letra «غ» que indica ausencia, una casilla vacía o escritura que no es un numero, devolviendo ademas una puntuacion de confianza por componente.

El modelo se ha entrenado desde cero y esta pensado para ejecutarse en el navegador o en un telefono sin servidor: se distribuye como red ONNX y como modulo JavaScript de 0,2 MB con los pesos incrustados. Resuelve un problema acotado de digitalizacion de actas escolares en soporte papel, y su relevancia radica en que permite hacer inferencia local en tiempo real sin sacar las imagenes del dispositivo.

No es un modelo de lenguaje ni un detector de tablas completo: no localiza la casilla, no lee una pagina entera ni nombres; el recorte de la casilla debe hacerse antes de pasarla al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (no disponible el detalle de capas) |
| Parametros totales | 129.000 pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible (se distribuye directamente en ONNX de 0,5 MB, sin variantes cuantizadas publicadas) |
| Idiomas soportados | ar (digitos arabe-índicos; no soporta digitos occidentales 1, 2, 3) |
| Licencia | Apache 2.0 (pesos y codigo) |
| Formato de pesos | ONNX (`model.onnx`, 0,5 MB), JavaScript con pesos incrustados (`digits.js`, 0,2 MB) |

## Arquitectura y entrenamiento

El modelo es una red neuronal para clasificacion de imagenes que recibe un tensor de entrada llamado `ink` con forma `n x 1 x 32 x 44`, donde 0 representa papel y 1 tinta. Produce tres salidas de probabilidad: `tens` (0-9, con 0 como ausencia), `unit` (0-9, 10 = «غ», 11 = no es un numero, 12 = vacio) y `half` (1 = y medio). Esa descomposicion en tres cabezas permite leer numeros de hasta dos cifras y medios puntos, como «7» o «23,5».

El entrenamiento se realizo desde cero con dos fuentes de datos: 560.000 casillas generadas programaticamente (trazos, lineas de la tabla, desenfoque, sombras y suciedad) y unas 5.000 casillas extraidas de 12 paginas reales de actas de un unico profesor, reutilizadas con pequenas variaciones. Las paginas originales contienen datos de alumnos y no se incluyen en el paquete. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias.

## Capacidades

- Clasificacion de una casilla manuscrita con un numero en digitos arabe-índicos (hasta dos cifras) o con media unidad.
- Deteccion de la marca de ausencia «غ».
- Deteccion de casillas vacias.
- Rechazo explicito de escritura que no es un numero (salida `unit` = 11).
- Salida con nivel de confianza por lectura (`conf`), lo que permite prefijar un umbral de revision manual.
- Ejecucion local en navegador mediante `digits.js` y en Python mediante `digits.py` con ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues mas alla del arabe.
- No detecta ni recorta tablas; el recorte de la casilla (de la mitad de una linea a la mitad de la siguiente) es responsabilidad del usuario.

## Casos de uso

- Digitalizacion de actas escolares con revision humana: el modelo lee cada casilla recortada y se marca manualmente toda lectura con confianza inferior a 0,9, lo que segun el autor reduce de forma drastica los errores antes de registrar notas.
- Aplicacion web de captura de notas sin backend: con `digits.js` los pesos van dentro del modulo (0,2 MB), de modo que la imagen del cuaderno no se envia a ningun servidor, algo relevante por privacidad de datos de alumnos.
- Uso en telefono en zonas con conectividad limitada: al ejecutarse localmente no requiere red ni un servidor de inferencia, y cabe en paginas web moviles sin penalizar la carga.
- Preprocesado asistido de registros historicos: recortando casillas de escaneos de libros de notas, el modelo puede generar un borrador de tabla de calificaciones que despues se valida.
- Deteccion de ausencias en listas de clase: la salida «غ» identifica de forma directa las casillas marcadas como ausencia, util para contar faltas en un acta.
- Validacion de calidad del escaneo: si una casilla devuelve `unit` = 11 o confianza baja, se puede pedir al usuario un mejor encuadre o un recorte distinto antes de continuar.
- Demostraciones educativas de IA en el navegador: la pagina `index.html` permite escribir en una casilla o subir una imagen y ver la lectura y la confianza, util para ensenar clasificacion de imagenes sin infraestructura.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Prueba | Casillas escritas | Leidas correctamente | Con confianza >= 0,9 |
|---|---|---|---|
| 4 paginas adicionales del mismo profesor | 1.244 | 99,8% | 94,9% aceptadas, ninguna erronea |
| Digitos escritos por otras personas | 8.000 | 82,6% | 55,6% aceptadas, 1,0% de ellas erroneas |

En la primera prueba, ninguna de las 562 casillas vacias se leyo como un numero. El autor advierte de que este resultado es algo optimista, porque los errores de una version anterior sobre esas mismas paginas guiaron que se dibujara mas en el generador de datos sinteticos. La segunda prueba toma digitos del conjunto de test de MADBase (datacenter.aucegypt.edu/shazeem), los pega en casillas dibujadas y los degrada a proposito; MADBase se uso solo para medir, nunca para entrenar.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: 129.000 pesos y 0,5 MB de modelo, sin necesidad de GPU.
- Dispositivos objetivo segun el autor: telefono y navegador web.
- Cabe en cualquier GPU de consumo (RTX 4090 y similares) y en cualquier CPU moderna; no requiere memoria dedicada reseñable.
- Opciones de despliegue: ONNX Runtime en Python (`onnxruntime`, `numpy`, `pillow`), JavaScript en navegador mediante `digits.js`, y el CLI `python3 digits.py examples/*.png`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrada de `model.onnx`: `ink` de forma `n x 1 x 32 x 44`; el preprocesado de referencia esta en la funcion `patch()` de `digits.py`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (clasificacion de digitos manuscritos arabe-índicos en casillas de actas escolares) con datos verificables de parametros, contexto, rendimiento, licencia y disponibilidad. Los unicos datos de referencia son los resultados sobre MADBase mencionados en la propia model card, sin cifras publicadas de los sistemas comparados con los que se midio.

## Limitaciones y advertencias

- Mayor tasa de error esperable con la letra de otros profesores: las paginas reales de entrenamiento provienen de una sola persona.
- Disenado para notas de 0 a 60; los numeros mas largos no se leen.
- No soporta digitos escritos en formato occidental (1, 2, 3).
- La confianza no es una garantia: el autor recomienda revision humana de las casillas dudosas (confianza inferior a 0,9) antes de registrar una nota.
- En la prueba con digitos de otras personas solo se acepto el 55,6% de las casillas al umbral 0,9, y un 1,0% de las aceptadas era erronea.
- No localiza la tabla ni recorta las casillas: hay que entregar la casilla ya recortada de la mitad de una linea a la mitad de la siguiente.
- No lee nombres ni el contenido completo de una pagina.
- Licencia Apache 2.0, que permite uso comercial; las paginas reales de actas no se distribuyen con el paquete por contener datos de alumnos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta (creado el 26 de diciembre de 2026), por lo que no hay evidencia independiente de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aeghub/arabic-grade-digits
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- MADBase (conjunto de digitos manuscritos usados solo para evaluacion): https://datacenter.aucegypt.edu/shazeem
