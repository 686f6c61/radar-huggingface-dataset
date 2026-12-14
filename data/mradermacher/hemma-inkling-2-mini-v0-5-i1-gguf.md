# mradermacher/hemma-inkling-2-mini-v0.5-i1-GGUF

## Resumen

hemma-inkling-2-mini-v0.5 es un modelo de lenguaje conversacional del que se desconoce el desarrollador original (el repositorio de origen apunta a la organizacion naiss-se en Hugging Face). La ficha describe la version cuantizada en formato GGUF publicada por mradermacher, un conocido creador de cuantizaciones para llama.cpp, que ha generado un conjunto amplio de variantes con y sin imatrix a partir del modelo base en precision completa.

El modelo cuenta con aproximadamente 26.070 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos densos de tamano medio-grande. El repositorio ocupa 23,8 GB e incluye un espectro muy amplio de cuantizaciones, desde IQ1_S hasta Q6_K, lo que permite desplegarlo tanto en hardware muy limitado como en GPUs con suficiente VRAM.

La relevancia de esta ficha es practica: se trata de la puerta de entrada para ejecutar el modelo en llama.cpp, Ollama o cualquier runtime compatible con GGUF. No obstante, la informacion publica disponible es muy escasa: no se detallan arquitectura exacta, licencia, idiomas ni datos de entrenamiento, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer denso, inferido del formato GGUF y del numero de parametros) |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con y sin imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base hemma-inkling-2-mini-v0.5. Por el numero de parametros (26,1 mil millones) y el formato de publicacion (GGUF para llama.cpp), se trata de un transformer denso, pero no se confirma si emplea atencion completa, atencion lineal, mezcla de expertos u otra variante. Tampoco se detalla la longitud de contexto nativa ni la composicion del vocabulario.

Respecto al entrenamiento, la model card del repositorio cuantizado no incluye informacion sobre el numero de tokens, la mezcla de datos, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. La unica informacion tecnica disponible son los metadatos de la cuantizacion: se han generado variantes con imatrix (ponderadas) y sin ella, y el proceso de conversion se realizo desde pesos en formato Hugging Face (convert_type: hf) con cuantizacion de tensores de salida (output_tensor_quantised: 1) y version de cuantizacion 2.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de texto general: capacidad esperable por su tamano, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede desplegarse en la infraestructura de inferencia de Hugging Face.

## Casos de uso

- Chat conversacional autoalojado: el modelo puede desplegarse con llama.cpp u Ollama en un servidor propio para gestionar conversaciones multi-turno, aprovechando las cuantizaciones Q4_K_M o Q5_K_M como equilibrio entre calidad y consumo de memoria.
- Prototipado en estaciones de trabajo con GPU de consumo: las variantes IQ3_M o Q4_K_S permiten ejecutar el modelo en GPUs con 12-16 GB de VRAM, lo que facilita la experimentacion sin infraestructura dedicada.
- Asistentes internos para equipos de desarrollo: integrado mediante una API compatible con OpenAI (por ejemplo, a traves de llama.cpp server), puede servir como asistente de documentacion o de preguntas frecuentes internas.
- Evaluacion comparativa de cuantizaciones: el amplio conjunto de variantes (desde IQ1_S hasta Q6_K) permite medir el impacto de la cuantizacion en la calidad de las respuestas para un caso de uso concreto antes de fijar una version en produccion.
- Despliegue en entornos con memoria muy limitada: las cuantizaciones IQ1_S e IQ2_XXS posibilitan ejecutar el modelo en hardware con 8 GB de RAM o VRAM, a costa de una perdida de calidad significativa, util para demos o pruebas de concepto.
- Generacion de texto por lotes en CPU: con llama.cpp y cuantizaciones Q4_0 o Q4_K_S, el modelo puede procesar tareas de generacion offline (resumenes, clasificacion, redaccion) en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y 26,1 mil millones de parametros):
  - IQ1_S / IQ2_XXS: en torno a 7-9 GB.
  - IQ3_M / Q3_K_M: en torno a 11-13 GB.
  - Q4_K_M: en torno a 15-17 GB.
  - Q5_K_M: en torno a 18-20 GB.
  - Q6_K: en torno a 21-23 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y para mayor throughput; RTX 3090/4080 (16 GB) para IQ3_M o Q4_K_S.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M o Q5_K_M, y en GPUs de 12-16 GB con cuantizaciones IQ3 o Q4_K_S.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el tag endpoints_compatible indica soporte en los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para produccion con garantias.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base (naiss-se/hemma-inkling-2-mini-v0.5) antes de cualquier despliegue.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks publicados no puede acotarse su fiabilidad en tareas factuales.
- Perdida de calidad por cuantizacion: las variantes IQ1_S, IQ2_XXS e IQ2_XS degradan notablemente la calidad; no se recomiendan para uso en produccion.
- Contexto desconocido: al no documentarse la ventana de contexto, no debe asumirse soporte para conversaciones o documentos largos.
- Idiomas no declarados: no puede garantizarse un rendimiento adecuado en castellano ni en otros idiomas distintos del que se uso en el entrenamiento.
- Modelo de origen poco conocido: la organizacion naiss-se no ofrece informacion publica verificable en la informacion disponible, lo que anade riesgo reputacional y de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.5-i1-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.5
