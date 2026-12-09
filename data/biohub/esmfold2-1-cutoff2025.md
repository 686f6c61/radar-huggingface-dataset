# biohub/ESMFold2.1-Cutoff2025

## Resumen

ESMFold2.1-Cutoff2025 es un modelo de predicción de estructura de biomoléculas desarrollado por Biohub (Chan Zuckerberg Initiative). Predice estructuras 3D a resolución atómica directamente a partir de secuencias de aminoácidos, con soporte opcional de alineamientos múltiples (MSA) para mejorar la precisión en dianas difíciles. A diferencia del ESMFold original, es capaz de predecir estructuras de todas las biomoléculas: proteínas, ADN, ARN, aminoácidos modificados y ligandos de molécula pequeña.

Esta variante concreta utiliza un corte de datos del 30 de junio de 2025 para las estructuras del Protein Data Bank (PDB) usadas en entrenamiento, lo que la hace adecuada para evaluar el rendimiento en dianas recientes sin contaminación temporal. Los cabezales de confianza se reentrenaron para corregir las puntuaciones pLDDT excesivamente altas en regiones desordenadas (issue #434 del repositorio de Biohub).

El modelo tiene 6.579.755.843 parámetros (aproximadamente 6,6 mil millones) y se distribuye en formato safetensors con código personalizado, integrable mediante la librería `transformers` y el paquete `esm` de PyPI. La licencia es MIT. Es relevante ahora porque redefine el estado del arte en predicción de estructura de complejos, igualando o superando a AlphaFold3 en benchmarks de complejos anticuerpo-antígeno y proteína-proteína.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (transformer con módulo de difusión para generación de coordenadas) |
| Parametros totales | 6.579.755.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta del modelo; la entrada es secuencia biológica, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 26,3 GB |

## Arquitectura y entrenamiento

ESMFold2 combina un codificador de secuencia de tipo transformer con un módulo generativo de estructura basado en difusión (el API expone parámetros `num_loops` y `num_sampling_steps`, típicamente 3 y 50, además de `num_diffusion_samples`). Admite dos modos: predicción condicionada únicamente por secuencia o condicionada por MSA, este último para mejorar la precisión en dianas difíciles. La variante Fast es una versión optimizada para inferencia que no acepta MSA.

El entrenamiento se realizó sobre estructuras del PDB; en esta variante el corte de datos es el 30 de junio de 2025. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Los cabezales de confianza (pLDDT, pAE, pTM, iPTM) se reentrenaron específicamente para corregir la sobreconfianza en regiones desordenadas. El modelo genera coordenadas de todos los átomos (esqueleto y cadenas laterales) y, opcionalmente, distogramas.

## Capacidades

- Predicción de estructura 3D de proteínas a resolución atómica (todos los átomos, incluidas cadenas laterales).
- Predicción de complejos multiméricos: proteína-proteína, anticuerpo-antígeno.
- Predicción de estructuras de ADN y ARN, incluidas residuos modificados (por ejemplo, 5-fluoro-2′-desoxicitidina, CCD C36).
- Predicción de interacciones con ligandos de molécula pequeña (por ejemplo, cofactor SAH).
- Estimación de confianza estructural mediante métricas pLDDT, pAE, pTM e iPTM.
- Predicción opcional de distogramas para análisis detallado.
- Condicionamiento por MSA para mejorar la precisión en dianas difíciles (solo en la variante no Fast).
- Control del cómputo en inferencia mediante `num_loops`, `num_sampling_steps` y `num_diffusion_samples`, con mejora del rendimiento a mayor cómputo, especialmente en complejos anticuerpo-antígeno.
- Exportación de resultados a formato mmCIF.
- No soporta tool calling, agentes ni razonamiento multi-turno: es un modelo especializado de biología estructural.

## Casos de uso

- Predicción de estructura de proteínas individuales: dado un identificador o secuencia (por ejemplo, ubiquitina, PDB 1UBQ), el modelo devuelve coordenadas atómicas y métricas de confianza en una sola llamada, útil para validación rápida en pipelines de biología computacional.
- Modelado de complejos proteína-proteína y anticuerpo-antígeno: el modelo iguala o supera a AlphaFold3 en FoldBench para estas tareas, lo que lo hace adecuado para diseño de anticuerpos y análisis de interfaces de unión.
- Diseño de proteínas: al proporcionar estructuras de alta resolución con métricas de confianza calibradas (cabezales reentrenados), sirve como componente de evaluación en bucles de diseño computacional.
- Modelado de complejos proteína-ADN/ARN con modificaciones: el ejemplo de la model card (HhaI metiltransferasa + ADN con C36 + SAH, PDB 1MHT) demuestra su uso en biología estructural de ácidos nucleicos modificados.
- Docking y análisis de ligandos: la predicción de complejos con moléculas pequeñas permite estudiar sitios de unión y validar hipótesis de farmacóforos.
- Evaluación sin contaminación temporal: la variante Cutoff2025 permite evaluar el rendimiento en dianas depositadas en el PDB después de septiembre de 2021 (fecha de corte de las variantes estándar), útil en benchmarks metodológicos.
- Integración en plataformas en la nube: disponible a través de la Biohub Platform API para despliegues sin infraestructura propia.

## Benchmarks y rendimiento

La model card indica que ESMFold2 se evaluó frente a modelos de predicción de estructura de secuencia única y basados en MSA en el benchmark FoldBench, y que iguala o supera a AlphaFold3 en predicción de complejos anticuerpo-antígeno, complejos proteína-proteína y los benchmarks Runs N' Poses. No se proporcionan cifras numéricas concretas en la información disponible; se remite al paper para métricas detalladas.

| Benchmark | Resultado | Comparación |
|---|---|---|
| FoldBench (complejos anticuerpo-antígeno) | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |
| FoldBench (complejos proteína-proteína) | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |
| Runs N' Poses | iguala o supera a AlphaFold3 (sin cifras) | AlphaFold3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,58 mil millones de parámetros en precisión completa (fp32) se requieren aproximadamente 26 GB solo para pesos, por lo que se recomienda GPU con al menos 40 GB (A100 40GB, A100 80GB, H100).
- GPU recomendadas: A100 (40/80 GB) o H100 para el modelo completo con MSA; el ejemplo de la model card usa `device="cuda"`.
- GPU de consumo: no confirmado; con cuantización a 8 bits o 4 bits podría caber en RTX 4090 (24 GB) o RTX 3090, pero no se documentan formatos de cuantización ni soporte en la información disponible.
- Opciones de despliegue: librería `esm` de PyPI, `transformers` con `EsmFold2Model` y `device_map="auto"`, y la Biohub Platform API. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; la model card indica que aumentar el cómputo en inferencia (`num_loops`, `num_sampling_steps`, `num_diffusion_samples`) mejora el rendimiento, especialmente en complejos anticuerpo-antígeno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ESMFold2.1-Cutoff2025 | 6,58 B | no disponible | MIT | Hugging Face + API Biohub | Corte PDB junio 2025, MSA opcional, todas las biomoléculas |
| ESMFold2.1-Fast-Cutoff2025 | no disponible | no disponible | MIT | Hugging Face | Optimizado para inferencia, sin MSA |
| ESMFold2.1 | no disponible | no disponible | MIT | Hugging Face | Corte PDB septiembre 2021 |
| AlphaFold3 | no disponible | no disponible | no disponible | no disponible | Referencia en FoldBench; ESMFold2 lo iguala o supera en varios benchmarks |

No se dispone de datos de parámetros ni contexto de AlphaFold3 en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de sobreconfianza en regiones desordenadas: los cabezales de confianza se reentrenaron para corregirlo (issue #434), pero conviene validar pLDDT en regiones intrínsecamente desordenadas.
- Dependencia del corte de datos: las predicciones pueden verse afectadas por estructuras del PDB posteriores al 30 de junio de 2025 (no incluidas en entrenamiento), lo que puede infraestimar el rendimiento en dianas muy recientes.
- Idiomas: el modelo está etiquetado solo para inglés; la entrada es secuencia biológica, no texto natural, por lo que no aplica soporte multilingüe.
- Licencia MIT: permite uso comercial, pero se enlaza un THIRD_PARTY_NOTICE.md en GitHub que debe revisarse por posibles dependencias de terceros.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-turno; su uso está restringido a biología estructural.
- No se documentan tipos de cuantización ni requisitos exactos de VRAM, lo que dificulta el despliegue en hardware de consumo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere adopción temprana; conviene validar el modelo en casos propios antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/biohub/ESMFold2.1-Cutoff2025
- Variante Fast: https://huggingface.co/biohub/ESMFold2.1-Fast-Cutoff2025
- Variante estándar: https://huggingface.co/biohub/ESMFold2.1
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Plataforma Biohub: https://biohub.ai/
- Consola de API: https://biohub.ai/developer-console/api-keys
- Repositorio GitHub: https://github.com/Biohub/esm
- Aviso de terceros: https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Issue #434: https://github.com/Biohub/esm/issues/434
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Estructura 1MHT: https://www.rcsb.org/structure/1MHT
