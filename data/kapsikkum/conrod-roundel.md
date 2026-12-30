# kapsikkum/conrod-roundel

## Resumen
Conrod Roundel es un paquete de modelos ONNX publicado por el usuario kapsikkum para el proyecto Conrod, una herramienta de lectura de numeros de carrera en vehicles. No es un modelo de lenguaje generativo, sino un pipeline de vision por computador compuesto por un detector YOLO11n y un lector PARSeq-tiny, mas un selector ligero de 20 caracteristicas que decide si se acepta un numero leido o se abstiene.

El detector localiza el numero de carrera en la imagen con una entrada de `[1,3,960,960]` y una salida de `[1,5,18900]`. El lector decodifica el recorte a `[1,3,32,128]` y produce una secuencia de `[1,26,95]`. Conrod 2.0 usa el modo "ours", que no requiere candidatos de PP-OCR para numeros de carrera; los umbrales por defecto son 0,68 y 0,84 para la ruta rapida de lista de inscripcion.

Su relevancia es acotada: es una release muy reciente (27-28 de diciembre de 2026), con 32 descargas y 0 likes, orientada exclusivamente a la integracion dentro de Conrod. No contiene fotos, datos de entrenamiento ni fixtures de paridad en el repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision: detector YOLO11n + lector PARSeq-tiny + selector de 20 caracteristicas |
| Parametros totales | No disponible; el detector pesa 10.873.323 bytes y el lector 24.213.392 bytes en ONNX |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Detector AGPL-3.0; lector Apache-2.0; selector, config e integracion bajo proyecto Conrod |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El pipeline combina dos redes. El detector `number_det_v5.onnx` es un YOLO11n ajustado y exportado a ONNX con entrada `[1,3,960,960]` y salida `[1,5,18900]`, separando localizacion y clase para 18.900 anclajes en una rejilla de alta resolucion. El lector `number_rec_v5.onnx` es un PARSeq-tiny (base `baudm/parseq`) que recibe `[1,3,32,128]` y emite `[1,26,95]`, es decir, hasta 26 posiciones de secuencia sobre un vocabulario de 95 clases.

La seleccion final no la hace la red: `selector_v5_ours.json` (modo ours, 20 caracteristicas) y `selector_v5.json` (futura union con PP-OCR) son clasificadores ligeros que deciden si aceptar un numero o abstenerse. Los umbrales por defecto son 0,68 y 0,84 para la ruta rapida de lista de inscripcion. No se han publicado detalles de tokens, composicion del dataset, RLHF/DPO ni datos de entrenamiento; el README indica expresamente que no hay fotos ni datos de entrenamiento en el repositorio.

## Capacidades
- Deteccion de numeros de carrera sobre vehiculos en imagenes de alta resolucion (960x960).
- Lectura de numeros en tres tramos horizontales mediante el recodificador PARSeq-tiny.
- Abstencion controlada: el selector decide entre aceptar una lectura o rechazarla segun umbral.
- Modo "ours" de Conrod 2.0, sin necesidad de candidatos PP-OCR para numeros de carrera.
- Ruta rapida de entrada por lista de inscripcion con umbral mas estricto (0,84).
- Funcionamiento offline en inferencia ONNX, sin dependencia de APIs externas.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento, codigo, matematicas ni tool calling.

## Casos de uso
- Identificacion de participantes en carreras de bicicletas o vehiculos: el detector localiza el dorsal y el lector extrae el numero para asociarlo a un tiempo o llegada.
- Cronometraje y control de paso en eventos deportivos: integrado en Conrod, permite verificar los numeros leidos contra la lista de inscripcion con umbrales 0,68/0,84.
- Contabilidad de vehiculos en pistas o circuitos: lectura automatica de dorsales a partir de fotos de camara fija o movil.
- Verificacion rapida con lista de inscripcion: la ruta de umbral 0,84 prioriza precision y solo acepta lecturas cuando la coincidencia es alta.
- Procesado por lotes de archivos fotograficos: los tres componentes ONNX + selector se ejecutan localmente sobre carpetas enteras sin servicios externos.
- Auditoria y control de calidad: el selector de 20 caracteristicas permite registrar cuando el modelo se abstiene, aislando los casos dudosos para revision humana.
- Integracion en pipelines propios: `INTEGRATION.md` documenta preprocesado exacto, puntuacion y reglas de lista de inscripcion para reimplementar el flujo en otro sistema.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma publicada; por tamano de los ONNX (10,9 MB y 24,2 MB), cabe holgadamente en GPUs consumer.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con soporte ONNX Runtime deberia poder ejecutar el pipeline; una GPU consumer como RTX 3060/4060 es suficiente por tamano.
- Cabe en GPU consumer: si, dado el tamano reducido de ambos modelos.
- Opciones de despliegue: ONNX Runtime, integracion directa en Conrod, y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No se han aportado modelos comparables en la informacion y se trata de un pipeline especifico del proyecto Conrod, no de un modelo de proposito general.

## Limitaciones y advertencias
- Licencia del detector AGPL-3.0: restringe el uso comercial y obliga a compartir modificaciones del codigo que lo incorpora; el lector es Apache-2.0.
- El selector, `config.json` e `INTEGRATION.md` se declaran trabajo del proyecto Conrod sin licencia explicita indicada; conviene revisar con el autor antes de redistribuir.
- No es un modelo de lenguaje: no sirve para chat, generacion de texto, codigo, razonamiento ni tareas multilingues.
- No se publican datos de entrenamiento, sesgos, evaluacion ni metricas; el rendimiento real es desconocido fuera de lo indicado en el README.
- El selector esta embebido en Conrod y los dos ONNX deben colocarse juntos en la carpeta de modelos, por lo que usarlo fuera del proyecto exige adaptar `INTEGRATION.md`.
- El modo "ours" no usa PP-OCR; el selector `selector_v5.json` solo aplica a un futuro modo union.
- Con 32 descargas y 0 likes, el modelo carece de validacion externa significativa.
- Riesgo de falsos positivos en dorsales parcialmente ocultos o repetidos: de ahi la abstencion por umbral y la ruta de control con lista.
- El repositorio excluye fixtures de paridad y fotos, por lo que no se puede reproducir la validacion desde el propio repo.

## Enlaces
- Modelo: https://huggingface.co/kapsikkum/conrod-roundel
- Proyecto Conrod: https://github.com/24th-Frame-Media/conrod
- Base del lector PARSeq: https://huggingface.co/baudm/parseq
