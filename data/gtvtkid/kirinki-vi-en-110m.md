# gtvtkid/Kirinki-VI-EN-110M

## Resumen

Kirinki-VI-EN-110M es un modelo de reconocimiento automático del habla (ASR) de 114 millones de parámetros desarrollado por el usuario gtvtkid, pensado para dictado bilingüe vietnamita-inglés con cambio de código (code-switching) en dispositivos locales. Forma parte de un pipeline de tres etapas que combina el modelo ASR principal, un modelo de edición de transcripciones de ~21M parámetros y un motor determinista de normalización inversa de texto (ITN).

El modelo se basa en la arquitectura FastConformer con decodificación híbrida TDT-CTC y un vocabulario BPE de 2.048 tokens para vietnamita e inglés. Está optimizado para exportarse a Core ML (formatos lut4/lut6-pgc16, ~75 MB) y ONNX INT8 (~115 MB), lo que lo hace adecuado para inferencia en dispositivos Apple y entornos de borde.

Su relevancia actual radica en el soporte nativo de code-switching vietnamita-inglés (incluyendo tonos y diacríticos del vietnamita) y en un pipeline de entrenamiento reproducible diseñado para ejecutarse en Google Colab con presupuesto limitado de Compute Units, sin necesidad de montar Google Drive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion hibrida TDT-CTC |
| Parametros totales | 114M (modelo ASR); ~21M (modelo de edicion asociado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Core ML lut4/lut6-pgc16 (~75 MB); ONNX INT8 (~115 MB); STE 4-bit QAT en el modelo de edicion |
| Idiomas soportados | Vietnamita (con diacriticos) e ingles, con code-switching VI-EN |
| Licencia | No disponible |
| Formato de pesos | Core ML, ONNX, NeMo (.nemo), PyTorch (pytorch_edit) |

## Arquitectura y entrenamiento

El modelo ASR emplea FastConformer, una variante de Conformer con capas de atencion de complejidad lineal, combinada con una cabeza de decodificacion hibrida TDT-CTC. El vocabulario es un tokenizador BPE de 2.048 tokens compartido entre vietnamita e ingles, lo que facilita la transcripcion de enunciados con cambio de codigo. El modelo de edicion de la etapa 2 es un MiniLMv2-L6-H384 podado (~21M) con un vocabulario de 28k tokens VI-EN y cuantizacion 4-bit con quantisation-aware training (STE), disenado para eliminar muletillas, tartamudeos y autocorrecciones sin introducir alucinaciones.

El entrenamiento se realizo en tres etapas: (1) ASR sobre ~415 horas de datos publicos no restringidos (LSVSC, fpt_fosd, vlsp2020_vinai_100h, vivos y LibriSpeech clean/train.100, con ~100h en ingles para mantener el code-switching), con ~500h adicionales opcionales de viet_bud500; (2) edicion de transcripciones; (3) exportacion y pruebas. El pipeline esta disenado para ejecutarse en Google Colab con A100 o L4, con un coste estimado de 80-120 Compute Units de las 200 mensuales de Google AI Pro. No se especifica si hubo RLHF, DPO ni datos sinteticos adicionales.

## Capacidades

- Reconocimiento automatico del habla en vietnamita con diacriticos y tonos correctos.
- Code-switching vietnamita-ingles dentro de una misma frase.
- Edicion de transcripciones: eliminacion de muletillas (`ờ`, `ừm`, `um`, `uh`), tartamudeos y autocorrecciones (`à nhầm`, `khoan`, `wait no`) sin alucinacion.
- Normalizacion inversa de texto (ITN) determinista: conversion de cifras, porcentajes (`62%`), moneda (`2.500.000đ`), horas (`15:30`), fechas (`19/12/2026`), telefonos vietnamitas, correos y dominios.
- Exportacion a Core ML para inferencia en Apple Silicon (iOS/macOS) y a ONNX INT8 para entornos de borde.
- No se mencionan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado en movil iOS: el modelo exportado a Core ML (~75 MB) permite transcripcion local sin conexion en iPhone, con edicion posterior en el dispositivo mediante el modelo de ~21M.
- Aplicaciones de notas por voz bilingues para usuarios vietnamitas que alternan con ingles: el soporte de code-switching evita errores de idioma en frases mixtas.
- Atencion al cliente en vietnamita: transcripcion de llamadas con normalizacion de numeros de telefono, fechas y montos en dong mediante el motor ITN.
- Subtitulado y transcripcion de reuniones: el pipeline de tres etapas elimina muletillas y autocorrecciones, produciendo texto limpio listo para publicar.
- Procesamiento en el borde (edge) en entornos sin GPU: la version ONNX INT8 (~115 MB) cabe en dispositivos con poca memoria y permite inferencia en CPU.
- Investigacion en ASR de bajo recurso: el pipeline de entrenamiento reproducible en Colab con presupuesto de 80-120 CU sirve como base para adaptar el modelo a otros pares de idiomas.
- Integracion en flujos de dictado medico o legal en vietnamita: la ITN convierte automaticamente cantidades y fechas a formato estructurado sin post-procesado adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (114M parametros en ASR y ~21M en edicion), la inferencia en FP32 requiere aproximadamente 0,5-1 GB, y en INT8 o Core ML lut4/lut6 bastante menos.
- GPU recomendadas para entrenamiento: A100 (~7-10h, ~70-100 CU) o L4 (~20h, ~55-80 CU) para la etapa ASR; L4 (~1h, ~3-5 CU) para la etapa de edicion.
- Cabe en GPU de consumo: si, dado el tamano del modelo (114M), es viable en GPUs consumer con suficiente VRAM para el runtime elegido.
- Opciones de despliegue: Core ML (Apple Silicon, iOS/macOS), ONNX Runtime (INT8), NeMo para inferencia en GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el motor ITN tiene latencia < 0,5 ms; no se proporcionan cifras de latencia ni throughput para las etapas ASR y de edicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirinki-VI-EN-110M | 114M (ASR) + ~21M (edicion) | No disponible | VI-EN con code-switching | No disponible | Hugging Face (gtvtkid) |
| FeanorLabs/Kirinki-110M | ~110M | No disponible | No especificado (base del pipeline) | No disponible | Hugging Face |
| Whisper (small/medium) | 244M / 769M | 30 s por ventana | Multilingue (sin code-switching nativo optimizado) | MIT (segun version) | Abierto, ampliamente disponible |
| wav2vec2 / MMS vietnamita | Variable | No disponible | Vietnamita | Variable | Hugging Face |

El modelo de gtvtkid se diferencia por el soporte explicito de code-switching VI-EN y por el pipeline de edicion e ITN integrado, mientras que Whisper ofrece mayor cobertura multilingue pero sin edicion de muletillas ni ITN determinista incluidos.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; debe verificarse antes de cualquier uso comercial.
- No se han publicado benchmarks que permitan comparar su precision frente a Whisper u otros sistemas ASR.
- El modelo esta especializado en vietnamita e ingles; no se garantiza su comportamiento en otros idiomas.
- El modelo de edicion puede eliminar contenido legitimo si el hablante usa expresiones coloquiales que coincidan con patrones de muletilla.
- El pipeline de entrenamiento depende de Google Colab y de un presupuesto limitado de Compute Units; la reproducibilidad fuera de ese entorno no esta documentada.
- Algunos datasets del entrenamiento estan sujetos a gating (viet_bud500), lo que puede afectar la reproducibilidad completa del entrenamiento.
- No se documentan sesgos conocidos ni tasas de alucinacion del modelo ASR; el modelo de edicion declara explicitamente no alucinar, pero no se aportan metricas.
- La exportacion a Core ML requiere un Mac con Apple Silicon, lo que limita el flujo de despliegue a ese ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtvtkid/Kirinki-VI-EN-110M
- Modelo base del pipeline: https://huggingface.co/FeanorLabs/Kirinki-110M
- Dataset LSVSC: https://huggingface.co/datasets/doof-ferb/LSVSC
- Dataset fpt_fosd: https://huggingface.co/datasets/doof-ferb/fpt_fosd
- Dataset vlsp2020_vinai_100h: https://huggingface.co/datasets/doof-ferb/vlsp2020_vinai_100h
- Dataset VIVOS: https://huggingface.co/datasets/AILAB-VNUHCM/vivos
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset viet_bud500 (gated): https://huggingface.co/datasets/linhtran92/viet_bud500
