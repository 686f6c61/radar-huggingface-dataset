# Chucks90/tinydino-1k

## Resumen

TinyDINO-1K es un clasificador de vista de radiografía de tórax (proyección AP frente a PA) extremadamente compacto, desarrollado por el usuario Chucks90. El modelo completo ocupa 1.943 bytes en disco (1.814 bytes de parámetros en int8), cabe literalmente en un código QR y se ejecuta en 3,07 MB de memoria residente en C++ sin intérprete ni bibliotecas compartidas.

El modelo se distribuye en dos formatos de pesos propietarios (contenedor `.tdq1`) y una implementación de referencia compacta en C++ y en numpy. Su objetivo declarado es demostrar que un clasificador médico de tarea concreta puede reducirse hasta la escala de un artefacto incrustable en un QR, manteniendo una precisión balanceada de 0,8659 sobre 807 imágenes en test (emparejadas por brillo y con pacientes disjuntos).

Es relevante por su enfoque de destilación de conocimiento hacia modelos de tamaño mínimo con resultados reproducibles y verificables bit a bit entre dos implementaciones independientes. No es un modelo diagnóstico: no predice enfermedad, solo la posición de la cámara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder destilado tipo DINO (sin cabeza de predicción DINO) + sonda lineal |
| Parametros totales | 1.814 bytes en disco (int8); 1.172 bytes encoder + 642 bytes sonda |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 en escala de grises) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (modelo de visión, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.tdq1` (int8); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo combina un encoder destilado tipo DINO (al que se le ha eliminado la cabeza de predicción) con una sonda lineal de 642 bytes. Ambos componentes están cuantizados a int8. El modelo procesa una imagen de 224x224 en escala de grises y produce 320 características agrupadas (pooled features) más una puntuación de clasificación AP/PA.

El entrenamiento se realizó sobre MIMIC-CXR, un conjunto de acceso acreditado de PhysioNet, en un único centro sanitario. La evaluación es con pacientes disjuntos (patient-disjoint). El autor indica que el modelo se obtuvo mediante destilación de conocimiento a partir de un profesor no especificado. No se publican detalles sobre el número de tokens, composición del dataset, ni fases de RLHF/DPO (no aplicable a un modelo de visión). Se menciona que un artefacto de validación de entrada de 51 bytes alcanza 0,9577 frente a un techo de profesor de 0,9979.

## Capacidades

- Clasificación binaria de proyección de radiografía de tórax: AP (anteroposterior) frente a PA (posteroanterior).
- Extracción de 320 características agrupadas (pooled features) a partir de la imagen de entrada.
- Inferencia en C++ sin dependencias externas (sin BLAS, ONNX, ncnn ni decodificador JPEG).
- Inferencia en numpy como referencia de verificación.
- Verificación cruzada entre las dos implementaciones con una diferencia máxima absoluta de características de 8,94e-07, media de 7,19e-08 y coseno de 1,000000.
- Tiempo de pasada hacia delante: 2,76 ms en numpy y 2,27 ms en C++ (entorno x86 Linux, una sola imagen, sin batching).
- Memoria residente pico: 217,9 MB en numpy y 3,07 MB en C++ (1,02 MB estático).
- Entrada: raster de 224x224 en 8 bits de escala de grises, PGM P5 binario o bytes crudos sin cabecera.
- Distribución del modelo: archivo `.tdq1` descargable o extraíble de una imagen PNG de código QR (2.592 caracteres base64, versión 38, 169 módulos, corrección de errores L).
- No soporta tool calling, agentes, multi-step reasoning, visión genérica ni generación de texto.

## Casos de uso

- Clasificación automática de proyección en pipelines de adquisición de radiografías: el modelo se integra en el flujo de ingesta para etiquetar cada imagen como AP o PA en 2,27 ms en C++, sin dependencias. Es adecuado por su tamaño (1.943 bytes) y por el binario estático de 829.735 bytes.
- Empaquetado y distribución de modelos en entornos sin red: el modelo cabe en un código QR de 15.261 bytes que se puede escanear con zxing-cpp y decodificar a base64 para obtener el archivo `.tdq1` con hash SHA-256 coincidente. Útil en entornos air-gapped o auditorías de cadena de suministro.
- Referencia educativa de destilación extrema: permite estudiar cómo un modelo de visión se reduce a 1.814 bytes de parámetros cuantizados a int8 y reproducir tanto la inferencia (rutas A y B) como la verificación cruzada entre implementaciones.
- Validación de integración de sistemas: la doble implementación (C++ y numpy) con verificación bit a bit (diferencia máxima 8,94e-07) sirve para comprobar que un runtime propio reproduce correctamente el formato `.tdq1`.
- Prototipos en dispositivos con recursos mínimos: el consumo de 3,07 MB residentes en C++ y el binario de 829.735 bytes permiten probar la inferencia en entornos sin intérprete de Python. La ejecución en Android de gama media está declarada como no verificada.
- Selección de modelo dentro de la familia TinyDINO: para tareas de detalle focal (por ejemplo, nódulos pulmonares) el autor indica que TinyDINO-1K está cerca del azar (0,537), mientras que TinyDINO-7K (9.206 bytes) alcanza 0,7666 y TinyDINO-45K (50.086 bytes) 0,7946; el caso de uso sería elegir el miembro de la familia según el presupuesto de bytes y la tarea.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision balanceada (AP/PA) | 0,8659 (n_test = 807, emparejado por brillo, pacientes disjuntos) |
| Pasada hacia delante | 2,76 ms (numpy) · 2,27 ms (C++) |
| Memoria residente pico | 217,9 MB (numpy) · 3,07 MB (C++) |
| Diferencia maxima de caracteristicas (C++ vs numpy) | 8,94e-07 |
| Diferencia media de caracteristicas | 7,19e-08 |
| Coseno entre implementaciones | 1,000000 |
| Puntuacion AP en arm64 macOS vs x86 Linux | 12,2679 vs 12,2678 |
| Nodulos pulmonares (tarea de detalle focal) | 0,537 (cerca del azar) |
| Artefacto de validacion de entrada (51 bytes) | 0,9577 frente a techo de profesor 0,9979 |
| Tabla legible alternativa (fracaso publicado) | 27,35 ms frente a 2,76 ms; menos precisa y no mas pequena |
| Clasificador por media global de intensidad (6 bytes) | Iguala al artefacto aprendido en AP/PA |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto, al ser un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,07 MB de memoria residente pico en C++ (1,02 MB estático). En numpy, 217,9 MB.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecución en CPU.
- Cabe en GPU de consumo: si, pero el caso de uso declarado es CPU; no se han publicado mediciones en GPU.
- Opciones de despliegue: compilación directa de `tinydino.cpp` con `c++ -O2 -std=c++17`; inferencia en Python mediante `ship.py` con numpy; sin soporte de vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia: 2,27 ms en C++ y 2,76 ms en numpy (x86 Linux, una imagen, sin batching, sin kernels de fabricante).
- Throughput: no disponible (no se han publicado mediciones con lotes).
- Validación en dispositivo móvil: no verificada; el autor indica que la ejecución en Android de gama media está pendiente de probar en un dispositivo real.
- Decodificación de entrada: el modelo no incluye decodificador JPEG; el llamante debe proporcionar la imagen como PGM P5 binario o bytes crudos. Un decodificador JPEG medido tardó 38,57 ms, más que cualquiera de las dos implementaciones del modelo.

## Comparativa con modelos similares

| Modelo | Parametros en disco | Contexto / tarea | Rendimiento (AP/PA o tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyDINO-1K | 1.814 bytes (1.943 con contenedor) | Clasificacion AP/PA; 224x224 escala de grises | 0,8659 AP/PA; 0,537 en nodulos | Apache 2.0 | Hugging Face (Chucks90/tinydino-1k) |
| TinyDINO-7K | 9.206 bytes | Clasificacion AP/PA y detalle focal | 0,7666 en nodulos | no disponible | Familia TinyDINO (referenciada por el autor) |
| TinyDINO-45K | 50.086 bytes | Clasificacion AP/PA y detalle focal | 0,7946 en nodulos | no disponible | Familia TinyDINO (referenciada por el autor) |
| Encoder DINO profesor (referencia) | no disponible | Vision general | Techo de profesor 0,9979 en validacion | no disponible | no disponible |

El autor indica que por encima de aproximadamente 45 KB todos los miembros medidos de la familia empeoraron en todas las tareas, y que no se han calculado intervalos emparejados entre miembros, por lo que el orden entre los modelos superiores no está establecido.

## Limitaciones y advertencias

- No es un modelo diagnóstico: solo clasifica la proyección AP/PA. Ninguna salida dice nada sobre la salud del paciente.
- En tareas de detalle focal, como nódulos pulmonares, está cerca del azar (0,537).
- La ejecución en dispositivo móvil no está validada; todas las mediciones son en contenedor x86 Linux con una sola imagen.
- El ranking entre miembros de la familia TinyDINO no está establecido por falta de intervalos emparejados.
- La premisa de "artefacto legible" fracasó según el propio autor: la tabla legible resultó menos precisa, no más pequeña y 10 veces más lenta (27,35 ms frente a 2,76 ms).
- En AP/PA, una media global de intensidad de 6 bytes igualó al artefacto aprendido, lo que sugiere que parte de la señal es trivial y no requiere un modelo.
- Entrenado en MIMIC-CXR de un único centro con acceso acreditado de PhysioNet; no se incluye ningún dato de MIMIC-CXR en el repositorio. Para reproducir el entrenamiento se requieren credenciales propias de PhysioNet y una copia propia del dataset.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es un dispositivo médico ni está validado clínicamente; cualquier uso en contextos sanitarios requiere validación regulatoria independiente.
- El formato de pesos `.tdq1` es propietario; los consumidores deben usar `tinydino.cpp` o `ship.py` o implementar el formato.
- La lectura del QR con `cv2.QRCodeDetector` es poco fiable en un código tan denso (2 de 21 condiciones exitosas); se debe usar un lector de la familia zxing. La cámara de un teléfono no ofrecerá acción alguna al escanear el QR porque no contiene una URL.
- No se han publicado datos sobre sesgos, idioma (no aplica a visión) ni límites de contexto (modelo de visión sin contexto textual).
- No hay licencia ni disponibilidad confirmadas para los otros miembros de la familia TinyDINO (referenciados en la model card pero no enlazados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chucks90/tinydino-1k
- Dataset de entrenamiento (acceso acreditado): https://physionet.org/content/mimic-cxr/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
