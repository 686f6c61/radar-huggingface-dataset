# cstr/nuqta-arabic-ocr-08b-crispembed-gguf

## Resumen

Nuqta Arabic OCR 0.8B for CrispEmbed es una cuantizacion experimental en formato GGUF del modelo SalahALHaismawi/Nuqta-Arabic-OCR-0.8B, un modelo de reconocimiento optico de caracteres (OCR) especializado en arabe. El modelo original es un fine-tuning de Qwen3.5 realizado por Salah Alhaismawi, y esta variante ha sido generada por el usuario cstr (CrispEmbed), que convirtio el checkpoint BF16 a GGUF, excluyo la cabeza de prediccion multi-token y aplico overrides de precision mixta en tensores concretos.

El modelo cuenta con 889.691.200 parametros (aproximadamente 0,89B) y su peso principal es la extraccion de texto arabe a partir de imagenes, incluyendo tanto el decodificador como los pesos de vision empaquetados en el mismo fichero. La relevancia de esta publicacion radica en que ofrece una opcion ligera y ejecutable en CPU para pipelines de OCR en arabe, un idioma con menor cobertura de herramientas OCR de calidad que el ingles o el castellano.

Se trata de un artefacto marcadamente experimental: requiere un loader especifico de CrispEmbed y el tokenizador `nuqta-08b-tokenizer.json` en el mismo directorio, y el propio autor advierte de que los saltos de linea, el orden de lectura y la precision de los tensores intermedios deben considerarse experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3.5) con modulo de vision; no se detalla en la model card |
| Parametros totales | 889.691.200 (~0,89B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con overrides de precision mixta por tensor (niveles concretos no disponibles) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decoder y pesos de vision conjuntos); tamano del repo 1,5 GB |

## Arquitectura y entrenamiento

El modelo base es SalahALHaismawi/Nuqta-Arabic-OCR-0.8B, un fine-tuning de Qwen3.5 orientado a OCR en arabe. Segun la model card, el checkpoint principal esta en BF16 e incluye una cabeza de prediccion multi-token (MTP), que CrispEmbed elimino durante la conversion a GGUF. La arquitectura subyacente de Qwen3.5 no se describe en detalle en la informacion disponible, aunque se trata de un transformer con componente de vision para procesar imagenes.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre el uso de RLHF o DPO. La conversion a GGUF aplica overrides de precision mixta en tensores seleccionados, lo que sugiere una cuantizacion por capas mas agresiva en unas partes que en otras, pero los niveles exactos no estan documentados. El tokenizador se mantiene sin modificar respecto al modelo original.

## Capacidades

- Reconocimiento optico de caracteres en arabe a partir de imagenes (la card menciona pruebas con entradas PNG acotadas).
- Procesamiento conjunto de vision y decodificacion de texto: los pesos de vision y del decoder estan empaquetados en el mismo fichero GGUF.
- Extraccion de texto con saltos de linea y orden de lectura, si bien ambos se marcan como experimentales.
- Capacidades multilingues limitadas al arabe (tag de idioma `ar`).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos arabes historicos o administrativos: el modelo puede procesar imagenes escaneadas de textos en arabe para convertirlos en texto plano, aprovechando su tamano reducido para ejecutarse en CPU en entornos sin GPU.
- Extraccion de datos de formularios y facturas en arabe: integrable en un pipeline de preprocesado que alimente un sistema de gestion documental, dado que el modelo acepta imagenes PNG como entrada.
- Archivado y busqueda de prensa arabe: conversion de recortes o paginas de periodico a texto indexable para motores de busqueda documental.
- Automatizacion de entrada de datos en entornos con recursos limitados: su condicion de modelo cuantizado en GGUF permite desplegarlo en servidores modestos o incluso en estaciones de trabajo sin GPU.
- Procesado por lotes en pipelines de CI/CD documentales: al estar en un unico fichero GGUF con tokenizador asociado, puede orquestarse en tareas periodicas de extraccion de texto de repositorios de imagenes.
- Investigacion en OCR arabe de bajo coste: como punto de partida para experimentos de post-procesado, correccion de orden de lectura o comparacion de cuantizaciones, aunque con la advertencia de que el loader de CrispEmbed es experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona "reference parity tests" con entradas PNG acotadas, sin cifras de exactitud, CER, WER ni comparaciones con otros modelos.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 1,5 GB, por lo que se recomienda al menos 2 GB libres para el fichero GGUF y el tokenizador.
- VRAM estimada para inferencia: no disponible de forma explicita; con ~0,89B parametros y cuantizacion mixta en GGUF, el modelo esta disenado para ejecucion en CPU.
- GPU recomendadas: no disponible. La model card se refiere explicitamente a "quantizations of experimental CPU", lo que indica un enfoque orientado a CPU.
- Cabe en GPU de consumo: probablemente si, dado su tamano inferior a 1B parametros, pero no hay confirmacion en la informacion disponible sobre compatibilidad con backends CUDA.
- Opciones de despliegue: requiere el loader experimental de CrispEmbed y el fichero `nuqta-08b-tokenizer.json` en el mismo directorio. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cstr/nuqta-arabic-ocr-08b-crispembed-gguf | ~0,89B | no disponible | Apache 2.0 | GGUF (CrispEmbed) | Experimental, solo arabe |
| SalahALHaismawi/Nuqta-Arabic-OCR-0.8B | ~0,89B | no disponible | no disponible en esta ficha | BF16 (checkpoint original) | Modelo base del anterior |
| Alternativas OCR arabes | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto experimental: requiere el loader especifico de CrispEmbed, distinto de los cargadores GGUF estandar (no se ha verificado compatibilidad con llama.cpp u otros).
- Necesita el fichero `nuqta-08b-tokenizer.json` colocado en el mismo directorio que los pesos.
- Los saltos de linea y el orden de lectura se marcan explicitamente como experimentales, lo que afecta a la calidad del texto extraido en documentos complejos.
- La precision de los tensores intermedios es experimental debido a los overrides de precision mixta.
- Solo cubre arabe; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion y de errores de transcripcion: no se han publicado metricas de exactitud, por lo que no es posible cuantificar la fiabilidad en produccion.
- Sesgos: no disponibles; no hay informacion sobre el dataset de fine-tuning ni sobre dominios de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un loader experimental anade riesgo operativo.
- Cero descargas y cero likes en el momento de la consulta, lo que sugiere un artefacto sin validacion comunitaria significativa.

## Enlaces

- Repositorio del modelo: https://huggingface.co/cstr/nuqta-arabic-ocr-08b-crispembed-gguf
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Checkpoint concreto usado como referencia: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B/tree/a82bd43ace70f6bc3139a65e671541b6245a7ca6
