# elvezjp/IXV-LM-Kanji-0.3B

## Resumen

IXV-LM-Kanji-0.3B es un modelo de lenguaje especializado en la conversión de kana a kanji (kana-kanji conversion), una tarea central en los métodos de entrada (IME) japoneses. Lo desarrolla elvezjp y se distribuye bajo licencia CC-BY-SA-4.0 con acceso restringido en Hugging Face. Con 268 millones de parámetros, está disenado para integrarse en teclados y sistemas de escritura japonesa, no como un modelo conversacional general.

El modelo se publica en formato MLX, lo que lo orienta a ejecución en hardware Apple Silicon (Metal), y está entrenado exclusivamente para japones. Su relevancia radica en que la conversión kana-kanji es un problema clásico de procesamiento del lenguaje japonés que requiere desambiguación contextual: una misma secuencia de kana puede corresponder a múltiples kanji, y el modelo debe elegir la representación correcta según el contexto.

Por su tamano reducido y su especialización, es un candidato para despliegue local en dispositivos, con latencia baja y sin dependencia de servicios en la nube. La informacion publica disponible es limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 268.101.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, numero de capas, dimensiones ocultas, mecanismo de atencion). El dato disponible es el numero de parametros (268.101.808) y que los pesos se distribuyen en safetensors para la libreria MLX, lo que indica compatibilidad con el ecosistema de inferencia de Apple (Metal).

Tampoco se detallan los datos de entrenamiento: no se conoce el volumen de tokens, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La unica indicacion sobre el dominio es la etiqueta kana-kanji-conversion y el uso previsto como componente de un input method.

## Capacidades

- Conversion de kana a kanji: tarea principal del modelo, orientada a la desambiguacion de lecturas en la composicion de texto japones.
- Generacion de texto: etiquetado como pipeline text-generation, aunque el uso previsto es la conversion dentro de un IME.
- Integracion en metodos de entrada: disenado para formar parte de un sistema de escritura japonesa.
- Ejecucion local en Apple Silicon: formato MLX y etiqueta metal.
- Idioma: exclusivamente japones.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Teclados japoneses en macOS: el modelo puede integrarse en un IME nativo para Apple Silicon, convirtiendo secuencias de kana en kanji mientras el usuario escribe, con ejecucion local gracias al formato MLX.
- Aplicaciones de escritura en iOS/iPadOS con Metal: al estar empaquetado para MLX, puede desplegarse en apps que aprovechen la GPU de dispositivos Apple para conversion en tiempo real.
- Procesamiento por lotes de texto japones: conversion de transcripciones o corpus en kana a su representacion con kanji en pipelines de preprocesamiento linguistico.
- Herramientas de accesibilidad: asistencia a usuarios con dificultades para seleccionar kanji manualmente, ofreciendo conversiones contextuales automaticas.
- Prototipos de investigacion en NLP japones: modelo pequeno para experimentar con tecnicas de desambiguacion kana-kanji sin grandes requisitos de computo.
- Educacion del japones: generacion de lecturas con kanji a partir de texto en kana para materiales didacticos, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 268 millones de parametros, en precision FP16 los pesos ocupan aproximadamente 0,54 GB; en cuantizacion de 8 bits, unos 0,27 GB; en 4 bits, unos 0,14 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que el hardware objetivo son los chips Apple Silicon (series M1, M2, M3, M4). No se indica soporte para GPU NVIDIA.
- GPU de consumo: cabe holgadamente en cualquier Mac con Apple Silicon; no se confirma compatibilidad con GPUs consumer de NVIDIA o AMD.
- Opciones de despliegue: libreria MLX (mlx-lm). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la categoria de conversion kana-kanji con estas caracteristicas y este formato. Los sistemas de conversion kana-kanji comerciales (Google Japanese Input, Mozc) no publican modelos con especificaciones comparables en Hugging Face.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| IXV-LM-Kanji-0.3B | 268 M | no disponible | CC-BY-SA-4.0 | safetensors (MLX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion, pero obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- Idioma unico: solo japones; no es util para otras lenguas.
- Dominio estrecho: especializado en conversion kana-kanji; su uso como modelo generativo general producira resultados pobres.
- Falta de documentacion: sin arquitectura, datos de entrenamiento ni benchmarks publicados, la evaluacion previa a produccion requiere pruebas propias.
- Riesgo de alucinacion: en la seleccion de kanji puede producir conversiones incorrectas en contextos ambiguos o poco frecuentes; se recomienda validacion o fallback en el IME.
- Dependencia de plataforma: el formato MLX limita el despliegue a hardware Apple; no hay pesos en GGUF u otros formatos para otras plataformas.
- Sesgos: no se ha documentado ningun analisis de sesgos; al entrenarse previsiblemente con corpus japoneses, puede reflejar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/elvezjp/IXV-LM-Kanji-0.3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
