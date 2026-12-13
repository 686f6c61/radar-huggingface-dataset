# ggufvault/cohere-transcribe-2.0-i1-GGUF

## Resumen

cohere-transcribe-2.0-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs. Esta publicacion corre a cargo del repositorio comunitario ggufvault y su objetivo es permitir la inferencia local del modelo en herramientas como llama.cpp, Ollama, LM Studio o Jan, sin necesidad de GPU de datacenter ni de conexion a la API de Cohere.

El modelo base emplea la arquitectura propietaria `CohereAsrV2ForConditionalGeneration` (identificador `cohere_asr_v2`) y esta orientado a transcripcion de audio, generacion de marcas de tiempo a nivel de palabra y alineamiento forzado. La model card del repositorio indica 2.15B parametros, mientras que el campo de parametros en safetensors del propio repo refleja 151.024.640; esta discrepancia debe tratarse con cautela y verificarse contra el modelo base antes de dimensionar infraestructura.

La relevancia de esta ficha radica en que empaqueta un modelo ASR multilingue (ocho idiomas) en ficheros de entre 0,08 y 0,09 GB, lo que lo hace desplegable en hardware de consumo muy modesto. Las cuantizaciones publicadas son IQ4_NL, IQ4_XS e IQ3_M, generadas con calibracion por importance matrix (imatrix) y proteccion de tensores de salida y embedding en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 2,15B segun model card del repo; 151.024.640 segun safetensors del repo (dato contradictorio, verificar en el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`, pero no se especifica como limite oficial del modelo) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base se construye sobre la arquitectura `CohereAsrV2ForConditionalGeneration`, una variante especifica para reconocimiento del habla dentro de la familia de modelos de Cohere Labs. Se trata de un modelo condicional que recibe audio y genera texto, con soporte para marcas de tiempo a nivel de palabra y alineamiento forzado, lo que sugiere un diseno encoder-decoder o un decoder condicionado por representaciones acusticas. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta publicacion concreta no esta en el modelo sino en el proceso de cuantizacion: ggufvault aplica cuantizaciones no lineales IQ* calibradas con importance matrix, protegiendo los tensores de salida y de embedding en Q8_0. Segun la model card, IQ4_NL supera a Q4_K_S con un tamano similar e IQ3_M supera a Q3_K_M gracias a la calibracion por importancia. El motor de cuantizacion es llama.cpp (ggml-org/llama.cpp).

## Capacidades

- Transcripcion de audio a texto en ocho idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano y japones.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps).
- Alineamiento forzado (forced alignment) entre audio y transcripcion.
- Reconocimiento automatico del habla etiquetado para el leaderboard hf-asr-leaderboard.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional (tag `conversational`).
- Inferencia local via llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion local de reuniones y entrevistas: el modelo puede convertir audio a texto en el propio portatil del usuario con los ficheros IQ4_XS (~0,09 GB) y un minimo de ~0,7 GB de RAM/VRAM, sin enviar datos a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado con marcas de tiempo: la capacidad de word timestamps permite generar subtitulos sincronizados para videos y podcasts, util para creadores de contenido que necesitan ficheros SRT o VTT.
- Alineamiento forzado en corpus linguisticos: investigadores pueden alinear transcripciones existentes con el audio para construir datasets de habla anotados, aprovechando la funcion de forced alignment.
- Atencion al cliente multilingue: con soporte para ocho idiomas, se puede integrar en pipelines de transcripcion de llamadas para analitica de calidad y cumplimiento normativo.
- Despliegue en dispositivos de borde: el tamano reducido de las cuantizaciones IQ3_M e IQ4_XS permite ejecutar el modelo en mini-PC, Raspberry Pi de gama alta o portatiles sin GPU dedicada mediante llama.cpp en CPU.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/ggufvault/cohere-transcribe-2.0-i1-GGUF:IQ4_XS` permite tener un servicio ASR local en minutos, ideal para pruebas de concepto y demos.
- Servidor compatible con OpenAI: mediante `llama-server` se puede exponer el modelo en un endpoint compatible con la API de OpenAI, facilitando la integracion en aplicaciones existentes que ya consumen ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~0,7 GB minimo segun la model card para cualquiera de las tres cuantizaciones, mas 1-2 GB de headroom para la cache KV.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en GTX 1050 Ti, RTX 3050, RTX 4060, Apple Silicon (Metal) y GPUs de datacenter como A100 o H100 (sobradamente dimensionadas).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card senala que las cuantizaciones IQ* son algo mas lentas en CPU pura y rinden mejor en NVIDIA cuBLAS, AMD rocBLAS y Apple Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| cohere-transcribe-2.0-i1-GGUF (este) | 2,15B (segun model card) | no disponible | 8 | apache-2.0 | GGUF | Cuantizado por la comunidad, orientado a ASR |
| CohereLabs/cohere-transcribe-2.0 (base) | 2,15B (segun model card) | no disponible | 8 | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Modelos ASR de OpenAI (Whisper) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible | Alternativa ASR ampliamente usada, no comparada en la informacion disponible |
| Modelos ASR de Meta (MMS / Seamless) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible | Alternativa ASR multilingue, no comparada en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparativa se limita a parametros estructurales y licencia.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: la model card indica 2,15B, pero el campo de safetensors del repo refleja 151.024.640. Verificar contra el modelo base antes de dimensionar hardware o estimar costes.
- La model card del repo cuantizado esta orientada a instrucciones de despliegue; no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o idioma del modelo base.
- El pipeline declarado es `text-generation`, pero el modelo es de ASR; esta etiqueta puede confundir a herramientas que enruten automaticamente por pipeline.
- Las cuantizaciones IQ* son mas lentas en CPU pura que las K-quants; si el despliegue es exclusivamente CPU, valorar Q4_K_M o Q5_K_M del repo estandar.
- Licencia apache-2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base antes de un despliegue en produccion o downstream.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse que las tenga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria del proceso de cuantizacion.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Analisis de cuantizaciones GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
