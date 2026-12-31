# dahuilangda/BioChemInsight-MolNexTR

## Resumen

BioChemInsight-MolNexTR es un modelo de reconocimiento óptico de estructuras químicas (OCSR) desarrollado por el autor de Hugging Face `dahuilangda` y puesto en producción por la plataforma BioChemInsight desde el 28 de diciembre de 2026. Su tarea es convertir recortes de imágenes de dibujos químicos en representaciones gráficas de moléculas (átomos con identidad y coordenadas, y enlaces), cubriendo moléculas pequeñas, estructuras Markush, péptidos y péptidos cíclicos, incluidas moléculas de más de cien átomos.

El modelo se distribuye como un checkpoint PyTorch de 0,38 GiB (`structure-recognition.pth`) que contiene los argumentos del modelo y los pesos del codificador y del decodificador compartido, sin estado del optimizador. La detección de páginas del documento, el ensamblaje de Markush, la extracción de secuencias y el enlazado de medidas se delegan en la aplicación BioChemInsight, por lo que el modelo cubre exclusivamente el recorte y la decodificación del grafo molecular.

La relevancia de esta versión (actualizada el 29 de diciembre de 2026) radica en la incorporación de cinco cabezas de grafo largo y una puerta de densidad para estructuras de 56 átomos o más, más un refinador de posición de átomo subcelda, lo que mejora la lectura de péptidos y macrociclos de 35 a 170 átomos sin alterar la decodificación de moléculas pequeñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador y decodificador transformer de secuencia a grafo; cinco cabezas de grafo largo (pointer, transition, neighborhood, history y long context) con puerta de densidad; refinador de átomo subcelda |
| Parametros totales | No disponible (checkpoint de 0,38 GiB, sin recuento de parametros publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 560 tokens de secuencia maxima en las cabezas de grafo largo; longitud de contexto del decodificador base no disponible |
| Tipos de cuantizacion | No disponible (solo pesos PyTorch en punto flotante) |
| Idiomas soportados | No disponible (modelo de vision para dibujos quimicos y etiquetas impresas; no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`structure-recognition.pth`, 0,38 GiB); archivo auxiliar `decode-confidence.json`; repositorio de 3,4 GB |

## Arquitectura y entrenamiento

MolNexTR es un modelo de reconocimiento óptico de estructuras químicas con arquitectura codificador-decodificador de tipo transformer: el codificador procesa la imagen del recorte químico y el decodificador compartido emite secuencias de tokens de átomo (elemento, coordenada x, coordenada y) y de enlace, que posteriormente se convierten en un grafo molecular y en SMILES o molfile. Sobre esa base, la versión del 17 de diciembre de 2026 añadió cinco cabezas de grafo largo y una puerta de densidad, entrenadas conjuntamente sobre características del codificador en caché con el codificador, el decodificador compartido y las capas de salida congelados.

El entrenamiento parte del checkpoint del 13 de diciembre de 2026, afinado durante dieciséis épocas adicionales en cuatro segmentos de cuatro, con tasa de aprendizaje de 2e-5 para el codificador y 4e-5 para el decodificador en cada segmento, schedule coseno, lotes de 8 imágenes con 4 pasos de acumulación y 5.400 actualizaciones por segmento. Los tres primeros segmentos usaron las 1.061.715 filas del manifiesto del 13 de diciembre en órdenes distintos; el último usó 1.205.820 filas, que incluyen 144.105 páginas sintéticas procedentes de 9.266 registros del corpus de patentes Markush (141.867 marcando un punto de unión anónimo y 56.045 con corchetes alrededor de una secuencia de átomos, con la molécula sin marcadores como objetivo). Ninguno de esos registros compartía esqueleto molecular con los benchmarks IP5-Markush, m2s, uspto-markush o MolMole Patent300 ni con los conjuntos de retención.

Las cabezas de grafo largo se entrenaron sobre péptidos sintéticos, dibujos reales de patente alineados con sus molfiles (peptoides y macrociclos de 35 a 170 átomos y moléculas de menos de 70 átomos) y variantes escaladas y densificadas; las secuencias de hasta 560 tokens y los conjuntos de moléculas pequeñas se mantuvieron fijados al decodificador inicial. La puerta de densidad se forzó abierta en los dibujos reales porque permanece cerrada en imágenes reales si no se ven en entrenamiento. El refinador de átomo, inicializado a cero, se entrenó 16 épocas sobre 15.000 imágenes de cinco dominios, muestreando características del codificador de stride 4 y 8 alrededor de la celda del token para devolver una posición subcelda con escala por coordenada.

## Capacidades

- Reconocimiento de estructuras químicas en imagen: predice identidades de átomo, coordenadas de imagen y enlaces a partir de recortes.
- Lectura de moléculas pequeñas, estructuras Markush, péptidos y péptidos cíclicos con un único modelo, incluidas moléculas de más de cien átomos.
- Tratamiento de etiquetas impresas tal como están dibujadas: una variable Markush o grupo R permanece como punto de unión etiquetado con su posición y su texto; las abreviaturas fijas como OMe o CF3 se expanden en el código de inferencia; una marca de unión sin texto se convierte en punto de unión anónimo.
- Desambiguación de letras que también son símbolos de elemento (W, V): se interpretan como variable dentro de un marco orgánico y como elemento cuando llevan carga, halógeno, doble enlace a oxígeno o azufre, o más de tres enlaces.
- Conversión de estructuras Markush a dummies numerados (`[1*]`, `[2*]`, etc.), conservando los dígitos impresos.
- Decodificación adaptativa por puerta de densidad: por debajo de 56 átomos predichos no se ejecutan las cabezas de grafo largo y la decodificación es idéntica a la del lanzamiento anterior; desde 56 átomos las cabezas participan.
- Mecanismo de recuperación: un grafo de hasta 128 átomos leído con las cabezas que no convierte se vuelve a decodificar sin ellas y se conserva si convierte (`decoder_fallback` `base`); un grafo de más de 128 átomos que no convierte devuelve `draft_molblock` para corrección manual.
- Estimación de confianza de la decodificación mediante la cabeza `decode-confidence.json`, con reglas de sustitución por lecturas de copias rotadas y un mapa logístico `long_graph` para grafos de más de 128 átomos.
- Refinado de posiciones de átomo subcelda, usado para la conversión a SMILES en grafos de 100 átomos o más.
- No incluye detección de páginas del documento, ensamblaje de Markush, extracción de secuencias ni enlazado de medidas: esas funciones las realiza la aplicación BioChemInsight.

## Casos de uso

- Digitalización de patentes químicas: conversión de miles de dibujos de patentes (incluidas estructuras Markush) a molfiles y SMILES para bases de datos de búsqueda estructural; el modelo maneja etiquetas Markush y variables R sin perder la posición ni el texto de la etiqueta.
- Extracción de péptidos y peptoides: lectura de cadenas peptídicas impresas y macrociclos de 35 a 170 átomos mediante las cabezas de grafo largo, con la puerta de densidad activándose automáticamente a partir de 56 átomos.
- Revisión de artículos científicos: procesamiento por lotes de recortes de figuras para reconstruir compuestos descritos en texto y validar contra el SMILES publicado, usando la confianza por página para priorizar la revisión manual.
- Corrección asistida de estructuras: explotación de `draft_molblock` en grafos de más de 128 átomos que no convierten, de modo que el químico recupera átomos y enlaces leídos y corrige manualmente en lugar de perder el resultado.
- Control de calidad en bases de datos químicas: uso del estimador de confianza y de la relectura de copias rotadas para detectar recortes de baja fiabilidad y reenviarlos a revisión humana.
- Automatización en la gestión de colecciones de compuestos: integración del modelo en un pipeline que, tras la detección de pagina y el ensamblaje Markush de la aplicación BioChemInsight, produce SMILES con coordenadas refinadas para grafos grandes y así alimenta sistemas de inventario o registro.
- Procesamiento de dibujos densificados o escalados: modelo entrenado también sobre variantes escaladas y densificadas de dibujos reales, adecuado para escaneos de baja resolución o figuras muy compactas.

## Benchmarks y rendimiento

| Conjunto | Resultado | Notas |
|---|---|---|
| Páginas de retención (1.722) | 1.316 leídas exactamente | 7 mejores y 7 peores frente al lanzamiento anterior; 260/337 páginas concretas, 207/309 Markush, 237/329 péptidos, 135/178 péptidos cíclicos, 477/569 etiquetas |
| Páginas de retención con menos de 56 átomos | 1.473 de 1.722 | Decodifican de forma idéntica al lanzamiento anterior |
| MolMole Patent300 (2.463 cajas sin punto de unión en la referencia) | 232 leídas con punto de unión | 215 en el lanzamiento del 13 de diciembre de 2026 |
| Sonda de páginas con enlace sin átomo (172) | 14 con estructura correcta | Marcador convencional de punto de unión frente a metilo en notación lineal |
| Cabeza de confianza para grafos largos (510 moléculas) | Pérdida logarítmica con validación cruzada de 5 pliegues: 1,60 | Frente a 0,22 de la cabeza base |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint ocupa 0,38 GiB en disco, pero no se publica el tamaño del codificador ni el consumo en memoria de inferencia.
- GPU recomendadas: no disponible; el entrenamiento usa lotes de 8 imágenes con acumulación de 4 pasos y 5.400 actualizaciones por segmento, lo que implica GPUs con memoria suficiente para inferencia de visión por lotes.
- Cabe en GPU de consumo: no disponible; no se detalla el modelo de GPU usado ni el consumo.
- Opciones de despliegue: inferencia en PyTorch con el código del repositorio; vLLM, llama.cpp, Ollama y TGI no aplican ni están documentados como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Contexto / grafo largo | Licencia | Disponibilidad |
|---|---|---|---|---|
| BioChemInsight-MolNexTR | OCSR (moléculas pequeñas, Markush, péptidos, macrociclos) | Cabezas de grafo largo hasta 560 tokens; más de 100 átomos | Apache 2.0 | Hugging Face (`dahuilangda/BioChemInsight-MolNexTR`), repo de 3,4 GB |
| IP5-Markush (conjunto de evaluación citado) | OCSR de estructuras Markush | No disponible | No disponible | No disponible |
| m2s | OCSR de moléculas | No disponible | No disponible | No disponible |
| uspto-markush | OCSR de estructuras Markush | No disponible | No disponible | No disponible |
| MolMole Patent300 | OCSR de dibujos de patentes | No disponible | No disponible | No disponible |

Los cuatro conjuntos citados se usan como referencias de evaluación y no como modelos comparables con especificaciones publicadas.

## Limitaciones y advertencias

- Convención ambigua de punto de unión: en 22.976 páginas un enlace que termina sin átomo es el punto de unión, mientras que en notación lineal el mismo dibujo representa un metilo; en 172 páginas de sonda el modelo acierta la estructura solo en 14 casos.
- Falso positivo de punto de unión: de 2.463 cajas de MolMole Patent300 cuya referencia no tiene punto de unión, 232 se leen con uno (215 en el lanzamiento anterior).
- Los grafos de más de 128 átomos que no convierten no se recuperan automáticamente: se devuelve `draft_molblock` para corrección manual.
- La conversión a SMILES de grafos de 100 átomos o más depende de las posiciones refinadas; grafos de menos átomos usan las coordenadas del token.
- El estimador de confianza para grafos largos tiene una pérdida logarítmica de 1,60 frente a 0,22 de la cabeza base, por lo que su fiabilidad es menor.
- La puerta de densidad solo se abre con seguridad en dibujos reales si estos aparecen en el entrenamiento; puede permanecer cerrada en dominios no vistos.
- No se documentan sesgos demográficos ni lingüísticos; el modelo no es un modelo de lenguaje y no se evalúa en tareas de texto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no hay cláusulas de uso restringido documentadas.
- Advertencia de contexto: la longitud de contexto de las cabezas de grafo largo está limitada a 560 tokens; estructuras muy grandes pueden excederla.

## Enlaces

- Hugging Face: https://huggingface.co/dahuilangda/BioChemInsight-MolNexTR
- Aplicación BioChemInsight: https://www.biocheminsight.top/
- Repositorio del autor: no disponible (no se cita en la información proporcionada)
- Artículo o paper: no disponible
- Demos: no disponible
