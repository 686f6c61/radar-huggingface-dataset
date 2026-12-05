# biohub/ESMFold2

## Resumen

ESMFold2 es un modelo de predicción y diseño de estructura de proteínas desarrollado por Biohub (Chan Zuckerberg Initiative). Predice estructuras tridimensionales de proteínas a resolución atómica directamente a partir de secuencias de aminoácidos, con la opción de incorporar un alineamiento múltiple de secuencias (MSA) para mejorar la precisión en dianas difíciles. A diferencia de ESMFold, es capaz de predecir estructuras de todo tipo de biomoléculas: proteínas, ADN, ARN, aminoácidos modificados y ligandos de molécula pequeña.

El modelo se distribuye en dos variantes: ESMFold2, condicionada por MSA y de mayor tamaño, y ESMFold2-Fast, optimizada para inferencia y de secuencia única. Con 6.579.755.843 parámetros y un repositorio de 28,1 GB en safetensors, se integra en la librería `transformers` mediante código personalizado y también está accesible a través de la API de la plataforma Biohub.

Su relevancia radica en que iguala o supera a AlphaFold3 en benchmarks como FoldBench, incluyendo la predicción de complejos antígeno-anticuerpo y complejos proteína-proteína, además de Runs N' Poses. La licencia MIT y la disponibilidad de pesos abiertos lo convierten en una alternativa atractiva para investigación y desarrollo en biología computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de predicción estructural con módulo de difusión y cabezas de confianza; detalles en el paper) |
| Parametros totales | 6.579.755.843 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la model card declara inglés; el modelo opera sobre secuencias biológicas, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de describirla como un modelo de predicción de estructura con salidas de coordenadas atómicas, métricas de confianza (pLDDT, pAE, pTM, iPTM) y distogramas opcionales. El proceso de inferencia emplea un esquema de difusión con parámetros configurables (`num_loops`, `num_sampling_steps`, `num_diffusion_samples`), lo que sugiere un módulo generativo iterativo para el refinamiento de coordenadas. La variante ESMFold2 admite condicionamiento por MSA, mientras que ESMFold2-Fast no.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La fecha de corte de datos indicada es septiembre de 2021. El modelo se apoya en la familia ESM (Evolutionary Scale Modeling) y requiere la instalación del paquete `esm` desde PyPI para su uso completo.

## Capacidades

- Predicción de estructura 3D de proteínas a resolución atómica (esqueleto y cadenas laterales) a partir de secuencia.
- Predicción condicionada por MSA para mejorar la precisión en dianas difíciles (solo ESMFold2, no en la variante Fast).
- Predicción de estructuras de biomoléculas diversas: ADN, ARN, aminoácidos modificados y ligandos de molécula pequeña.
- Predicción de complejos multiméricos, incluyendo complejos proteína-proteína y antígeno-anticuerpo.
- Estimación de confianza estructural mediante pLDDT, pAE, pTM e iPTM.
- Predicción opcional de distogramas para análisis detallado de la estructura.
- Soporte de modificaciones de residuos mediante códigos CCD (Chemical Component Dictionary).
- Capacidad de diseño de proteínas (etiquetada como `protein-design` en los tags del repositorio).
- Integración con la API de Biohub mediante clave de API.

## Casos de uso

- Predicción de estructura de proteínas de novo: dado un gen recién secuenciado, el modelo genera un modelo 3D con métricas de confianza para priorizar experimentos de cristalografía o criomicroscopía.
- Diseño de anticuerpos y evaluación de complejos antígeno-anticuerpo: ESMFold2 permite modelar la interfaz y estimar la calidad del acoplamiento mediante iPTM, útil en pipelines de descubrimiento de fármacos.
- Modelado de complejos proteína-ADN/ARN: la capacidad de incluir ácidos nucleicos con residuos modificados permite estudiar mecanismos de transcripción y edición genética, como demuestra el ejemplo del complejo HhaI metiltransferasa con ADN y cofactor SAH.
- Análisis de ligandos en molécula pequeña: la incorporación de ligandos mediante códigos CCD facilita el cribado virtual y el estudio de sitios de unión.
- Dinámica molecular y estudios conformacionales: la generación de múltiples muestras de difusión (`num_diffusion_samples`) permite explorar el paisaje conformacional de una proteína.
- Priorización en biología estructural a gran escala: con 201.829 descargas y despliegue vía `transformers`, se puede integrar en pipelines automatizados de anotación funcional de genomas.
- Diseño de proteínas: los tags del repositorio incluyen `protein-design`, lo que sugiere su uso en flujos de ingeniería de proteínas, aunque la model card no detalla el procedimiento.

## Benchmarks y rendimiento

La model card menciona evaluación en FoldBench frente a modelos de estructura de secuencia única y basados en MSA, y afirma que ESMFold2 iguala o supera a AlphaFold3 en:

- Predicción de complejos antígeno-anticuerpo.
- Predicción de complejos proteína-proteína.
- Benchmark Runs N' Poses.

No se proporcionan cifras numéricas concretas en la información disponible. Se indica que el cómputo en tiempo de inferencia puede mejorar notablemente el rendimiento, especialmente en complejos antígeno-anticuerpo. Para métricas detalladas hay que consultar el paper en bioRxiv.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 6.579.755.843 parámetros en precisión completa (FP32) se requerirían aproximadamente 26 GB solo para pesos; en FP16/BF16 unos 13 GB, más memoria para activaciones y el proceso de difusión.
- GPU recomendadas: no especificadas en la model card. Por tamaño, una A100 o H100 de 40-80 GB es adecuada para el modelo completo; una RTX 4090 de 24 GB podría alojar los pesos en FP16, aunque las activaciones del módulo de difusión pueden exceder la memoria.
- Cabe en GPU de consumo: probablemente solo en configuraciones con cuantización o en la variante ESMFold2-Fast, aunque no se documentan cuantizaciones.
- Opciones de despliegue: `transformers` con `device_map="auto"`, paquete `esm` de PyPI y API de Biohub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cobertura de biomoléculas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 | 6.579.755.843 | no disponible | Proteínas, ADN, ARN, modificaciones, ligandos | MIT | Pesos abiertos en HF y API |
| ESMFold2-Fast | no disponible | no disponible | Secuencia única (sin MSA) | MIT | Pesos abiertos en HF |
| AlphaFold3 | no disponible | no disponible | Complejos biomoleculares | no disponible | no disponible |
| ESMFold (versión previa) | no disponible | no disponible | Solo proteínas | no disponible | no disponible |

La comparación con AlphaFold3 se basa en la afirmación de la model card sobre FoldBench y Runs N' Poses; no se aportan cifras numéricas ni detalles de licencia de AlphaFold3 en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte que ESMFold2 y ESMFold2-Fast pueden reportar puntuaciones pLDDT excesivamente altas en regiones proteicas desordenadas. Las versiones ESMFold2.1 y ESMFold2.1-Fast corrigen este problema con cabezas de confianza reentrenadas.
- La fecha de corte de datos es septiembre de 2021, por lo que estructuras o secuencias posteriores pueden no estar bien representadas.
- La variante ESMFold2-Fast no admite condicionamiento por MSA, lo que reduce la precisión en dianas difíciles.
- No se documentan sesgos específicos, pero al ser un modelo biológico, su rendimiento puede variar según la familia proteica y la disponibilidad de homólogos en las bases de datos.
- Riesgo de alucinación estructural: como todo modelo generativo, puede producir coordenadas plausibles pero incorrectas; las métricas de confianza deben interpretarse con cautela, especialmente tras la advertencia sobre pLDDT en regiones desordenadas.
- La licencia MIT permite uso comercial, pero se enlaza un aviso de terceros (`THIRD_PARTY_NOTICE.md`) que conviene revisar.
- El modelo está etiquetado para inglés, aunque opera sobre secuencias biológicas; la interfaz y documentación están en inglés.
- Requiere código personalizado (`custom_code`) y el paquete `esm`, lo que puede complicar su integración en entornos que solo soportan `transformers` estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biohub/ESMFold2
- Variante Fast: https://huggingface.co/biohub/ESMFold2-Fast
- Versión corregida: https://huggingface.co/biohub/ESMFold2.1
- Versión corregida Fast: https://huggingface.co/biohub/ESMFold2.1-Fast
- Paper en bioRxiv: https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Plataforma Biohub: https://biohub.ai/
- Consola de API keys: https://biohub.ai/developer-console/api-keys
- Aviso de terceros: https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Estructura PDB 1UBQ (ejemplo): https://www.rcsb.org/structure/1UBQ
- Estructura PDB 1MHT (ejemplo): https://www.rcsb.org/structure/1MHT
