# biohub/ESMFold2-Fast

## Resumen

ESMFold2-Fast es un modelo de predicción de estructura de proteínas desarrollado por Biohub (Chan Zuckerberg Initiative). Predice estructuras tridimensionales de proteínas a resolución atómica directamente a partir de la secuencia de aminoácidos, sin necesidad de alineamientos múltiples de secuencias (MSA), lo que lo convierte en una variante optimizada para inferencia rápida. A diferencia del ESMFold original, es capaz de predecir estructuras de otras biomoléculas: ADN, ARN, ligandos de molécula pequeña y aminoácidos modificados.

El modelo cuenta con aproximadamente 6.530 millones de parámetros en formato safetensors y se distribuye bajo licencia MIT. Es la variante "Fast" de la familia ESMFold2: no está condicionada por MSA, lo que reduce el coste computacional del preprocesamiento a cambio de cierta precisión en dianas difíciles. La versión completa ESMFold2 sí admite condicionamiento por MSA.

Su relevancia actual radica en que combina velocidad de inferencia con precisión competitiva frente a AlphaFold3 en benchmarks como FoldBench, incluyendo la predicción de complejos antígeno-anticuerpo y complejos proteína-proteína. El modelo está pensado tanto para uso local mediante la librería `esm` como para acceso vía la API de la plataforma Biohub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (modelo de predicción de estructura basado en ESM con módulo de difusión; detalles completos en el paper) |
| Parametros totales | 6.533.751.875 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma; el modelo opera sobre secuencias biológicas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

ESMFold2 es un modelo de predicción de estructura proteica que genera coordenadas atómicas completas (esqueleto y cadenas laterales) mediante un proceso de difusión con muestreo iterativo (`num_sampling_steps`, por defecto 50) y reciclado (`num_loops`, por defecto 3). La variante Fast está optimizada para inferencia y no está condicionada por MSA: predice a partir de una única secuencia, lo que elimina el coste de generar alineamientos y acelera el pipeline. La versión completa ESMFold2 admite tanto secuencia única como MSA para mejorar la precisión en dianas difíciles.

El modelo produce métricas de confianza integradas: pLDDT, pAE, pTM e ipTM, además de predicciones opcionales de distograma. La fecha de corte de datos de entrenamiento es septiembre de 2021. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; el paper referenciado contiene esos detalles.

## Capacidades

- Predicción de estructura 3D de proteínas a resolución atómica (esqueleto y cadenas laterales) desde secuencia de aminoácidos.
- Predicción de estructuras de complejos multiméricos: proteína-proteína, antígeno-anticuerpo.
- Predicción de estructuras de ADN y ARN, incluidas residuos modificados (por ejemplo, 5-fluoro-2'-desoxicitidina, CCD `C36`).
- Predicción de interacciones con ligandos de molécula pequeña (por ejemplo, cofactor SAH) mediante CCD.
- Estimación de confianza por residuo y por par de residuos: pLDDT, pAE, pTM, ipTM.
- Predicción opcional de distograma para análisis estructural detallado.
- Modo de secuencia única (esta variante) sin necesidad de MSA.
- Control del esfuerzo de inferencia mediante `num_loops`, `num_sampling_steps` y `num_diffusion_samples`, con mejora de precisión a mayor cómputo (especialmente en complejos antígeno-anticuerpo).
- Exportación de resultados a formato mmCIF.
- Acceso programático local (librería `esm`, integración con transformers) y vía API de Biohub.

## Casos de uso

- Predicción rápida de estructura de proteínas individuales en pipelines de alto rendimiento: al no requerir MSA, la variante Fast elimina el cuello de botella del alineamiento y permite procesar grandes lotes de secuencias con menor latencia, adecuado para cribados iniciales.
- Modelado de complejos antígeno-anticuerpo para diseño de anticuerpos: el modelo alcanza o supera a AlphaFold3 en FoldBench para este tipo de complejos, y el cómputo de inferencia adicional (más `num_loops` y muestras) mejora la precisión.
- Predicción de complejos proteína-proteína en estudios de interacción molecular, usando la API de entrada que acepta múltiples cadenas con identificadores independientes.
- Modelado de complejos proteína-ADN/ARN con residuos modificados, útil en epigenética estructural y biología de ácidos nucleicos (por ejemplo, metiltransferasas con ADN cognado).
- Docking y análisis de unión de ligandos de molécula pequeña: la entrada `LigandInput` con CCD permite modelar el ligando junto con la proteína y estimar la confianza de la interfaz mediante ipTM.
- Diseño de proteínas asistido por estructura: las coordenadas y métricas de confianza permiten filtrar candidatos de diseño antes de validación experimental.
- Análisis de dinámica molecular y validación estructural: la exportación a mmCIF y las métricas por residuo permiten integrar las predicciones en flujos de trabajo de simulación y comparación con estructuras experimentales.
- Despliegue como servicio interno de folding: la disponibilidad de la API de Biohub y la integración con transformers permiten ofrecer predicción de estructuras como microservicio.

## Benchmarks y rendimiento

La model card indica que ESMFold2 fue evaluado frente a modelos de predicción de estructura de secuencia única y basados en MSA en el benchmark FoldBench, y que alcanza o supera el rendimiento de AlphaFold3 en predicción de complejos antígeno-anticuerpo, complejos proteína-proteína y en el benchmark Runs N' Poses. No se proporcionan cifras numéricas concretas en la información disponible; los detalles están en el paper.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| FoldBench | no disponible (cifras en el paper) | alcanza o supera a AlphaFold3 en varios apartados |
| Complejos antígeno-anticuerpo | no disponible | iguala o supera a AlphaFold3 |
| Complejos proteína-proteína | no disponible | iguala o supera a AlphaFold3 |
| Runs N' Poses | no disponible | iguala o supera a AlphaFold3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6.530 millones de parámetros, en precisión completa (fp32) los pesos ocupan aproximadamente 26 GB, en bf16/fp16 unos 13 GB, más memoria para activaciones y muestreo de difusión.
- GPU recomendadas: no especificadas en la información; por tamaño, una GPU con al menos 24 GB (RTX 4090, A10G, L4 con precisión reducida) o superior (A100, H100) para precisión completa y lotes mayores.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con bf16/fp16; en GPUs de 12-16 GB requeriría cuantización u optimizaciones no documentadas.
- Opciones de despliegue: librería `esm` (PyPI), transformers con `custom_code` (`EsmFold2Model.from_pretrained`), `device_map="auto"`, y API de Biohub (`esm.sdk.esmfold2_client`).
- Latencia y throughput: no disponibles; dependen de `num_loops`, `num_sampling_steps` y `num_diffusion_samples`.

## Comparativa con modelos similares

| Modelo | Parametros | MSA | Biomoleculas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2-Fast | 6.530 M | No | Proteinas, ADN, ARN, ligandos, modificaciones | MIT | Hugging Face, API Biohub |
| ESMFold2 | no disponible | Si | Proteinas, ADN, ARN, ligandos, modificaciones | MIT | Hugging Face, API Biohub |
| ESMFold2.1 / ESMFold2.1-Fast | no disponible | Si / No | no disponible | no disponible | Hugging Face |
| AlphaFold3 | no disponible | Si | Proteinas, acidos nucleicos, ligandos | no disponible | Referencia comparativa en FoldBench |

## Limitaciones y advertencias

- La model card advierte de que ESMFold2 y ESMFold2-Fast pueden reportar puntuaciones pLDDT excesivamente altas en regiones proteicas desordenadas; las versiones ESMFold2.1 y ESMFold2.1-Fast corrigen este problema con cabezas de confianza reentrenadas. Para producción donde la confianza en regiones desordenadas sea crítica, considerar las variantes 2.1.
- Esta variante no está condicionada por MSA, por lo que puede ser menos precisa que ESMFold2 en dianas difíciles donde el alineamiento aporta información.
- Fecha de corte de datos de entrenamiento: septiembre de 2021; puede tener menor cobertura de secuencias y estructuras posteriores.
- Riesgo de alucinación estructural: como todo modelo generativo de estructura, puede producir conformaciones plausibles pero incorrectas; deben usarse las métricas de confianza (pLDDT, pAE, pTM, ipTM) para filtrar.
- Sesgos: no documentados en la información disponible; la cobertura del PDB puede sesgar hacia familias proteicas sobrerrepresentadas.
- Idioma: la etiqueta de idioma es "en", aunque la entrada real son secuencias biológicas; no es un modelo de lenguaje general.
- Licencia MIT: permite uso comercial, pero debe revisarse el aviso de terceros enlazado en la model card (`THIRD_PARTY_NOTICE.md`) por posibles dependencias con licencias adicionales.
- Requiere la librería `esm` y código personalizado (`custom_code`) en transformers; verificar compatibilidad de versiones antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biohub/ESMFold2-Fast
- Variante completa ESMFold2: https://huggingface.co/biohub/ESMFold2
- ESMFold2.1: https://huggingface.co/biohub/ESMFold2.1
- ESMFold2.1-Fast: https://huggingface.co/biohub/ESMFold2.1-Fast
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Plataforma Biohub: https://biohub.ai/
- Consola de API keys: https://biohub.ai/developer-console/api-keys
- Repositorio esm (GitHub): https://github.com/Biohub/esm
- Aviso de terceros (licencia): https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
