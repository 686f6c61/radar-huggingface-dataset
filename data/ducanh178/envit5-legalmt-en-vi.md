# DucAnh178/envit5-legalmt-en-vi

## Resumen

`envit5-legalmt-en-vi` es un modelo seq2seq de traduccion automatica juridica bidireccional ingles-vietnamita desarrollado por DucAnh178 como proyecto final del curso de PLN (HK1 2026-2027, clase NLP 2). Se trata de un fine-tuning de `VietAI/envit5-translation`, un T5 base con 275.102.976 parametros, adaptado especificamente al dominio legal mediante 159.096 segmentos alineados 50/50 entre ambos idiomas, extraidos de 757 documentos internos de entrenamiento.

El modelo resuelve la traduccion a nivel documental de textos juridicos, un dominio donde los modelos genericos pierden terminos especializados y coherencia entre segmentos. Su relevancia radica en que mejora al modelo base en BLEU macro (73,08 / 50,22 frente a 69,97 / 48,41) y en correccion terminologica (98,27% / 66,86%), con un tiempo de inferencia reducido a 5,00 minutos para 21 documentos.

Se distribuye con pesos FP32 en formato Hugging Face y una conversion a CTranslate2 (FP16 en CUDA, INT8 en CPU) para inferencia eficiente, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder seq2seq) con `lm_head` no atado |
| Parametros totales | 275.102.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de encoder y 512 tokens de decoder (presupuestos separados) |
| Tipos de cuantizacion | FP32 (pesos maestros HF), FP16 en CUDA e INT8 en CPU via CTranslate2 |
| Idiomas soportados | Ingles (en) y vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face) y CTranslate2 (`ct/`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 clasica de encoder-decoder con `lm_head` no atado, heredada de `VietAI/envit5-translation`, y conserva el tokenizador BPE original del modelo base (`tokenizer.json` y `spiece.model`). La traduccion se controla mediante prefijos de prompt: `en: <fuente>` para ingles a vietnamita y `vi: <fuente>` para vietnamita a ingles.

El fine-tuning se realizo sobre 159.096 segmentos juridicos estrictamente equilibrados 50/50 entre direcciones, alineados exclusivamente a partir de 757 documentos internos de entrenamiento (`Split.csv`), sin solapamiento con `Dev21`, `Dev56/58` ni el conjunto de test publico. Se entreno 1 epoca con 4.694 pasos de optimizador, batch efectivo de 32, tasa de aprendizaje 3e-5 con decaimiento coseno, pesos maestros en FP32 con autocast FP16, durante 1,89 horas en 2x Tesla T4 de Kaggle. La decodificacion recomendada es greedy (`beam_size=1`, `no_repeat_ngram_size=0`).

## Capacidades

- Traduccion bidireccional ingles-vietnamita a nivel de documento (hasta 512 tokens de encoder y 512 de decoder).
- Traduccion en dominio juridico con preservacion de terminologia especializada (TermCorr 98,27% EN→VI y 66,86% VI→EN).
- Traduccion con coherencia de codigos y referencias legales (CodeExact 14/20 en ambas direcciones).
- Ejecucion offline mediante `inference.py` del repositorio complementario `LegalMT`.
- Inferencia optimizada con CTranslate2 en FP16 (GPU) o INT8 (CPU).
- No dispone de tool calling, agentes, modo de razonamiento, vision ni audio.

## Casos de uso

- Traduccion de contratos y acuerdos bilaterales: el modelo procesa documentos completos por segmentos de hasta 512 tokens manteniendo el prefijo de direccion, lo que permite traducir contratos EN↔VI conservando la terminologia juridica (98,27% de TermCorr en EN→VI).
- Localizacion de documentacion regulatoria: conversion de normativa vietnamita a ingles para equipos internacionales de cumplimiento, aprovechando la ventana de 512 tokens del decoder para mantener coherencia entre articulos contiguos.
- Soporte a despachos juridicos bilingues: pre-traduccion de expedientes y correspondencia antes de la revision por abogado cualificado, con un tiempo de 5,00 minutos por cada 21 documentos en la configuracion evaluada.
- Benchmarking academico de traduccion juridica: el checkpoint sirve como referencia reproducible (checksums SHA256 incluidos) para comparar sistemas de traduccion documental en el dominio legal.
- Preparacion de conjuntos de datos juridicos paralelos: generacion de pares EN↔VI para entrenar o evaluar otros sistemas, con control de calidad posterior por revisores humanos.
- Migracion de bases documentales legales: traduccion por lotes de repositorios de documentos internos en un entorno offline (ejecucion local con `inference.py`), sin necesidad de servicios en la nube.
- Analisis comparativo de terminologia: deteccion de discrepancias terminologicas entre versiones inglesa y vietnamita de un mismo texto gracias a la metrica TermCorr y al alineamiento segmento a segmento.

## Benchmarks y rendimiento

Evaluacion sobre `Dev21` (Parser v2):

| Sistema | BLEU corpus EN→VI / VI→EN | BLEU macro | TermCorr | CodeExact | Tiempo (21 docs) |
|---|---:|---:|---:|---:|---:|
| E1 (EnViT5 base) | 72,68 / 46,48 | 69,97 / 48,41 | 96,50% / 65,50% | 6/20 · 13/20 | 9,40 min |
| E3 (Hy-MT3-1.8B LoRA v1) | 63,94 / 41,69 | 60,39 / 38,46 | 95,49% / 60,10% | 10/20 · 2/20 | 49,98 min |
| E1-FT (este checkpoint, 512/512) | 75,63 / 48,57 | 73,08 / 50,22 | 98,27% / 66,86% | 14/20 · 14/20 | 5,00 min |

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 550 MB para los 275 millones de parametros mas overhead de activaciones y CTranslate2 (cabe holgadamente en cualquier GPU consumer).
- VRAM estimada en FP32: aproximadamente 1,1 GB solo de pesos, mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4090, T4, A100 y H100; el entrenamiento se realizo en 2x Tesla T4.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta actual; tambien en CPU mediante INT8 con CTranslate2.
- Opciones de despliegue: CTranslate2 (formato incluido en `ct/`), transformers de Hugging Face con los pesos safetensors y el script `inference.py` del repositorio LegalMT.
- Latencia y throughput: 5,00 minutos para 21 documentos (512/512 tokens por segmento) en la configuracion evaluada; no se especifica la GPU empleada en esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU macro (Dev21) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| envit5-legalmt-en-vi (este) | 275,1 M | 512/512 | 73,08 / 50,22 | Apache 2.0 | Hugging Face + CTranslate2 |
| VietAI/envit5-translation (base) | no disponible | 512/512 | 69,97 / 48,41 | no disponible en la informacion | Hugging Face |
| Hy-MT3-1.8B LoRA v1 | 1,8 B | no disponible | 60,39 / 38,46 | no disponible en la informacion | no disponible |

El checkpoint supera al modelo base en ambas direcciones (+3,11 y +1,81 puntos de BLEU macro) y a Hy-MT3-1.8B LoRA v1 en BLEU macro, TermCorr y CodeExact, con un tiempo de ejecucion casi diez veces menor (5,00 frente a 49,98 minutos).

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de traduccion en textos legales: el propio autor recomienda revision por asesoramiento legal cualificado antes de cualquier uso oficial.
- TermCorr en VI→EN es notablemente inferior que en EN→VI (66,86% frente a 98,27%), por lo que la calidad terminologica es asimetrica.
- Limite de 512 tokens por lado (encoder y decoder): documentos mas largos deben segmentarse, con posible perdida de coherencia entre segmentos.
- Solo soporta ingles y vietnamita; no cubre otros idiomas.
- Entrenado con 757 documentos internos y 159.096 segmentos: la cobertura de generos juridicos y variantes dialectales puede ser limitada.
- Uso previsto academico y de benchmarking; el autor no documenta evaluacion en produccion ni en dominios legales distintos de los datos internos.
- No se han publicado datos de sesgos; el entrenamiento en un corpus interno de un unico origen puede introducir sesgos de dominio no caracterizados.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias implicitas del autor sobre idoneidad legal del resultado.

## Enlaces

- Hugging Face: https://huggingface.co/DucAnh178/envit5-legalmt-en-vi
- Modelo base: https://huggingface.co/VietAI/envit5-translation
- Repositorio complementario LegalMT (inference.py): no se proporciona URL en la informacion disponible
- Paper o blog: no disponible
- Demo: no disponible
