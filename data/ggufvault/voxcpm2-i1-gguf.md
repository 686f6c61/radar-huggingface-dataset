# ggufvault/VoxCPM2-i1-GGUF

## Resumen

VoxCPM2-i1-GGUF es la versión cuantizada en formato GGUF del modelo base openbmb/VoxCPM2, publicada por el usuario ggufvault. Aunque la model card del repositorio se presenta bajo la etiqueta de pipeline "text-generation", el modelo base VoxCPM2 es en realidad un sistema de síntesis de voz (text-to-speech) con capacidades de clonación de voz y diseño de voz, construido sobre una arquitectura de difusión según los tags del autor. Esta versión cuantizada permite ejecutar el modelo en local mediante llama.cpp, Ollama, LM Studio, Jan o KoboldCpp, reduciendo el peso a entre 0,75 y 0,91 GB según la cuantización elegida.

El modelo cuenta con aproximadamente 2.290 millones de parámetros según la model card (aunque los metadatos del Hub reportan 1.471.744.128 pesos completos, una discrepancia que conviene tener en cuenta). Soporta ocho idiomas: chino, inglés, árabe, birmano, danés, neerlandés, finlandés y francés. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados.

La relevancia de esta publicación radica en que ofrece cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con matrices de importancia (imatrix), que preservan mejor la calidad por bit que las cuantizaciones K estándar en el rango de 3 a 4,5 bits por peso. Esto permite desplegar un sistema TTS multilingüe en hardware de consumo con un consumo de memoria muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (segun tags del autor); el modelo base se distribuye mediante transformers |
| Parametros totales | 2,29B (model card); 1.471.744.128 pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor configurado en los ejemplos de ejecucion) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); las K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en otro repositorio |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna del modelo base, mas alla de etiquetarlo como "diffusion" y asociarlo a la familia VoxCPM orientada a sintesis de voz. El pipeline declarado en el Hub es "text-generation", pero los tags incluyen explicitamente text-to-speech, voice-cloning, voice-design y audio, lo que sugiere que el modelo base combina un componente de generacion de texto con un modulo de difusion para sintesis de audio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion: se emplean cuantizaciones no lineales IQ calibradas con matrices de importancia (imatrix) y se protegen los tensores de salida y de embedding con Q8_0. Segun el autor, esto permite que IQ4_NL supere a Q4_K_S con un tamano similar, y que IQ3_M supere a Q3_K_M gracias a la calibracion por importancia. El formato de prompt es ChatML, con etiquetas im_start e im_end.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en ocho idiomas: chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances.
- Clonacion de voz a partir de muestras de referencia (voice cloning).
- Diseno de voz (voice design), es decir, generacion de voces con caracteristicas configurables.
- Generacion de audio mediante un componente de difusion.
- Conversacion multi-turno con formato ChatML.
- Compatibilidad con endpoints OpenAI a traves de llama-server.
- Soporte de tool calling nativo al habilitar la opcion --jinja en llama-server, segun la model card.
- Ejecucion local en CPU y GPU mediante llama.cpp, Ollama, LM Studio, Jan y KoboldCpp.

## Casos de uso

- Sintesis de voz para asistentes conversacionales locales: el modelo puede generar respuestas habladas en ocho idiomas dentro de un pipeline con llama-server y un frontend compatible con la API de OpenAI, sin depender de servicios en la nube.
- Clonacion de voz para audiolibros y contenido accesible: a partir de una muestra de referencia, permite narrar textos largos con una voz consistente, aprovechando el contexto de 8192 tokens para mantener la coherencia entre fragmentos.
- Generacion de voces para videojuegos y prototipos: el modo de diseno de voz permite crear personajes con timbres diferenciados sin necesidad de grabaciones reales, con un coste de VRAM inferior a 2 GB.
- Doblaje y localizacion de contenido: al soportar chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances, puede emplearse para generar pistas de audio en varios idiomas a partir de un mismo guion.
- Integracion en aplicaciones de escritorio con LM Studio o Jan: usuarios finales pueden cargar el GGUF IQ4_XS (0,87 GB) en equipos con GPU de gama media y obtener respuestas habladas sin configuracion avanzada.
- Automatizacion de avisos y notificaciones por voz: en entornos de atencion al cliente o sistemas de alerta, el modelo puede sintetizar mensajes dinamicos en varios idiomas con baja latencia gracias a su reducido tamano.
- Investigacion en TTS y cuantizacion: el repositorio sirve como referencia para estudiar el impacto de las cuantizaciones IQ con imatrix en la calidad de audio generado, comparando IQ4_NL, IQ4_XS e IQ3_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma de forma cualitativa que IQ4_NL supera a Q4_K_S y que IQ3_M supera a Q3_K_M, sin aportar metricas numericas.

## Requisitos de hardware

- VRAM/RAM minima estimada: ~1,5 GB para IQ4_NL e IQ4_XS; ~1,4 GB para IQ3_M, segun la tabla del autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; el autor menciona compatibilidad con CUDA (cuBLAS), ROCm (rocBLAS) y Apple Metal.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna de consumo (por ejemplo, GTX 1650, RTX 3050, RTX 4060, Apple Silicon) puede ejecutar las cuantizaciones disponibles.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexion compatible con OpenAI.
- Latencia y throughput: no disponibles; el autor solo senala que las cuantizaciones IQ son ligeramente mas lentas en inferencia pura por CPU y mas eficientes en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VoxCPM2-i1-GGUF (este) | 2,29B (model card) | 8192 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion con imatrix; 8 idiomas; TTS con clonacion y diseno de voz |
| VoxCPM2-GGUF (K-quants) | 2,29B | 8192 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base con cuantizaciones estandar; referenciado por el autor |
| openbmb/VoxCPM2 (base) | 2,29B | no disponible | Apache 2.0 | safetensors / transformers | Modelo original sin cuantizar; mayor peso en disco y VRAM |

No se dispone de informacion sobre otros modelos TTS comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un sistema TTS, existe riesgo de generar voces con acentos o caracteristicas no representativas de los idiomas indicados.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion, deepfakes); es responsabilidad del usuario cumplir la normativa aplicable y obtener consentimiento.
- El pipeline declarado en el Hub ("text-generation") no coincide con la naturaleza real del modelo (TTS); las herramientas que dependen del pipeline tag pueden clasificarlo incorrectamente.
- Existe una discrepancia entre los 2,29B declarados en la model card y los 1.471.744.128 pesos de los metadatos del Hub; conviene verificar el modelo base antes de dimensionar el despliegue.
- No se han publicado benchmarks objetivos de calidad de audio ni de fidelidad de clonacion; las afirmaciones de superioridad de las cuantizaciones IQ son cualitativas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base openbmb/VoxCPM2 y de los datos de entrenamiento originales.
- El contexto de 8192 tokens es el valor configurado en los ejemplos, no una especificacion oficial del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio de K-quants: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de caracteristicas de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
