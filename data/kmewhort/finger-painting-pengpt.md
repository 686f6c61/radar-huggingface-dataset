# kmewhort/finger-painting-pengpt

## Resumen

PenGPT es un modelo de transformer de dibujo orientado a la finalizacion de bocetos (sketch completion), distribuido en este repositorio de Hugging Face como espejo de compatibilidad de dos ficheros sin modificar del proyecto original greydanus/PenGPT. El modelo de dibujo cuenta con 54 millones de parametros empaquetados a 8 bits por peso en formato NumPy (`sketch.npz`), y se acompana de un codificador de texto (`siglip-text.npz`) derivado de SigLIP 2 So400m 224 de Google para condicionar el dibujo a una frase corta.

El modelo fue entrenado sobre diez fuentes de datos y seleccionado en el paso 16.500 de entrenamiento. Este repositorio contiene unicamente el subconjunto de dibujo del lanzamiento original: la escritura a mano y el trazado sobre fotos quedan fuera del flujo de trabajo del lienzo. Su relevancia es acotada: no es un modelo de lenguaje general, sino una pieza de un motor de dibujo interactivo ("Finger Painting") que completa trazos sobre un lienzo existente.

La licencia es Apache 2.0, heredada del proyecto upstream, y el repositorio ocupa 0,4 GB. No se proporciona informacion sobre idiomas soportados ni sobre el pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dibujo (PenGPT) con codificador de texto SigLIP 2 So400m 224 |
| Parametros totales | 54 millones (modelo de dibujo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits por peso (empaquetado en NumPy) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy (`.npz`): `sketch.npz` y `siglip-text.npz` |

## Arquitectura y entrenamiento

El componente principal es un transformer de dibujo de 54 millones de parametros empaquetado a ocho bits por peso, que genera continuaciones de trazos sobre un boceto existente. La condicion textual la aporta un codificador de texto empaquetado por PenGPT a partir de SigLIP 2 So400m 224 de Google, que permite condicionar el dibujo a una frase corta. El codificador de texto empaquetado es independiente del modelo de vision de 384 pixeles que se usa para reconocimiento.

El modelo de dibujo fue entrenado sobre diez fuentes de datos y se selecciono el checkpoint del paso 16.500. No se dispone de informacion sobre el numero total de tokens o muestras de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La generacion es una continuacion muestreada (sampled continuation), no determinista.

## Capacidades

- Finalizacion de bocetos: genera trazos adicionales sobre un dibujo existente en un lienzo.
- Condicionamiento por texto: usa una frase corta para orientar la continuacion del dibujo.
- Integracion en un motor interactivo: pensado para el flujo de "long-press a named drawing to request more strokes" en el motor Finger Painting.
- No soporta generacion de texto, codigo, matematicas ni vision general.
- No hay informacion sobre tool calling, function calling ni razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Completar bocetos interactivos en un lienzo: el modelo recibe el estado actual del dibujo y genera trazos de continuacion, util para herramientas de dibujo asistido donde el usuario pide "mas trazos" sobre un objeto nombrado.
- Condicionamiento por etiqueta textual: al pasar una frase corta al codificador SigLIP, el motor puede orientar la continuacion hacia el objeto nombrado, por ejemplo al completar un contorno etiquetado como "pajaro".
- Prototipado de motores de dibujo generativo: sirve como pieza de referencia para desarrolladores que quieran integrar un transformer de dibujo de 54 M de parametros en un pipeline propio usando los modulos de inferencia de PenGPT.
- Investigacion sobre continuacion de trazos: el checkpoint del paso 16.500 y el empaquetado a 8 bits permiten reproducir experimentos de generacion de bocetos con bajo coste de almacenamiento (0,4 GB).
- Analisis comparativo de sugerencias generadas frente a input humano: el modelo permite estudiar como se comporta una continuacion muestreada frente a trazos humanos, manteniendo la distincion entre sugerencia generada e input del participante.
- Integracion en el runtime Dreambox: el par de ficheros se descarga mediante `python -m engine.scripts.download_models --group completion` para su uso dentro del checkout de Finger Painting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 54 M de parametros a 8 bits por peso, el peso del modelo de dibujo ronda decenas de MB, pero no se especifica el consumo total del runtime.
- GPU recomendadas: no disponible; la model card menciona instrucciones de configuracion de GPU en el checkout de Finger Painting, sin detallar modelos concretos.
- Cabe en GPU consumer: no disponible; por tamano de parametros es plausible, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: modulos de inferencia de PenGPT (clases `Pen` y `Words`) en la revision `1f53c20efb2d652c7bba2e7ed80ccfcbdcb6c72c`; runtime Dreambox dentro del checkout de Finger Painting. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (transformers de dibujo o sketch completion) en la informacion disponible.

## Limitaciones y advertencias

- La finalizacion es una continuacion muestreada: puede no coincidir con la intencion del participante, repetir un contorno o arrastrar una etiqueta de objeto incorrecta.
- Es necesario preservar en el analisis posterior la distincion entre sugerencias generadas y input humano.
- Este repositorio solo contiene el subconjunto de dibujo: la escritura a mano y el trazado sobre fotos quedan fuera del flujo de trabajo del lienzo.
- El codificador de texto empaquetado es independiente del modelo de vision de 384 pixeles usado para reconocimiento; no debe confundirse con el.
- El runtime integrado Dreambox y los logs de experimentos requieren acceso al checkout del proyecto; no estan incluidos en este repositorio.
- No hay informacion sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- Los ficheros son un espejo de compatibilidad de dos ficheros upstream sin modificar; el credito del transformer de dibujo y del codigo de empaquetado corresponde a los autores de PenGPT.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kmewhort/finger-painting-pengpt
- PenGPT upstream (GitHub): https://github.com/greydanus/pengpt
- Release de modelos PenGPT: https://github.com/greydanus/pengpt/releases/tag/models-2026-11-16
- Checkout de Finger Painting: https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp
- SigLIP 2 So400m 224 (Google): https://huggingface.co/google/siglip2-so400m-patch14-224
