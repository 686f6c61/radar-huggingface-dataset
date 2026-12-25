# litert-community/NVIDIA-NemotronLabs-RE-USE-LiteRT

## Resumen

NVIDIA-NemotronLabs-RE-USE es un modelo de mejora y restauracion universal de voz desarrollado por NVIDIA. Una unica red neuronal de 9,6 millones de parametros corrige simultaneamente locuciones afectadas por ruido aditivo, reverberacion, clipping, limitacion de banda, artefactos de codec y perdida de paquetes. Su relevancia radica en que, a diferencia de las soluciones especializadas, un solo modelo abarca todos esos dominios de degradacion con una huella muy reducida.

Este repositorio concreto, alojado por la comunidad litert-community, es una conversion del original de NVIDIA a LiteRT (formato TFLite) realizada con litert-torch 0.9.4 para su ejecucion en dispositivo, orientada a Android y GPU moviles. La conversion opera exclusivamente a 16 kHz mono y procesa fragmentos fijos de 2 segundos, mientras que la STFT, la STFT inversa y el ensamblado de fragmentos con solapamiento se ejecutan en el host. En un Galaxy S26, el archivo principal en GPU restauro 10 clips de prueba a 2,697 s por segundo de audio, es decir, por debajo del tiempo real: sirve para grabaciones, no para llamadas en directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder, 30 bloques de Mamba bidireccional (sobre tiempo y frecuencia) y decoders de magnitud y fase; grafo LiteRT/TFLite con STFT en host |
| Parametros totales | 9,6 M (red original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa fragmentos de 2 s de audio a 16 kHz con solapamiento de 0,25 s entre vecinos (inicio cada 1,75 s) |
| Tipos de cuantizacion | Pesos en float32 en los dos archivos disponibles (fp32) |
| Idiomas soportados | No es un modelo de idioma; soporta audio de voz generico a 16 kHz (el original acepta 8, 16, 22,05, 24, 32, 44,1 y 48 kHz) |
| Licencia | OpenMDW-1.1 (ademas LICENSE.mamba_ssm.txt con Apache 2.0) |
| Formato de pesos | TFLite/LiteRT (.tflite); original en safetensors probablemente, no confirmado en la informacion disponible |

## Arquitectura y entrenamiento

La red original emplea un encoder que transforma la entrada en representaciones de frecuencia, seguido de 30 bloques de Mamba bidireccional que modelan dependencias tanto en el eje temporal como en el frecuencial, y decoders separados para magnitud y fase. La conversion a LiteRT reimplementa esta misma funcion en float32 para GPU, con un grafo de 91.014 operaciones en el archivo principal; el archivo fastload reduce a 33.114 operaciones cambiando el orden del escaneo temporal en los bloques Mamba (bloques de 8 frames en lugar de un frame cada vez). El grafo recibe `[1, 2, T, 321]` (log1p del modulo y angulo de la STFT, con n_fft 640, hop 80 y ventana Hann periodica) y produce `[1, 3, T, 321]` (magnitud compresion y fase como componentes real e imaginaria). Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Restauracion universal de voz con una sola red: elimina ruido aditivo, reverberacion, clipping, limitacion de banda, artefactos de codec y perdida de paquetes.
- Preservacion del hablante principal con supresion de hablantes secundarios en audio con solapamiento (segun la model card del original).
- Procesamiento de audio degradado en resume (entrada audio-to-audio): entrada espectral y salida espectral reensambladas en el host.
- Ejecucion on-device en Android y GPU moviles mediante LiteRT, con version Python para escritorio (CPU con XNNPACK o GPU con Metal).
- No es un modelo generativo de texto ni de voz: no hace transcripcion, sintesis ni dialogo.
- No se documentan capacidades de tool calling, agentes ni multilingues.

## Casos de uso

- Restauracion de grabaciones de voz historicas o de calidad deficiente en dispositivos Android: el modelo corrige reverberacion, ruido y limitacion de banda en fragmentos de 2 s con solapamiento de 0,25 s, adecuado para archivos ya grabados.
- Limpieza de llamadas grabadas o podcasts antes de su publicacion: con STFT en host y grafo en GPU movil, se puede integrar en una app de edicion de audio que procese ficheros 16 kHz mono y los exporte en float32.
- Recuperacion de audio dañado por transmision: corrige artefactos de codec (por ejemplo Opus a 8 kb/s) y perdida de paquetes, util para archivos de voz recibidos por redes de baja calidad.
- Preprocesado para sistemas de reconocimiento de voz en el dispositivo: al mejorar la relacion señal-ruido antes de la transcripcion, reduce errores de ASR en entornos ruidosos, aunque deben medirse los beneficios reales.
- Aplicaciones de accesibilidad en movil: el archivo fastload, con menor memoria y carga mas rapida, es adecuado para telefonos con recursos limitados que necesiten restaurar audio grabado bajo demanda.
- Prototipado e investigacion en Python: el script de ejemplo con ai-edge-litert 2.3.0 permite validar la conversion y comparar los dos grafos en CPU (XNNPACK) o GPU (Metal en Mac) sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si aporta medidas de velocidad en un Galaxy S26 (medidas el 2026-11-03): el archivo principal en GPU restauro 10 clips de prueba a 2,697 s por segundo de audio, por debajo de tiempo real. Cargar el archivo principal tardo mas de un minuto; el archivo fastload tardomenos de un minuto. En GPU cada fragmento tarda mas con fastload.

## Requisitos de hardware

- VRAM/RAM: el archivo principal ocupa 54.155.412 bytes y el fastload 44.289.500 bytes; el tamaño del repo es de 0,1 GB.
- GPU recomendadas: el modelo esta pensado para GPU moviles (Galaxy S26 medido) y para ejecucion en escritorio con Metal en Mac; no se proporcionan requisitos de GPU de datacenter.
- Cabe en GPU consumer y en telefonos: si, verificado en Galaxy S26; el fastload es la opcion para telefonos con menos memoria.
- Opciones de despliegue: LiteRT (ai-edge-litert 2.3.0), grafo TFLite; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput: 2,697 s de proceso por segundo de audio en GPU de Galaxy S26 (principal); el fastload carga mas rapido pero procesa mas lento en GPU. No hay datos de latencia en CPU de escritorio ni throughput de datacenter.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de restauracion universal de voz con conversiones LiteRT equivalentes.

## Limitaciones y advertencias

- Mas lento que tiempo real en Galaxy S26 (2,697 s por segundo de audio): no apto para llamadas en directo, solo para grabaciones.
- Solo procesa audio a 16 kHz mono; otras frecuencias deben remuestrearse en el host antes de la inferencia.
- Procesa en fragmentos de 2 s con solapamiento de 0,25 s; para grabaciones de mas de 30 s hay que usar inferencia por bloques, como hace este repositorio.
- El tiempo de carga del archivo principal supera un minuto en Galaxy S26.
- El grafo requiere STFT/inverse STFT y ensamblado de fragmentos en el host: no es un modelo autocontenido de extremo a extremo en el dispositivo.
- La calidad de restauracion no tiene benchmarks publicados; las pruebas son cualitativas (espectrogramas de ejemplo).
- La licencia OpenMDW-1.1 impone condiciones cuyo uso comercial concreto no se detalla en la informacion disponible; revisar LICENSE.
- Incluye codigo de mamba_ssm bajo Apache 2.0 con su propio NOTICE.
- Riesgo de artefactos o alucinacion espectral en condiciones no vistas durante el entrenamiento; el original esta entrenado con clips de menos de 10 s, por lo que el manejo de contenido mas largo depende del chunking.
- No se han documentado sesgos por idioma ni de otro tipo; el modelo no es de idioma.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/NVIDIA-NemotronLabs-RE-USE-LiteRT
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Articulos referenciados en tags: arxiv:2603.02641 y arxiv:2606.25621 (URL: https://arxiv.org/abs/2603.02641, https://arxiv.org/abs/2606.25621)
- Repositorio mamba_ssm (referencia del NOTICE): no disponible
- Enlaces adicionales, demos o blogs: no disponibles en la informacion proporcionada
