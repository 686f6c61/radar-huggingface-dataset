# aeghub/arabic-grade-digits

## Resumen

Arabic grade digits es un modelo de clasificación de imágenes desarrollado por aeghub que lee cuadros individuales de tablas de calificaciones manuscritas en árabe. Concretamente reconoce un número en dígitos arábigo-índicos (٠١٢٣٤٥٦٧٨٩), la letra «غ» para indicar ausencia, un cuadro vacío o escritura que no constituye un número, devolviendo además una puntuación de confianza. El modelo fue entrenado desde cero y cuenta con 129.000 pesos, lo que permite ejecutarlo en un teléfono o en una página web sin servidor.

Su relevancia radica en su extrema ligereza (0,5 MB en formato ONNX) y en su enfoque de privacidad: la inferencia ocurre en el dispositivo del usuario y la imagen no se envía a ningún servidor. Está pensado para el ámbito educativo, donde profesores en países arabófonos necesitan digitalizar registros de notas manuscritos de forma rápida y local, con revisión humana para los casos de baja confianza.

La arquitectura concreta no está detallada en la información disponible, más allá de tratarse de una red neuronal de clasificación de imágenes de 129.000 pesos operando sobre entradas de 1×32×44 píxeles binarios (tinta sobre papel).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de imágenes (tipo no especificado), entrada 1×32×44 píxeles binarios |
| Parametros totales | 129.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX (~0,5 MB) y pesos embebidos en JavaScript (~0,2 MB) |
| Idiomas soportados | ar (dígitos arábigo-índicos) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX; JavaScript con pesos embebidos (digits.js) |

## Arquitectura y entrenamiento

El modelo es una red neuronal de clasificación de imágenes con 129.000 pesos, entrenada desde cero, que recibe como entrada un parche binario de 1×32×44 píxeles (0 para papel, 1 para tinta) y produce tres cabezas de probabilidad: `tens` (0–9, 0 = ninguno), `unit` (0–9, 10 = «غ», 11 = no es un número, 12 = vacío) y `half` (1 = medio punto). La arquitectura interna concreta no está documentada en la información disponible.

El entrenamiento se basó en 560.000 cuadros generados programáticamente (trazos, renglones, desenfoque, sombras y polvo) y en unos 5.000 cuadros reales procedentes de 12 páginas de registros de notas manuscritos de un único profesor, observadas múltiples veces con pequeñas variaciones. Los datos originales no se incluyen por contener información personal de alumnos. No se menciona uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Reconocimiento de un número manuscrito en dígitos arábigo-índicos (٠١٢٣٤٥٦٧٨٩) dentro de un cuadro individual.
- Detección de la marca «غ» para indicar ausencia.
- Detección de cuadros vacíos.
- Detección de escritura que no constituye un número válido.
- Soporte de números decimales con medio punto (por ejemplo, «7.5»).
- Devolución de una puntuación de confianza junto a la lectura.
- Inferencia local sin servidor: ejecución en Python (onnxruntime, numpy, pillow) y en navegador (digits.js con pesos embebidos).
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Digitalización de registros de notas en el aula: el profesor fotografía una tabla manuscrita, se corta cada cuadro y el modelo lee la nota en local sin enviar imágenes de alumnos a un servidor, lo que facilita el cumplimiento de protección de datos.
- Aplicación web offline de cálculo de medias: integrando digits.js en una página, el usuario introduce las notas casilla a casilla o desde una imagen y el navegador calcula la media sin conexión.
- Aplicación móvil de captura de calificaciones: la ligereza de 0,5 MB permite empaquetar el ONNX en una app Android o iOS y ejecutar la inferencia en el propio dispositivo.
- Filtro previo en pipelines de digitalización: clasificar cuadros como número, ausencia o vacío antes de aplicar un OCR general, rebajando costes computacionales y mejorando la detección de ausencias.
- Control de calidad en la introducción de datos escolares: la confianza asociada permite marcar los cuadros dudosos (confianza < 0,9) para revisión humana antes de registrar una nota.
- Prototipado educativo: experimentos y demostraciones sobre reconocimiento de dígitos arábigos manuscritos para investigadores o estudiantes por su bajo coste de entrenamiento e inferencia.

## Benchmarks y rendimiento

| Prueba | Cuadros escritos | Leídos correctamente | Con confianza ≥ 0,9 |
|---|---|---|---|
| 4 páginas adicionales del mismo profesor | 1.244 | 99,8 % | 94,9 % aceptados, ninguno incorrecto |
| Dígitos escritos por otras personas (MADBase) | 8.000 | 82,6 % | 55,6 % aceptados, 1,0 % de ellos incorrectos |

- En la primera prueba, ninguno de los 562 cuadros vacíos fue leído como número. El autor advierte que este resultado es algo optimista, porque los errores de una versión anterior en esas páginas guiaron el diseño de más ejemplos de entrenamiento.
- La segunda prueba pega dígitos del conjunto de test de MADBase en cuadros dibujados y los degrada intencionadamente. MADBase se usó solo para medir, nunca para entrenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; el tamaño de 0,5 MB indica que es inferior a la de cualquier modelo de lenguaje. En la práctica se ejecuta en CPU.
- GPU recomendadas: no aplicable; el modelo está diseñado para CPU y dispositivos móviles.
- Cabe en GPU de consumo: sí, aunque no es necesario; también en CPU, teléfonos y navegadores.
- Opciones de despliegue: ONNX Runtime (Python), navegador con digits.js, o cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| aeghub/arabic-grade-digits | 129.000 | Imagen 1×32×44 binaria | Apache 2.0 | Hugging Face (ONNX, JS) |
| Modelos OCR generales (no disponibles en la información) | no disponible | Imagen de página completa | no disponible | no disponible |

No se dispone de datos en la información proporcionada para comparar con modelos concretos de reconocimiento de dígitos arábigos manuscritos. Las alternativas genéricas de OCR no están caracterizadas aquí y no conviene inventar cifras.

## Limitaciones y advertencias

- El modelo solo lee un cuadro aislado; no localiza la tabla, no lee la página completa ni los nombres.
- El entrenamiento con escritura real proviene de un único profesor, por lo que se esperan más errores con la caligrafía de otras personas.
- Está pensado para notas de 0 a 60; los números más largos no se leen.
- No admite dígitos en formato occidental (1, 2, 3).
- La puntuación de confianza no es una garantía; conviene revisar manualmente todo cuadro con confianza inferior a 0,9 antes de registrar una nota.
- Los datos reales usados en entrenamiento contenían información de alumnos y no se distribuyen; no se incluyen esos cuadros en el paquete.
- Licencia Apache 2.0 para pesos y código, sin restricciones adicionales conocidas para uso comercial.
- Riesgo de alucinación: no aplica del mismo modo que en modelos generativos, pero una escritura no numérica puede clasificarse erróneamente; de ahí la importancia de la revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/aeghub/arabic-grade-digits
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- MADBase (conjunto de test usado para medición): https://datacenter.aucegypt.edu/shazeem
