# Allinsama/Zyphra__ZONOS3-Mini

## Resumen

ZONOS3-Mini es un modelo de sintesis de voz (text-to-speech) compacto y de codigo abierto desarrollado por Zyphra. Con solo 100 millones de parametros activos, ofrece sintesis de habla natural y clonacion de voz de alta fidelidad, y puede ejecutarse en tiempo real en telefonos, portatiles y directamente en el navegador mediante WebGPU.

El modelo destaca por su soporte de 43 idiomas y por un control granular sobre la locucion: permite clonar una voz a partir de una muestra de audio, disenar personajes ajustando edad, acento y textura vocal, y modular emocion, ritmo y entonacion palabra por palabra. Los pesos se publican bajo licencia Apache 2.0.

Este repositorio (Allinsama/Zyphra__ZONOS3-Mini) es una replica del modelo oficial de Zyphra, que incluye pesos en safetensors y GGUF, y acompania el lanzamiento descrito en su blog y en el articulo arXiv 2611.16525.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | 100 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye pesos en GGUF) |
| Idiomas soportados | 43 idiomas: en, fr, es, de, it, pt, nl, pl, ru, sv, tr, uk, cs, da, fi, el, hu, no, ro, sk, bg, zh, ja, ko, ar, he, vi, id, th, tl, ms, ka, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Libreria | zonos3 (tambien compatible con transformers) |
| Tamano del repositorio | 32,6 GB |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura ni del proceso de entrenamiento en la informacion disponible. La model card solo indica que el modelo cuenta con 100 millones de parametros activos y que se expone en la libreria `zonos3` y en Transformers mediante la clase `Zonos3MiniForConditionalGeneration`.

Se sabe que el procesador incluye una etapa de normalizacion de texto con la libreria `zyphra_textnorm`, dependiente del idioma, que convierte numeros, fechas, divisas y unidades a su forma hablada antes de la sintesis. El checkpoint oficial incorpora 27 voces predefinidas (`voices/<Nombre>.safetensors`), cada una con los codigos de un clip de referencia. No hay informacion disponible sobre volumen de datos de entrenamiento, composicion del dataset ni tecnicas de ajuste (RLHF, DPO, etc.).

## Capacidades

- Sintesis de voz (text-to-speech) natural a partir de texto normalizado.
- Clonacion de voz zero-shot a partir de una muestra de audio.
- Diseno de voz/ personaje ajustando edad, acento y textura vocal.
- Control granular de emocion, ritmo y entonacion, incluso palabra a palabra.
- Soporte multilingue en 43 idiomas de Europa, Oriente Medio, Asia Oriental, Sudeste Asiatico y Asia del Sur.
- Normalizacion automatica de texto hablado (numeros, fechas, divisas, unidades) mediante `zyphra_textnorm`.
- Ejecucion en el navegador con WebGPU (Zonos Voice Studio y version Lite).
- Compatibilidad con la libreria `zonos3` y con Transformers.
- No se menciona soporte de tool calling, agentes ni vision.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede generar habla en tiempo real en telefonos y portatiles gracias a sus 100 millones de parametros activos, adecuado para aplicaciones de movil sin GPU dedicada.
- Clonacion de voz para audiolibros y narracion: a partir de una muestra de audio se puede clonar una voz concreta y aplicar control de emocion, ritmo y enfasis palabra por palabra.
- Doblaje multilingue: al soportar 43 idiomas, un mismo guion puede sintetizarse en distintos idiomas manteniendo el timbre mediante la voz clonada.
- Prototipado de voces para videojuegos: el diseno de personajes ajustando edad, acento y textura vocal permite crear voces de personajes antes de contratar locutores.
- Atencion al cliente automatizada: integracion en IVR o bots de voz con locuciones naturales y consistentes en multiples idiomas.
- Narracion de accesibilidad: lectura en voz alta de contenido web o documentos en el navegador mediante WebGPU, sin instalar software ni servidores.
- Generacion de audio para contenido educativo: conversion de articulos y apuntes a formato audio con normalizacion correcta de numeros, fechas y divisas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo esta disenado para ejecutarse en tiempo real en telefonos, portatiles y navegadores con WebGPU, segun la model card.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Si cabe en GPU de consumo: la model card indica que funciona en portatiles y telefono, pero no especifica modelos concretos.
- Opciones de despliegue: WebGPU para navegador (Zonos Voice Studio y Lite), libreria `zonos3`, Transformers, GGUF y Zyphra Cloud (hosting gestionado).
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 32,6 GB, lo que no debe interpretarse como requisito de VRAM (el recuento de parametros no esta verificado).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado informacion al respecto.
- Riesgo de alucinacion: no aplica de la misma forma que en modelos de texto, pero no hay evaluaciones publicadas sobre calidad de sintesis.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto; se soportan 43 idiomas, pero no se detalla rendimiento por idioma.
- Restricciones de licencia: los pesos se liberan bajo Apache 2.0, lo que permite uso comercial con atribucion; conviene consultar los terminos del repositorio oficial.
- El modelo requiere normalizacion previa del texto con `zyphra_textnorm` para leer numeros, fechas y divisas correctamente.
- Repositorio de terceros (Allinsama): es una copia del modelo oficial de Zyphra; para uso en produccion se recomienda emplear el repositorio oficial `Zyphra/ZONOS3-Mini`.
- La clonacion de voz puede tener implicaciones legales y eticas; asegurese de contar con consentimiento del propietario de la voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Allinsama/Zyphra__ZONOS3-Mini
- Repositorio oficial: https://huggingface.co/Zyphra/ZONOS3-Mini
- Articulo arXiv: https://arxiv.org/abs/2611.16525
- GitHub: https://github.com/Zyphra/ZONOS3-Mini
- Blog de Zyphra: https://www.zyphra.com/our-work/zonos3-mini
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- Zonos Voice Studio (WebGPU): https://zyphra.com/zonos3-mini/localplayground#cast
- Zonos Voice Studio Lite: https://zyphra.com/zonos3-mini/localplayground/lite
- Libreria de normalizacion de texto: https://pypi.org/project/zyphra-textnorm/
- Listado de voces: https://huggingface.co/Zyphra/ZONOS3-Mini/blob/main/voices/voices.json
- Discord: https://discord.gg/gTW9JwST8q
