# dahuilangda/BioChemInsight-MolNexTR

## Resumen

BioChemInsight-MolNexTR es un modelo de reconocimiento óptico de estructuras químicas (OSCR, por sus siglas en inglés) desarrollado por el usuario dahuilangda para la aplicación BioChemInsight. Su tarea es convertir recortes de imagen de estructuras químicas en representaciones legibles por máquina: predice identidades de átomos, coordenadas en la imagen y enlaces químicos. No es un modelo de lenguaje, sino un modelo de visión especializado en química, basado en la arquitectura MolNexTR y afinado sobre un corpus masivo de páginas de patentes y fragmentos reales.

El modelo destaca por cubrir en un único checkpoint moléculas pequeñas, estructuras Markush, péptidos y péptidos cíclicos, además de leer etiquetas impresas tal como están dibujadas (grupos R, variables Markush, abreviaturas como OMe o CF3). La versión publicada el 17 de diciembre de 2026 es el resultado de 16 épocas adicionales de afinamiento sobre el release del 13 de diciembre de 2026, entrenadas en cuatro segmentos con un total de más de 1,2 millones de filas de manifiesto y 144.105 páginas sintéticas de patentes Markush.

La relevancia actual radica en la digitalización automática de literatura química y de patentes, un cuello de botella histórico en quimioinformática. El modelo incluye además una cabeza de confianza de decodificación (`decode-confidence.json`) que estima la probabilidad de que una estructura decodificada sea exactamente correcta, lo que permite filtrar lecturas dudosas en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MolNexTR (encoder-decoder para reconocimiento de estructuras químicas; detalles internos no disponibles) |
| Parametros totales | No disponible (el checkpoint pesa 1,13 GB, de los cuales unos 0,38 GB corresponden a argumentos del modelo, pesos de encoder y decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; tamaño de entrada de 384 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo procesa imágenes de estructuras químicas, no texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`), con fichero auxiliar `decode-confidence.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MolNexTR, un sistema encoder-decoder diseñado para reconocimiento óptico de estructuras químicas que predice átomos, coordenadas y enlaces a partir de recortes de imagen. El checkpoint publicado contiene los argumentos del modelo, los pesos del encoder y del decoder, así como el estado del optimizador, scheduler y gradient scaler del último segmento de entrenamiento; para inferencia solo se usan los argumentos del modelo y los pesos de encoder y decoder (aproximadamente 0,38 GB de los 1,13 GB totales). Los argumentos del modelo son los del release anterior, con un tamaño de entrada de 384 píxeles.

El afinamiento parte del checkpoint del release del 13 de diciembre de 2026 y se extiende durante 16 épocas adicionales en cuatro segmentos de cuatro épocas cada uno, encadenados secuencialmente. Se usó un learning rate de 2e-5 para el encoder y 4e-5 para el decoder por segmento, con schedule coseno, batches de 8 imágenes con 4 pasos de acumulación y 5.400 actualizaciones por segmento. Una época equivale a 1.350 actualizaciones, aproximadamente 43.200 imágenes, sin recorrer el manifiesto completo. Los tres primeros segmentos entrenaron sobre las 1.061.715 filas del manifiesto del release anterior, cada uno en un orden distinto. El último segmento entrenó sobre 1.205.820 filas: las anteriores más 144.105 páginas sintéticas extraídas de 9.266 registros fuente del corpus de patentes Markush. De estas páginas sintéticas, 141.867 marcan un punto de unión anónimo mediante squiggle cruzado, línea ondulada, punto, cuña, asterisco o extremo de enlace desnudo, y 56.045 llevan corchetes o paréntesis con subíndice alrededor de una secuencia de átomos; en ambos casos el objetivo es la molécula sin marcadores ni corchetes.

Una convención relevante del entrenamiento: en 22.976 páginas un enlace que termina sin átomo es el punto de unión, mientras que en notación lineal el mismo dibujo representa un grupo metilo. En un conjunto de prueba de 172 páginas de este tipo, el modelo lee correctamente 14. El efecto en otros conjuntos es pequeño: de las 2.463 cajas de MolMole Patent300 cuya referencia no tiene punto de unión, 232 se leen con uno, frente a 215 del release anterior. La cabeza de confianza `decode-confidence.json` se ajustó con los mismos 45.947 páginas que la cabeza del release anterior (ninguna en las filas de entrenamiento) y está vinculada al checkpoint por SHA-256, fallando al cargar con cualquier otro fichero. Estima la probabilidad de que una estructura decodificada sea exactamente correcta y almacena la regla por la que lecturas coincidentes de copias rotadas sustituyen a una lectura de baja confianza.

## Capacidades

- Reconocimiento óptico de estructuras químicas a partir de recortes de imagen: predice identidades de átomos, coordenadas en la imagen y enlaces.
- Lectura de moléculas pequeñas, estructuras Markush, péptidos y péptidos cíclicos con un único modelo.
- Lectura de etiquetas impresas tal como están dibujadas: variables Markush, grupos R y letras sueltas como X se conservan como puntos de unión etiquetados con su posición y su texto.
- Interpretación de letras sueltas que también son símbolos de elementos (por ejemplo W o V) como variables dentro de un marco orgánico.
- Expansión de abreviaturas fijas como OMe o CF3 mediante el código de inferencia.
- Conversión de marcas de unión sin texto en puntos de unión anónimos.
- Cabeza de confianza de decodificación que estima la probabilidad de que una estructura sea exactamente correcta y aplica una regla de consenso entre copias rotadas para sustituir lecturas de baja confianza.
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso, y no tiene capacidades multilingües ni de audio.

## Casos de uso

- Digitalización de patentes químicas: el modelo convierte recortes de estructuras de patentes en representaciones legibles por máquina (átomos, coordenadas y enlaces), lo que permite indexar y buscar estructuras en grandes corpus de patentes. Su entrenamiento sobre 144.105 páginas sintéticas de patentes Markush lo hace adecuado para este dominio.
- Extracción de estructuras Markush: lee variables Markush, grupos R y puntos de unión etiquetados conservando su posición y su texto, lo que permite reconstruir el esqueleto y las sustituciones variables en pipelines de quimioinformática.
- Reconocimiento de péptidos y péptidos cíclicos: el modelo cubre ambas categorías con un único checkpoint, útil en bases de datos de péptidos y en literatura de química de péptidos donde antes se requerían modelos separados.
- Control de calidad en pipelines de digitalización: la cabeza de confianza `decode-confidence.json` permite filtrar lecturas con baja probabilidad de ser exactamente correctas; según el autor, en las páginas con puntuación de 0,95 o más, el 98,4 % son correctas, lo que permite enrutar solo las lecturas dudosas a revisión humana.
- Procesamiento de fragmentos reales de literatura: con la cabeza de confianza, el modelo lee exactamente 717 de 2.000 páginas de fragmentos reales (frente a 678 del release anterior), lo que lo hace apto para extraer estructuras de artículos y documentos escaneados.
- Lectura de etiquetas y abreviaturas en diagramas: expande abreviaturas como OMe o CF3 y conserva etiquetas impresas como grupos R, lo que simplifica la normalización de estructuras dibujadas con convenciones de etiquetado habituales en química orgánica.
- Integración en la aplicación BioChemInsight: el checkpoint se despliega en el contenedor de BioChemInsight (ruta por defecto `/app/data/models/structure-recognition.pth`), donde la detección de páginas, el ensamblaje Markush, la extracción de secuencias y el enlazado de medidas los gestiona la aplicación, no el modelo.

## Benchmarks y rendimiento

El autor publica resultados de exactitud de lectura página a página frente al release anterior, leído de la misma forma:

| Conjunto de evaluación | Nuevo release | Release anterior | Diferencia |
|---|---|---|---|
| Hold-out con cabeza de confianza (1.722 páginas) | 1.314 exactas | 1.310 exactas | +44 mejores, 40 peores |
| Páginas con puntuación ≥ 0,95 (con cabeza) | 425 de 98,4 % correctas | 426 de 98,4 % correctas | — |
| Fragmentos reales sin cabeza (2.000 páginas) | 717 exactas | 678 exactas | +67 mejores, 28 peores |
| IP5-Markush sin cabeza (878 páginas) | 602 con estructura correcta | 590 | +38 mejores, 26 peores (dentro del azar) |
| Páginas concretas con cabeza (337) | 260 exactas | 257 | — |
| Páginas Markush con cabeza (309) | 206 exactas | 205 | — |
| Páginas de péptidos con cabeza (329) | 238 exactas | 236 | — |
| Páginas de péptidos cíclicos con cabeza (178) | 136 exactas | 140 | — |
| Páginas de etiquetas con cabeza (569) | 474 exactas | 472 | — |

No se han publicado resultados de benchmarks estándar de quimioinformática (como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible. El autor indica que leer con la cabeza de confianza tarda aproximadamente tres veces más por página que sin ella.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint completo pesa 1,13 GB y la parte de inferencia (argumentos, encoder y decoder) unos 0,38 GB, por lo que el requisito de memoria es modesto y cabe en GPUs de consumo.
- GPU recomendadas: no disponible; por el tamaño del modelo de inferencia (unos 0,38 GB de pesos) es razonable esperar que funcione en GPUs de consumo como RTX 4090, aunque el autor no publica requisitos concretos.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño reducido de los pesos de inferencia; no se especifican modelos concretos.
- Opciones de despliegue: el autor documenta el despliegue en el contenedor de BioChemInsight (ruta por defecto `/app/data/models/structure-recognition.pth`, cabeza de confianza configurable con `STRUCTURE_RECOGNITION_CONFIDENCE_HEAD`) y la descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles; el autor solo indica que leer con la cabeza de confianza tarda aproximadamente tres veces más por página que sin ella.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioChemInsight-MolNexTR | OSCR (visión, química) | Entrada de 384 píxeles | 1.314/1.722 páginas hold-out exactas con cabeza; 717/2.000 fragmentos reales sin cabeza | Apache 2.0 | Hugging Face (`dahuilangda/BioChemInsight-MolNexTR`) |
| MolNexTR (upstream) | OSCR (visión, química) | No disponible | No disponible en la información proporcionada | No disponible | Pesos en Hugging Face (`CYF200127/MolNexTR`) y código en GitHub |
| Release anterior de BioChemInsight-MolNexTR (13 dic 2026) | OSCR (visión, química) | Entrada de 384 píxeles | 1.310/1.722 hold-out; 678/2.000 fragmentos reales | Apache 2.0 | Checkpoint base del afinamiento (SHA-256 `e116ce37...`) |

No se dispone de datos de otros modelos comparables de OSCR en la información proporcionada.

## Limitaciones y advertencias

- Convención ambigua de enlace sin átomo: en 22.976 páginas de entrenamiento un enlace que termina sin átomo es el punto de unión, mientras que en notación lineal el mismo dibujo es un grupo metilo. En una prueba de 172 páginas de este tipo, el modelo solo lee correctamente 14, por lo que este caso es un punto débil conocido.
- Falsos puntos de unión: de las 2.463 cajas de MolMole Patent300 cuya referencia no tiene punto de unión, 232 se leen con uno (frente a 215 del release anterior), lo que indica una tasa pequeña pero no nula de puntos de unión espurios.
- La mejora en IP5-Markush sin cabeza de confianza (602 frente a 590 de 878 páginas) está dentro del azar según el propio autor, por lo que no debe asumirse una mejora real en ese conjunto.
- La cabeza de confianza triplica el tiempo de lectura por página, lo que afecta al throughput en producción.
- La cabeza de confianza está vinculada por SHA-256 al checkpoint `structure-recognition.pth` y falla al cargar con cualquier otro fichero, lo que restringe su uso a ese checkpoint concreto.
- El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; su ámbito es exclusivamente el reconocimiento de estructuras químicas a partir de imágenes.
- El checkpoint incluye estado de optimizador, scheduler y gradient scaler del último segmento; el contador de pasos cuenta solo el último segmento y el learning rate almacenado es cero, por lo que reanudar el entrenamiento requiere reiniciar el schedule (la inferencia no usa estos campos).
- La detección de páginas, el ensamblaje Markush, la extracción de secuencias y el enlazado de medidas no los hace el modelo, sino la aplicación BioChemInsight.
- Licencia Apache 2.0: permite uso comercial con atribución; el autor incluye un fichero NOTICE con la atribución correspondiente y el copyright de 2026 de dahuilangda para el afinamiento y el release.
- No se han publicado datos sobre sesgos, idiomas soportados ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dahuilangda/BioChemInsight-MolNexTR
- Aplicación BioChemInsight: https://www.biocheminsight.top/
- Repositorio BioChemInsight en GitHub: https://github.com/dahuilangda/BioChemInsight
- Instrucciones de despliegue: https://github.com/dahuilangda/BioChemInsight/blob/main/docs/model-deployment.md
- MolNexTR (upstream) en GitHub: https://github.com/CYF2000127/MolNexTR
- Pesos de MolNexTR (upstream): https://huggingface.co/datasets/CYF200127/MolNexTR
