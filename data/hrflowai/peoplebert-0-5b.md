# HrFlowAI/PeopleBERT-0.5B

## Resumen

PeopleBERT-0.5B es un modelo de embeddings de frases (sentence-transformers) desarrollado por HrFlowAI, especializado en dominios de reclutamiento, CRM, ventas, redes sociales, job-matching, ranking de CV y dating. Está construido sobre una arquitectura XLM-RoBERTa con 567.754.752 parámetros (aproximadamente 0,57 B), orientado a tareas de similitud semántica y extracción de características vectoriales.

El modelo cubre 30 idiomas (entre ellos español, inglés, francés, alemán, árabe, chino, hindi y vietnamita) e incluye etiquetas específicas de dominio que lo diferencian de embeddings genéricos multilingües. Su distribución es de acceso restringido (gated) en Hugging Face y se publica bajo la licencia `peoplebert-open-weight-license`, con soporte para Text Embeddings Inference (TEI) y endpoints compatibles.

Es relevante ahora porque los sistemas de RRHH y CRM requieren representaciones semánticas afinadas para emparejar candidatos con ofertas, puntuar CV y construir motores de recomendación multilingües, tareas donde los embeddings generalistas suelen perder precisión por vocabulario y jerga específicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, sentence-transformers) |
| Parámetros totales | 567.754.752 (~0,57 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 30 idiomas: af, sq, ar, bn, bg, ca, zh, hr, cs, da, nl, en, et, fi, fr, de, el, he, hi, hu, id, it, ja, ko, lv, lt, mk, ne, no, fa, pl, pt, ro, ru, sk, sl, es, sv, tl, th, tr, uk, vi |
| Licencia | peoplebert-open-weight-license (license:other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo encoder basada en XLM-RoBERTa, adaptada como modelo de oraciones mediante la librería `sentence-transformers`. Con 567.754.752 parámetros, genera embeddings densos para tareas de similitud de frases y extracción de características, con la pipeline declarada `sentence-similarity`.

No se ha proporcionado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Las etiquetas del repositorio indican afinado en dominios de reclutamiento, CRM, ventas, redes sociales, job-matching, ranking de CV y dating, lo que sugiere datos de entrenamiento orientados a esos sectores.

## Capacidades

- Generación de embeddings de frases y párrafos para similitud semántica.
- Extracción de características vectoriales (`feature-extraction`).
- Emparejamiento y ranking de candidatos frente a ofertas de empleo (job-matching).
- Puntuación y ordenación de CV (cv-ranking).
- Similitud semántica orientada a CRM y ventas.
- Procesamiento multilingüe en 30 idiomas con cobertura de lenguas europeas, asiáticas y de Oriente Medio.
- Soporte para Text Embeddings Inference (TEI) y endpoints compatibles.
- No se ha indicado soporte de tool calling, agentes, modo de razonamiento, visión ni audio.

## Casos de uso

- Emparejamiento de candidatos y vacantes: el modelo genera embeddings de CV y descripciones de puesto para calcular similitud semántica y ordenar candidatos por afinidad.
- ATS (Applicant Tracking Systems): integración en pipelines de selección para puntuar currículums frente a requisitos y reducir el volumen de revisión manual.
- Ranking de CV en portales de empleo: ordenación semántica de candidaturas multilingües en una misma oferta.
- Motores de recomendación de CRM: representación de clientes, notas y oportunidades para sugerir cuentas o contactos similares.
- Similitud en redes sociales y dating: cálculo de compatibilidad semántica entre perfiles descritos en múltiples idiomas.
- Búsqueda semántica en bases de talento: indexación vectorial de perfiles y recuperación por lenguaje natural.
- Procesamiento de documentación multilingüe de RRHH: agrupación y deduplicación de currículums en 30 idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con ~0,57 B parámetros en fp32 se requieren aproximadamente 2,3 GB solo para pesos; en fp16/bf16 alrededor de 1,2 GB; con cuantización de 8 bits o 4 bits los requisitos serían menores, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: una GPU con 4 GB o más de VRAM es suficiente en fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles con el Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeopleBERT-0.5B | ~0,57 B | no disponible | 30 | peoplebert-open-weight-license | Gated en HF |
| Modelos XLM-RoBERTa base genéricos | ~0,28 B | no disponible | ~100 | MIT/Apache según variante | Abierta |
| Embeddings multilingües genéricos de ~0,5 B | ~0,5 B | no disponible | variable | variable | variable |

No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia `peoplebert-open-weight-license` de tipo `other`: deben revisarse las restricciones de uso comercial antes de desplegarlo en producción.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación por idioma.
- Al ser un modelo de embeddings y no generativo, no produce texto; su uso se limita a representaciones vectoriales y similitud.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar el truncado de documentos largos.
- No se han publicado cuantizaciones oficiales ni métricas de throughput/latencia.
- El afinado en dominios de RRHH, CRM y dating puede introducir sesgos específicos de esos sectores.

## Enlaces

- Hugging Face: https://huggingface.co/HrFlowAI/PeopleBERT-0.5B
