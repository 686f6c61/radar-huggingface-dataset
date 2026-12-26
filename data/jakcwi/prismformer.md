# JakCwi/prismformer

## Resumen

Prismformer es una arquitectura de modelos de secuencia propuesta por Jakub Ćwirlej, investigador independiente, en la que el estado de cada token no es un vector único sino un conjunto de 32 slots con dos "prismas" cada uno. Cada prisma combina tres brazos, definidos como direcciones en la 3-esfera unidad S³ con longitud, más un 4-vector libre denominado altura. La escritura de estado se realiza mediante rotaciones con el mapa de Cayley racional y la atención mantiene softmax pero sustituye las proyecciones densas de query, key, value y output por mapas estructurados por rol, reduciendo los pesos de proyección por capa de 786.432 a 127.488 (6,17× menos) a anchura 512.

El repositorio de Hugging Face contiene únicamente el artículo (33 páginas) y no publica pesos del modelo. El trabajo reporta varios modelos entrenados: Prism 500M (518,6M parámetros mixtos con 160,7M activos, 36 capas), Prism-PRO 60M para secuencias y estructuras de proteínas, un modelo de corpus formal de 71,4M y Prism-GEO 66M para trayectorias 3D. La relevancia actual reside en la propuesta arquitectónica: una alternativa a la atención densa estándar orientada a dominios científicos y geométricos con vocabularios pequeños, donde la tabla de rotaciones indexada por token resulta barata.

La licencia del material publicado es CC BY 4.0, pero al no existir pesos descargables no es posible evaluar el modelo en producción ni reproducir los resultados sin contactar con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con estado cuaterniónico (prismas en S³), atención softmax estructurada por rol y núcleo feed-forward SwiGLU denso o MoE |
| Parametros totales | 518,6M (Prism 500M); 160,7M activos por token; 36 capas. Otras variantes: 60,5M (Prism-PRO), 71,4M (corpus formal), 66M (Prism-GEO) |
| Parametros activos | 160,7M en Prism 500M (arquitectura MoE) |
| Longitud de contexto | No disponible de forma general; el modelo de corpus formal usa ventana de 8.192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en` en la model card); capacidades multilingües no documentadas |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos, solo el artículo) |

## Arquitectura y entrenamiento

El estado de cada token se representa como 32 slots, cada uno con dos prismas. Un prisma es un triángulo de tres brazos; cada brazo es una dirección en la 3-esfera unidad S³ con una longitud, más una altura como 4-vector libre. Los bloques escriben estado rotando las direcciones de los brazos mediante el mapa de Cayley racional, fijan las longitudes con una regla en forma cerrada y suman a las alturas; el ángulo de rotación permanece finito para cualquier salida del bloque. Los lectores dividen los brazos de un token por su longitud cuadrática media, eliminando la normalización aprendida sobre el stream. La atención conserva softmax pero sustituye las matrices densas Q, K, V y O por mapas que actúan rol a rol, y una tabla de rotaciones indexada por token en la entrada se contabiliza en el presupuesto de parámetros. El núcleo feed-forward es SwiGLU, denso o MoE, con cabeza de salida densa. El optimizador angular empleado tiene un paso que alcanza 3·10⁻² rad en todos los modelos, de 60M a 0,5B.

Los datos de entrenamiento reportados en el artículo son: Prism 500M con 47,2B tokens de lenguaje y código (ejecución en curso sobre un objetivo de 250B); Prism-PRO 60M con 32,5B tokens de secuencia y estructura de proteínas (modelo forward, con un segundo modelo que lee en dirección C→N); el modelo de corpus formal con 1,15B tokens de Python, matemáticas, rompecabezas de rejilla y CAD; y Prism-GEO 66M detenido tras aproximadamente un tercio de época en trayectorias 3D. No se documenta uso de RLHF ni DPO.

## Capacidades

- Modelado de lenguaje y generación de código en el modelo Prism 500M.
- Predicción de efectos de variantes en proteínas (variant-effect prediction) en Prism-PRO.
- Modelado de secuencias y estructuras proteicas en ambas direcciones (forward y C→N).
- Razonamiento sobre corpus formales: Python, matemáticas, rompecabezas de rejilla y CAD.
- Pronóstico cero-shot de trayectorias 3D.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: inglés declarado; no hay evidencia de otros idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Predicción de efectos de variantes en proteínas: Prism-PRO con 60,5M parámetros alcanza una correlación de Spearman de 0,432 en ProteinGym completo en modo cero-shot, lo que lo hace útil para priorizar variantes en cribados de laboratorio donde el coste experimental es alto.
- Modelado de estructura proteica bidireccional: la existencia de un segundo modelo que lee C→N permite combinar señales de ambas direcciones del polipéptido para tareas de anotación de residuos.
- Generación de código en dominios científicos: el modelo de corpus formal (71,4M, ventana de 8.192) está entrenado específicamente en Python, matemáticas y CAD, lo que encaja en pipelines de asistencia a cálculo simbólico o generación de piezas CAD.
- Evaluación de arquitecturas en investigación: la reducción de 6,17× en pesos de proyección por capa a anchura 512 convierte al diseño en un punto de partida para experimentos comparativos sobre atención eficiente.
- Pronóstico de tráficos y trayectorias: Prism-GEO 66M obtiene errores de desplazamiento de 1,057/2,064 km (promedio/final) frente a 1,299/2,826 km de un filtro IMM-UKF, útil en modelos de predicción de intención de vuelo.
- Razonamiento geométrico: el estado cuaterniónico en S³ está pensado para dominios con estructura geométrica, como simulación y robótica, donde las representaciones vectoriales convencionales no capturan rotaciones de forma natural.
- Experimento de bajo coste para desarrolladores: el modelo de 66M parámetros y menor cabe en GPUs de consumo si se publicasen los pesos, aunque actualmente no están disponibles.

## Benchmarks y rendimiento

| Metrica | Resultado | Modelo / condicion |
|---|---|---|
| Pérdida en dominio retenido (lenguaje y código) | 2,25 nats tras 47,2B tokens | Prism 500M, ejecución en curso |
| Pérdida frente a gemelo Transformer | 0,056 nats por debajo a 5,2B tokens; 0,040 nats a 10,5B | Prism 500M, un solo seed, 20 dominios retenidos |
| ProteinGym (sustituciones), Spearman | 0,432 cero-shot | Prism-PRO 60,5M |
| ProteinGym con perfil de homólogo y prior de k-meros | 0,460 | Prism-PRO 60,5M |
| ProteinGym, diferencia frente a Transformer 76M | +0,049 al mismo número de pasos | Prism-PRO 60,5M frente a Transformer 76M con AdamW |
| Precisión de trayectorias (TartanAviation, aeropuerto retenido) | 1,057 km media / 2,064 km final (mejor de 6) | Prism-GEO 66M frente a 1,299 / 2,826 km de IMM-UKF |
| Throughput entrenamiento | 7 % más rápido a 0,92B en RTX PRO 6000; 7,6 % más lento a 0,5B en V100S | Comparado con el gemelo Transformer |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; en el patrón habitual de un modelo de 518,6M parámetros en BF16 serían del orden de 1 a 2 GB, pero al ser MoE y carecer de pesos publicados no puede confirmarse.
- GPU de entrenamiento reportadas: RTX PRO 6000 (0,92B) y V100S (0,5B).
- GPU de consumo: el artículo no confirma compatibilidad, aunque el tamaño de 60M a 500M parámetros sugiere que modelos de esta escala son viables en GPU consumer si existieran pesos.
- Opciones de despliegue: no disponible; no hay pesos, cuantizaciones ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se reportan las cifras relativas de entrenamiento descritas arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prismformer 500M | 518,6M (160,7M activos) | No disponible | Pérdida 2,25 nats; ProteinGym de Prism-PRO 0,432 | CC BY 4.0 | Solo artículo; sin pesos |
| SaProt 650M | 650M | No disponible | Referencia superada por Prism-PRO 60,5M en ProteinGym | No disponible en el material | Modelo publicado previamente |
| TranceptEVE L | No disponible en el material | No disponible | Referencia superada por Prism-PRO 60,5M en ProteinGym | No disponible en el material | Modelo publicado previamente |
| VortexBall (predecesor del autor) | No disponible | No disponible | Diseño 0-GEMM, cerrado | No disponible | Repositorio cerrado |

No se dispone de comparativas con Transformers estándar de tamaño equivalente más allá del gemelo entrenado por el propio autor.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio solo contiene el artículo; no es posible descargar, evaluar ni desplegar el modelo.
- Un solo par de modelos (500M) está emparejado en datos, optimizador y esquema, con un único seed, paso constante y sin decaimiento final.
- No hay ablaciones de componentes que separen el estado, los acoplamientos, las proyecciones por rol y la tabla de rotación.
- Todos los modelos usan 32 slots y anchura de lector 512; el tamaño crece únicamente por profundidad y expertos.
- Prism 500M ha visto 47B de 250B tokens previstos, por lo que sus cifras son una instantánea de una ejecución en curso.
- Los pesos de perfil y k-meros en ProteinGym se fijaron sobre un subconjunto del benchmark, y la mejor configuración es la mejor de seis.
- El modelo no es matrix-free: persisten productos densos en el núcleo, el kernel de atención y la cabeza.
- Riesgo de alucinación y sesgos: no documentados en el material disponible.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; sin embargo, al no haber pesos no se aplica a ningún artefacto desplegable.
- La arquitectura está orientada a vocabularios pequeños de dominios científicos y geométricos; su rendimiento en dominios con vocabulario amplio no está documentado más allá de Prism 500M en lenguaje y código.

## Enlaces

- Hugging Face: https://huggingface.co/JakCwi/prismformer
- Paper (PDF en el repositorio): Prismformer_Quaternion-State_Sequence_Models_with_Lightweight_Role-Structured_Attention.pdf
- Sitio del proyecto: https://prismformer.com
- DOI: https://doi.org/10.5281/zenodo.25569225
- Repositorio predecesor (VortexBall): https://huggingface.co/JakCwi/vortexball
