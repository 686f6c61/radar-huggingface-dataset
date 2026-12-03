# GhaythMahadin/femto-voca-arabic

## Resumen

femto-voca-arabic es un modelo de sintesis de voz (text-to-speech) para arabe estandar moderno (MSA, فصحى) desarrollado por GhaythMahadin, publicado bajo licencia Apache 2.0. Se trata de la variante de un dieciseisavo de tamano del modelo tiny-voca-arabic v2.1, con tan solo 282.587 parametros, lo que lo situa entre los modelos TTS mas pequenos publicados para este idioma. Convierte texto en audio de 24 kHz e incluye el generador de forma de onda completo, sin vocoder neuronal separado.

El modelo deriva de la arquitectura y el codigo de entrenamiento de tiny-voca, creado por Muhammed Nazeem, pero ha sido entrenado desde cero sobre datos de arabe, sin reutilizar pesos del modelo original. Conserva las ocho voces (cuatro estilos: assistant, news, story y promo, con una voz femenina y otra masculina en cada uno) y es un reemplazo directo de tiny-voca-arabic v2.1: mismos formatos de entrada, salida y orden de voces.

Su relevancia radica en la eficiencia: funciona en CPU a aproximadamente 370 veces el tiempo real con cuatro hilos en ONNX Runtime, lo que lo hace apto para despliegues en dispositivos sin GPU, entornos embebidos y aplicaciones de bajo consumo. A pesar del recorte de tamano, mantiene una tasa de error de caracteres (CER) muy proxima a la de su hermano mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo tiny-voca (prediccion de duraciones, pausas, tono, sonoridad y energia; sintetizador fuente-filtro para la forma de onda, sin vocoder neuronal) |
| Parametros totales | 282.587 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors PyTorch de 1,2 MB y ONNX de 4,4 MB) |
| Idiomas soportados | arabe (ar), arabe estandar moderno (MSA) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces | 8 (4 estilos x 2 generos) |
| Anchura de capas (canales / feed-forward / predictor) | 48 / 144 / 32 |
| Entrenamiento | desde cero sobre oddadmix/tiny-voca-arabic-v2.1-dataset |

## Arquitectura y entrenamiento

La arquitectura replica la de tiny-voca con capas mas estrechas: 48 canales, 144 unidades en la capa feed-forward y 32 en el predictor, frente a 192/640/128 del modelo v2.1. El mismo numero de capas. El pipeline de sintesis procesa el texto mediante normalizacion de numeros a palabras en MSA, diacritizacion con CATT, un fonemizador basado en reglas de 49 simbolos para arabe estandar moderno y, finalmente, la red tiny-voca predice duraciones, pausas, tono, sonoridad y energia. La forma de onda se genera con un sintetizador fuente-filtro, sin vocoder neuronal independiente.

El entrenamiento se realizo desde cero sobre el dataset oddadmix/tiny-voca-arabic-v2.1-dataset, empleando la misma receta que tiny-voca-arabic v2.1. No se reutilizaron pesos del modelo original. No se dispone de informacion detallada sobre el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en TTS). El modelo se distribuye tanto en safetensors (para PyTorch) como en ONNX (para inferencia en CPU con onnxruntime).

## Capacidades

- Sintesis de voz a partir de texto en arabe estandar moderno (MSA), con salida de audio a 24 kHz.
- Ocho voces predefinidas: cuatro estilos (assistant, news, story, promo) con una voz femenina y otra masculina cada uno.
- Normalizacion de numeros leidos como palabras en MSA.
- Diacritizacion automatica mediante CATT.
- Fonemizacion basada en reglas para MSA (49 simbolos).
- Generacion de prosodia: duraciones, pausas, tono, sonoridad y energia.
- Inferencia en CPU sin GPU, con onnxruntime, a aproximadamente 370x tiempo real con cuatro hilos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Lectura de noticias y boletines: el estilo news (voces nf2 y nm2) permite generar locuciones de actualidad con prosodia adecuada para contenido informativo, usando la sintesis en CPU para servidores de bajo coste.
- Asistentes de voz para dispositivos embebidos: el modelo cabe en 4,4 MB en ONNX y funciona a 370x tiempo real en cuatro hilos de CPU, lo que lo hace viable en Raspberry Pi, routers o electrodomesticos conectados sin GPU.
- Audiolibros y narracion de cuentos: el estilo story (sf1 y sm3) esta pensado para narracion, con duraciones proximas a las grabaciones originales (0,94-0,96 de ratio en las voces mas rapidas).
- Anuncios y promociones: el estilo promo (pf4 y pm2) permite generar mensajes publicitarios con entonacion mas enfatica.
- Accesibilidad para personas con discapacidad visual: lectura de textos en arabe en aplicaciones de lectores de pantalla, con bajo consumo de recursos y latencia reducida.
- Generacion de contenido educativo: conversion de materiales didacticos en arabe a audio para plataformas de aprendizaje, con multiples voces para alternar narradores.
- Integracion en pipelines de CI/CD o pruebas automatizadas: su tamano minimo y su naturaleza determinista facilitan la generacion de audio de prueba en entornos sin GPU.

## Benchmarks y rendimiento

Los datos de evaluacion publicados en la model card se basan en transcripciones con Whisper large-v3 del audio generado frente al texto de entrada (sin diacriticos ni puntuacion). Se usaron 25 frases de validacion, 25 de test y 8 frases nuevas por voz, las mismas que para v2.1. La tasa de error de caracteres (CER) se presenta con la CER de las grabaciones originales entre parentesis.

| Voz | Validacion | Test | Frases nuevas |
|---|---|---|---|
| a000 (assistant F) | 0,4% (0,6%) | 1,6% (1,8%) | 0,5% |
| am6 (assistant M) | 0,4% (0,5%) | 0,3% (0,2%) | 0,2% |
| nf2 (news F) | 0,8% (1,7%) | 3,0% (3,5%) | 1,9% |
| nm2 (news M) | 0,4% (0,5%) | 1,0% (1,0%) | 1,1% |
| sf1 (story F) | 0,4% (0,3%) | 0,4% (0,5%) | 0,3% |
| sm3 (story M) | 0,4% (0,5%) | 0,3% (0,3%) | 0,0% |
| pf4 (promo F) | 2,3% (2,5%) | 1,8% (2,0%) | 0,3% |
| pm2 (promo M) | 1,0% (0,9%) | 1,3% (1,5%) | 0,6% |

Comparativa directa con tiny-voca-arabic v2.1:

| Metrica | femto-voca-arabic | tiny-voca-arabic v2.1 |
|---|---|---|
| Parametros | 282.587 | 4.534.411 |
| Velocidad en CPU (4 hilos, ONNX) | ~370x tiempo real | ~200x tiempo real |
| CER validacion / test / nuevas | 0,8% / 1,2% / 0,6% | 0,8% / 1,1% / 0,5% |
| Calidad DNSMOS P.808 (40 muestras) | 3,63 | 3,76 |

Todas las voces quedan a menos de 0,8 puntos de CER respecto a v2.1. La mayor diferencia se da en nm2 con frases nuevas (0,3% a 1,1%). Las duraciones generadas estan dentro del 7% de las grabaciones originales en todas las voces.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX ocupa 4,4 MB y el PyTorch 1,2 MB, por lo que la memoria necesaria es minima (unos pocos MB en RAM).
- GPU recomendadas: no son necesarias. Cualquier CPU moderna es suficiente; no se han publicado pruebas en GPU.
- Cabe en cualquier GPU consumer, pero no es su caso de uso objetivo; esta disenado para CPU.
- Opciones de despliegue: onnxruntime (recomendado, con numpy, soundfile y tqdm), PyTorch con safetensors, y el repositorio original tiny-voca (github.com/n4ze3m/tiny-voca).
- Latencia y throughput: aproximadamente 370x tiempo real con cuatro hilos de CPU en ONNX Runtime, lo que implica que un audio de 10 segundos se genera en torno a 27 milisegundos de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Velocidad CPU | CER (test) | Disponibilidad |
|---|---|---|---|---|---|---|
| femto-voca-arabic | 282.587 | arabe (MSA) | Apache 2.0 | ~370x tiempo real | 1,2% (media) | Hugging Face |
| tiny-voca-arabic v2.1 | 4.534.411 | arabe (MSA) | Apache 2.0 | ~200x tiempo real | 1,1% (media) | Hugging Face |
| pico-voca-arabic | 0,56M (segun model card) | arabe (MSA) | Apache 2.0 | no disponible | no disponible | Hugging Face |
| nano-voca-arabic | 1,2M | arabe (MSA) | Apache 2.0 | no disponible | no disponible | Hugging Face |

La familia voca-arabic (atto, femto, pico, nano, micro, tiny) cubre un espectro de tamanos desde 0,14M hasta 4,5M de parametros, todos con la misma receta y dataset. femto-voca-arabic se situa como la segunda variante mas pequena, con un equilibrio entre velocidad y calidad proximo al modelo completo.

## Limitaciones y advertencias

- Solo soporta arabe estandar moderno (MSA); no cubre dialectos arabes regionales ni otros idiomas.
- La calidad de sintesis (DNSMOS 3,63) es ligeramente inferior a la de tiny-voca-arabic v2.1 (3,76), lo que puede ser perceptible en aplicaciones que exijan alta fidelidad.
- La voz nf2 (news femenina) presenta una CER de test del 3,0%, la mas alta del conjunto, lo que indica mayor propension a errores de pronunciacion en ese estilo.
- Al ser un modelo entrenado desde cero con un dataset limitado, puede presentar artefactos en textos con vocabulario poco frecuente, nombres propios o terminologia tecnica.
- No se han publicado datos sobre sesgos de genero, dialectales o de otro tipo; el uso de voces femeninas y masculinas esta predefinido y no es configurable mas alla de las ocho opciones.
- Riesgo de alucinacion no aplica en el sentido de los modelos de lenguaje, pero si puede generar pronunciaciones incorrectas o prosodia inadecuada en textos fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia del dataset de entrenamiento para asegurar el cumplimiento de derechos.
- No dispone de soporte para SSML avanzado, control fino de prosodia ni clonacion de voz.
- El modelo se publico con 0 descargas y 1 like en el momento de la consulta, por lo que su validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/femto-voca-arabic
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/oddadmix/femto-voca-arabic
- Dataset: https://huggingface.co/datasets/oddadmix/tiny-voca-arabic-v2.1-dataset
- Modelo tiny-voca-arabic v2.1: https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1
- Modelo pico-voca-arabic: https://huggingface.co/oddadmix/pico-voca-arabic
- Modelo nano-voca-arabic: https://huggingface.co/oddadmix/nano-voca-arabic
- Modelo micro-voca-arabic: https://huggingface.co/oddadmix/micro-voca-arabic
- Modelo atto-voca-arabic: https://huggingface.co/oddadmix/atto-voca-arabic
- tiny-voca original: https://huggingface.co/n4ze3m/tiny-voca
- Repositorio tiny-voca: https://github.com/n4ze3m/tiny-voca
- CATT (diacritizacion): https://github.com/abjadai/catt
