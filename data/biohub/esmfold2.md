# biohub/ESMFold2

## Resumen

ESMFold2 es un modelo de predicción y diseño de estructuras de proteínas desarrollado por Biohub (Chan Zuckerberg Initiative). Predice estructuras tridimensionales de proteínas a resolución atómica directamente a partir de secuencias de aminoácidos, con soporte opcional de alineamiento múltiple de secuencias (MSA) para mejorar la precisión en dianas difíciles. A diferencia de ESMFold original, ESMFold2 puede predecir estructuras de todo tipo de biomoléculas, incluyendo moléculas pequeñas, ADN, ARN y aminoácidos modificados.

El modelo emplea una arquitectura de tipo transformer con un módulo de difusión para la generación de coordenadas atómicas, junto con cabezas de confianza que producen métricas pLDDT, pAE, pTM e iPTM. Con aproximadamente 6.580 millones de parámetros y un repositorio de 28,1 GB, se posiciona como una alternativa open source (licencia MIT) a AlphaFold3, con resultados que igualan o superan a este en benchmarks de complejos antígeno-anticuerpo, complejos proteína-proteína y Runs N' Poses.

Su relevancia actual radica en que combina precisión de nivel AlphaFold3 con una licencia permisiva y disponibilidad abierta, además de una variante optimizada para inferencia (ESMFold2-Fast) que no requiere MSA. El modelo está integrado en la librería `transformers` y en el ecosistema `esm` de PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con módulo de difusión para generación de coordenadas atómicas (familia ESMFold) |
| Parametros totales | 6.579.755.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; el modelo procesa secuencias biológicas, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 es un modelo de la familia ESMFold que combina un codificador de secuencias de proteínas con un módulo de difusión encargado de generar las coordenadas tridimensionales de todos los átomos (esqueleto y cadenas laterales). El modelo acepta entrada de secuencia única o condicionada por MSA, lo que permite mejorar la precisión en dianas difíciles. Genera además predicciones de distogramas opcionales y métricas de confianza (pLDDT, pAE, pTM, iPTM).

El entrenamiento se realizó con datos hasta septiembre de 2021 (data cutoff). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es la capacidad de plegar complejos multimoleculares (proteínas, ADN, ARN con residuos modificados y ligandos de molécula pequeña) en una sola pasada, junto con la variante ESMFold2-Fast, optimizada para inferencia y no condicionada por MSA. El modelo admite parámetros de inferencia como `num_loops`, `num_sampling_steps` y `num_diffusion_samples`, que permiten aumentar el cómputo en tiempo de inferencia para mejorar la precisión.

## Capacidades

- Predicción de estructura 3D de proteínas a resolución atómica (esqueleto y cadenas laterales) a partir de secuencia de aminoácidos.
- Predicción de estructuras de complejos multimoleculares: proteínas, ADN, ARN (con residuos modificados) y ligandos de molécula pequeña.
- Condicionamiento por MSA opcional para mejorar la precisión en dianas difíciles (solo en ESMFold2, no en ESMFold2-Fast).
- Salida de métricas de confianza: pLDDT, pAE, pTM e iPTM.
- Predicción opcional de distogramas para análisis detallado de estructuras.
- Soporte de aminoácidos modificados mediante especificación CCD (Chemical Component Dictionary).
- Capacidad de diseño de proteínas (etiquetada en la model card como `protein-design`).
- Ajuste del cómputo en inferencia mediante `num_loops`, `num_sampling_steps` y `num_diffusion_samples`.
- Exportación de resultados en formato mmCIF.
- Integración con la API de Biohub Platform y con la librería `esm` de PyPI.
- No soporta tool calling, agentes ni razonamiento multi-step en el sentido de los LLM de texto; es un modelo especializado en biología estructural.

## Casos de uso

- Predicción de estructuras de proteínas individuales: dado que acepta secuencia única o MSA, se puede usar para plegar proteínas de las que no existe estructura experimental, con la ventaja de la variante Fast para cribados rápidos a gran escala.
- Predicción de complejos antígeno-anticuerpo: la model card indica que ESMFold2 iguala o supera a AlphaFold3 en este benchmark, por lo que es adecuado para el diseño y análisis de anticuerpos terapéuticos.
- Predicción de complejos proteína-proteína: útil para estudiar interacciones moleculares y validar hipótesis de dimerización o ensamblaje, con métricas iPTM para evaluar la confianza en la interfaz.
- Plegado de complejos proteína-ADN/ARN: el modelo acepta entradas de ADN y ARN con modificaciones (por ejemplo, 5-fluoro-2′-deoxycytidine), lo que permite modelar complejos nucleoproteicos como el ejemplo HhaI metiltransferasa + ADN + cofactor SAH.
- Docking y análisis de ligandos de molécula pequeña: con `LigandInput` y especificación CCD, se pueden predecir complejos proteína-ligando para estudios de unión y diseño de fármacos.
- Diseño de proteínas: la capacidad de diseño permite generar y evaluar secuencias candidatas, usando las métricas de confianza como filtro de calidad estructural.
- Cribado estructural a gran escala: la variante ESMFold2-Fast, sin MSA, reduce el coste computacional y es adecuada para pipelines que procesan miles de secuencias.
- Integración en flujos de dinámica molecular: las estructuras predichas con métricas de confianza pueden servir como punto de partida para simulaciones de dinámica molecular.

## Benchmarks y rendimiento

La model card menciona evaluación en FoldBench contra modelos de predicción de estructura de secuencia única y basados en MSA. Se indica que ESMFold2 iguala o supera a AlphaFold3 en predicción de complejos antígeno-anticuerpo, complejos proteína-proteína y en el benchmark Runs N' Poses. Sin embargo, no se proporcionan cifras numéricas concretas en la información disponible.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| FoldBench (antígeno-anticuerpo) | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |
| FoldBench (proteína-proteína) | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |
| Runs N' Poses | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 6.580 millones de parámetros, en precisión completa (fp32) se requerirían aproximadamente 26 GB solo para los pesos, más memoria para activaciones y el módulo de difusión; en fp16/bf16, alrededor de 13 GB para pesos.
- GPU recomendadas: A100 o H100 para inferencia en precisión completa y para complejos grandes; RTX 4090 (24 GB) podría ser suficiente en fp16 para proteínas individuales.
- Cabe en GPU de consumo: probablemente en RTX 4090 o superiores en fp16, aunque el plegado de complejos grandes puede exceder la memoria disponible.
- Opciones de despliegue: librería `esm` de PyPI, `transformers` (con `EsmFold2Model`), API de Biohub Platform. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que el cómputo en inferencia (`num_loops`, `num_sampling_steps`) puede mejorar drásticamente el rendimiento, especialmente en complejos antígeno-anticuerpo, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ESMFold2 | 6.580 M | no disponible | MIT | Hugging Face, API Biohub | Predice complejos multimoleculares; iguala o supera a AlphaFold3 en varios benchmarks |
| ESMFold2-Fast | no disponible | no disponible | MIT | Hugging Face | Variante optimizada para inferencia, sin MSA |
| AlphaFold3 | no disponible | no disponible | no disponible (no open source) | no disponible | Referencia en predicción de estructura; ESMFold2 lo iguala o supera en varios benchmarks |
| ESMFold (original) | no disponible | no disponible | no disponible | no disponible | Solo proteínas; ESMFold2 amplía a ADN, ARN y ligandos |

No se dispone de datos de parámetros ni contexto de AlphaFold3 ni de ESMFold original en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte que ESMFold2 y ESMFold2-Fast pueden reportar puntuaciones pLDDT demasiado altas en regiones de proteínas desordenadas. Las versiones ESMFold2.1 y ESMFold2.1-Fast corrigen este problema con cabezas de confianza reentrenadas.
- El modelo está entrenado con datos hasta septiembre de 2021, por lo que no incorpora información estructural posterior a esa fecha.
- La variante ESMFold2-Fast no está condicionada por MSA, lo que puede reducir la precisión en dianas difíciles.
- El modelo está orientado a secuencias biológicas; el único idioma declarado es inglés, aunque no procesa texto natural.
- Riesgo de alucinación estructural: como todo modelo generativo, puede producir coordenadas plausibles pero incorrectas; las métricas de confianza deben interpretarse con cautela, especialmente en regiones desordenadas.
- Licencia MIT: permite uso comercial, pero se debe consultar el enlace de licencia (`THIRD_PARTY_NOTICE.md`) para posibles dependencias de terceros.
- No se detallan sesgos conocidos en la información disponible.
- Para producción, es recomendable validar las predicciones con métodos experimentales o con múltiples semillas y muestras de difusión.

## Enlaces

- Hugging Face: https://huggingface.co/biohub/ESMFold2
- Variante Fast: https://huggingface.co/biohub/ESMFold2-Fast
- Versión corregida: https://huggingface.co/biohub/ESMFold2.1
- Versión corregida Fast: https://huggingface.co/biohub/ESMFold2.1-Fast
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Plataforma Biohub: https://biohub.ai/
- Consola de API keys: https://biohub.ai/developer-console/api-keys
- Repositorio ESM en GitHub: https://github.com/Biohub/esm
- Aviso de licencia de terceros: https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Estructura PDB 1UBQ (ubicuitina): https://www.rcsb.org/structure/1UBQ
- Estructura PDB 1MHT (HhaI metiltransferasa): https://www.rcsb.org/structure/1MHT
