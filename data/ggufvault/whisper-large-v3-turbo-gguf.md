# ggufvault/whisper-large-v3-turbo-GGUF

## Resumen

`ggufvault/whisper-large-v3-turbo-GGUF` es una recopilación de pesos cuantizados en formato GGUF del modelo de reconocimiento automático del habla Whisper large-v3-turbo, desarrollado originalmente por OpenAI. La cuantización la publica el usuario ggufvault y se ha construido con las herramientas de whisper.cpp y llama.cpp, lo que permite ejecutar la transcripción en local sobre CPU o GPU sin depender de la API de OpenAI.

El modelo base es Whisper large-v3-turbo, una variante reducida del large-v3 con 809 millones de parámetros (frente a los 1.550 millones del large-v3 completo). Mantiene la arquitectura encoder-decoder de Whisper y cubre ocho idiomas declarados en la model card (inglés, chino, alemán, español, ruso, coreano, francés y japonés). El repositorio ofrece tres cuantizaciones: q8_0 (0,87 GB), q5_0 (0,57 GB) y q4_0 (0,47 GB), con requisitos de memoria entre aproximadamente 1,1 y 1,5 GB.

Su relevancia práctica radica en que reduce el coste de despliegue de un modelo ASR de calidad cercana al original a un tamaño que cabe en portátiles, equipos de borde y contenedores pequeños, y se integra con runtimes habituales del ecosistema GGUF (whisper.cpp, llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhisperForConditionalGeneration (transformer encoder-decoder) |
| Parametros totales | 809 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos en Whisper estándar) |
| Tipos de cuantizacion | q8_0, q5_0, q4_0 |
| Idiomas soportados | en, zh, de, es, ru, ko, fr, ja |
| Licencia | MIT |
| Formato de pesos | GGUF / binario GGML para whisper.cpp y llama.cpp |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Whisper: un encoder transformer que procesa espectrogramas mel logarítmicos del audio y un decoder transformer autorregresivo que genera tokens de texto, con tokens especiales para transcripción, traducción e identificación de idioma. La variante "turbo" reduce el número de capas del decoder respecto al large-v3 completo, lo que explica la caída de 1.550 a 809 millones de parámetros y una inferencia sustancialmente más rápida.

Esta ficha corresponde únicamente a la cuantización publicada por ggufvault: los pesos se han convertido a GGML/GGUF mediante whisper.cpp y llama.cpp con cuantizaciones estáticas de 8, 5 y 4 bits. La model card no detalla el volumen de datos de entrenamiento, la composición del corpus ni si hubo etapas de ajuste con RLHF o DPO en el modelo base; esa información pertenece a la model card de `openai/whisper-large-v3-turbo`, que no se ha reproducido en la información disponible.

## Capacidades

- Transcripción de voz a texto en ocho idiomas declarados: inglés, chino, alemán, español, ruso, coreano, francés y japonés.
- Detección automática del idioma del audio en el pipeline estándar de Whisper.
- Traducción de audio a texto en inglés (capacidad heredada del modelo base de Whisper).
- Procesamiento de audio en segmentos de 30 segundos con contexto de prompt previo para continuidad entre segmentos.
- Ejecución local en CPU, GPU (CUDA, Metal, Vulkan) y configuraciones híbridas gracias al formato GGUF.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible` en el repositorio).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo estrictamente de ASR.
- No dispone de modo de razonamiento ni capacidades de visión, audio generativo o diálogo conversacional.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio de forma privada en el propio equipo, sin enviar datos a servicios externos, usando la cuantización q8_0 para máxima fidelidad con tan solo 0,87 GB de pesos.
- Subtitulado de vídeo en español y otros siete idiomas: el pipeline puede generar transcripciones sincronizadas en lotes sobre CPU o GPU moderada, y la salida sirve como base para archivos de subtítulos.
- Asistentes de voz en aplicaciones de escritorio: el bajo requisito de memoria (~1,1 GB con q4_0) permite integrar el modelo en aplicaciones de escritorio o extensiones como Open WebUI y LM Studio sin dependencias en la nube.
- Servicios de transcripción en el borde: en Raspberry Pi, mini-PC o dispositivos industriales, la cuantización q4_0 ofrece inferencia local para comandos de voz, registros de campo o dictado.
- Análisis de grabaciones de atención al cliente: la cuantización q5_0 equilibra tamaño (0,57 GB) y precisión para transcribir grandes volúmenes de llamadas en servidores sin GPU dedicada.
- Accesibilidad y aplicaciones para personas con discapacidad auditiva: transcripción casi en tiempo real de conversaciones o clases grabadas, desplegable en portátiles con GPU integrada.
- Traducción de audio a texto en inglés: uso de la capacidad de traducción heredada de Whisper para generar resúmenes en inglés a partir de audio en los otros idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate) ni comparativas frente al modelo base sin cuantizar; tan solo afirma que q8_0 es "virtualmente indistinguible de BF16" sin aportar cifras.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~1,5 GB para q8_0, ~1,2 GB para q5_0 y ~1,1 GB para q4_0.
- Cabe en cualquier GPU de consumo actual: GTX 1650, RTX 3050, RTX 4090, Apple Silicon de cualquier generación y GPUs integradas recientes con al menos 2 GB asignados.
- Funciona en CPU: el formato GGML con cuantización de enteros y soporte AVX2/AVX512 permite inferencia sin GPU; en CPU la latencia es mayor pero viable en equipos de escritorio modernos.
- Opciones de despliegue documentadas: whisper.cpp (`whisper-cli -m whisper-large-v3-turbo-q8_0.bin -f audio.wav`), llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Configuraciones híbridas GPU+RAM permiten cargar modelos mayores con offload parcial.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Memoria aproximada |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-GGUF (este repo, q8_0) | 809 M | 8 | MIT | GGUF (whisper.cpp) | ~1,5 GB |
| openai/whisper-large-v3-turbo (base completo) | 809 M | 8+ | MIT | safetensors (PyTorch) | ~3,2 GB en BF16 |
| openai/whisper-large-v3 (tamaño completo) | 1.550 M | 99 según la model card de Whisper | MIT | safetensors | ~6 GB en BF16 |

Los modelos comparables proceden del propio linaje de OpenAI; los datos de idiomas del large-v3 completo proceden de la documentación general de Whisper y no se han verificado en la información proporcionada. No se dispone de resultados de benchmarks comparativos en el repositorio.

## Limitaciones y advertencias

- La cuantización reduce la precisión: las etiquetas q4_0 y q5_0 indican menor fidelidad que el modelo base en BF16, especialmente en audio con ruido o idiomas menos representados.
- La cuantización es estática (q8_0, q5_0, q4_0) sin matriz de importancia (no se ofrecen variantes K-quant o I-quant más eficientes por bit en este repositorio).
- Riesgo de alucinación en transcripción: Whisper puede inventar texto en segmentos de silencio o audio ininteligible, un comportamiento conocido del modelo base.
- Cobertura lingüística limitada declarada a ocho idiomas; no se garantiza el rendimiento en otros idiomas aunque Whisper base los conociera.
- La ventana de procesamiento de Whisper es de 30 segundos por segmento; audios más largos requieren partición y gestión de prompts de continuidad.
- Sesgos: no se documentan análisis de sesgos en la model card; los sesgos heredados del modelo base de OpenAI no se abordan en este repositorio.
- Licencia MIT: permite uso comercial, pero la model card recomienda revisar la licencia y las condiciones del modelo base antes de despliegues comerciales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad de los archivos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/whisper-large-v3-turbo-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Linaje previo: https://huggingface.co/openai/whisper-large-v3
- Cuantización con llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de funcionalidades de cuantización: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantizaciones GGUF: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Botón de descarga directa q8_0: https://huggingface.co/ggufvault/whisper-large-v3-turbo-GGUF/resolve/main/whisper-large-v3-turbo-q8_0.bin
