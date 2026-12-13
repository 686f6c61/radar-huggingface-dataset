# litert-community/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B es un modelo de lenguaje y visión (vision-language) desarrollado por Liquid AI, disenado especificamente para comprension visual en dispositivos (on-device). Esta ficha corresponde a la conversion del modelo original a LiteRT-LM, realizada por la comunidad litert-community, que empaqueta los pesos en formato `.litertlm` optimizado para inferencia en dispositivos moviles y edge con el runtime LiteRT de Google.

El modelo base cuenta con 1.92B parametros totales, distribuidos en un decodificador de lenguaje LFM3 de 1.73B parametros (24 capas: 13 convoluciones cortas con gating, 5 capas de atencion con ventana deslizante y 6 capas de atencion global), un codificador visual de 164M parametros (14 capas: 8 convoluciones 2D depthwise con gating y 6 capas de atencion bidireccional) y un proyector de 25M parametros. Procesa texto, imagenes y video, aunque los archivos de esta conversion solo admiten texto e imagenes.

La relevancia de esta version LiteRT radica en su optimizacion para hardware movil: el archivo int4 decodifica 37.88 tokens/s en la GPU de un Galaxy S26 tras un prefill de 1.024 tokens, frente a 14.96 tokens/s del archivo float16. Esta disponible en tres variantes (int4 con contexto 2.048, int4 con contexto 4.096 y float16) y en paquetes AOT precompilados para NPU de Google Tensor G6 y Qualcomm SM8850.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: decodificador LFM3 con convoluciones cortas con gating, atencion de ventana deslizante y atencion global; codificador visual con convoluciones depthwise 2D y atencion bidireccional |
| Parametros totales | 1.92B (1.73B LM + 164M vision encoder + 25M projector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`int4` y `f16`) o 4.096 tokens (`int4_ctx4096`) |
| Tipos de cuantizacion | int4 (bloques de 32, proyeccion de salida int8, embeddings int8), fp16 (embeddings int8), vision encoder fp32, adaptador fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM), con paquetes AOT NPU y CPU precompilados |
| Tamano de archivo | int4: 2.07 GB; f16: 4.44 GB |
| Entrada de imagen | 512 x 512 px, 256 tokens por imagen |
| Libreria | litert-lm 0.18.1 |

## Arquitectura y entrenamiento

El modelo combina un decodificador de lenguaje LFM3 con un codificador visual en una arquitectura hibrida. El decodificador de 24 capas alterna 13 convoluciones cortas con gating (gated short convolutions), 5 capas de atencion con ventana deslizante y 6 capas de atencion global, un diseno que busca reducir el coste computacional del mecanismo de atencion manteniendo capacidad de contexto. El codificador visual de 14 capas emplea 8 convoluciones 2D depthwise con gating y 6 capas de atencion bidireccional, y se conecta al decodificador mediante un proyector de 25M parametros. Cada imagen se tokeniza en 256 tokens a resolucion 512 x 512.

El modelo base incorpora un modo de razonamiento por defecto: genera un bloque de etiquetas think antes de emitir la respuesta final. La conversion a LiteRT-LM se realizo con litert-torch (release 0.10.0 para el codificador visual y commit f61d0b7 de main para el decodificador de texto) y litert-lm-builder 0.18.1. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo original.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text).
- Razonamiento visual: responde preguntas sobre el contenido de imagenes con una unica respuesta correcta (verificado en Galaxy S26, Pixel 8a y Mac con 7, 7 y 18 preguntas correctas respectivamente).
- Modo de razonamiento (thinking) activable o desactivable, con bloque de etiquetas think antes de la respuesta.
- Localizacion de objetos en imagenes: capacidad de indicar donde colocar un objeto en una foto (21 de 30 solicitudes correctas con el archivo de contexto 4.096 y thinking activado).
- Procesamiento de video en el modelo original (no incluido en esta conversion LiteRT).
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia visual en dispositivos moviles: el modelo puede responder preguntas sobre fotos capturadas por el usuario directamente en el telefono, sin conexion a la nube, gracias a su tamano de 2.07 GB en int4 y su velocidad de 37.88 tokens/s en GPU movil.
- Accesibilidad para personas con discapacidad visual: descripcion de imagenes en tiempo real en el dispositivo, con latencia baja y sin enviar datos personales a servidores externos.
- Analisis de documentos y capturas de pantalla: extraccion de informacion de imagenes de documentos, facturas o interfaces de usuario en aplicaciones moviles, aprovechando la ventana de contexto de 4.096 tokens para prompts largos.
- Verificacion de inventario o control de calidad en campo: un tecnico fotografia un producto o componente y el modelo responde preguntas sobre su estado o ubicacion, con el modo thinking activado para razonamiento mas cuidadoso.
- Asistente de navegacion visual para robots o drones de bajo consumo: integracion del paquete AOT NPU precompilado para Google Tensor G6 o Qualcomm SM8850 en pipelines de percepcion embebidos.
- Prototipado rapido de aplicaciones multimodales: uso de los fixtures de imagenes 512 x 512 incluidos en el repositorio para validar pipelines de inferencia LiteRT-LM antes de desplegar en produccion.
- Educacion interactiva: aplicaciones que muestran una imagen (mapa, diagrama, fotografia cientifica) y permiten al estudiante hacer preguntas sobre ella en un dispositivo de bajo coste.

## Benchmarks y rendimiento

| Metrica | int4 (ctx 2048) | int4 (ctx 4096) | f16 |
|---|---|---|---|
| Decodificacion en Galaxy S26 GPU (tokens/s, tras prefill de 1.024) | 37.88 | 34.35 | 14.96 |
| Decodificacion en Galaxy S26 GPU (tokens/s, tras prefill de 1.024) | 37.65 | 34.35 | no disponible |
| Precisión en preguntas visuales con respuesta unica (Galaxy S26 / Pixel 8a / Mac) | 7 / 7 / 18 correctas | no disponible | al menos igual que int4 |
| Solicitudes de colocacion de objeto resueltas (30 total, Mac GPU) | 17 | 21 | no disponible |
| Solicitudes sin respuesta por agotar contexto (30 total, Mac GPU) | 7 | 0 | no disponible |
| Memoria en Pixel 8a | >1.4 GB por debajo del limite de prueba | no disponible | en el limite |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2.07 GB para los archivos int4, 4.44 GB para el archivo float16.
- GPU moviles verificadas: Galaxy S26 GPU (37.88 tokens/s en int4), Pixel 8a GPU (el int4 queda mas de 1.4 GB por debajo del limite de memoria de la prueba, mientras que el f16 esta en el limite).
- GPU de escritorio verificada: Mac GPU (funciona con los tres archivos).
- Paquetes AOT precompilados para NPU: Google Tensor G6 y Qualcomm SM8850, ademas de un paquete CPU dynamic-int8.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2.5 GB de VRAM para int4 o 5 GB para f16.
- Opciones de despliegue: runtime LiteRT-LM 0.18.1 (los archivos `.litertlm` no son compatibles con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: 37.88 tokens/s en Galaxy S26 GPU con int4; 14.96 tokens/s con f16 en el mismo dispositivo. El archivo int4 con contexto 4.096 decodifica un 9 % mas lento que el de 2.048 en Galaxy S26 y un 11 % mas lento en Mac GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-LiteRT (esta ficha) | 1.92B | 2.048 / 4.096 | `.litertlm` | lfm1.0 | Hugging Face, litert-community |
| LiquidAI/LFM3-VL-2B (original) | 1.92B | no disponible | safetensors | lfm1.0 | Hugging Face, Liquid AI |
| LiquidAI/LFM3-VL-2B-GGUF | 1.92B | no disponible | GGUF | lfm1.0 | Hugging Face, Liquid AI |
| LiquidAI/LFM3-VL-2B-MLX-4bit | 1.92B | no disponible | MLX | lfm1.0 | Hugging Face, Liquid AI |
| LiquidAI/LFM3-VL-2B-ONNX | 1.92B | no disponible | ONNX | lfm1.0 | Hugging Face, Liquid AI |

Las cuatro variantes comparten los mismos pesos y arquitectura; difieren en el formato de empaquetado y el runtime de destino. No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La resolucion de entrada esta fijada a 512 x 512: LiteRT-LM 0.18.1 estira la imagen sin mantener la relacion de aspecto ni la orientacion EXIF, por lo que es necesario rotar y redimensionar la imagen antes de la inferencia.
- El video no esta incluido en esta conversion, aunque el modelo original lo soporta.
- El archivo int4 con contexto 2.048 puede agotar el contexto cuando el modo thinking esta activado y la respuesta es larga: en 7 de 30 solicitudes de colocacion de objetos no se emitio respuesta. Se recomienda usar `int4_ctx4096` en esos casos.
- El archivo float16 se acerca al limite de memoria en dispositivos como el Pixel 8a; el int4 es mas seguro en moviles de gama media.
- El modo thinking consume tokens adicionales y reduce el throughput efectivo.
- La licencia lfm1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE incluido en el repositorio antes de desplegar en produccion.
- No se documentan sesgos especificos, pero al ser un modelo entrenado principalmente en ingles, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las respuestas sobre imagenes deben validarse en aplicaciones criticas.
- El formato `.litertlm` requiere el runtime LiteRT-LM y no es compatible con los runners de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Version GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Version MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-4bit
- Version ONNX: https://huggingface.co/LiquidAI/LFM3-VL-2B-ONNX
- Licencia: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LICENSE
