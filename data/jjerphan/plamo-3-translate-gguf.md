# jjerphan/plamo-3-translate-gguf

## Resumen

PLaMo 3 Translate 2B es un modelo de traduccion automatica neuronal desarrollado por Preferred Networks (PFN) bajo la familia PLaMo. Con 2.878.595.584 parametros (aproximadamente 2,9 mil millones), esta especializado en traduccion entre cinco idiomas: frances, ingles, ruso, espanol y aleman. La version aqui documentada es una cuantizacion GGUF publicada por el usuario jjerphan, que anade una matriz de importancia (imatrix) calculada especificamente sobre los prompts de Tolka, un interprete de voz offline para telefonos.

La relevancia de esta ficha radica en que se trata de una cuantizacion optimizada para un caso de uso concreto: la traduccion en dispositivo movil sin conexion. Frente a los ficheros GGUF oficiales de PFN, esta version reduce el tamano de los ficheros manteniendo puntuaciones chrF practicamente identicas, lo que la hace atractiva para despliegues con recursos limitados.

El modelo base emplea una arquitectura transformer y esta disenado exclusivamente para traduccion, no como modelo de proposito general. Su ventana de contexto, regimen de entrenamiento y composicion del dataset no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 2.878.595.584 (aprox. 2,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K (con imatrix), Q3_K_M (con imatrix); BF16 disponible como paso intermedio de conversion |
| Idiomas soportados | Frances (fr), ingles (en), ruso (ru), espanol (es), aleman (de) |
| Licencia | PLaMo Community License (uso personal y no comercial gratuito) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base pfnet/plamo-3-translate-2b mas alla de que se trata de un transformer con 2,9 mil millones de parametros. No se especifican el numero de capas, la dimension oculta, el numero de cabezas de atencion ni la longitud de contexto. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion de esta version GGUF. Se genero con llama.cpp en el commit b12387 (a956a852c), el mismo contra el que se compila el motor de Tolka. El flujo fue: conversion a BF16 con convert_hf_to_gguf.py, calculo de la matriz de importancia con llama-imatrix sobre un fichero de calibracion de 1600 prompts (unos 150.000 tokens), y cuantizacion final con llama-quantize usando dicha imatrix. Los prompts de calibracion son exactamente los que construye Tolka, en formato PFML3, cubriendo las 20 direcciones de traduccion entre los cinco idiomas, con el ruso ponderado al doble. Aproximadamente el 30% de los prompts incluyen una frase anterior como contexto. Las frases provienen de los splits dev y train de FLEURS (google/fleurs), sin solapamiento con el split de test usado para las puntuaciones.

## Capacidades

- Traduccion automatica entre los cinco idiomas soportados (fr, en, ru, es, de), en las 20 direcciones posibles.
- Traduccion con contexto conversacional: los prompts pueden incluir una frase previa como referencia, lo que permite coherencia en dialogos multi-turno.
- Formato de prompt especifico PFML3, propio de la familia PLaMo.
- Ejecucion en llama.cpp, lo que habilita inferencia en CPU y en dispositivos con recursos limitados.
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere integracion con infraestructuras de servicio estandar.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Interpretacion de voz offline en telefonos: es el proposito original de Tolka. El modelo traduce en tiempo real entre los cinco idiomas sin conexion, gracias a su tamano reducido (1,1-1,4 GB cuantizado) y a la imatrix calibrada sobre los prompts reales de la aplicacion.
- Traduccion de conversaciones multi-turno: al aceptar una frase previa como contexto, mantiene coherencia en dialogos, util para chats de soporte o mensajeria entre hablantes de distintos idiomas.
- Traduccion embebida en aplicaciones de escritorio: con llama.cpp y un GGUF Q3_K_M de 1,4 GB, cabe en equipos sin GPU dedicada y permite traduccion local sin enviar datos a la nube.
- Procesamiento por lotes de documentos multilingues: para traduccion de correos, notas o textos cortos entre los cinco idiomas, con throughput aceptable en CPU.
- Prototipado de pipelines de traduccion: al estar en formato GGUF y ser compatible con endpoints, sirve para validar arquitecturas de servicio antes de escalar a modelos mayores.
- Traduccion en entornos con requisitos de privacidad: al ejecutarse localmente, evita la exposicion de contenido sensible a servicios externos, adecuado para sectores regulados.

## Benchmarks y rendimiento

Las puntuaciones publicadas son chrF sobre 50 frases del split de test de FLEURS, con la misma herramienta y frases que el README de Tolka (tools/eval). Las cifras son la media sobre seis direcciones entre frances, ingles y ruso, seis con espanol y ocho con aleman. Diferencias por debajo de medio punto se consideran ruido.

| Fichero | fr/en/ru | es | de | Tamano |
|---|---|---|---|---|
| pfnet Q3_K_M | 61,5 | 55,6 | 59,5 | 1496 MB |
| esta Q3_K_M-imat | 61,8 | 55,5 | 59,3 | 1427 MB |
| pfnet Q2_K | 61,1 | 54,6 | 58,9 | 1226 MB |
| esta Q2_K-imat | 61,1 | 55,0 | 58,8 | 1169 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con un modelo especializado exclusivamente en traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para Q2_K-imat y 1,5 GB para Q3_K_M-imat, incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en CPU pura.
- Cabe holgadamente en GPU consumer y en telefonos de gama media-alta, que es su destino original.
- Opciones de despliegue: llama.cpp (version b12387 o superior recomendada), y por extension Ollama u otros frontends basados en llama.cpp. No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| plamo-3-translate-2b (GGUF oficial PFN) | 2,9 mil M | No disponible | fr, en, ru, es, de | PLaMo Community License | GGUF |
| esta cuantizacion (jjerphan) | 2,9 mil M | No disponible | fr, en, ru, es, de | PLaMo Community License | GGUF con imatrix |
| Modelos de traduccion dedicados de 2-3 mil M (p. ej. NLLB-200 distilled) | Variable | Variable | Hasta 200 idiomas | CC-BY-NC u otras | Safetensors, GGUF via conversion |

La comparativa directa mas relevante es con los GGUF oficiales de PFN: esta version ofrece ficheros entre un 4 y un 5% mas pequenos con puntuaciones chrF equivalentes dentro del margen de ruido. Frente a alternativas multilingues de mayor cobertura como NLLB, este modelo cubre solo cinco idiomas pero esta optimizado para ellos con contexto conversacional. No se dispone de datos de rendimiento de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre FLEURS y datos no especificados, puede heredar sesgos de dichos corpus.
- Riesgo de alucinacion: en traduccion, el riesgo se manifiesta como omisiones, adiciones o traducciones inventadas, especialmente en frases largas o idiomas con menos representacion (ruso ponderado al doble en la calibracion sugiere menor calidad base).
- Limitaciones de contexto: la longitud de contexto no esta documentada; los prompts de calibracion usan 512 tokens, lo que sugiere un contexto moderado.
- Restricciones de licencia: la PLaMo Community License es gratuita para uso personal y no comercial; el uso comercial requiere consultar los terminos en el enlace de licencia.
- La cuantizacion Q2_K puede degradar la calidad en frases fuera de la distribucion de calibracion (los prompts de Tolka); para otros dominios conviene validar con Q3_K_M o superior.
- El modelo esta especializado exclusivamente en traduccion; no es adecuado para generacion libre, codigo ni razonamiento general.
- Solo cubre cinco idiomas; no soporta otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjerphan/plamo-3-translate-gguf
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- GGUF oficiales de PFN: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF
- Repositorio de Tolka: https://github.com/jjerphan/tolka
- Licencia PLaMo Community: https://huggingface.co/jjerphan/plamo-3-translate-gguf/blob/main/LICENSE/en
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
