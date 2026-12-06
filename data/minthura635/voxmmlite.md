# minthura635/voxmmlite

## Resumen

VoxCPM2-Burmese-Light es un modelo de texto a voz (TTS) derivado de VoxCPM2, la base TTS de OpenBMB, adaptado por el desarrollador independiente minthura635 para cubrir exclusivamente birmano (my-MM) e ingles (en). El modelo parte de los pesos originales multilingues y poda el vocabulario eliminando 28.930 tokens chinos y de otros idiomas, conservando intactos los tokens de bytes UTF-8 del birmano y los tokens BPE del ingles. Con 2.230.739.520 parametros (unos 2,23 mil millones) y un repositorio de 4,8 GB en safetensors, se posiciona como una alternativa ligera para sintesis de voz en un idioma con escasa cobertura en el ecosistema TTS abierto.

La propuesta central es la eficiencia: mediante cuantizacion dinamica INT8 en memoria, el modelo reduce su huella de 10,5 GB a aproximadamente 3,5 GB de RAM o VRAM, lo que permite ejecutarlo en Macs con Apple Silicon (M1 a M4), GPUs NVIDIA de 4 a 6 GB e incluso servidores Ubuntu sin GPU. Genera audio a 48 kHz, una tasa propia de entornos de estudio, y anade una funcion de bloqueo de identidad de hablante (auto voice-lock) para mantener la consistencia de la voz a lo largo de varias frases, orientada a audiolibros y relatos cortos.

Es relevante ahora porque el birmano esta practicamente ausente de los modelos TTS abiertos de gran tamano, y esta variante demuestra que se puede recortar un modelo fundacional multilingue para un par de idiomas concretos sin perder cobertura, a un coste de hardware muy bajo y con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de sintesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de VoxCPM2, libreria voxcpm) |
| Parametros totales | 2.230.739.520 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica en memoria (mencionada en la model card); otras no disponibles |
| Idiomas soportados | birmano (my), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base VoxCPM2 (tipo de transformer, mecanismo de atencion ni modulos de decodificacion acustica). Lo que si se documenta es el proceso de adaptacion: se partio de los pesos de VoxCPM2 y se podo el vocabulario eliminando 28.930 tokens correspondientes al chino y a otros idiomas multilingues, manteniendo el 100 % de los tokens de bytes UTF-8 del birmano y los tokens BPE del ingles. Esta poda reduce el tamano del modelo y elimina capacidad no utilizada para los dos idiomas objetivo.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado adicional tras la poda. Tampoco se documentan innovaciones de decodificacion como decodificacion especulativa o atencion lineal. La optimizacion destacada es la cuantizacion dinamica INT8 aplicada en memoria durante la inferencia, que rebaja el consumo de 10,5 GB a unos 3,5 GB, y la funcion de auto voice-lock para consistencia de hablante entre frases.

## Capacidades

- Sintesis de voz (text-to-speech) en birmano e ingles con salida a 48 kHz.
- Clonacion de voz (voice cloning), segun las etiquetas del repositorio.
- Bloqueo automatico de identidad de hablante (auto voice-lock) para mantener la misma voz a lo largo de varias frases, pensado para audiolibros y relatos cortos.
- Manejo nativo de texto birmano mediante tokens de bytes UTF-8, sin depender de un tokenizador multilingue completo.
- Inferencia en CPU, Apple Silicon y GPUs de gama baja gracias a la cuantizacion INT8.
- Servidor compatible con la API de OpenAI para sintesis (`POST /v1/audio/speech`), segun el repositorio oficial del autor.
- Interfaz web independiente (WebUI) e instalador de un solo comando, segun el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Audiolibros y relatos cortos en birmano: la funcion de auto voice-lock mantiene la identidad del narrador entre frases y parrafos, y la salida a 48 kHz ofrece calidad suficiente para publicacion en plataformas de audio.
- Locucion y doblaje en ingles para contenido de formato corto: el modelo genera voz sintetica a tasa de estudio, util para videos, anuncios y narraciones donde se requiere una voz consistente en varias tomas.
- Accesibilidad para hablantes de birmano: conversion de texto a voz para lectores de pantalla, articulos y documentos, en un idioma con escasa oferta en TTS abierto.
- Asistentes de voz y chatbots telefonicos: el servidor compatible con la API de OpenAI (`POST /v1/audio/speech`) permite integrar la sintesis en aplicaciones existentes que ya consumen esa interfaz, sin reescribir el cliente.
- Prototipado en hardware de consumo: con unos 3,5 GB de RAM o VRAM en modo INT8, se puede desarrollar y probar en un MacBook con Apple Silicon o en una GPU NVIDIA de 4 a 6 GB, sin depender de un servidor dedicado.
- Generacion de contenido educativo bilingue birmano-ingles: narracion de materiales de aprendizaje, cursos de idiomas y glosarios donde se alternan ambos idiomas.
- Despliegue en servidores sin GPU: la model card indica que funciona en servidores Ubuntu dedicados solo con CPU, lo que facilita entornos de bajo coste para sintesis por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 3,5 GB en modo INT8 dinamico; el modelo sin cuantizar requiere unos 10,5 GB segun la model card.
- GPU recomendadas: NVIDIA con 4 a 6 GB de VRAM o superior; el modelo esta disenado para funcionar en el limite inferior de esa franja.
- Apple Silicon: soporte explicito para M1, M2, M3 y M4.
- CPU: ejecutable en servidores Ubuntu dedicados solo con CPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 a 6 GB de VRAM (la model card no lista modelos concretos como RTX 4090 o similares).
- Opciones de despliegue: libreria voxcpm, WebUI independiente y servidor compatible con la API de OpenAI incluidos en el repositorio del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| VoxCPM2-Burmese-Light | 2,23 mil millones | my, en | no disponible | Apache 2.0 | safetensors | Poda de vocabulario y cuantizacion INT8; 48 kHz |
| VoxCPM2 (base, OpenBMB) | no disponible en la informacion | multilingue (incluye chino) | no disponible | no disponible en la informacion | no disponible | Modelo fundacional del que deriva; mayor huella (10,5 GB sin cuantizar) |
| Alternativas TTS abiertas para birmano | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Cobertura limitada a birmano e ingles: la poda elimina el chino y otros idiomas, por lo que el modelo no debe usarse para sintesis en lenguas distintas de my y en.
- No se documentan sesgos especificos, pero al derivar de un modelo multilingue podrian persistir sesgos de pronunciacion, prosodia o registro segun el hablante de referencia.
- Riesgo de alucinacion acustica y errores de pronunciacion en palabras birmanas poco frecuentes, nombres propios o prestamos; no hay evaluacion publicada que lo cuantifique.
- La clonacion de voz plantea riesgos de suplantacion de identidad y uso indebido; conviene aplicar consentimiento explicito y controles de uso en produccion.
- No se detallan limitaciones de longitud de contexto ni de duracion maxima de audio generado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta condiciones adicionales sobre las voces de referencia empleadas en la clonacion.
- El modelo tiene un historial muy reciente y pocas descargas (92 en el momento de la consulta), por lo que la validacion comunitaria es escasa.
- La informacion sobre arquitectura, entrenamiento y rendimiento es incompleta; no se recomienda su adopcion en produccion critica sin una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/minthura635/voxmmlite
- Repositorio oficial (instalador, WebUI y API compatible con OpenAI): https://github.com/minminthaw/voxcpm-burmese-light
- Modelo base VoxCPM2 de OpenBMB: no disponible en la informacion proporcionada
