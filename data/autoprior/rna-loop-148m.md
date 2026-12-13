# Autoprior/rna-loop-148m

## Resumen

Autoprior/rna-loop-148m, también conocido como Loop-148M, es un transformer con bucle ("looped transformer") compacto desarrollado por Autoprior y especializado en la predicción de estructura secundaria de ARN bajo condiciones estrictas de cambio de familia (*out-of-distribution*, OOD). El modelo resuelve un problema concreto y bien documentado: los grandes modelos de lenguaje de ARN obtienen buenos resultados F1 en distribución memorizando motivos canónicos de las familias de entrenamiento, pero colapsan ante familias no vistas. Loop-148M desplaza capacidad de anchura bruta hacia refinamiento iterativo con pesos compartidos, lo que mejora la generalización OOD sin aumentar el número de parámetros.

El checkpoint publicado contiene 163.718.288 parámetros en formato safetensors (EMA de un modelo base de 147,6M más una cabeza 2D de contactos de 4,67M), con un tamaño de repositorio de 0,7 GB. La arquitectura combina un tronco 1D con pasadas iterativas de refinamiento (K evaluado en {1, 3, 5}) y una cabeza 2D ligera que predice mapas simétricos de contactos de pares de bases.

Su relevancia actual radica en que establece un nuevo punto de la frontera de Pareto en el benchmark CHANRG OOD (n=18.718) para modelos fundacionales de secuencia pura, superando a RiNALMo-651M en un 66-80% relativo con 4,0 veces menos parámetros, y acercándose a pipelines especializados de plegamiento como BPfold sin usar alineamiento múltiple de secuencias ni entradas termodinámicas. La licencia Apache-2.0 facilita su adopción en investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle 1D (tronco compartido de 147,6M) + cabeza 2D de contactos por pares (4,67M) |
| Parametros totales | 163.718.288 (EMA); tronco 1D de 147,6M + cabeza 2D de 4,67M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Predicción de estructura secundaria de ARN (mapas de contactos de pares de bases) |
| Benchmark principal | CHANRG OOD (n=18.718: GenA=12.497, GenC=4.424, GenF=1.797) |
| Umbral de contacto | th=0.22 (Loop-148M) |
| Pasadas iterativas | K ∈ {1, 3, 5}; checkpoint publicado con T=4 EMA |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer con bucle ("looped transformer") de dos componentes. Un tronco 1D compartido de 147,6M parámetros aplica pasadas iterativas de refinamiento con pesos compartidos; el checkpoint publicado corresponde a T=4 con media móvil exponencial (EMA). La salida del tronco alimenta una cabeza 2D ligera de 4,67M parámetros que predice mapas simétricos de contactos de pares de bases, con un umbral de 0,22 para Loop-148M. Esta separación traslada capacidad desde la anchura hacia el refinamiento iterativo, lo que según el autor explica la mejora de generalización OOD.

El entrenamiento incorpora regularización explícita para generalización OOD: límites de muestreo a nivel de familia (fam_cap=64) y sobreponderación de pares positivos (pos_weight=10.0), de modo que las geometrías raras de apareamiento no quedan ahogadas por familias de ARN sobrerrepresentadas. La evaluación separa estrictamente el test en distribución de CHANRG (n=13.696 evaluados sobre un split de 14.070) del conjunto OOD de familias no vistas (n=18.718). Las comparaciones primarias usan F1 exacto de pares de bases (mean_f1_exact); el F1 flex (±1 nt de deslizamiento) se reporta por separado. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Predicción de estructura secundaria de ARN a partir de secuencia pura, sin alineamiento múltiple de secuencias ni entradas termodinámicas.
- Generación de mapas simétricos de contactos de pares de bases mediante cabeza 2D dedicada.
- Generalización OOD ante familias de ARN no vistas, con retención del 56,3% de la precisión en distribución (frente al 23,5-28,2% de la familia RiNALMo).
- Escalado iterativo en tiempo de test: pasar de T=1 (0,3439) a T=4 (0,3551 exacto) añade +1,12 pp exactos y +1,41 pp flex sin parámetros adicionales.
- Transferencia zero-shot bpRNA -> CHANRG con 0,3854 exacto y 0,4556 flex.
- Evaluación con ensemble de test (ens3) y configuraciones K ∈ {1, 3, 5}.
- No dispone de capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso; es un modelo biológico especializado.

## Casos de uso

- Anotación de estructura secundaria de ARN en pipelines genómicos: el modelo predice mapas de contactos directamente desde la secuencia, lo que permite procesar transcritos sin depender de alineamientos múltiples ni de cálculos termodinámicos costosos.
- Análisis de familias de ARN poco representadas: gracias a su retención OOD del 56,3%, es adecuado para ARN de familias raras o recién descubiertas donde los modelos grandes entrenados en distribución fallan.
- Filtrado previo a plegamiento especializado: al situarse a 0,57 pp de BPfold (0,3608) sin MSA ni entradas termodinámicas, puede usarse como primera etapa rápida antes de pipelines más caros.
- Transferencia a nuevos conjuntos de datos: su rendimiento zero-shot bpRNA -> CHANRG (0,3854 exacto) permite desplegarlo sobre distribuciones distintas a las de entrenamiento sin reentrenamiento.
- Búsqueda de diseño de ARN: los mapas de contactos predichos sirven como señal para evaluar candidatos de diseño de estructuras de ARN en herramientas de diseño computacional.
- Investigación en generalización OOD: el modelo y su protocolo de evaluación (separación ID/OOD, fam_cap, pos_weight) constituyen una referencia reproducible para estudiar retención de precisión en modelos biológicos.
- Despliegue en entornos con recursos limitados: con 163,7M parámetros y 0,7 GB de pesos, cabe en una GPU de consumo para inferencia por lotes de secuencias.

## Benchmarks y rendimiento

Resultados del benchmark CHANRG (F1 exacto de pares de bases; ID test n=13.696, OOD n=18.718):

| Modelo | Parámetros | ID test (exacto) | OOD medio (exacto) | GenA | GenC | GenF | Retención OOD/ID |
|---|---|---|---|---|---|---|---|
| Loop-148M (T=4 EMA) | 163,7M | 0,6312 | 0,3551 | 0,3669 | 0,3680 | 0,2412 | 56,3% |
| Loop-148M (T=1 EMA) | 163,7M | 0,6294 | 0,3439 | no disponible | no disponible | no disponible | no disponible |
| Loop-33M | 37,8M | no disponible | 0,3175 | no disponible | no disponible | no disponible | 53,5% |
| RiNALMo-651M | 651M | 0,7579 | 0,2140 | no disponible | no disponible | no disponible | 28,2% |
| RiNALMo-mega-148M | 148M | no disponible | 0,1697 | no disponible | no disponible | no disponible | no disponible |
| ERNIE-RNA | no disponible | no disponible | 0,2807 | no disponible | no disponible | no disponible | no disponible |
| EternaFold | no disponible | no disponible | 0,3064 | no disponible | no disponible | no disponible | no disponible |
| structRFM | no disponible | no disponible | 0,3124 | no disponible | no disponible | no disponible | no disponible |
| BPfold (pipeline especializado) | no disponible | no disponible | 0,3608 | no disponible | no disponible | no disponible | no disponible |
| OFoldNA-SS (techo especializado) | no disponible | no disponible | 0,3898 | no disponible | no disponible | no disponible | no disponible |

Transferencia zero-shot bpRNA -> CHANRG (153,5M, ens3): 0,3854 exacto y 0,4556 flex OOD F1, frente a 0,3733 del modelo base emparejado de 147,9M. El escalado iterativo en test aporta +1,12 pp exactos y +1,41 pp flex de T=1 a T=4.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 0,7 GB en safetensors (fp32/fp16 según el checkpoint); con activaciones y lotes pequeños, cabe holgadamente en 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 8 GB; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para lotes grandes de secuencias, una A100 o H100 reduce el tiempo total.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 en adelante, dado el reducido tamaño del modelo.
- Opciones de despliegue: al ser safetensors con arquitectura personalizada (autoprior_rna_loop), requiere el código del autor; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | OOD CHANRG (exacto) | Retención OOD/ID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-148M (T=4 EMA) | 163,7M | 0,3551 | 56,3% | Apache-2.0 | Hugging Face |
| Loop-33M | 37,8M | 0,3175 | 53,5% | Apache-2.0 (según autor) | Hugging Face |
| RiNALMo-651M | 651M | 0,2140 | 28,2% | no disponible | no disponible |
| RiNALMo-mega-148M | 148M | 0,1697 | no disponible | no disponible | no disponible |
| ERNIE-RNA | no disponible | 0,2807 | no disponible | no disponible | no disponible |
| EternaFold | no disponible | 0,3064 | no disponible | no disponible | no disponible |

Loop-148M supera a RiNALMo-651M en un 66-80% relativo con 4,0 veces menos parámetros, y más que duplica a RiNALMo-mega-148M con parámetros comparables. Su hermano Loop-33M, con 37,8M parámetros, supera a RiNALMo-651M en +10,4 pp con 17 veces menos parámetros.

## Limitaciones y advertencias

- Modelo especializado en ARN: no es un modelo de lenguaje general; no genera texto, código ni responde a instrucciones.
- El rendimiento OOD, aunque líder en su categoría, sigue por debajo del techo especializado OFoldNA-SS (0,3898) y ligeramente por debajo de BPfold (0,3608).
- La retención OOD/ID del 56,3% implica que pierde cerca de la mitad de su precisión en distribución ante familias no vistas; la brecha GenF (0,2412) es notablemente inferior a GenA y GenC.
- Riesgo de error en regiones de apareamiento poco representadas: el entrenamiento con pos_weight=10.0 y fam_cap=64 mitiga pero no elimina el sesgo hacia familias sobrerrepresentadas.
- No se documentan sesgos de otro tipo, limitaciones de contexto ni idiomas; el modelo opera sobre secuencias de ARN.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las condiciones de los datos de entrenamiento (CHANRG, bpRNA) para producción.
- Requiere el código de la arquitectura autoprior_rna_loop; no hay soporte documentado en frameworks de inferencia estándar.
- No se han publicado datos de latencia ni throughput, lo que dificulta planificar despliegues de alto volumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Autoprior/rna-loop-148m
- Organización Autoprior: https://huggingface.co/Autoprior
- Paper de referencia: arXiv:2603.22330 (citado en la model card; no se dispone de URL verificada)
