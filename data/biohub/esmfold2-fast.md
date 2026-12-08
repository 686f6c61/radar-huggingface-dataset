# biohub/ESMFold2-Fast

## Resumen

ESMFold2-Fast es un modelo de prediccion de estructura de proteinas desarrollado por Biohub (Chan Zuckerberg Initiative) que predice estructuras tridimensionales al atomo completo directamente a partir de secuencias de aminoacidos. Se trata de la variante optimizada para inferencia del modelo ESMFold2, disenada especificamente para prediccion de secuencia unica (sin condicionamiento por alineamiento multiple de secuencias, MSA), lo que reduce drasticamente el coste computacional del preprocesamiento.

El modelo emplea una arquitectura de lenguaje proteico ESM combinada con un modulo de plegamiento basado en difusion, con 6.533.751.875 parametros totales (aproximadamente 6,5 mil millones) y pesos en formato safetensors. A diferencia del ESMFold original, ESMFold2 puede predecir estructuras de todo tipo de biomoleculas, incluyendo proteinas, ADN, ARN, aminoacidos modificados y ligandos de molecula pequena, lo que lo situa como una alternativa open source a AlphaFold3.

Su relevancia actual radica en que ofrece prediccion de estructura de alta resolucion con un coste de inferencia reducido (al no requerir MSA) y una licencia MIT permisiva para uso comercial, algo poco habitual en modelos de esta categoria. La model card advierte, no obstante, que puede reportar valores de pLDDT excesivamente altos en regiones proteicas desordenadas, problema corregido en la version posterior ESMFold2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM (lenguaje proteico) + modulo de plegamiento por difusion, con cabezas de confianza |
| Parametros totales | 6.533.751.875 (≈6,5 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la entrada es secuencia de aminoacidos/nucleotidos, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

ESMFold2 combina un codificador de lenguaje proteico de la familia ESM con un modulo de plegamiento generativo basado en difusion que produce coordenadas atomicas completas (esqueleto y cadenas laterales). El proceso de inferencia se controla mediante parametros como `num_loops` (numero de iteraciones de reciclado) y `num_sampling_steps` (pasos de muestreo de difusion), lo que permite un compromiso ajustable entre velocidad y precision. El modelo genera ademas metricas de confianza estructural: pLDDT, pAE, pTM e ipTM, y opcionalmente predicciones de distograma.

La variante Fast esta optimizada para inferencia y no acepta condicionamiento por MSA, lo que la hace adecuada para escenarios de alto rendimiento donde el coste de generar alineamientos multiples es prohibitivo. El modelo base ESMFold2 si admite condicionamiento por MSA para mejorar la precision en dianas dificiles. El corte de datos de entrenamiento es septiembre de 2021. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de estructura tridimensional al atomo completo (esqueleto y cadenas laterales) a partir de secuencia de aminoacidos.
- Prediccion de estructuras de proteinas, ADN, ARN (incluyendo residuos modificados) y ligandos de molecula pequena en un mismo complejo.
- Estimacion de confianza estructural mediante pLDDT, pAE, pTM e ipTM.
- Prediccion opcional de distogramas para analisis detallado de la estructura.
- Soporte de residuos modificados mediante codigos CCD (Chemical Component Dictionary).
- Capacidad de plegamiento de complejos multimoleculares (proteina-ADN, proteina-ligando, antigeno-anticuerpo).
- Modo de secuencia unica (esta variante Fast), sin necesidad de MSA.
- Control ajustable del coste de inferencia mediante `num_loops` y `num_sampling_steps`.
- Uso mediante libreria `esm` de PyPI, transformers o API de Biohub.

## Casos de uso

- Prediccion de estructura proteica a gran escala: al no requerir MSA, ESMFold2-Fast permite procesar genomas o metagenomas completos en pipelines de alto rendimiento donde generar alineamientos para cada secuencia seria inviable.
- Diseno de proteinas: el modelo sirve como evaluador estructural en bucles de diseno computacional, permitiendo validar rapidamente candidatos generados por modelos generativos de secuencias.
- Prediccion de complejos proteina-ligando para descubrimiento de farmacos: la capacidad de incluir ligandos de molecula pequena y cofactores (por ejemplo SAH) permite modelar sitios de union y apoyar estudios de docking y cribado virtual.
- Modelado de complejos proteina-ADN/ARN: util para estudiar factores de transcripcion, enzimas de modificacion del ADN (como la metiltransferasa HhaI del ejemplo de la model card) y complejos nucleoproteicos.
- Prediccion de interfaces antigeno-anticuerpo: la model card indica que ESMFold2 iguala o supera a AlphaFold3 en prediccion de complejos antigeno-anticuerpo, lo que lo hace util en ingenieria de anticuerpos y diseno de vacunas.
- Analisis de dinamica molecular y estudios conformacionales: los distogramas y las metricas de confianza permiten identificar regiones flexibles o mal definidas antes de simulaciones de dinamica molecular.
- Integracion en plataformas bioinformaticas via API de Biohub: equipos sin infraestructura GPU propia pueden acceder al modelo a traves del servicio alojado con clave de API.

## Benchmarks y rendimiento

La model card menciona evaluacion en el benchmark FoldBench frente a modelos de prediccion de estructura de secuencia unica y basados en MSA. Segun la informacion proporcionada, ESMFold2 iguala o supera el rendimiento de AlphaFold3 en prediccion de complejos antigeno-anticuerpo, complejos proteina-proteina y en los benchmarks Runs N' Poses. No se proporcionan cifras numericas concretas en la informacion disponible; los detalles completos se remiten al paper.

| Benchmark | Resultado | Comparacion |
|---|---|---|
| FoldBench (antigeno-anticuerpo) | iguala o supera a AlphaFold3 | AlphaFold3 |
| FoldBench (complejo proteina-proteina) | iguala o supera a AlphaFold3 | AlphaFold3 |
| Runs N' Poses | iguala o supera a AlphaFold3 | AlphaFold3 |
| Cifras numericas detalladas | no disponible en la informacion proporcionada | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6,5 mil millones de parametros, en precision fp16 se requeririan aproximadamente 13 GB solo para pesos, mas memoria para activaciones y el modulo de difusion, por lo que se recomienda al menos 24 GB.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas (RTX 4090, L40S) para inferencia comoda; el ejemplo de la model card usa `device_map="auto"`.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con cuantizacion, aunque no se documentan tipos de cuantizacion.
- Opciones de despliegue: libreria `esm` de PyPI, transformers con `custom_code` (`EsmFold2Model`), y API alojada de Biohub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; ajustables mediante `num_loops` y `num_sampling_steps`.

## Comparativa con modelos similares

| Modelo | Parametros | MSA | Biomoleculas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2-Fast | ≈6,5 mil millones | No | Proteinas, ADN, ARN, ligandos | MIT | Hugging Face + API Biohub |
| ESMFold2 | no disponible | Si | Proteinas, ADN, ARN, ligandos | MIT | Hugging Face + API Biohub |
| AlphaFold3 | no disponible | Si | Proteinas, ADN, ARN, ligandos | no disponible (no open source) | Servidor web |
| ESMFold (original) | no disponible | No | Solo proteinas | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card advierte explicitamente que ESMFold2 y ESMFold2-Fast pueden reportar valores de pLDDT demasiado altos en regiones proteicas desordenadas; se recomienda usar ESMFold2.1 o ESMFold2.1-Fast, con cabezas de confianza reentrenadas, si esto es critico.
- Esta variante no acepta condicionamiento por MSA, lo que puede reducir la precision en dianas dificiles frente a ESMFold2.
- El corte de datos de entrenamiento es septiembre de 2021, por lo que estructuras o familias proteicas descritas posteriormente pueden estar peor representadas.
- Riesgo de sobreconfianza en las metricas de confianza (pLDDT) para regiones intrinsecamente desordenadas.
- La entrada es secuencia biologica, no texto natural; el tag de idioma "en" es meramente administrativo.
- No se documentan sesgos especificos ni restricciones de uso comercial mas alla de la licencia MIT, que permite uso comercial con atribucion.
- Requiere instalar la libreria `esm` y usar `custom_code` en transformers; no es un modelo de texto estandar y no funciona con pipelines genericos.
- El rendimiento depende fuertemente de los parametros de inferencia (`num_loops`, `num_sampling_steps`); valores bajos pueden degradar la calidad estructural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biohub/ESMFold2-Fast
- Modelo base ESMFold2: https://huggingface.co/biohub/ESMFold2
- Version corregida ESMFold2.1: https://huggingface.co/biohub/ESMFold2.1
- Version corregida ESMFold2.1-Fast: https://huggingface.co/biohub/ESMFold2.1-Fast
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Plataforma Biohub: https://biohub.ai/
- Consola de claves API: https://biohub.ai/developer-console/api-keys
- Repositorio esm (GitHub): https://github.com/Biohub/esm
- Aviso de terceros (licencia): https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Estructura PDB 1UBQ (ubiquitina): https://www.rcsb.org/structure/1UBQ
- Estructura PDB 1MHT (HhaI metiltransferasa): https://www.rcsb.org/structure/1MHT
