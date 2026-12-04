# biohub/ESMFold2.1-Fast

## Resumen

ESMFold2.1-Fast es un modelo de predicción de estructura de proteínas desarrollado por Biohub (Chan Zuckerberg Initiative), publicado bajo licencia MIT. Predice estructuras 3D de proteínas de alta resolución, con todos los átomos (esqueleto y cadenas laterales), directamente a partir de secuencias de aminoácidos, sin necesidad de alineamiento múltiple de secuencias (MSA). Es la variante optimizada para inferencia de la familia ESMFold2, y su cabeza de confianza fue reentrenada en la versión 2.1 para corregir puntuaciones pLDDT excesivamente altas en regiones desordenadas.

El modelo emplea una arquitectura de plegamiento basada en un codificador de lenguaje de proteínas combinado con un módulo de difusión estructural, con aproximadamente 6.530 millones de parámetros en formato safetensors. A diferencia de ESMFold original, ESMFold2 puede predecir estructuras de todo tipo de biomoléculas: proteínas, ADN, ARN, ligandos de molécula pequeña y aminoácidos modificados, lo que lo sitúa como una alternativa práctica a AlphaFold3 en tareas de complejos biomoleculares.

Su relevancia actual radica en que combina precisión cercana al estado del arte con una modalidad de secuencia única que elimina la dependencia de bases de datos MSA, reduciendo drásticamente el coste computacional y la latencia en pipelines de plegamiento a gran escala. La variante Fast está pensada para escenarios de alto rendimiento donde la velocidad prima sobre la precisión máxima que ofrece la variante condicionada por MSA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (codificador ESM + modulo de difusion estructural para plegamiento atomico) |
| Parametros totales | 6.533.751.875 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | en (etiqueta de idioma; el modelo opera sobre secuencias biologicas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2.1-Fast es un modelo de plegamiento de proteínas que combina un codificador de lenguaje de proteínas de la familia ESM con un módulo generativo de estructura tridimensional. El proceso de inferencia utiliza un esquema de difusión con parámetros explícitos de `num_loops` y `num_sampling_steps` (por ejemplo, 3 bucles y 50 pasos de muestreo en los ejemplos de la model card), y permite generar múltiples muestras de difusión (`num_diffusion_samples`). La variante Fast está optimizada para inferencia y no está condicionada por MSA, lo que la hace adecuada para plegamiento de secuencia única a gran escala.

La versión 2.1 no modifica la arquitectura respecto a ESMFold2-Fast: únicamente se reentrenaron las cabezas de confianza para corregir el sesgo de pLDDT elevado en regiones desordenadas (referenciado como issue #434 del repositorio de Biohub). El corte de datos de entrenamiento es septiembre de 2021. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, aunque el modelo está diseñado para predecir estructuras de proteínas, ADN, ARN, ligandos y residuos modificados. El modelo produce métricas de confianza (pLDDT, pAE, pTM, ipTM) y opcionalmente distribuciones de distancia (distogram).

## Capacidades

- Predicción de estructura 3D de proteínas a nivel atómico completo (esqueleto y cadenas laterales) a partir de secuencia de aminoácidos.
- Plegamiento de complejos biomoleculares: proteínas, ADN, ARN, ligandos de molécula pequeña y aminoácidos modificados (por ejemplo, residuos con CCD como C36).
- Estimación de confianza estructural mediante pLDDT, pAE, pTM e ipTM.
- Predicción opcional de distogramas para análisis detallado de la estructura.
- Plegamiento de secuencia única sin MSA (característica de la variante Fast); la variante completa admite condicionamiento por MSA para mayor precisión.
- Generación de múltiples muestras de difusión para exploración conformacional.
- Exportación de resultados a formatos PDB y mmCIF.
- Acceso mediante API alojada (Biohub Platform) además de inferencia local.
- No soporta tool calling ni razonamiento multi-step en el sentido de los LLM; es un modelo especializado en estructura biomolecular.

## Casos de uso

- Plegamiento masivo de proteomas: al no requerir MSA y estar optimizado para inferencia, permite procesar genomas completos o metagenomas en pipelines de alto rendimiento con menor coste que los métodos dependientes de MSA.
- Diseño de proteínas y anticuerpos: la predicción de complejos proteína-proteína y antígeno-anticuerpo permite evaluar candidatos de diseño antes de su síntesis experimental.
- Análisis de interacciones proteína-ADN/ARN: útil para estudiar factores de transcripción, ribonucleoproteínas y complejos nucleicos con modificaciones.
- Docking y estudio de unión de ligandos: el plegamiento conjunto de proteína y molécula pequeña (con cofactores como SAH) apoya el cribado virtual y la priorización de compuestos.
- Anotación funcional de proteínas desconocidas: la estructura predicha y las métricas de confianza ayudan a inferir función en proteínas sin homólogos caracterizados.
- Integración en pipelines de biología estructural: exportación a PDB/mmCIF facilita el análisis posterior con herramientas como PyMOL, ChimeraX o pipelines de dinámica molecular.
- Evaluación de regiones desordenadas: gracias al reentrenamiento de la cabeza de confianza en 2.1, las puntuaciones pLDDT son más fiables en regiones intrínsecamente desordenadas.

## Benchmarks y rendimiento

La model card indica que ESMFold2 fue evaluado frente a modelos de predicción de estructura de secuencia única y basados en MSA en el benchmark FoldBench, y que iguala o supera a AlphaFold3 en predicción de complejos antígeno-anticuerpo, complejos proteína-proteína y en el benchmark Runs N' Poses. El cómputo en tiempo de inferencia puede mejorar notablemente el rendimiento, especialmente en complejos antígeno-anticuerpo. Sin embargo, no se proporcionan cifras numéricas concretas de los benchmarks en la información disponible.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| FoldBench | iguala o supera a AlphaFold3 en varias categorias (sin cifras) | AlphaFold3 |
| Antigeno-anticuerpo | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |
| Protein-protein complex | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |
| Runs N' Poses | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |

No se han publicado resultados numéricos detallados de benchmarks en la información disponible.

## Requisitos de hardware

- El repo pesa 26,1 GB en safetensors, lo que implica que la inferencia en precisión completa (fp32/bf16) requiere del orden de 26 GB de VRAM o más, además de memoria para activaciones y muestreo de difusión.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia cómoda en precisión completa; GPU de 24 GB (RTX 4090, L40S) pueden requerir cuantización o descarga parcial a CPU.
- Cabe en GPU de consumo solo con cuantización o con `device_map` que reparta capas entre GPU y CPU; no se documentan cuantizaciones oficiales.
- Opciones de despliegue: librería `esm` (PyPI), `transformers` (con `trust_remote_code`/`custom_code`), `device_map="auto"` para reparto automático, y API alojada de Biohub Platform.
- Latencia y throughput: no disponibles; dependen de `num_loops`, `num_sampling_steps` y `num_diffusion_samples`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/MSA | Tipo de moleculas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2.1-Fast (este) | ~6,53 mil M | secuencia unica (sin MSA) | proteinas, ADN, ARN, ligandos, modificaciones | MIT | Hugging Face + API Biohub |
| ESMFold2.1 | no disponible | secuencia unica o MSA | proteinas, ADN, ARN, ligandos, modificaciones | MIT | Hugging Face + API Biohub |
| AlphaFold3 | no disponible | MSA | proteinas, acidos nucleicos, ligandos | no disponible | no disponible (acceso restringido) |
| ESMFold (original) | no disponible | secuencia unica | solo proteinas | no disponible | no disponible |

La comparativa se limita a lo indicado en la model card; no se dispone de cifras de parámetros ni de licencia de AlphaFold3 o ESMFold original en la información proporcionada.

## Limitaciones y advertencias

- La variante Fast no está condicionada por MSA, por lo que puede ser menos precisa en dianas difíciles donde el MSA aporta información evolutiva; para esos casos se recomienda ESMFold2.1.
- Aunque la versión 2.1 corrige el exceso de confianza en regiones desordenadas, las métricas pLDDT/pTM siguen siendo estimaciones y no garantizan la validez experimental de la estructura.
- Riesgo de alucinación estructural: el modelo puede generar conformaciones plausibles pero incorrectas en regiones sin señal; conviene validar con métricas de confianza y, si es posible, con datos experimentales.
- Corte de datos de entrenamiento en septiembre de 2021: puede no reflejar estructuras o modificaciones descritas con posterioridad.
- Idioma etiquetado como `en`; el modelo opera sobre secuencias biológicas, no sobre texto natural, por lo que la etiqueta de idioma es meramente informativa.
- Licencia MIT, lo que permite uso comercial, pero se recomienda revisar el aviso de terceros enlazado en la model card (`THIRD_PARTY_NOTICE.md`) por posibles dependencias de componentes con otras licencias.
- Requiere `custom_code` y la librería `esm`; la integración con `transformers` puede requerir versiones específicas.
- No disponible información sobre sesgos biológicos específicos, rendimiento en organismos no representados en entrenamiento ni límites de longitud de secuencia.

## Enlaces

- Hugging Face: https://huggingface.co/biohub/ESMFold2.1-Fast
- Variante con MSA: https://huggingface.co/biohub/ESMFold2.1
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Repositorio de código: https://github.com/Biohub/esm
- Aviso de terceros (licencia): https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Issue #434 (pLDDT en regiones desordenadas): https://github.com/Biohub/esm/issues/434
- Biohub Platform: https://biohub.ai/
- Consola de API keys: https://biohub.ai/developer-console/api-keys
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Estructura PDB 1UBQ (ubicuitina): https://www.rcsb.org/structure/1UBQ
- Estructura PDB 1MHT (ejemplo complejo): https://www.rcsb.org/structure/1MHT
