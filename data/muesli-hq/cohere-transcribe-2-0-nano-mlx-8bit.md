# Muesli-HQ/cohere-transcribe-2.0-nano-mlx-8bit

## Resumen

Cohere Transcribe 2.0 Nano (450M) es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por CohereLabs. Esta ficha concreta es una exportacion cuantizada a 8 bits en formato MLX, publicada por Muesli-HQ, pensada para inferencia nativa en Apple Silicon mediante el framework MLX y la aplicacion Muesli. El modelo resuelve el problema de transcripcion de audio a texto con marcas de tiempo a nivel de palabra en 14 idiomas, con un tamano lo bastante reducido como para ejecutarse en hardware de consumo.

La arquitectura combina un encoder FastConformer de 24 capas (dimension 768) con un decoder GQA de 4 capas (dimension 1024), e incorpora cabeceras especificas para timestamps: una cabecera CTC y una cabecera de fronteras de palabra a 10 ms. Con 455,9 millones de parametros y un peso de aproximadamente 479 MB en safetensors, el modelo esta disenado para despliegues ligeros y locales.

Su relevancia actual radica en que permite transcripcion multilingue con alineacion temporal precisa sobre ordenadores Apple, sin necesidad de GPU dedicada ni de servicios en la nube. La licencia Apache 2.0 facilita su uso comercial, y el autor declara una paridad verificada frente al modelo original en BF16 con un 0,20% de CER en los 14 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer de 24 capas (d=768) + decoder GQA de 4 capas (d=1024), con cabeceras CTC y de fronteras de palabra |
| Parametros totales | 455.911.799 (~456M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64) en proyecciones lineales 2D; embeddings, convoluciones, normalizaciones y sesgos en FP16; BatchNorm1d plegada en FP32 sobre depthwise_conv |
| Idiomas soportados | 14 idiomas: arabe, chino mandarin, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol, vietnamita (mas autodeteccion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder orientada a ASR: un encoder FastConformer de 24 capas con dimension 768 procesa el audio, y un decoder GQA de 4 capas con dimension 1024 genera la transcripcion. FastConformer es una variante de Conformer que reduce el coste computacional del mecanismo de atencion, lo que explica la eficiencia de un modelo de este tamano. La exportacion MLX cuantiza a 8 bits solo las proyecciones lineales 2D, manteniendo en FP16 los embeddings, convoluciones, normalizaciones y sesgos, y plegando la BatchNorm1d en FP32 dentro de la convolucion depthwise para preservar la estabilidad numerica.

El modelo incorpora dos mecanismos de alineacion temporal: una cabecera CTC de timestamps de palabra y una cabecera de fronteras de palabra con resolucion de 10 ms, acompanadas de un tokenizador de alineacion (`alignment_tokenizer.json`). No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El autor declara una verificacion de paridad entre la implementacion Swift MLX y la version HF en BF16, con un 0,20% de CER en los 14 idiomas y 23 de 28 coincidencias exactas en clips oficiales de test de FLEURS.

## Capacidades

- Transcripcion de voz a texto (ASR) en 14 idiomas con autodeteccion de idioma.
- Generacion de marcas de tiempo a nivel de palabra mediante cabecera CTC y cabecera de fronteras a 10 ms.
- Soporte multilingue: arabe, chino mandarin, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita.
- Alineacion temporal precisa, util para subtitulado y sincronizacion.
- Inferencia nativa en Apple Silicon mediante MLX y la aplicacion Muesli.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de vision o audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico de video: las cabeceras de timestamps a nivel de palabra permiten generar subtitulos sincronizados (SRT/VTT) con fronteras de 10 ms, adecuadas para contenido multilingue.
- Transcripcion de reuniones en local: al ejecutarse en Apple Silicon sin GPU dedicada, permite procesar reuniones en el propio portatil manteniendo la privacidad del audio.
- Actas y notas de voz: transcripcion de grabaciones de entrevistas o notas de voz en 14 idiomas con marcas temporales para localizar fragmentos concretos.
- Busqueda y indexacion de audio: los timestamps de palabra facilitan alinear la transcripcion con el audio para construir indices de busqueda sobre archivos de audio o video.
- Accesibilidad: generacion de subtitulos para personas con discapacidad auditiva en entornos de escritorio macOS con hardware de consumo.
- Prototipado rapido en investigacion: el bajo peso (479 MB) y la licencia Apache 2.0 permiten integrar el modelo en pipelines de experimentacion de ASR sin coste de licencia ni infraestructura de GPU.
- Aplicaciones de dictado: integracion en herramientas de escritura por voz en macOS gracias a la inferencia MLX nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER/CER sobre FLEURS, LibriSpeech u otros) en la informacion disponible. El unico dato de rendimiento proporcionado es la verificacion de paridad del autor: 0,20% de CER frente al modelo HF en BF16 en los 14 idiomas y 23 de 28 coincidencias exactas en clips oficiales de test de FLEURS.

| Metrica | Valor |
|---|---|
| CER vs HF BF16 (14 idiomas) | 0,20% |
| Coincidencias exactas en FLEURS test | 23/28 |
| WER/CER absolutos por idioma | no disponible |

## Requisitos de hardware

- VRAM/unificacion de memoria estimada: ~479 MB de pesos en 8 bits, mas overhead de activaciones; el modelo cabe holgadamente en cualquier Mac con Apple Silicon.
- Hardware recomendado: chips Apple Silicon (serie M1 en adelante); no requiere GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada; en GPU NVIDIA no es el formato nativo (requiere conversion desde MLX).
- Opciones de despliegue: MLX y la aplicacion Muesli (Swift) para Apple Silicon; el modelo base CohereLabs puede desplegarse con frameworks HF convencionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (ASR de ~450M) con parametros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Solo cubre 14 idiomas; el rendimiento en idiomas no listados o en variantes dialectales no esta documentado.
- Formato MLX especifico para Apple Silicon: no es directamente utilizable en GPUs NVIDIA o entornos CUDA sin conversion.
- No se dispone de datos sobre sesgos, tasas de alucinacion o robustez ante ruido, acentos o audio de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los terminos del modelo original CohereLabs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado fuera de la verificacion del autor.
- El rendimiento en produccion puede diferir del 0,20% de CER declarado, que es una comparacion relativa frente al modelo BF16, no una metrica absoluta de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/cohere-transcribe-2.0-nano-mlx-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de la aplicacion Muesli: https://github.com/Muesli-HQ/muesli
