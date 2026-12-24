# InkCommons/inkcommons-recognition-preview

## Resumen

InkCommons Recognition M2.10 preview es un modelo experimental de reconocimiento de escritura manual a partir de trazos de lápiz digital (ink digital) en formato InkML. Lo desarrolla el proyecto InkCommons y está orientado a leer palabras aisladas y líneas cortas en francés e inglés, no imágenes o escaneos de paginas.

El modelo es un reconocedor secuencial con decodificación CTC (Connectionist Temporal Classification) que procesa trazos ordenados con características de línea en su versión 1, un conjunto de 133 clases y un alfabeto fijo, junto con modelos de lenguaje de caracteres de orden 4 incluidos en el paquete. Sus pesos ocupan 249.605 parámetros según los metadatos del Hub y el repositorio se distribuye con licencia MIT.

Esta versión concreta parte del checkpoint M2.9 y se ha ajustado con un 30 % de tinta real procedente de una única persona adulta que consintió el uso de sus datos, y se ha seleccionado sobre líneas separadas de esa misma persona. La relevancia actual es metodológica: documenta de forma transparente un incremento de rendimiento sobre un escritor concreto, advirtiendo de que parte de la mejora puede deberse a adaptación a ese escritor y no a generalización. Es un research preview, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor secuencial con decodificación CTC; características de línea versión 1, 133 clases |
| Parametros totales | 249.605 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada variable: palabra aislada o línea corta en trazos ordenados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se mantiene idéntica a la del checkpoint M2.9: mismo número de clases (133), mismas características de línea (versión 1), mismo archivo de alfabeto y mismos modelos de lenguaje. Solo cambian los pesos, de modo que los hosts que cargaban M2.9 pueden cargar este paquete sin modificaciones. La decodificación utiliza CTC con búsqueda en haz de prefijo (beam 4) y un LM de caracteres de orden 4 incluido, con peso 0,35, bonus de palabra 1,5 y bonus de carácter 1,0.

El ajuste parte de M2.9 y se prolonga seis épocas sobre todas las capas, con optimizador Adam a 5e-4 y tamaño de lote 32. Cada época de 5.600 muestras contiene 1.680 muestras reales (280 líneas y palabras reales de un único escritor más cinco copias aumentadas de cada una), 1.000 números sintéticos largos y agrupados, 800 gemelos numéricos sintéticos, 1.802 gemelos robustos sintéticos y 318 palabras de PluColl. El directorio `math/` no se modifica en esta versión.

La selección de hiperparámetros se hizo con una regla fijada antes del entrenamiento que comparaba un brazo de control sin tinta real con tres proporciones de tinta real, cada una con tres semillas. La regla se enmendó después de observar los resultados de desarrollo (límites por categoría contados en caracteres, PR #242 de reconocimiento), porque con el límite original un error adicional en la categoría de cartas de 32 caracteres excluía todos los brazos con tinta real. La mitad de test, escrita tras la enmienda y no leída con anterioridad, fue la que decidió.

## Capacidades

- Reconocimiento de palabras aisladas y líneas cortas escritas con lápiz digital a partir de trazos ordenados en formato InkML.
- Operación en inglés y francés.
- Decodificación con LM de caracteres de orden 4 integrado y ajuste de bonus de palabra y carácter.
- Aumento de datos en tiempo de test (TTA): estiramiento y cizalladura de la línea (dos estiramientos y dos cizalladuras) con agrupación de lecturas, a un coste aproximado de cinco veces el tiempo de decodificación.
- Preservación de mayúsculas, acentos y puntuación en el protocolo de evaluación estricto.
- Integración orientada a Rust y WASM según las etiquetas del repositorio.
- No soporta: fotos, escaneos, segmentación de página ni transcripción automática sin revisión.

## Casos de uso

- Digitalización de notas manuscritas en aplicaciones de tinta digital: el modelo consume trazos ordenados directamente desde el cuaderno o la tableta, sin pasar por OCR de imagen, y devuelve texto para búsqueda e indización.
- Corrección asistida en interfaces de escritura: como el modelo trabaja sobre una palabra o línea ya segmentada, puede sugerir una transcripción al usuario en el momento de terminar un trazo, siempre con revisión contra la tinta.
- Formularios con campos de escritura corta: campos de nombre, código o fecha escritos con lápiz digital se transcriben con un reconocedor especializado en líneas cortas.
- Pruebas de investigación en evaluación de sistemas de reconocimiento de tinta: el repositorio publica protocolo de evaluación, umbrales y reportes, lo que permite reproducir comparativas y auditar métodos de selección.
- Prototipos web mediante el formato WASM: las etiquetas del proyecto indican soporte para WASM, útil para demos de reconocimiento en el navegador sin servicio de servidor.
- Anotación de números y series cortas: el modelo se entrenó con números sintéticos largos y agrupados, lo que lo hace útil como componente en la lectura de campos numéricos manuscritos.
- Filtro de calidad en pipelines de digitalización: al estar limitado a palabras y líneas cortas, puede insertarse como etapa previa en un pipeline mayor, marcando las lecturas de baja confianza para revisión humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre líneas separadas de un único escritor (mitad de test: 40 líneas, leídas una sola vez). CER estricto en porcentaje, calculado como ediciones totales divididas por caracteres de referencia totales, conservando mayúsculas, acentos y puntuación. Decodificación: beam de prefijo 4, LM de caracteres de orden 4 incluido con peso 0,35, bonus de palabra 1,5, bonus de carácter 1,0 y `markOrder: "strokes"`.

| Modelo | Decodificacion | CER | Lineas exactas | Letras | Palabras | Frases | Numeros | Simbolos |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M2.9 preview | plana | 32,75 | 6 | 36,7 | 13,6 | 37,8 | 21,5 | 43,1 |
| M2.9 preview | TTA | 31,57 | 6 | 40,0 | 12,1 | 36,3 | 17,7 | 44,6 |
| M2.10 | plana | 23,33 | 16 | 33,3 | 7,6 | 32,6 | 6,3 | 16,9 |
| M2.10 | TTA (seleccionada) | 22,94 | 17 | 33,3 | 7,6 | 31,9 | 5,1 | 18,5 |

Otras cifras publicadas en la model card:

| Medida | M2.9 | M2.10 | Control sin tinta real |
| --- | ---: | ---: | ---: |
| Test, CER sin espacios | 21,88 | 3,13 (plana) / 1,56 (TTA) | no disponible |
| Mitad de desarrollo (40 líneas, seleccion) | 18,2 | 8,8 plana / 7,4 TTA | 17,3 (media de 3 semillas) |
| Dispersión entre semillas del brazo r30, plana | no disponible | 8,8 / 9,8 / 10,0 | no disponible |
| Gemelos robustos M2.9 (CER estricto) | 3,38 | 2,95 | 2,22 |
| Gemelos numericos M2.9 (CER estricto) | 3,71 | 2,32 | 2,29 |
| Numeros largos y agrupados (CER estricto) | 2,68 | 0,56 | 0,10 |

En las frases de test que caben en una sola fila, el CER mediano de frase con decodificación plana es 15,6 % en M2.9 y 4,6 % en M2.10, frente a 14,4 % y 7,9 % en la mitad de desarrollo. Las vistas de test sintéticas de la card de M2.9 no se volvieron a puntuar para esta versión.

## Requisitos de hardware

- Con 249.605 parámetros y un repositorio de 0,0 GB, el modelo cabe en CPU y en cualquier GPU con unos pocos megabytes libres; no requiere VRAM significativa.
- No hay cifras de latencia o throughput publicadas en la información disponible; la model card solo indica que la decodificación TTA multiplica el tiempo de decodificación por un factor aproximado de cinco.
- Cualquier GPU consumer sirve; no se especifican modelos recomendados por el autor.
- Opciones de despliegue: el proyecto se asocia a Rust y WASM según los tags del Hub, con pin a un commit concreto para sitio web y herramientas del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Los hosts que ya cargaban el bundle M2.9 cargan este paquete sin cambios, según la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InkCommons M2.10 preview | 249.605 | palabra o línea corta en trazos InkML | CER estricto 22,94 % en test de un escritor | MIT | Hub de Hugging Face, research preview |
| InkCommons M2.9 preview | mismo paquete y arquitectura | idem | CER estricto 32,75 % (plana) en el mismo test | MIT | tag `m2.9-preview` |
| Control sin tinta real del mismo estudio | misma arquitectura | idem | 17,3 % en desarrollo (media de 3 semillas) | no disponible | interno del estudio |
| Modelos de reconocimiento de escritura basados en imagen (OCR) | no disponible | imágenes de página | no disponible | no disponible | no disponible |

No se ha encontrado en la información proporcionada ninguna comparativa externa frente a otros reconocedores de tinta; la única comparación disponible es interna entre versiones y contra el brazo de control del propio estudio.

## Limitaciones y advertencias

- El checkpoint es experimental y de vista previa de investigación; no está pensado para transcripción automática sin revisión.
- Entrada restringida a tinta digital ya segmentada en palabra o línea corta. Fotos, escaneos, segmentación de página y transcripción automática quedan fuera del alcance declarado.
- La mejora de 32,75 % a 22,94 % se midió en líneas separadas de un único escritor adulto, y la selección se hizo sobre ese mismo escritor. Parte de la ganancia puede ser adaptación a ese escritor y no generalización a otros.
- La regla de selección se enmendó después de ver los resultados de desarrollo, lo cual condiciona la interpretación del resultado de test.
- Ambos modelos empeoran entre 14 y 16 puntos en la mitad de test respecto a la de desarrollo por cuatro frases consecutivas que excedían el ancho del pad y se escribieron en dos filas; un lector de una sola línea mezcla las filas (CER aproximado de 50 a 65 % en ambos modelos). No hay soporte para líneas de varias filas.
- Cada mitad de evaluación consta de 40 líneas de un único escritor; el tamaño de muestra es pequeño.
- No hay pruebas de precisión para estilos de escritura, dispositivos, edades o alfabetos distintos del latino.
- El modelo no aporta predicciones sobre su propia fiabilidad; no se documentan sesgos específicos más allá de la limitación de datos de un solo escritor.
- Licencia MIT: permite uso comercial, pero la condición de research preview y la falta de garantías de generalización desaconsejan su uso directo en producción sin validación propia.
- Los pesos están fijados al commit `c864e49` (tag `m2.10-preview`); los commits posteriores solo cambian la model card y `SHA256SUMS`.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/InkCommons/inkcommons-recognition-preview
- Commit de pesos `c864e49`: https://huggingface.co/InkCommons/inkcommons-recognition-preview/tree/c864e49dde807e672387cb8f9a6e5f5ab3cf75cf
- Informe de evaluación M2.10: https://github.com/InkCommons/inkcommons-recognition/blob/fadeb512515322a8272c98d23b35ac86299a3c22/eval/reports/m2.10-real.md
- Umbrales de selección `m2.10-real.toml`: https://github.com/InkCommons/inkcommons-recognition/blob/fadeb512515322a8272c98d23b35ac86299a3c22/eval/thresholds/m2.10-real.toml
- Protocolo de evaluación: https://github.com/InkCommons/inkcommons-recognition/blob/fadeb512515322a8272c98d23b35ac86299a3c22/docs/evaluation.md
- Repositorio principal: https://github.com/InkCommons/inkcommons-recognition
