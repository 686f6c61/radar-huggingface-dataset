# 10vro/yugioh-card-reader

## Resumen

Yu-Gi-Oh! card text reader es un modelo OCR especializado en leer campos impresos de cartas de Yu-Gi-Oh!: nombre, ATK/DEF, codigo de set y passcode. Lo desarrolla el usuario 10vro y se distribuye en formato ONNX bajo licencia MIT. Combina una CNN pequena con decodificacion CTC y cuenta con 2,1 millones de parametros, por lo que esta disenado para ejecutarse en CPU sin GPU.

El modelo no procesa la carta completa: recibe recortes (crops) ya localizados por un detector de campos separado, el modelo `10vro/yugioh-card-fields`, y devuelve el texto reconocido. Está integrado en el Space `10vro/yugioh-card-lens`, que orquesta el pipeline completo de deteccion y lectura.

Su relevancia para desarrolladores radica en el caso de uso: es un ejemplo de OCR de dominio estrecho con un modelo minimo, inferencia exclusivamente en CPU, 2,1 M de parametros y precision declarada por el autor del 96 % de coincidencia exacta en nombres y del 99 % o superior en ATK/DEF, codigo de set y passcode sobre fotos retenidas. Todo ello con una licencia permisiva (MIT) que facilita su integracion en aplicaciones de catalogacion de colecciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN + CTC (reconocimiento de texto por secuencia) |
| Parámetros totales | 2,1 M |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (entrada de imagen redimensionada a 32 px de alto y hasta 512 px de ancho) |
| Tipos de cuantización | no disponible (pesos ONNX estándar; el modelo ya es de tamano minimo) |
| Idiomas soportados | únicamente inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (`reader.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional (CNN) acoplada a una cabeza de Connectionist Temporal Classification (CTC), lo que permite transcribir secuencias de longitud variable sin segmentacion previa por caracter. El tamaño del vocabulario de caracteres no esta documentado en la model card, pero el autor indica que la lista de caracteres se almacena como metadato dentro del propio archivo ONNX, accesible mediante `custom_metadata_map["charset"]`.

No se dispone de informacion sobre el conjunto de entrenamiento (numero de imagenes, procedencia, aumentos de datos), el esquema de anotacion ni si se aplicaron tecnicas de regularizacion o destilacion. El unico dato de evaluacion publicado es la coincidencia exacta sobre fotos retenidas: 96 % en nombres y 99 % o mas en ATK/DEF, codigo de set y passcode. La entrada esperada es una imagen en RGB redimensionada a 32 px de alto, con anchura variable divisible por 4 y limitada a 512 px.

## Capacidades

- Reconocimiento de texto (OCR) por secuencias CTC sobre recortes de cartas impresas.
- Lectura del nombre de la carta.
- Lectura de los valores ATK y DEF.
- Lectura del codigo de set.
- Lectura del passcode.
- Ejecucion en CPU con ONNX Runtime, sin dependencia de GPU.
- Inferencia con un unico modelo de 2,1 M de parametros y modelo ONNX de tamaño muy reducido.
- Soporte de texto solo en ingles.
- No dispone de tool calling, modo agente ni capacidades multimodales mas alla de la lectura de texto en imagenes.

## Casos de uso

- Catalogacion de colecciones personales: el modelo permite extraer nombre, ATK/DEF, codigo de set y passcode de cada carta fotografiada, alimentando una base de datos con inventario y estado de la coleccion.
- Integracion en la aplicacion Yu-Gi-Oh! Card Lens: forma parte del pipeline del Space del mismo autor para identificar y mostrar los datos de las cartas capturadas con la camara.
- Automatizacion de inventario en tiendas: escanear lotes de cartas para registrar codigos de set y passcodes en un ERP o hoja de calculo sin introduccion manual.
- Verificacion de autenticidad y coherencia: contrastar el codigo de set y el passcode leidos contra una base de datos oficial de cartas para detectar discrepancias o reediciones.
- Accesibilidad: lectura de los valores impresos de una carta para usuarios con discapacidad visual, mediante un movil que ejecuta el modelo en local.
- Aplicaciones moviles offline: al caber en CPU y pesar muy poco, se puede embarcar en un dispositivo sin conectividad ni GPU para consultas rapidas de valores ATK/DEF.
- Generacion de conjuntos de datos para investigacion: extraccion masiva y semiautomatica de metadatos de cartas para crear datasets de vision o bases de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El unico dato de rendimiento comunicado por el autor es la coincidencia exacta sobre fotos retenidas en el conjunto de evaluacion:

| Campo | Coincidencia exacta |
|---|---|
| Nombre | 96 % |
| ATK/DEF | 99 % o superior |
| Código de set | 99 % o superior |
| Passcode | 99 % o superior |

No se especifican metricas como CER/WER ni comparativas con otros modelos OCR.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU con ONNX Runtime.
- GPU: no necesaria. Puede ejecutarse tambien en GPU si se provee un proveedor ONNX con soporte CUDA, aunque no es el escenario previsto.
- Caben en consumer GPU: si, en cualquier GPU integrada o dedicada, y tambien en CPU de portatil o movil, dado su tamano de 2,1 M de parametros y el archivo ONNX.
- Opciones de despliegue: ONNX Runtime (Python, C++, etc.), integracion en aplicaciones web via ONNX Web, y como parte del Space `10vro/yugioh-card-lens`. No hay versiones GGUF ni Ollama publicadas.
- Latencia y throughput: no disponible. El autor solo indica que se ejecuta en CPU; no publica tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 10vro/yugioh-card-reader | CNN + CTC/ONNX | 2,1 M | Imagen 32 px alto, ≤512 px ancho | 96-99 % exact match (datos del autor) | MIT | Hugging Face, ONNX |
| Tesseract | OCR clasico | no disponible | Imagen completa | no disponible para cartas | Apache 2.0 | Amplia |
| EasyOCR | OCR basado en redes | no disponible | Imagen completa | no disponible para cartas | Apache 2.0 | Hugging Face, pip |
| PaddleOCR | OCR basado en redes | no disponible | Imagen completa | no disponible para cartas | Apache 2.0 | Hugging Face, pip |

El modelo se diferencia de los OCR genericos por el dominio cerrado de campos de cartas y por su tamano minimo, aunque no existen datos de evaluacion comparativa publicados frente a esas alternativas.

## Limitaciones y advertencias

- Solo reconoce cartas en inglés; no se garantiza el rendimiento en cartas en espanol, japones u otros idiomas.
- Depende de recortes correctos generados por el detector de campos `10vro/yugioh-card-fields`; errores en la deteccion degradan notablemente la lectura.
- No se documentan datos sobre sesgos, conjunto de entrenamiento ni distribucion de las imagenes de prueba.
- El 96 % de coincidencia exacta en nombres implica un 4 % de errores en ese campo, lo que debe considerarse en flujos sin verificacion humana.
- Riesgo de alucinacion: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas cuando la imagen tiene baja resolucion, reflejos o rotaciones no corregidas.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte.
- Para campos como codigo de set y passcode se recomienda validacion contra una base de datos para descartar lecturas erroneas.
- No se documenta el comportamiento con variantes de carta (festones, holografias, texto en relieve o ediciones especiales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10vro/yugioh-card-reader
- Detector de campos relacionado: https://huggingface.co/10vro/yugioh-card-fields
- Demo / Space: https://huggingface.co/spaces/10vro/yugioh-card-lens
