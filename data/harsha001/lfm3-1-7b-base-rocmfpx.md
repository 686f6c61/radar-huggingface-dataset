# Harsha001/LFM3-1.7B-Base-ROCmFPX

## Resumen

LFM3-1.7B-Base-ROCmFPX es una cuantizacion del modelo base LiquidAI/LFM3-1.7B-Base, publicada por el usuario independiente Harsha001 (HarshaVardhan3002) para el fork de llama.cpp denominado ROCmFPX, orientado a GPUs AMD, Vulkan y HIP/ROCm. No se trata de un modelo nuevo ni de un lanzamiento oficial de Liquid AI: es un artefacto de cuantizacion en formato GGUF que reempaqueta los pesos del modelo base de 1.728.801.742 parametros con tipos de peso de bajo bit disenados para hardware AMD, incluyendo un formato especifico para Strix Halo (FP4).

El modelo subyacente es la version preentrenada (sin ajuste conversacional) de la familia LFM3 de Liquid AI, pensada para fine-tuning y continuacion de texto, no para chat. La relevancia de esta publicacion es practica: ofrece alternativas de 8, 6 y 4 bits con imatrix que, segun el autor, igualan o superan en fidelidad a las cuantizaciones estandar de llama.cpp del mismo tamano (por ejemplo, el archivo de 6 bits reporta una divergencia KL de 0,0031 frente a 0,0039 del Q6_K estandar).

La ficha debe leerse con cautela: los archivos solo se han verificado en CPU y no se han probado en hardware AMD real, y requieren un fork concreto de llama.cpp, por lo que no cargan en llama.cpp estandar, LM Studio ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B-Base; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.742 (1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6-bit (Q6_0_ROCMFPX con escalas por tensor), ROCmFP4-FAST 4-bit para Strix Halo (capas de atencion y salida en 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial permitido a empresas con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | GGUF (generado con convert_hf_to_gguf.py del fork ROCmFPX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base LFM3-1.7B-Base ni sus datos de entrenamiento; esa informacion corresponde al repositorio original de Liquid AI y no se incluye aqui. Lo que si documenta esta publicacion es el proceso de cuantizacion: conversion del modelo a GGUF en BF16 con el script del fork, generacion de una importance matrix a partir del BF16 sobre el texto de calibracion `calibration_datav3` en fragmentos de 512 tokens, y cuantizacion con `llama-quantize --imatrix` para todos los archivos, incluidos los estandar de comparacion.

La innovacion tecnica propia de esta publicacion es el uso de los tipos de peso ROCmFPX: el archivo de 6 bits se genero con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos (aplicada por el runtime sin configuracion adicional) y usa `--token-embedding-type q6_K`. El archivo de 4 bits emplea pesos ROCmFP4-FAST con kernels FP4 rapidos del fork, manteniendo atencion y capa de salida en 8 bits. El soporte de LFM3 en el fork proviene del pull request #31252 de llama.cpp; LFM3-Omni y LFM3-Audio requeriran trabajo adicional upstream.

## Capacidades

- Generacion de texto y continuacion de texto: es un modelo base, disenado para completar texto, no para mantener conversaciones.
- Base para fine-tuning: al ser preentrenado y sin ajuste de chat, es el punto de partida adecuado para adaptaciones posteriores.
- Cuantizacion de bajo bit con fidelidad medida: el archivo de 6 bits conserva el 96,9% de los tokens top respecto a BF16 y el de 8 bits el 98,7%.
- Inferencia en hardware AMD: soporte de Vulkan y HIP/ROCm mediante el fork ROCmFPX, con un formato especifico para Strix Halo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso en infraestructura de inferencia, aunque la carga requiere el fork.
- No incluye: tool calling, function calling, modo thinking, vision, audio ni capacidades de agente documentadas en esta publicacion.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Fine-tuning de dominio especifico: al ser un modelo base de 1,7 B, se puede adaptar con LoRA o ajuste completo para tareas de clasificacion, extraccion o generacion especializada sin el coste de un modelo mayor.
- Continuacion de texto en aplicaciones de autocompletado: el modelo completa prefijos de texto de forma directa, adecuado para editores, documentacion o generacion de borradores.
- Prototipado en equipos con GPUs AMD: el formato ROCmFPX permite experimentar con inferencia de bajo bit en Vulkan o HIP/ROCm, util para validar pipelines antes de invertir en hardware mayor.
- Despliegue en dispositivos de borde con Strix Halo: el archivo de 4 bits (1,06 GB) esta pensado para los kernels FP4 rapidos del fork, lo que facilita ejecutar el modelo en un APU con memoria unificada.
- Evaluacion de tecnicas de cuantizacion: los datos de divergencia KL y coincidencia de token top permiten comparar recetas de cuantizacion frente a las estandar de llama.cpp en un modelo concreto.
- Generacion de datos sinteticos y aumento de corpus: un modelo base pequeno puede producir texto de relleno o variaciones para experimentos de entrenamiento, siempre con revision posterior.
- Educacion e investigacion: su tamano reducido y sus cuantizaciones de 1-2 GB permiten estudiar el comportamiento de modelos de lenguaje en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion frente al BF16, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) en CPU:

| Archivo | Tamano | Pesos | Divergencia KL vs BF16 (menor es mejor) | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| Q8_0_ROCMFPX | 1,80 GB | ROCmFPX 8-bit con escalas por tensor | 0,0007* | 98,7%* |
| Q6_K_ROCMFPX (recomendado) | 1,43 GB | ROCmFPX 6-bit con escalas por tensor | 0,0031 | 96,9% |
| Q4_0_ROCMFP4_STRIX_O8 | 1,06 GB | ROCmFP4-FAST 4-bit, atencion y salida en 8-bit | 0,040* | 89,7%* |
| Q8_0 estandar (referencia) | 1,85 GB | llama.cpp Q8_0 | 0,0006 | 98,7% |
| Q6_K estandar (referencia) | 1,43 GB | llama.cpp Q6_K | 0,0039 | 96,6% |
| Q4_K_M estandar (referencia) | 1,10 GB | llama.cpp Q4_K_M | 0,0267 | 92,0% |

*Los datos de los archivos de 8 y 4 bits proceden de una ejecucion de octubre con recetas casi identicas y estan pendientes de reemplazo por mediciones propias de los archivos actuales.

## Requisitos de hardware

- VRAM estimada: entre 1,06 GB (4 bits Strix) y 1,80 GB (8 bits) solo para pesos; anadir margen para contexto y buffers del runtime.
- GPUs objetivo: AMD con soporte Vulkan o HIP/ROCm, incluido gfx1151 (Strix Halo) y gfx1100 (RX 7900) segun los ejemplos de compilacion de la model card.
- GPU de consumo: si, cabe en cualquier GPU con 2-4 GB de VRAM libre; el archivo de 4 bits esta optimizado para APUs Strix Halo con memoria unificada.
- Software de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`); llama.cpp estandar, LM Studio y Ollama pueden no cargar los archivos ROCmFPX.
- Verificacion: los archivos se comprobaron en CPU y no se han probado en hardware AMD real, por lo que el rendimiento en GPU es desconocido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-ROCmFPX (esta publicacion) | 1,7 B | no disponible | GGUF ROCmFPX | LFM Open License v1.0 (comercial < 10 M USD) | Requiere fork ROCmFPX; verificado solo en CPU |
| LiquidAI/LFM3-1.7B-Base | 1,7 B | no disponible | safetensors/GGUF | LFM Open License v1.0 | Modelo original de Liquid AI; sin cuantizacion especifica para AMD |
| Cuantizaciones estandar de llama.cpp del mismo modelo (Q8_0, Q6_K, Q4_K_M) | 1,7 B | no disponible | GGUF | LFM Open License v1.0 | Compatibles con llama.cpp, LM Studio y Ollama; fidelidad ligeramente inferior en 6 bits segun el autor |
| Otros modelos base de ~1-2 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo de chat: es la version base sin ajuste conversacional; para dialogo debe usarse LFM3-1.7B o aplicar fine-tuning.
- Compatibilidad restringida: los archivos ROCmFPX requieren el fork de llama.cpp de HarshaVardhan3002; otras builds pueden no cargarlos.
- Sin validacion en GPU: el autor indica que los archivos se comprobaron en CPU y no se han probado en hardware AMD, por lo que puede haber fallos en produccion.
- Calidad del 4 bits: el archivo Strix se aleja mas del BF16 (KL 0,040) que el Q4_K_M estandar (0,0267); para calidad debe preferirse el 6 o el 8 bits.
- Metricas parciales: los datos de los archivos de 8 y 4 bits provienen de una ejecucion anterior y estan pendientes de confirmacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en un modelo base pequeno la generacion puede derivar con facilidad, especialmente en contextos largos o dominios especializados.
- Sesgos: no documentados en la informacion disponible; al ser un modelo preentrenado, puede reproducir sesgos de sus datos de entrenamiento.
- Idiomas y contexto: no se especifican, lo que impide garantizar cobertura multilingue ni ventanas largas.
- Licencia: el uso comercial solo esta cubierto para empresas con ingresos anuales inferiores a 10 millones de USD; por encima, no queda amparado por la LFM Open License v1.0.
- No es un lanzamiento oficial de Liquid AI: el credito del modelo corresponde a sus autores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-Base-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: #31252
- Licencia LFM Open License v1.0: archivo LICENSE del repositorio
