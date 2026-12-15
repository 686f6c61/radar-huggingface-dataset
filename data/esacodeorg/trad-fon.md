# esacodeorg/trad-fon

## Resumen

trad-fon es un modelo de traduccion automatica neuronal especializado en la direccion fon (fongbe) a frances, desarrollado por esacodeorg. Se trata de un ajuste fino (fine-tuning) del modelo multilingue google/madlad400-3b-mt, una arquitectura T5 encoder-decoder de aproximadamente 2.940 millones de parametros, adaptada especificamente para un par de idiomas de muy bajos recursos: el fon, lengua gbe hablada principalmente en Benin, y el frances.

El modelo aborda un problema recurrente en la traduccion automatica: la escasez de datos paralelos de alta calidad para lenguas africanas de bajos recursos. Al partir de un modelo multilingue preentrenado de gran cobertura (MADLAD-400), el ajuste fino aprovecha el conocimiento transferido para mejorar la calidad en un par concreto sin necesidad de entrenar desde cero. Su relevancia radica en que ofrece una herramienta abierta (licencia CC-BY-4.0) para traduccion fon-frances, un par practicamente ausente en los sistemas comerciales.

El modelo se distribuye en formato transformers/safetensors, con un tamano de repositorio de 8,8 GB y acceso restringido (gated) en Hugging Face, lo que exige aceptar las condiciones del autor antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), ajuste fino de google/madlad400-3b-mt |
| Parametros totales | 2.940.374.016 (~2,94 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no declaradas) |
| Idiomas soportados | fon (fongbe), frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

trad-fon hereda la arquitectura T5 de google/madlad400-3b-mt: un transformer encoder-decoder con atencion completa, disenado para tareas secuencia-a-secuencia como la traduccion. El modelo base MADLAD-400-3B-MT fue preentrenado por Google sobre un corpus masivo multilingue (del orden de cientos de idiomas y billones de tokens, segun la documentacion publica de MADLAD-400), lo que le proporciona una base multilingue solida.

El ajuste fino realizado por esacodeorg adapta ese modelo base al par fon-frances. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El modelo se presenta como un ajuste fino supervisado orientado a traduccion de bajos recursos.

## Capacidades

- Traduccion automatica de fon (fongbe) a frances, tarea principal del modelo.
- Generacion de texto secuencia-a-secuencia mediante la arquitectura T5.
- Capacidad multilingue heredada del modelo base MADLAD-400, aunque el ajuste se centra en el par fon-frances.
- Soporte de pipeline `translation` en la libreria transformers.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentos administrativos y legales en Benin: el modelo permite convertir textos en fon a frances para tramites oficiales, aprovechando su ajuste especifico en un par con escasa cobertura comercial.
- Localizacion de contenidos educativos: traduccion de materiales escolares del fon al frances para su uso en aulas donde el frances es la lengua de instruccion.
- Atencion ciudadana y servicios publicos: integracion en sistemas de ventanilla o formularios para que hablantes de fon puedan presentar solicitudes en frances.
- Investigacion linguistica y preservacion documental: transcripcion y traduccion de corpus orales transcritos en fon para su analisis academico.
- Traduccion de noticias y comunicados locales: conversion rapida de boletines en fon a frances para medios de comunicacion regionales.
- Desarrollo de aplicaciones moviles de traduccion: al ser un modelo abierto con licencia CC-BY-4.0, puede integrarse en apps de traduccion sin coste de licencia, siempre que se respeten las condiciones de acceso restringido.
- Generacion de datos paralelos: uso del modelo para producir corpus fon-frances que alimenten el entrenamiento de sistemas posteriores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Traduccion fon a frances | esacode Fon-French test set (500 frases no vistas) | chrF++ | 52,4 |
| Traduccion fon a frances | esacode Fon-French test set (500 frases no vistas) | BLEU | 38,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 12 GB para los 2,94 mil millones de parametros, mas overhead de activaciones.
- En fp16/bf16: alrededor de 6 GB de pesos, con overhead adicional segun la longitud de secuencia.
- En cuantizacion de 8 bits: aproximadamente 3 GB; en 4 bits: aproximadamente 1,5-2 GB (estimaciones teoricas, no declaradas por el autor).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para inferencia en fp16 sin problemas; GPUs consumer de 8-12 GB (RTX 3060, RTX 4070) viables con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (TGI), vLLM y endpoints compatibles. No se declara soporte explicito de llama.cpp u Ollama, aunque al ser safetensors podria convertirse.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trad-fon (esacodeorg) | 2,94 B | no disponible | fon, fr | CC-BY-4.0 | Gated en Hugging Face |
| google/madlad400-3b-mt | 3 B | no disponible | ~400 idiomas | Apache 2.0 (segun documentacion publica) | Abierto en Hugging Face |
| NLLB-200 (Meta) | 600 M - 54 B | no disponible | 200 idiomas | CC-BY-NC 4.0 (variantes) | Abierto en Hugging Face |

trad-fon se diferencia de MADLAD-400-3B-MT por estar especializado en el par fon-frances, lo que previsiblemente mejora la calidad frente al modelo base en ese par concreto. Frente a NLLB-200, trad-fon ofrece una licencia permisiva (CC-BY-4.0) que permite uso comercial, mientras que las variantes de NLLB suelen tener restricciones no comerciales. No se dispone de datos comparativos de rendimiento entre estos modelos en el par fon-frances en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha ajustado para la direccion fon a frances; no se documenta capacidad de traduccion inversa (frances a fon).
- Los benchmarks declarados (chrF++ 52,4 y BLEU 38,4) no estan verificados y corresponden a un conjunto de test propio de 500 frases, lo que limita su comparabilidad externa.
- Riesgo de alucinacion y errores en terminos especializados, nombres propios y expresiones idiomaticas, habitual en modelos de traduccion de bajos recursos.
- Sesgos potenciales heredados del corpus de preentrenamiento de MADLAD-400 y del dataset de ajuste, no documentados.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso automatizado en pipelines.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero deben respetarse las condiciones de acceso del autor.
- No se documentan la longitud de contexto maxima ni las cuantizaciones soportadas oficialmente, lo que exige validacion previa en produccion.
- El modelo tiene un numero muy bajo de descargas (2) y likes (1), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/esacodeorg/trad-fon
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Paper MADLAD-400 (referencia del modelo base): https://arxiv.org/abs/2309.10979
