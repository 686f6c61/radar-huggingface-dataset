# biohub/ESMFold2.1

## Resumen

ESMFold2.1 es un modelo de predicción y diseño de estructura de proteínas desarrollado por Biohub (Chan Zuckerberg Initiative). Predice estructuras tridimensionales de proteínas a resolución atómica directamente a partir de secuencias de aminoácidos, con entrada opcional de alineamiento múltiple de secuencias (MSA) para mejorar la precisión en dianas difíciles. A diferencia de ESMFold original, es capaz de predecir estructuras de todo tipo de biomoléculas: proteínas, ADN, ARN, ligandos de molécula pequeña y aminoácidos modificados.

La versión 2.1 es una actualización que reentrena únicamente las cabezas de confianza para corregir las puntuaciones pLDDT excesivamente altas que se reportaban en regiones proteicas desordenadas (issue #434 del repositorio). El resto de pesos son idénticos a ESMFold2. La arquitectura y la API de inferencia se mantienen sin cambios respecto a la versión anterior.

El modelo cuenta con aproximadamente 6.580 millones de parámetros y un repositorio de 26,3 GB. Se distribuye bajo licencia MIT a través de Hugging Face con la librería `transformers` y requiere el paquete `esm` de PyPI para su uso. Su relevancia actual radica en que iguala o supera a AlphaFold3 en benchmarks de complejos anticuerpo-antígeno, complejos proteína-proteína y Runs N' Poses, según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (transformer con cabeza de difusión para generación de coordenadas; no disponible el detalle completo de capas) |
| Parametros totales | 6.579.755.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; el modelo opera sobre secuencias biológicas, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 emplea una arquitectura basada en transformer con un módulo de difusión para la generación de coordenadas atómicas, según se deduce de los parámetros de inferencia `num_loops`, `num_sampling_steps` y `num_diffusion_samples` expuestos en la API. El modelo puede condicionarse opcionalmente con MSA para mejorar la precisión en dianas difíciles; la variante Fast no admite condicionamiento por MSA y está optimizada para inferencia de secuencia única. La entrada admite proteínas, ADN, ARN con residuos modificados (mediante códigos CCD) y ligandos de molécula pequeña, todo en una misma estructura de predicción.

El corte de datos de entrenamiento es de septiembre de 2021. La model card no especifica el número de tokens ni la composición exacta del dataset, ni detalla si se empleó RLHF o DPO (procesos no aplicables habitualmente a modelos de estructura). La innovación técnica destacable es la capacidad de predecir complejos multimoleculares heterogéneos y la mejora del cómputo en tiempo de inferencia, que según la model card incrementa de forma notable el rendimiento en complejos anticuerpo-antígeno. La versión 2.1 reentrena solo las cabezas de confianza para calibrar el pLDDT en regiones desordenadas.

## Capacidades

- Predicción de estructura 3D de proteínas a resolución atómica (esqueleto y cadenas laterales) desde secuencia.
- Predicción de estructuras de complejos multimoleculares: proteína-proteína, proteína-ADN, proteína-ARN y proteína-ligando.
- Soporte de residuos modificados mediante códigos CCD y de ligandos de molécula pequeña.
- Condicionamiento por MSA opcional para mejorar la precisión en dianas difíciles (solo en la variante no Fast).
- Salida de métricas de confianza: pLDDT, pAE, pTM e ipTM.
- Predicción opcional de distogramas para análisis detallado de la estructura.
- Generación de archivos en formato mmCIF y PDB.
- Modo de muestreo por difusión configurable (`num_sampling_steps`, `num_diffusion_samples`, `seed`).
- Acceso vía API de Biohub Platform además de inferencia local.

## Casos de uso

- Predicción de estructura de proteínas individuales en pipelines de biología estructural: el modelo genera coordenadas atómicas y métricas pLDDT/pTM en una sola llamada, lo que permite cribar secuencias candidatas antes de recurrir a cristalografía o criomicroscopía.
- Modelado de complejos anticuerpo-antígeno para diseño de anticuerpos: la model card reporta que el cómputo en tiempo de inferencia mejora notablemente el rendimiento en estos complejos, lo que lo hace adecuado para priorizar candidatos terapéuticos.
- Predicción de interacciones proteína-ADN y proteína-ARN: útil en estudios de regulación génica y diseño de moléculas de ARN terapéutico, ya que admite entradas de ácido nucleico con modificaciones.
- Docking y análisis de unión de ligandos: al aceptar `LigandInput` con códigos CCD, permite modelar complejos proteína-ligando y evaluar la plausibilidad de la unión antes de simulaciones de dinámica molecular.
- Diseño de proteínas y cribado in silico: combinado con las métricas de confianza, sirve para filtrar diseños generados por otros modelos y descartar los que presentan pLDDT bajo en regiones clave.
- Integración en flujos de dinámica molecular: las estructuras predichas y los distogramas sirven como punto de partida para simulaciones, y la calibración mejorada del pLDDT en regiones desordenadas evita sobreestimar la confianza en segmentos flexibles.
- Servicio de predicción vía API para aplicaciones web: el cliente `esmfold2_client` de Biohub permite desplegar la funcionalidad sin infraestructura GPU propia, adecuado para herramientas de investigación colaborativa.

## Benchmarks y rendimiento

La model card indica que ESMFold2 fue evaluado contra modelos de predicción de estructura de secuencia única y basados en MSA en el benchmark FoldBench, y que iguala o supera a AlphaFold3 en predicción de complejos anticuerpo-antígeno, complejos proteína-proteína y en el benchmark Runs N' Poses. Sin embargo, no se proporcionan cifras numéricas concretas en la información disponible.

| Benchmark | Resultado | Comparación |
|---|---|---|
| FoldBench | no disponible (sin cifras) | iguala o supera a AlphaFold3 según la model card |
| Anticuerpo-antígeno | no disponible (sin cifras) | supera a AlphaFold3 según la model card |
| Proteína-proteína | no disponible (sin cifras) | supera a AlphaFold3 según la model card |
| Runs N' Poses | no disponible (sin cifras) | supera a AlphaFold3 según la model card |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6.580 millones de parámetros en safetensors, los pesos ocupan aproximadamente 26,3 GB en precisión original (probablemente fp32 o bf16), por lo que se requiere una GPU con al menos 24-32 GB de VRAM para carga completa.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia cómoda; RTX 4090 (24 GB) podría ser insuficiente en precisión completa y requeriría reducción de precisión.
- Cabe en GPU de consumo: probablemente solo en modelos con 24 GB o más (RTX 3090/4090) y con cuantización o precisión reducida; no confirmado en la información disponible.
- Opciones de despliegue: `transformers` con `EsmFold2Model.from_pretrained(..., device_map="auto")`, paquete `esm` de PyPI, y API de Biohub Platform mediante `esmfold2_client`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ESMFold2.1 | 6.580 M | no disponible | MIT | Hugging Face, API Biohub | Predice proteínas, ADN, ARN y ligandos; MSA opcional |
| ESMFold2.1-Fast | no disponible | no disponible | MIT | Hugging Face | Sin condicionamiento MSA, optimizado para inferencia |
| AlphaFold3 | no disponible | no disponible | no disponible | no disponible | Referencia en la model card; ESMFold2.1 iguala o supera en varios benchmarks |
| ESMFold (original) | no disponible | no disponible | no disponible | no disponible | Solo proteínas; ESMFold2 amplía a otras biomoléculas |

## Limitaciones y advertencias

- La versión 2.1 corrige específicamente el problema de pLDDT excesivamente alto en regiones desordenadas; versiones anteriores pueden sobreestimar la confianza en esas zonas.
- El corte de datos de entrenamiento es septiembre de 2021, por lo que estructuras o variantes posteriores pueden no estar bien representadas.
- Riesgo de alucinación estructural: como todo modelo generativo de estructura, puede producir conformaciones plausibles pero incorrectas, especialmente en dianas sin homólogos cercanos.
- La variante Fast no admite condicionamiento por MSA, lo que reduce la precisión en dianas difíciles.
- El modelo está orientado a secuencias biológicas; no es un modelo de lenguaje natural y su etiqueta de idioma "en" no implica capacidades conversacionales.
- Licencia MIT permite uso comercial, pero debe revisarse el aviso de terceros enlazado en la model card (`THIRD_PARTY_NOTICE.md`) por posibles restricciones de componentes.
- No se dispone de información sobre sesgos, calibración fuera de distribución ni comportamiento en secuencias muy largas.
- El uso en producción requiere validación experimental; las métricas de confianza son estimaciones, no garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biohub/ESMFold2.1
- Variante Fast: https://huggingface.co/biohub/ESMFold2.1-Fast
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Repositorio GitHub (esm): https://github.com/Biohub/esm
- Issue #434 (pLDDT en regiones desordenadas): https://github.com/Biohub/esm/issues/434
- Aviso de terceros: https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Biohub Platform: https://biohub.ai/
- Consola de API keys: https://biohub.ai/developer-console/api-keys
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Estructura PDB 1UBQ (ubicuitina): https://www.rcsb.org/structure/1UBQ
- Estructura PDB 1MHT: https://www.rcsb.org/structure/1MHT
