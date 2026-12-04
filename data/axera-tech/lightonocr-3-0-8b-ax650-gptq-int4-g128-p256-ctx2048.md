# AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int4-G128-P256-CTX2048

## Resumen

LightOnOCR-3-0.8B-AX650-GPTQ-Int4-G128-P256-CTX2048 es un artefacto de pesos publicado por AXERA-TECH para ejecutar el modelo de OCR LightOnOCR-3 (0,8 mil millones de parametros) sobre el SoC de inferencia AX650 de Axera Semiconductor. Se trata de una cuantizacion GPTQ de 4 bits con grupos de 128 y empaquetado P256, con una ventana de contexto declarada de 2048 tokens, pensada para desplegar OCR de forma local en hardware de borde en lugar de en GPU de servidor.

El modelo base LightOnOCR-3 es un modelo especializado en reconocimiento optico de caracteres y comprension de documentos, y esta version concreta no es un modelo entrenado desde cero por Axera, sino una conversion de pesos para su NPU. La relevancia actual reside en que permite llevar OCR de calidad a dispositivos de bajo consumo y sin conectividad, un escenario habitual en digitalizacion de documentos, industria y automocion.

La informacion publicada es muy escasa: la model card apenas contiene la licencia Apache 2.0, sin descripcion de arquitectura, datos de entrenamiento ni resultados. Todo lo que no aparece explicitamente en la informacion disponible se marca como tal en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de OCR LightOnOCR-3; detalles no publicados en la model card) |
| Parametros totales | 0,8 mil millones (segun el identificador del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (segun el identificador del modelo) |
| Tipos de cuantizacion | GPTQ Int4, grupos de 128, empaquetado P256 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (cuantizacion GPTQ para el SoC AX650; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base LightOnOCR-3 en la model card disponible. Por el identificador y la naturaleza del artefacto, se trata de un modelo de 0,8 mil millones de parametros orientado a OCR, convertido a GPTQ de 4 bits con cuantizacion por grupos de 128 y empaquetado P256 para su ejecucion en el SoC AX650 de Axera. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el despliegue: la cuantizacion a 4 bits con grupos de 128 reduce el peso del modelo y el empaquetado P256 lo adapta al formato nativo de la NPU AX650, lo que permite inferencia de OCR en un SoC de borde. No se dispone de informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones del modelo base.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, segun la naturaleza del modelo base LightOnOCR-3.
- Procesamiento de documentos con una ventana de contexto de 2048 tokens.
- Ejecucion en hardware de borde mediante el SoC AX650 de Axera.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, vision adicional, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalizacion de documentos en dispositivo: el modelo puede ejecutarse sobre el SoC AX650 para extraer texto de facturas, albaranes y formularios sin enviar imagenes a la nube, lo que es adecuado por su tamano reducido y su cuantizacion a 4 bits.
- Lectura de matriculas y senalizacion en sistemas de vision para automocion: el AX650 esta orientado a mercados de camara frontal inteligente y monitorizacion de conductor, y un OCR de 0,8 B cabe en ese presupuesto de computo.
- Procesamiento de documentos en industria y logistica: lectura de etiquetas, codigos y hojas de ruta en entornos sin conectividad, aprovechando la inferencia local del SoC.
- Escaneo de documentos en dispositivos de consumo: la cuantizacion Int4 con grupos de 128 reduce el espacio de almacenamiento y la memoria necesarios, lo que permite integrar OCR en hardware de bajo coste.
- Preprocesado de pipelines documentales: extraccion de texto en el borde antes de enviar solo el texto a un servicio central, reduciendo ancho de banda y exposicion de datos.
- Archivado y busqueda de documentos historicos: conversion de imagenes escaneadas a texto en lotes sobre hardware AX650, con contexto de 2048 tokens suficiente para paginas individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC AX650 de Axera Semiconductor, no GPU convencional.
- VRAM estimada: no disponible; al ser un modelo de 0,8 B en Int4, el peso de los parametros ronda los 0,4 GB en teoria, aunque no se confirma en la informacion disponible.
- GPU recomendadas: no disponible; el artefacto esta empaquetado para la NPU AX650.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato GPTQ P256 esta orientado al SoC, no a llama.cpp ni a GPUs de escritorio.
- Opciones de despliegue: SDK de Axera para el AX650; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con otras alternativas de OCR.

## Limitaciones y advertencias

- La model card no documenta arquitectura, datos de entrenamiento ni evaluacion; la ficha se basa en el identificador del modelo y en la informacion del fabricante del SoC.
- El artefacto esta empaquetado para el SoC AX650; no es directamente utilizable en GPU estandar ni en frameworks como transformers sin conversion adicional.
- La cuantizacion Int4 puede degradar la precision del OCR en documentos con ruido, baja resolucion o tipografias complejas; no se han publicado mediciones al respecto.
- No se declaran idiomas soportados, por lo que no puede confirmarse el rendimiento en castellano ni en otros idiomas.
- La ventana de contexto de 2048 tokens limita el procesamiento a documentos o paginas de tamano moderado.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base LightOnOCR-3 y del SDK de Axera antes de desplegar en produccion.

## Enlaces

- [Hugging Face: AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int4-G128-P256-CTX2048](https://huggingface.co/AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int4-G128-P256-CTX2048)
- [Axera Semiconductor (sitio oficial)](https://axera-tech.com/en)
- [Axera M57, SoC de inferencia AI](https://www.axera-tech.com/en/product/2826.html)
