# loscrossos/ZONOS3-Mini

## Resumen

ZONOS3-Mini es un modelo de texto a voz (text-to-speech) de codigo abierto desarrollado por Zyphra, disenado para sintesis de habla natural y clonacion de voz de alta fidelidad con un coste computacional muy reducido. Con solo 100 millones de parametros activos sobre un total de 886 millones, el modelo esta pensado para ejecutarse en tiempo real en telefonos, portatiles y directamente en el navegador mediante WebGPU, lo que lo situa en la categoria de TTS ligero y desplegable en el borde.

El modelo emplea una arquitectura hibrida de mezcla de expertos (MoE) que combina capas de atencion con capas GDN (gated delta network), y genera audio a 44,1 kHz mediante un cabezal iSTFT causal multi-resolucion. Soporta 43 idiomas y ofrece control fino sobre emocion, ritmo y diccion, ademas de clonacion de voz a partir de una muestra de audio de referencia o diseno de voces mediante atributos como edad, acento y textura vocal.

Su relevancia actual radica en que combina una licencia permisiva (Apache 2.0), un tamano que permite inferencia local en hardware de consumo y una cobertura linguistica amplia, lo que lo hace adecuado para aplicaciones de sintesis de voz en produccion sin dependencia de servicios en la nube. Los pesos se distribuyen en safetensors y GGUF, con runtimes nativos para CUDA, Apple Silicon (MLX), CPU (ggml) y navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas GDN (gated delta network) y atencion; cabezal iSTFT causal multi-resolucion |
| Parametros totales | 886.342.504 |
| Parametros activos | 100 millones (aproximado, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); otras no disponibles |
| Idiomas soportados | 43 idiomas (en, fr, es, de, it, pt, nl, pl, ru, sv, tr, uk, cs, da, fi, el, hu, no, ro, sk, bg, zh, ja, ko, ar, he, vi, id, th, tl, ms, ka, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, shards WebGPU |

## Arquitectura y entrenamiento

ZONOS3-Mini procesa el texto mediante normalizacion NeMo (para ingles, mandarin, japones, coreano, aleman, espanol, frances, italiano y portugues; el resto de idiomas pasa tal cual) y lo codifica con un tokenizador SuperBPE de 8.192 entradas. El modelo de lenguaje genera de forma autorregresiva tramas dual-codec a 15 Hz, compuestas por 10 codebooks de 4.096 entradas cada uno: un codebook semantico destilado de un profesor Wav2Vec2-BERT y nueve codebooks acusticos. La generacion esta condicionada por el texto, un prompt de hablante y tres controles acusticos agrupados en buckets.

El backbone hibrido GDN/atencion con MoE predice los diez codebooks de la siguiente trama bajo un patron de retardo, y un cabezal iSTFT causal multi-resolucion renderiza las tramas a audio de 44,1 kHz a medida que se producen. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) de alta fidelidad a 44,1 kHz.
- Clonacion de voz a partir de una muestra de audio de referencia, sin necesidad de transcripcion.
- Diseno de personajes vocales mediante el ajuste de edad, acento y textura vocal.
- Control de emocion, ritmo y diccion por palabra individual.
- Soporte multilingue para 43 idiomas, con normalizacion de texto especifica para nueve de ellos.
- 27 voces por defecto agrupadas por idioma.
- Ejecucion en tiempo real en telefonos, portatiles y navegador (WebGPU).
- API HTTP compatible con el endpoint `/v1/audio/speech` de OpenAI mediante SGLang-Omni.
- Streaming de audio PCM a 44,1 kHz durante la generacion.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje general).

## Casos de uso

- Asistentes de voz en dispositivos moviles: el modelo puede ejecutarse en tiempo real en telefonos gracias a sus 100 millones de parametros activos y su backend WebGPU, permitiendo sintesis local sin enviar datos a la nube.
- Audiolibros y narracion automatizada: el control de emocion, ritmo y diccion por palabra permite generar narraciones con entonacion variable y multiples voces para distintos personajes.
- Clonacion de voz para doblaje y localizacion: a partir de una muestra de audio de referencia se puede replicar una voz en cualquiera de los 43 idiomas soportados, util para doblar contenido audiovisual.
- Videojuegos y personajes interactivos: el diseno de voces mediante atributos (edad, acento, textura) y el control de emocion permiten generar dialogos dinamicos para NPCs sin coste de estudio de grabacion.
- Atencion al cliente automatizada: la integracion mediante el endpoint compatible con OpenAI (`/v1/audio/speech`) con streaming PCM permite respuestas de voz de baja latencia en sistemas de IVR o chatbots telefonicos.
- Accesibilidad: conversion de texto a voz de alta calidad en el navegador para personas con discapacidad visual, con ejecucion local que preserva la privacidad.
- Generacion de contenido para redes y podcasts: sintesis rapida de locuciones con voces personalizadas y control de estilo para produccion de audio a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 886 millones de parametros totales, en precision FP16 el modelo ocuparia aproximadamente 1,8 GB, y en cuantizaciones GGUF de 4-8 bits entre 0,5 y 1 GB, aunque estos calculos son estimaciones y no datos oficiales.
- GPU recomendadas: NVIDIA con CUDA (servidor CUDA nativo y SGLang-Omni), Apple Silicon mediante MLX, y CPU, CUDA, Metal o Vulkan mediante el servidor C++/ggml.
- Cabe en GPU de consumo: si, segun la model card el modelo esta disenado para ejecutarse en telefonos y portatiles en tiempo real; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: SGLang-Omni (servidor compatible con OpenAI), runtimes nativos de Zyphra (CUDA, MLX, C++/ggml, WebGPU), y ejecucion directa en navegador mediante WebGPU.
- Latencia y throughput: no disponibles de forma numerica; la model card indica ejecucion en tiempo real en telefonos y portatiles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion no aplicable en el sentido de texto generado, pero si en terminos de artefactos de sintesis o pronunciacion incorrecta en idiomas sin normalizacion NeMo (los idiomas fuera de la lista de nueve pasan el texto tal cual, lo que puede afectar a la calidad).
- La longitud de contexto no esta documentada, lo que limita la planificacion de entradas de texto largas.
- La clonacion de voz plantea riesgos de suplantacion de identidad y uso indebido; aunque la licencia Apache 2.0 permite uso comercial, es responsabilidad del usuario cumplir la normativa sobre deepfakes y consentimiento.
- El modelo esta disenado exclusivamente para sintesis de voz; no soporta razonamiento, codigo ni tool calling.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que impide evaluar posibles sesgos linguisticos o de acento.

## Enlaces

- Hugging Face: https://huggingface.co/loscrossos/ZONOS3-Mini
- Repositorio original en Hugging Face: https://huggingface.co/Zyphra/ZONOS3-Mini
- Paper (arXiv): https://arxiv.org/abs/2611.16525
- GitHub: https://github.com/Zyphra/ZONOS3-Mini
- Blog de Zyphra: https://www.zyphra.com/our-work/zonos3-mini
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- Discord: https://discord.gg/gTW9JwST8q
- SGLang-Omni: https://github.com/sgl-project/sglang-omni
- Cookbook de ZONOS3: https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/zonos3.md
- Zonos Voice Studio: https://zyphra.com/zonos3-mini/localplayground#cast
- Lite (clonacion rapida): https://zyphra.com/zonos3-mini/localplayground/lite
- GGUF: https://huggingface.co/Zyphra/ZONOS3-Mini/tree/main/gguf
- Shards WebGPU: https://huggingface.co/Zyphra/ZONOS3-Mini/tree/main/web
- Voces por defecto: https://huggingface.co/Zyphra/ZONOS3-Mini/blob/main/gguf/voices/README.md
