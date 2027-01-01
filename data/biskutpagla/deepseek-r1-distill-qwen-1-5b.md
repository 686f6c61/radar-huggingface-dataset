# BiskutPagla/DeepSeek-R1-Distill-Qwen-1.5B

## Resumen

BiskutPagla/DeepSeek-R1-Distill-Qwen-1.5B es un espejo de los artefactos LiteRT de deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B empaquetados para su despliegue en Android mediante la pila LiteRT (antigua TFLite), la MediaPipe LLM Inference API y LiteRT-LM. Se trata, por tanto, de una conversion de un modelo derivado por destilacion de la familia DeepSeek-R1 sobre una base Qwen de 1,5 mil millones de parametros, orientado a generacion de texto conversacional y razonamiento.

Su relevancia practica radica en que permite ejecutar un modelo de razonamiento de ~1,5B parametros completamente en dispositivo (ciudadano, no servidor) en telefonos Android, con cuantizacion int8 dinamica y una ventana de contexto de hasta 4096 tokens. El paquete expone variantes con nombres como `DeepSeek-R1-Distill-Qwen-1.5B_multi-prefill-seq_q8_ekv4096.litertlm`, pensadas para la API Kotlin de LiteRT-LM.

El repositorio tiene licencia MIT, no acumula descargas ni valoraciones y fue creado y actualizado el 31 de diciembre de 2026. El tamaño del repositorio (34,2 GB) se debe al conjunto de variantes empaquetadas, no a un unico archivo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (heredada de Qwen, destilada de DeepSeek-R1); detalles internos completos no disponibles en la informacion proporcionada |
| Parametros totales | 1,5 mil millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la variante empaquetada (`..._ekv4096.litertlm`); la maxima del modelo base no se especifica |
| Tipos de cuantizacion | dynamic_int8 (pesos int8, activaciones float) en las variantes LiteRT; otras no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` y `.tflite` (flatbuffer LiteRT); no se enumeran archivos safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decodificador de 1,5B parametros obtenido por el procedimiento de destilacion de DeepSeek-R1 sobre la base Qwen-1.5B. La model card del repositorio espejo no documenta la arquitectura interna, el numero de capas, cabezas o dimensiones, ni detalla el proceso de destilacion (datos de entrenamiento, numero de tokens, uso de RLHF o DPO). Toda esa informacion debe consultarse en la model card del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B.

La contribucion tecnica de este repositorio es el empaquetado: las variantes estan convertidas y optimizadas para el runtime LiteRT en Android, con `dynamic_int8` como esquema de cuantizacion y soporte de multiples firmas de prefill (multi-prefill-sequence) para acelerar el procesamiento de prompts. El backend en CPU se acelera con el delegado XNNPACK de LiteRT, lo que habilita la inferencia sin GPU dedicada.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno (etiqueta `chat`, `pipeline_tag: text-generation`).
- Razonamiento paso a paso derivado de DeepSeek-R1: los modelos destilados de R1 emiten trazas de razonamiento entre etiquetas think antes de la respuesta final (comportamiento documentado en la familia DeepSeek-R1; la card de este espejo no lo detalla explicitamente).
- Ejecucion local en Android dentro de una app mediante LiteRT-LM o, en modo mantenimiento, la MediaPipe LLM Inference API.
- Soporte de KV cache gestionada por el runtime (la variante `ekv4096` reserva una memoria KV equivalente a 4096 tokens).
- Capacidades de herramienta (function calling), agentes, vision, audio o multilingues: no disponibles como capacidades documentadas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional sin conexion en Android: integrando el archivo `_multi-prefill-seq_q8_ekv4096.litertlm` en una app via `com.google.ai.edge.litertlm:litertlm-android`, el modelo atiende conversaciones de hasta 4096 tokens en el propio dispositivo sin enviar datos a la nube.
- Privacidad y cumplimiento en dispositivos gestionados: en entornos corporativos o sanitarios donde no se permite salida de datos a servidores externos, el despliegue on-device con LiteRT mantiene las conversaciones en el terminal.
- Prototipacion rapida en Colab: el repositorio incluye un notebook para familiarizarse con la pila LiteRT antes de pasar a un movil real, util para evaluar calidad y latencia de la cuantizacion int8.
- Generacion de borradores de texto en apps de productividad movil: con ~27 tokens/s de decodificacion en GPU de movil del segmento (Samsung S24 Ultra), sirve para redactar correos, notas o resumenes cortos de forma interactiva.
- Educacion y tutoria local: el modelo puede guiar explicaciones paso a paso con trazas de razonamiento, ejecutandose sin cuota de API ni red.
- Evaluacion de despliegue edge en investigacion: comparar latencia y memoria peak entre CPU (XNNPACK, 4 hilos) y GPU en dispositivos Android para estudiar el coste real de la cuantizacion int8 en modelos de razonamiento destilados.
- Uso como componente en la app Edge Gallery: probar el modelo dentro de la aplicacion de referencia de Google antes de integrarlo en desarrollos propios.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion proporcionada corresponden a inferencia en dispositivo (Samsung S24 Ultra, KV cache de 1280 tokens, multiples firmas de prefill). No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en el repositorio.

| Backend | Cuantizacion | Contexto | Prefill (tk/s) | Decode (tk/s) | TTFT (s) | Tamano (MB) | Peak RSS (MB) | GPU mem (MB) |
|---|---|---|---|---|---|---|---|---|
| CPU (XNNPACK, 4 hilos) | dynamic_int8 | 4096 | 166,50 | 26,35 | 6,41 | 1831,43 | 2221 | N/A |
| GPU | dynamic_int8 | 4096 | 927,54 | 26,98 | 5,46 | 1831,43 | 2096 | 1659 |

Notas: el tamano se mide sobre el flatbuffer `.tflite`; la inferencia en CPU se acelera con el delegado XNNPACK con 4 hilos; las cifras corresponden a ejecuciones en caliente con cache inicializada, por lo que el time-to-first-token de la primera ejecucion puede diferir.

## Requisitos de hardware

- VRAM/unidad de memoria esperada: la variante `dynamic_int8` ocupa ~1831 MB en disco y ~2,1-2,2 GB de RSS en ejecucion; en Android con GPU, el uso de memoria grafica medido es de ~1659 MB.
- GPU de movil: validado en Samsung S24 Ultra; otros SoC de gama alta Android con backend GPU compatible no disponibles.
- GPU de escritorio/servidor: no hay datos para A100, H100 ni RTX 4090 en este repositorio; el objetivo de despliegue declarado es Android/iOS/Web, no escritorio.
- Cabe en GPU de consumo: no aplica directamente; es un modelo pensado para movil. En un entorno de escritorio, un modelo de 1,5B en int8 aproximadamente 1,8 GB, pero el formato `.litertlm` no es el mas idoneo para ese caso.
- Opciones de despliegue: LiteRT-LM (Kotlin, Android), MediaPipe LLM Inference API (modo mantenimiento), Edge Gallery de Google; el uso en vLLM, llama.cpp, Ollama o TGI no esta cubierto por este repositorio.
- Latencia y throughput: 26,35 tk/s (CPU) y 26,98 tk/s (GPU) de decodificacion; 166,50 tk/s y 927,54 tk/s de prefill respectivamente, con TTFT de 6,41 s y 5,46 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiskutPagla/DeepSeek-R1-Distill-Qwen-1.5B (este) | 1,5B | 4096 (variante empaquetada) | Android via LiteRT/LiteRT-LM | MIT | HF (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (modelo base) | 1,5B | No disponible en esta ficha | Multiplataforma (safetensors, GGUF, etc.) | MIT (segun el espacio de trabajo de este repo) | Oficial, ampliamente usado |
| litert-community/DeepSeek-R1-Distill-Qwen-1.5B (origen del empaquetado) | 1,5B | 4096 | Android via LiteRT/LiteRT-LM | MIT | HF, canonico para LiteRT |
| Qwen2.5-1.5B-Instruct | ~1,5B | No disponible en esta ficha | Multiplataforma | Apache 2.0 | HF, ampliamente usado |

Advertencia: los datos de terceros modelos (base, litert-community, Qwen2.5) no estan detallados en la informacion proporcionada; las filas son orientativas por coincidencia de encuadre del repositorio y deben verificarse en sus cards respectivas.

## Limitaciones y advertencias

- Este repositorio es un espejo sin traccion: 0 descargas y 0 valoraciones al momento de la creacion de la ficha. La fuente canonica es `litert-community/DeepSeek-R1-Distill-Qwen-1.5B`.
- Modelo pequeno (1,5B): la destilacion de R1 sobre una base de 1,5B mantiene capacidad de razonamiento limitada comparada con DeepSeek-R1 de 671B; no es adecuada para tareas de razonamiento complejas o agenticas prolongadas.
- Riesgo de alucinacion presente, como en cualquier LLM de su escala; la emision de trazas de razonamiento entre etiquetas think consume tokens de la ventana de 4096 y puede reducir el espacio disponible para la respuesta.
- Ventana de contexto efectiva limitada a 4096 tokens en la variante empaquetada; la KV cache reservada en el ejemplo de benchmark se reduce a 1280 tokens en algunos ajustes.
- Idiomas: no documentados en el repositorio; no se puede garantizar rendimiento en castellano.
- Restricciones de despliegue: los archivos `.litertlm`/`.tflite` no son directamente utilizables en pipelines de servidor convencionales (vLLM, TGI, llama.cpp). Para eso, usar el modelo base en formato safetensors o GGUF.
- Rendimiento en Colab: la propia card advierte que el rendimiento en Colab puede ser mucho peor que en dispositivos reales, ya que la pila esta optimizada para Android/iOS/Web.
- La MediaPipe LLM Inference API esta en modo mantenimiento: la ruta recomendada es LiteRT-LM.
- Licencia MIT permite uso comercial, pero se recomienda revisar tambien los terminos del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B y de Qwen.

## Enlaces

- Repositorio espejo: https://huggingface.co/BiskutPagla/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio canonico LiteRT: https://huggingface.co/litert-community/DeepSeek-R1-Distill-Qwen-1.5B
- LiteRT (antigua TFLite): https://ai.google.dev/edge/litert
- MediaPipe LLM Inference API: https://ai.google.dev/edge/mediapipe/solutions/genai/llm_inference
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Guia Kotlin de LiteRT-LM: https://ai.google.dev/edge/litert-lm/android
- Edge Gallery (GitHub): https://github.com/google-ai-edge/gallery
- Edge Gallery (Google Play): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- LiteRT samples: https://github.com/google-ai-edge/litert-samples
- Notebook de Colab: https://colab.research.google.com/#fileId=https://huggingface.co/litert-community/DeepSeek-R1-Distill-Qwen-1.5B/blob/main/notebook.ipynb
- XNNPACK: https://github.com/google/XNNPACK
