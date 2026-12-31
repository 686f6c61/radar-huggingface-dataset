# Harsha001/MiniCPM-o-5_5-ROCmFPX-Unified-GGUF

## Resumen

MiniCPM-o 5.5 ROCmFPX Unified GGUF es una cuantizacion en formato GGUF del modelo multimodal openbmb/MiniCPM-o-5_5, desarrollado por OpenBMB y redistribuido aqui por Harsha001. La variante permite ejecutar un modelo "any-to-any" de aproximadamente 34.660 millones de parametros sobre GPUs AMD usando ROCm, Vulkan y una arquitectura llamada ROCmFPX (compatible con APUs Strix Halo y GPUs Radeon), algo poco habitual en el ecosistema GGUF, tradicionalmente dominado por CUDA.

El modelo base es un transformer disperso (MoE) con capacidades omni: procesa texto, imagenes en movimiento (video con una imagen por segundo) y audio, y genera tanto texto como voz sintetizada. Esta cuantizacion reduce el peso a 11,4 GB (2-bit) o 20,8 GB (Q4), manteniendo una divergencia KL frente a BF16 de 0,226 y 0,068 respectivamente, y consigue 82 tokens/s de generacion en un portatil Strix Halo de 13 pulgadas.

Su relevancia ahora radica en que lleva un modelo omni de 35B a hardware de consumo (16 GB de VRAM o mini-PC de 32 GB), con soporte de tool calling, vision y voz en tiempo real, y licencia Apache 2.0, permitiendo prototipos de asistentes multimodales ejecutados localmente sin nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (MoE) del modelo base MiniCPM-o 5.5, cuantizado en GGUF |
| Parametros totales | 34.660.008.576 (34,66B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de ejemplo `-c 32768` en la model card) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_Q8BASE (Q4) e IQ2_XXS_ROCMIQ (2-bit) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj F16 para vision y subcarpetas audio, tts, vision y token2wav-gguf |

## Arquitectura y entrenamiento

La cuantizacion se apoya en la arquitectura MoE del modelo base OpenBMB/MiniCPM-o-5_5, manteniendo los expertos en formatos comprimidos: en la variante Q4 se usan ROCmFP4 para los expertos y 8 bits para el resto de pesos; en la variante 2-bit se aplican ROCmIQ2_XXS y 3 bits a los expertos, con un metodo de redondeo que bajo la divergencia KL de 0,255 a 0,226 al mismo tamano. Las partes de vision y voz corresponden a los ficheros F16 originales de OpenBMB sin modificar, y el mmproj se construyo a partir de ellos para su uso en `llama-server`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. Si se documentan mediciones comparativas frente a BF16 evaluadas en CPU sobre 30 bloques de 2048 tokens no utilizados para cuantizar (KL de 0,068 para Q4 y 0,226 para 2-bit; coincidencia del token top-1 de 94,7% y 86,7% respectivamente). No se especifica un mecanismo de decodificacion especulativa ni attention lineal en la informacion disponible.

## Capacidades

- Generacion de texto y codigo, con soporte de tool calling (segun pruebas del autor en Strix Halo con Vulkan).
- Razonamiento "thinking" por defecto; la model card indica desactivarlo con `--chat-template-kwargs '{"enable_thinking": false}'` para respuestas cortas.
- Procesamiento de imagen (pipeline `any-to-any`): lectura de texto en imagenes, identificacion de colores, formas y posiciones.
- Comprension de audio y reconocimiento de voz (pregunta hablada y respuesta hablada, 3 de 3 aciertos en pruebas del autor).
- Generacion de voz sintetizada (TTS) via la utilidad `llama-omni-cli`, con `--lang en` o `--lang zh`.
- Modo conversacional omni con video: procesa sonido y una imagen por segundo en tiempo real (probado con un clip de 36 segundos).
- Capacidades multilingues: ingles y chino.
- Compatibilidad con endpoints de llama.cpp (`endpoints_compatible`) y soporte AMD ROCm y Vulkan.

## Casos de uso

- **Atencion al cliente con voz en dispositivo:** el modelo permite mantener conversaciones habladas en ingles o chino con respuesta TTS en menos de 2 segundos, sobre un portatil Strix Halo o un mini-PC de 32 GB, sin enviar audio a la nube.
- **Asistente de camara o vision en directo:** con el modo omni procesando una imagen por segundo se puede construir una demo de asistencia guiada (por ejemplo, lectura de carteles o paneles) en tiempo real; el autor valido un clip de 36 s con 0,4 s de coste por segundo de entrada.
- **Extraccion de contenido de facturas y documentos:** el fichero 2-bit leyo correctamente todas las lineas de una factura pequena y detecto colores, formas y posiciones, lo que permite montar un pipeline local de OCR estructurado en `llama-server` con el mmproj F16.
- **Generacion de codigo y llamadas a herramientas en entornos AMD:** la model card reporta tool calls funcionales sobre Vulkan, util para pipelines de automatizacion de desarrollo ejecutados en GPUs Radeon sin CUDA.
- **Asistente domestico para mini-PC o consola portatil:** al caber en 16 GB de VRAM con el fichero 2-bit (11,4 GB mas contexto, 1,1 GB de vision y aproximadamente 2,4 GB de voz), es viable desplegar un asistente multimodal local en dispositivos de consumo.
- **Prototipado de agentes multimodales:** con 32K de contexto y `endpoints_compatible`, se puede conectar a orquestadores de agentes para tareas multi-paso que combinen texto, imagen y audio.
- **Demos academicas de modelos omni en GPU no NVIDIA:** la combinacion ROCm + ROCmFPX + Vulkan permite reproducir investigacion sobre modelos any-to-any en laboratorios con hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento facilitados por el autor son las siguientes metricas de eficiencia y calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL vs BF16 (Q4) | 0,068 |
| Divergencia KL vs BF16 (2-bit) | 0,226 |
| Coincidencia top-1 vs BF16 (Q4) | 94,7% |
| Coincidencia top-1 vs BF16 (2-bit) | 86,7% |
| Velocidad de escritura (2-bit, Strix Halo, Vulkan) | 82 tokens/s |
| Velocidad de lectura de prompt | 1.830 tokens/s |
| Respuesta sobre imagen | 70 a 75 tokens/s |
| Latencia hasta iniciar respuesta hablada | 1,2 a 1,9 s |
| Generacion TTS | 12,3 s de voz en 7,5 s |

## Requisitos de hardware

- **VRAM estimada:** el fichero 2-bit ocupa 11,4 GB y el Q4 20,8 GB; hay que sumar aproximadamente 1,1 GB del mmproj si se usa vision y unos 2,4 GB adicionales para voz, mas el espacio de contexto (configurado a 32K en los ejemplos).
- **GPUs recomendadas:** AMD Radeon 8060S (APU Strix Halo) con Vulkan, GPUs AMD con ROCm (etiquetas rocm y rocmiq), y cualquier GPU con soporte Vulkan compatible con llama.cpp.
- **En GPU de consumo:** el fichero 2-bit cabe en GPUs de 16 GB y en equipos de 32 GB; el Q4 esta orientado a sistemas de 32 GB o superiores.
- **Opciones de despliegue:** `llama-server` (texto, imagen, tool calling) y `llama-omni-cli` (audio, TTS y modo omni con video) desde la rama `minicpm-o-55` del repositorio ROCmFPX, compilado con `-DGGML_VULKAN=ON`. No se indica compatibilidad con vLLM, Ollama o TGI.
- **Latencia y throughput:** 82 tokens/s de generacion y 1.830 tokens/s de prompt en un Strix Halo con Windows y Vulkan; la primera pregunta tras cargar tarda unos 4 segundos segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |ejecucion local en 16 GB |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 ROCmFPX (2-bit) | 34,66B | 32.768 (ejemplo) | Texto, imagen, audio, voz | Apache 2.0 | Si (11,4 GB) |
| MiniCPM-o 5.5 ROCmFPX (Q4) | 34,66B | 32.768 (ejemplo) | Texto, imagen, audio, voz | Apache 2.0 | No (20,8 GB) |
| Modelos omni de 7B a 10B (p. ej. Qwen2.5-Omni 7B) | no disponible en la informacion proporcionada | no disponible | Texto, imagen, audio | no disponible | Parcial |
| Modelos texto 32B en GGUF (p. ej. Qwen2.5-32B-Instruct) | 32B | no disponible | solo texto | no disponible | No en Q4 (aproximadamente 20 GB) |

Los datos de los modelos alternativos no provienen de la informacion proporcionada y se incluyen solo como referencia de categoria; no hay comparativa de rendimiento publicada por el autor.

## Limitaciones y advertencias

- El fichero 2-bit presenta errores de detalle: en una prueba el autor confunde una mochila roja con una chaqueta roja, y puede equivocarse en fechas dentro de respuestas largas.
- No hay pruebas del Q4 para imagen, video ni tool calling; solo se verifico el 2-bit para esas tareas.
- El modo voz funciona con ficheros grabados (WAV a 16 kHz mono); el autor indica que `llama-omni-cli` no funciona con microfono en directo, y el modo video en tiempo real solo se valido con un programa de prueba y un unico clip.
- Soporte de idiomas limitado a ingles y chino.
- La rama `minicpm-o-55` de ROCmFPX debe compilarse manualmente; el flujo requiere mantener las subcarpetas `audio`, `tts`, `vision` y `token2wav-gguf` junto al fichero GGUF.
- El sesgo del modelo base no se documenta en la model card y las cuantizaciones de 2 bits amplian el riesgo de alucinacion frente a BF16 (coincidencia top-1 del 86,7%).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que las dependencias (ROCmFPX y llama.cpp-omni, MIT) y los ficheros de audio/voz de OpenBMB no tengan restricciones adicionales.
- El repositorio no tiene descargas ni "likes" al momento de la ficha (0 descargas, 0 likes), lo que indica que es un artefacto nuevo y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/MiniCPM-o-5_5-ROCmFPX-Unified-GGUF
- Modelo base OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Rama de ROCmFPX para este modelo: https://github.com/HV3002/ROCmFPX/tree/minicpm-o-55
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- Herramienta llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
