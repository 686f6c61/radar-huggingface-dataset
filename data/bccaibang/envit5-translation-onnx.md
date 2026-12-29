# bccaibang/envit5-translation-onnx

## Resumen
EnViT5 Translation ONNX (int8) es una exportación a ONNX con cuantización dinámica a int8 del modelo de traducción inglés-vietnamita VietAI/envit5-translation, desarrollado por VietAI. La conversión y el mantenimiento de este paquete los realiza Phạm Ngọc Trân (bccaibang), y su objetivo es habilitar traducción sin conexión dentro de la aplicación ClassCanvas de Teacher Hub Pro, en la función de consulta de palabras. El modelo resuelve el problema de traducción bidireccional inglés-vietnamita en entornos sin internet y con recursos reducidos, mediante el formato ONNX compatible con Transformers.js. Es relevante ahora porque permite ejecutar inferencia local en el navegador o en el dispositivo con un tamaño de repositorio de aproximadamente 0,3 GB, sin necesidad de servidores externos. La arquitectura subyacente es T5 (text2text-generation) y el modelo base se publicó junto al artículo MTet (arXiv:2210.05610).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | T5 (text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica via ONNX Runtime) |
| Idiomas soportados | en, vi |
| Licencia | openrail |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento
El modelo es una exportacion del modelo base VietAI/envit5-translation, que emplea una arquitectura T5 de tipo secuencia-a-secuencia para traduccion automatica neuronal. La conversion a ONNX se realizo con Optimum y la cuantizacion dinamica a int8 con ONNX Runtime; segun la model card, no hubo reentrenamiento de los pesos. El modelo original se describe en el articulo *MTet: Multi-domain Translation for English and Vietnamese* (arXiv:2210.05610), aunque los detalles de composicion del dataset, numero de tokens y tecnicas de ajuste no estan disponibles en la informacion proporcionada.

## Capacidades
- Traduccion bidireccional ingles-vietnamita: el prefijo `en: ` indica ingles a vietnamita y `vi: ` indica vietnamita a ingles.
- Generacion de texto de tipo text2text para frases y parrafos.
- La salida incluye el prefijo del idioma destino al inicio, que debe retirarse al mostrar el resultado.
- Ejecucion local sin conexion a internet mediante Transformers.js y ONNX Runtime.
- Capacidad multilingue limitada a los dos idiomas soportados (en, vi).
- No se mencionan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Traduccion en aplicaciones educativas sin conexion: integracion en la funcion de consulta de palabras de ClassCanvas para traducir frases y parrafos en el dispositivo, sin depender de servicios en la nube.
- Diccionario ingles-vietnamita offline: el modelo puede traducir consultas individuales o frases cortas como apoyo a estudiantes y docentes en entornos con conectividad limitada.
- Traduccion de material didactico: conversion de instrucciones y textos cortos en ingles a vietnamita para su incorporacion en contenidos de clase.
- Integracion en el navegador con Transformers.js: despliegue en aplicaciones web que necesitan inferencia local con un paquete de aproximadamente 0,3 GB.
- Evaluacion de modelos T5 en formato ONNX: uso como referencia para probar el flujo de conversion Optimum, cuantizacion int8 y ejecucion con ONNX Runtime.
- Sistemas de bajo consumo en el dispositivo: escenarios en los que no es viable mantener un servidor de traduccion dedicado y se requiere una solucion embebida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de aproximadamente 0,3 GB, lo que sugiere requisitos moderados en CPU o GPU, aunque no se indican cifras exactas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Transformers.js con ONNX Runtime, segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bccaibang/envit5-translation-onnx | no disponible | no disponible | no disponible | openrail | Hugging Face, formato ONNX |
| VietAI/envit5-translation | no disponible | no disponible | no disponible | openrail | Hugging Face, modelo base original |
| Otras alternativas de traduccion en-v i | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificado en la informacion disponible es el modelo base VietAI/envit5-translation, del que este paquete deriva sin reentrenamiento.

## Limitaciones y advertencias
- Los detalles de sesgos conocidos no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion en traduccion: no se proporcionan datos especificos; la model card recomienda traducir frase por frase para obtener la mejor calidad.
- La salida incluye el prefijo del idioma destino al inicio, que debe eliminarse antes de mostrar el resultado.
- La licencia OpenRAIL incluye restricciones de uso responsable: no se permite el uso para fines daninos, ilegales, fraudulentos o discriminatorios; al redistribuir hay que mantener la licencia y las condiciones.
- No se especifican limitaciones de longitud de contexto en la informacion disponible.
- La cuantizacion int8 puede afectar a la calidad respecto al modelo base, aunque no se aportan metricas comparativas.
- El modelo esta destinado a la traduccion en y desde vietnamita; no se documenta soporte para otros idiomas.

## Enlaces
- Hugging Face: https://huggingface.co/bccaibang/envit5-translation-onnx
- Modelo base: https://huggingface.co/VietAI/envit5-translation
- Articulo MTet: https://arxiv.org/abs/2210.05610
