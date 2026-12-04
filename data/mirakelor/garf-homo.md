# Mirakelor/GARF-Homo

## Resumen

GARF-Homo es un modelo de reconstrucción 3D de fragmentos de cráneos humanos desarrollado por Mirakelor mediante adaptación de dominio del framework GARF (Generalizable 3D Reassembly Framework). El modelo estima la pose SE(3) de fragmentos óseos para reensamblarlos digitalmente, empleando flow matching sobre nubes de puntos. Se trata de un fine-tuning LoRA del GARF preentrenado, orientado específicamente a especímenes arqueológicos humanos.

El modelo se enmarca en una investigación metodológica sobre reconstrucción digital de esqueletos en arqueología computacional y antropología biológica. Su relevancia radica en explorar si frameworks de reensamblado 3D de propósito general pueden adaptarse con muestras muy pequeñas (tres cráneos arqueológicos, 155 fragmentos en total) a dominios especializados donde los datos escasean.

GARF-Homo debe considerarse una prueba de concepto, no un modelo validado para producción. El repositorio ocupa 0,1 GB y el modelo se distribuye bajo licencia MIT. No se especifican arquitectura base detallada, tamaño total de parámetros ni longitud de contexto, ya que se trata de un modelo de visión 3D y no de un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GARF (flow matching SE(3) sobre nubes de puntos) con adaptación LoRA |
| Parámetros totales | no disponible (7,58M parámetros entrenables en LoRA) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible |
| Rango LoRA | 128 |
| Alpha LoRA | 256 |
| Dropout LoRA | 0,1 |
| Optimizador | AdamW |
| Learning rate inicial | 2e-4 |
| Batch efectivo | 64 |
| Épocas de entrenamiento | 100 |

## Arquitectura y entrenamiento

GARF-Homo parte del framework GARF, que emplea flow matching en el grupo SE(3) para estimar la pose de fragmentos 3D y reensamblarlos. Sobre este modelo preentrenado se aplica una adaptación de bajo rango (LoRA) con rango 128, alpha 256 y dropout 0,1, entrenando 7,58 millones de parámetros con AdamW, learning rate inicial de 2e-4, batch efectivo de 64 y 100 épocas. La configuración LoRA es idéntica a la empleada en GARF-Hylo.

El conjunto de entrenamiento se construyó a partir de tres cráneos humanos arqueológicos de distintos periodos históricos: un cráneo de la era vikinga de Gotland (3 escenas de fractura, 53 fragmentos, split de entrenamiento), un cráneo de Skriðuklaustur (3 escenas, 54 fragmentos, validación) y el Hombre de Gristhorpe (3 escenas, 48 fragmentos, test). En total, 9 escenas de fractura y 155 fragmentos. Las escenas de fractura se generaron usando los modos de fractura precalculados del dataset Breaking Bad. No se documenta el número de tokens ni la composición completa del dataset original de GARF.

## Capacidades

- Estimación de pose SE(3) de fragmentos 3D para reensamblado.
- Reconstrucción digital de cráneos humanos fragmentados.
- Procesamiento de nubes de puntos de fragmentos óseos.
- Adaptación de dominio mediante LoRA sobre un modelo preentrenado de reensamblado 3D.
- Aplicación en entornos de muestra pequeña (small-sample settings).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión 2D, audio ni generación de texto.

## Casos de uso

- Reconstrucción digital de cráneos arqueológicos fragmentados: el modelo estima la pose de cada fragmento para reensamblar el espécimen, útil en estudios de antropología biológica donde el ensamblaje manual es inviable o destructivo.
- Investigación metodológica en arqueología computacional: permite evaluar si frameworks de reensamblado 3D de propósito general se adaptan a dominios especializados con pocos datos, sirviendo de base para experimentos comparativos.
- Análisis morfométrico de restos óseos: tras el reensamblado, los cráneos reconstruidos pueden alimentar pipelines de medición y comparación morfológica entre especímenes de distintos periodos.
- Docencia y divulgación en arqueología: la reconstrucción digital permite visualizar y explorar restos fragmentados sin manipular los originales.
- Desarrollo de métodos de simulación de fracturas: el modelo se apoya en modos de fractura del dataset Breaking Bad, y su adaptación sirve para probar métodos alternativos de simulación en muestras pequeñas.
- Prueba de concepto para pipelines de reconstrucción de esqueletos completos: GARF-Homo puede integrarse como módulo de reensamblado en un framework mayor de reconstrucción esquelética digital, según el artículo asociado.

## Benchmarks y rendimiento

La model card indica que GARF-Homo supera al GARF preentrenado en Part Accuracy (PA@0.01) tanto en validación como en test bajo inicialización estándar. Sin embargo, no se proporcionan valores numéricos de PA@0.01 ni de otras métricas, ni tablas comparativas con modelos similares.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB y el adaptador LoRA entrena 7,58M parámetros, por lo que el modelo base GARF más el adaptador debería ser ligero, pero no se especifican requisitos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente sí dado el tamaño reducido del adaptador y del repositorio, pero no confirmado en la información disponible.
- Opciones de despliegue: no disponible. Al ser un modelo de visión 3D con flow matching, no aplican vLLM, llama.cpp, Ollama ni TGI; requeriría el código del framework GARF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros entrenables | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GARF-Homo | LoRA sobre GARF | 7,58M (LoRA) | Cráneos humanos arqueológicos | MIT | Hugging Face |
| GARF (preentrenado) | Flow matching SE(3) | no disponible | Reensamblado 3D general | no disponible | Referenciado en la model card |
| GARF-Hylo | LoRA sobre GARF | misma configuración LoRA | no disponible | no disponible | Referenciado en la model card |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa entre estos modelos. GARF-Hylo se menciona únicamente como referencia de la configuración LoRA empleada.

## Limitaciones y advertencias

- Prueba de concepto: el propio autor indica que no debe considerarse un modelo de reconstrucción validado de forma exhaustiva.
- Dataset mínimo: el entrenamiento se basa en un solo cráneo humano con tres escenas de fractura simuladas; la validación y el test usan un cráneo cada uno.
- Las mejoras no se observan en todas las métricas de evaluación.
- Los resultados pueden variar según los hiperparámetros de entrenamiento y la asignación de especímenes a los splits de entrenamiento, validación y test.
- Requiere validación con datasets mayores y más diversos, incluyendo especímenes arqueológicos fracturados reales (el entrenamiento usa fracturas simuladas).
- Riesgo de sobreajuste a los tres especímenes concretos empleados.
- No es un modelo de lenguaje: no aplican sesgos lingüísticos, alucinación textual ni limitaciones de contexto idiomático.
- Licencia MIT: permite uso comercial y modificación, pero el autor restringe el uso previsto a investigación exploratoria; conviene verificar la licencia del modelo base GARF antes de uso en producción.
- No se documentan sesgos demográficos, pero la muestra de tres cráneos de contextos europeos del norte limita la generalización a otras poblaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Mirakelor/GARF-Homo
- Artículo asociado: "Generalizable flow-matching-based 3D reassembly of fragmented gibbon crania and mandibles: a computational framework for digital skeleton reconstruction", Zetao Rong, Xinling Shi, Junlan You, Kailin Mo, Ziyi Wang, Pianpian Wei.
- Contacto del autor correspondiente: Pianpian Wei — weipianpian@fudan.edu.cn
- Dataset de fracturas de referencia: Breaking Bad dataset (mencionado en la model card, sin enlace directo).
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
