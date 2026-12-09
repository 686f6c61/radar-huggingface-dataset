# biohub/ESMFold2.1-Fast-Cutoff2025

## Resumen

ESMFold2.1-Fast-Cutoff2025 es un modelo de prediccion de estructura de proteinas desarrollado por Biohub (Chan Zuckerberg Initiative). Predice estructuras tridimensionales de proteinas directamente a partir de su secuencia de aminoacidos, generando coordenadas atomicas de alta resolucion (esqueleto y cadenas laterales) junto con metricas de confianza como pLDDT, pAE, pTM e iPTM. A diferencia del ESMFold original, es capaz de predecir estructuras de biomoleculas completas: proteinas, DNA, RNA, aminoacidos modificados y ligandos de molecula pequena.

Esta variante concreta ("Fast") esta optimizada para inferencia y trabaja unicamente en modo de secuencia unica, sin condicionamiento por MSA (multiple sequence alignment). La variante "Cutoff2025" emplea un corte de datos del 30 de junio de 2025 para las estructuras del Protein Data Bank usadas en entrenamiento, lo que reduce la fuga de informacion y mejora la evaluacion en dianas recientes. Los cabezales de confianza de la version 2.1 se reentrenaron para corregir los valores excesivamente altos de pLDDT en regiones desordenadas.

El modelo tiene 6.533.751.875 parametros (~6,5 mil millones) y se distribuye en formato safetensors bajo licencia MIT, integrado en la libreria transformers con codigo personalizado. Su relevancia actual radica en que combina velocidad de inferencia con prediccion todo-atomo de complejos multimoleculares, un caso de uso central en diseno de farmacos y biologia estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (transformer de proteinas con modulo de difusion estructural; codigo personalizado en transformers) |
| Parametros totales | 6.533.751.875 (~6,5 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la entrada es secuencia biologica, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Condicionamiento MSA | No (variante Fast) |
| Corte de datos de entrenamiento | 30 de junio de 2025 |
| Modalidades de entrada | Proteinas, DNA, RNA, aminoacidos modificados, ligandos de molecula pequena |
| Salidas | Coordenadas todo-atomo, pLDDT, pAE, pTM, iPTM, distogramas opcionales |
| Tamano del repositorio | 26,1 GB |

## Arquitectura y entrenamiento

ESMFold2 es un modelo de prediccion de estructura que combina un codificador de lenguaje de proteinas de tipo ESM con un modulo generativo de estructura tridimensional. El proceso de inferencia utiliza muestreo iterativo controlado por los parametros `num_loops` y `num_sampling_steps` (en el ejemplo de la model card, 3 y 50 respectivamente), y admite multiples muestras de difusion mediante `num_diffusion_samples`. La variante Fast esta optimizada para inferencia y no esta condicionada por MSA, lo que la hace adecuada para escenarios donde no se dispone de alineamientos multiples o donde prima la latencia.

El entrenamiento emplea estructuras del Protein Data Bank con un corte temporal del 30 de junio de 2025, lo que permite evaluar el modelo sobre dianas posteriores a esa fecha sin contaminacion por datos de entrenamiento. Los cabezales de confianza de la version 2.1 se reentrenaron especificamente para corregir los pLDDT excesivamente altos reportados en regiones de proteinas desordenadas (issue #434 del repositorio de Biohub). El modelo es capaz de predecir complejos que incluyen proteinas, acidos nucleicos con residuos modificados y ligandos, integrando todas las cadenas en una unica prediccion estructural. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla del corte temporal.

## Capacidades

- Prediccion de estructura 3D todo-atomo de proteinas a partir de secuencia de aminoacidos, incluyendo esqueleto y cadenas laterales.
- Prediccion de complejos multimoleculares: proteinas, DNA, RNA, aminoacidos modificados y ligandos de molecula pequena en una sola pasada.
- Estimacion de confianza estructural mediante pLDDT, pAE, pTM e iPTM.
- Generacion opcional de distogramas para analisis detallado de las estructuras predichas.
- Soporte de residuos modificados mediante codigos CCD (Chemical Component Dictionary).
- Modo de secuencia unica (sin MSA) en esta variante Fast, optimizado para velocidad.
- Exportacion de resultados a formato mmCIF.
- Capacidad de mejorar la precision aumentando el computo en inferencia (mas bucles y pasos de muestreo), especialmente en complejos antigeno-anticuerpo.
- Integracion con la libreria `esm` (PyPI) y con `transformers` mediante `EsmFold2Model`.
- Acceso via API de la plataforma Biohub.

## Casos de uso

- Descubrimiento de farmacos y diseno de ligandos: el modelo puede predecir la estructura de un complejo proteina-ligando en una sola pasada, permitiendo evaluar rapidamente el ajuste de candidatos antes de simulaciones de dinamica molecular mas costosas.
- Prediccion de complejos antigeno-anticuerpo: segun la model card, ESMFold2 iguala o supera a AlphaFold3 en benchmarks de prediccion de complejos antigeno-anticuerpo, lo que lo hace util en ingenieria de anticuerpos y diseno de vacunas.
- Biologia estructural de acidos nucleicos: permite modelar complejos proteina-DNA y proteina-RNA, incluyendo residuos modificados, util en estudios de mecanismos epigeneticos y de reconocimiento molecular.
- Analisis de regiones desordenadas: gracias al reentrenamiento de los cabezales de confianza, los valores de pLDDT son mas fiables en regiones intrinsecamente desordenadas, lo que ayuda a distinguir desorden real de errores de prediccion.
- Cribado estructural a gran escala: al no requerir MSA y estar optimizado para inferencia, permite procesar grandes lotes de secuencias en pipelines automatizados de anotacion estructural.
- Validacion de disenos de proteinas: en flujos de protein design, el modelo puede predecir la estructura del diseno y usar pTM/iPTM como filtro de calidad antes de sintesis experimental.
- Docencia y prototipado: la integracion con `esm` y `transformers` permite generar una primera estructura con pocas lineas de codigo, adecuado para exploracion rapida en entornos de investigacion.
- Analisis de dinamica conformacional: la posibilidad de generar multiples muestras de difusion (`num_diffusion_samples`) permite explorar variantes estructurales plausibles de una misma secuencia.

## Benchmarks y rendimiento

La model card indica que ESMFold2 fue evaluado frente a modelos de prediccion de estructura de secuencia unica y basados en MSA en el benchmark FoldBench, y que iguala o supera el rendimiento de AlphaFold3 en prediccion de complejos antigeno-anticuerpo, complejos proteina-proteina y en el benchmark Runs N' Poses. Sin embargo, no se proporcionan cifras numericas concretas en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con ~6,5 mil millones de parametros en precision completa (fp32) el modelo ronda los 26 GB de pesos, coherente con el tamano del repositorio; en bf16/fp16 se reduce aproximadamente a la mitad (~13 GB), y una cuantizacion a 8 bits lo situaria en torno a 7 GB.
- GPU recomendadas: para inferencia en precision completa se recomienda A100 (40/80 GB) o H100; en bf16 una RTX 4090 (24 GB) o A6000 (48 GB) deberian ser suficientes para secuencias de tamano moderado.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 con bf16 para proteinas individuales; los complejos grandes con muchas cadenas y multiples muestras de difusion pueden exceder la VRAM disponible.
- Opciones de despliegue: libreria `esm` (PyPI), `transformers` con `EsmFold2Model` y `device_map="auto"`, y API alojada de Biohub. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM y no se mencionan en la model card).
- Latencia y throughput: no disponibles. La variante Fast esta optimizada para inferencia, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | MSA | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2.1-Fast-Cutoff2025 | ~6,5 mil M | No | Proteinas, DNA, RNA, ligandos, modificaciones | MIT | Hugging Face, API Biohub |
| ESMFold2.1-Cutoff2025 | no disponible | Si | Proteinas, DNA, RNA, ligandos, modificaciones | MIT | Hugging Face, API Biohub |
| ESMFold2.1-Fast | no disponible | No | Proteinas, DNA, RNA, ligandos, modificaciones | MIT | Hugging Face |
| AlphaFold3 | no disponible | Si | Proteinas, acidos nucleicos, ligandos | no disponible | no disponible |

La model card situa a ESMFold2 al nivel o por encima de AlphaFold3 en varios benchmarks (complejos antigeno-anticuerpo, complejos proteina-proteina y Runs N' Poses), aunque no se aportan cifras. Los datos de parametros y licencia de AlphaFold3 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Esta variante Fast no esta condicionada por MSA, lo que puede reducir la precision en dianas dificiles frente a la variante ESMFold2.1-Cutoff2025 (con MSA).
- Los valores de pLDDT en regiones desordenadas fueron corregidos en la version 2.1; aun asi, la confianza estimada debe interpretarse con cautela y validarse experimentalmente.
- Riesgo de alucinacion estructural: el modelo puede generar coordenadas plausibles pero incorrectas, especialmente en regiones sin homologia o en complejos poco representados en el PDB.
- El corte de datos de junio de 2025 implica que estructuras depositadas despues de esa fecha no estan representadas en el entrenamiento; util para evaluacion, pero puede afectar a dianas muy recientes.
- El campo `language: en` refleja que la model card esta en ingles; la entrada real es secuencia biologica, no texto en lenguaje natural.
- Licencia MIT: permite uso comercial, pero se debe consultar el aviso de terceros enlazado en la model card (`THIRD_PARTY_NOTICE.md`) por posibles dependencias con licencias adicionales.
- No se documentan sesgos especificos ni limitaciones de longitud de secuencia en la informacion disponible.
- El modelo requiere codigo personalizado (`custom_code`) y no es compatible con pipelines estandar de `transformers` sin la implementacion `EsmFold2Model`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biohub/ESMFold2.1-Fast-Cutoff2025
- Variante con MSA: https://huggingface.co/biohub/ESMFold2.1-Cutoff2025
- Variante Fast sin corte 2025: https://huggingface.co/biohub/ESMFold2.1-Fast
- Variante con MSA sin corte 2025: https://huggingface.co/biohub/ESMFold2.1
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Plataforma Biohub: https://biohub.ai/
- Consola de API keys: https://biohub.ai/developer-console/api-keys
- Repositorio ESM (GitHub): https://github.com/Biohub/esm
- Aviso de terceros (licencia): https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Issue sobre pLDDT en regiones desordenadas: https://github.com/Biohub/esm/issues/434
- Estructura PDB 1UBQ (ejemplo ubiquitina): https://www.rcsb.org/structure/1UBQ
- Estructura PDB 1MHT (ejemplo complejo): https://www.rcsb.org/structure/1MHT
