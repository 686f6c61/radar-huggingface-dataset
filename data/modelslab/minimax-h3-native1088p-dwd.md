# ModelsLab/MiniMax-H3-Native1088p-DWD

## Resumen

MiniMax-H3-Native1088p-DWD es un paquete de pesos complementarios para la generacion de video con el modelo MiniMax-H3, publicado por ModelsLab sobre el checkpoint base multimodalart/MiniMax-H3-Pruned. Incluye un LoRA de rango 32 entrenado para la resolucion nativa 1088p (1920x1088 y 1088x1920) y un decodificador Ref2VA-DWD (Decoding-Without-a-Decoder) de 589 millones de parametros que sustituye al decodificador convencional del VAE de video.

El bloque LoRA se aplica sobre las 50 capas DiT (bloques transformer de difusion) del transformer_ref en su variante Ref2VA, entrenado con masters 4K publicos y pensado para fusionarse permanentemente en FP32 con escala 0,40 antes de cuantizar a MXFP8, de modo que no anade coste de inferencia en tiempo de ejecucion. El decodificador DWD se inicializa a partir del adaptador anti-flicker pi-H3 1.5 y se destila sobre el modelo BF16 oficial con perdidas L1, Sobel, LPIPS y consistencia temporal, reduciendo en 5,2 GB la VRAM necesaria y logrando decodificaciones de 0,82 s para clips de 5 s a 1088p.

Es relevante porque aborda dos cuellos de botella tipicos de los modelos de video abiertos: el coste del decodificador de latentes a pixeles y el flickering temporal en resoluciones altas. El repo ocupa 1,6 GB y la informacion publicada no incluye detalles sobre la arquitectura completa del modelo base ni sobre benchmarks comparativos con otros generadores de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) Ref2VA con adaptador DWD para decodificacion de latentes; LoRA de atencion y MLP de rango 32 sobre los 50 bloques DiT |
| Parametros totales | No disponible para el modelo base; el decodificador Ref2VADWDDecoder tiene 589 millones de parametros; el adaptador LoopedH3V2Adapter archivado pesa 87 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de video; no se especifica ventana de contexto) |
| Tipos de cuantizacion | MXFP8 para inferencia en B200 (SM100); fusion del LoRA en FP32 con escala 0,40; pesos oficiales en BF16 |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (LoRA y decodificador DWD; adaptador LoopedH3V2Adapter en directorio aparte) |

## Arquitectura y entrenamiento

El modelo se construye sobre MiniMax-H3 en su variante Ref2VA (referencia a video/audio), con un transformer de difusion de 50 bloques DiT. El LoRA de rango 32 cubre atencion y MLP de todos los bloques y se entrena sobre videos maestros 4K publicos para la resolucion nativa 1088p; la documentacion indica que debe fusionarse de forma permanente en FP32 con escala 0,40 antes de cuantizar a MXFP8, una operacion con cero milisegundos de sobrecoste en inferencia. El decodificador DWD (RMSNorm, afinidad por canal y cabecera SolH3DWDHead) sustituye al decoder tradicional, se inicializa desde el adaptador anti-flicker pi-H3 1.5 y se destila sobre el Ref2VA oficial en BF16, con combinaciones de referencia unica, multiples referencias, 1088p y 768p.

La destilacion de DWD emplea perdidas L1, Sobel, LPIPS y consistencia temporal anti-flicker, y alcanza 33,59 dB de PSNR en un conjunto retenido a 1088p y 0,0131 de LPIPS. El stack de produccion verificado en B200 (SM100) combina un AOTMXFP8Linear fusionado de 21,56 GB, AOTInductor regional, SM100 FA4 MXFP8 para los pasos 0 y 1, Q-Skip Sol-Attn con umbrales tau de 1,0, 1,15, 1,4 y 1,5 para los pasos 2 y 3, y el decodificador Ref2VA-DWD. Ademas, se incluye un adaptador opcional LoopedH3V2Adapter (87 MB) con Flow-GRPO para niveles de calidad de mayor computo.

## Capacidades

- Generacion de video a resolucion nativa 1088p, tanto en formato horizontal 1920x1088 como vertical 1088x1920.
- Generacion condicionada por referencias (Ref2VA): admite configuraciones de una o varias imagenes de referencia.
- Soporte de audio: los datos de produccion incluyen clips de 4 imagenes mas audio a 1088p para 6 s (141 fotogramas).
- Generacion de duraciones variables: de 5 s (124 fotogramas) a 15 s (362 fotogramas con chunk_latents de 35 o 55).
- Control de movimiento adicional mediante Fun-ControlNet-Union-2.0 (verificado a 124 fotogramas en 1088p).
- Decodificacion mejorada temporalmente con DWD, disenada para reducir flickering.
- Integracion en pipelines de difusion con pasos de muestreo reducidos (Q-Skip Sol-Attn en los pasos 2 y 3).
- No se documentan capacidades de texto, tool calling, agentes ni razonamiento general; el modelo es exclusivamente de generacion de video.

## Casos de uso

- Generacion de anuncios cortos en 1088p vertical (1088x1920): con 23-25 s para 5 s de video en B200, resulta viable producir variantes de anuncio multicliente en un pipeline por lotes a partir de imagenes de referencia del producto.
- Produccion de clips con audio y multiples referencias: la configuracion verificada de 6 s con 4 imagenes mas audio permite generar escenas de marca que mantengan coherencia de personaje y producto sobre varias referencias.
- Escenas largas de 10 a 15 s para contenido editorial o redes sociales: con 70,5 s para 10 s y 140,3 s para 15 s (chunk_latents=35/55), el modelo cubre tomas continuas sin ensamblaje manual de clips cortos.
- Video vertical para plataformas moviles: la salida nativa 1088x1920 evita el reencuadre posterior y el reescalado que degrada el resultado de modelos entrenados solo en horizontal.
- Prototipado en un entorno con una sola GPU de 96 GB: el decodificador DWD ahorra 5,2 GB de VRAM y la llamada reduccion a MXFP8 con fusion de LoRA permite desplegar el stack en una GPU de 80-96 GB con offload de Qwen.
- Generacion con control de movimiento: el uso de Fun-ControlNet-Union-2.0 sobre el stack (32,6 s para 124 fotogramas) permite aplicar trayectorias o poses de camara en produccion de video musical o editorial.
- Investigacion sobre decodificacion de latentes: el par DWD discriminado y el decodificador convencional permiten evaluar el compromiso entre PSNR (33,59 dB), LPIPS (0,0131) y coste de decodificacion (0,82-2,39 s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad generativa (como VBench o EvalCrafter) en la informacion disponible. Los unicos datos numericos publicados son metricas de reconstruccion del decodificador DWD y tiempos de inferencia del stack verificado en B200:

| Metrica | Valor |
|---|---|
| PSNR en 1088p (conjunto retenido) | 33,59 dB |
| LPIPS en 1088p | 0,0131 |
| 5 s 1088p (124 fotogramas) | 23,3-25,1 s totales; 0,82 s DWD |
| 6 s 1088p (141 fotogramas, 4 imagenes + audio) | 34,7 s totales; 0,94 s DWD |
| 10 s 1088p (243 fotogramas) | 70,5 s totales; 1,64 s DWD |
| 15 s 1088p (362 fotogramas) | 140,3 s totales; 2,39 s DWD; menos de 70 GB de VRAM pico con offload de Qwen en GPU de 96 GB |
| Fun-ControlNet-Union-2.0 (124 fotogramas, 1088p) | 32,6 s totales; 0,825 s DWD; min_cos_q = 0,9995 |

## Requisitos de hardware

- VRAM: el stack completo ocupa un AOTMXFP8Linear fusionado de 21,56 GB; con el decodificador DWD el pico a 15 s y chunks de 35/55 fotogramas se mantiene por debajo de 70 GB en una GPU de 96 GB, incluyendo offload del modelo Qwen. El DWD reduce 5,2 GB frente a la decodificacion convencional.
- GPU recomendadas: los datos verificados corresponden a NVIDIA B200 (SM100), con kernels SM100 FA4 MXFP8 y AOTInductor regional. Una GPU de 96 GB (p. ej. H100 o H200) del mismo autor soporta el pipeline con offload de Qwen.
- Cabe en GPU consumer: no disponible; no hay datos publicados para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: el material usa AOTInductor regional y AOTMXFP8Linear, lo que indica un pipeline compilado especifico para SM100; no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,82 s de decodificacion DWD para 5 s de video a 1088p; en total, 23,3-25,1 s por 5 s generados en B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Native1088p-DWD | No disponible (DWD: 589 M; LoRA rango 32 sobre 50 bloques DiT) | Hasta 15 s a 1088p en la validacion publicada | 23,3-25,1 s para 5 s en B200; PSNR DWD 33,59 dB | other | Hugging Face (ModelsLab) |
| multimodalart/MiniMax-H3-Pruned (base) | No disponible | No disponible | No disponible; el DWD se destila sobre el BF16 oficial | No disponible | Hugging Face |
| pi-H3 (Lakonik/pi-H3) | No disponible | No disponible | Adaptador anti-flicker usado como inicializacion del DWD | No disponible | Hugging Face |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros generadores de video abiertos como Wan, HunyuanVideo o CogVideoX; la comparativa queda limitada a los artefactos de la propia familia MiniMax-H3.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los terminos, por lo que el uso comercial requiere consultar la licencia completa del base model multimodalart/MiniMax-H3-Pruned antes de desplegar en produccion.
- Los tiempos y niveles de VRAM publicados corresponden exclusivamente a B200 (SM100) con kernels MXFP8; no hay verificacion en otras arquitecturas, por lo que los requisitos en Ampere, Ada o Hopper son desconocidos.
- El LoRA debe fusionarse en FP32 con escala 0,40; una aplicacion o fusion incorrecta (por ejemplo, no fijar la escala o fusionar tras cuantizar) puede degradar el resultado.
- La resolucion nativa esta limitada a 1088p; no se documenta soporte para 2K, 4K ni interpolacion de fotogramas.
- No se documentan idiomas de prompts ni sesgos; el modelo se evalua solo con prompts en ingles en la documentacion.
- El decodificador DWD sustituye al decoder convencional; no se publican comparativas de calidad percibida frente a este, solo metricas de PSNR y LPIPS.
- El adaptador LoopedH3V2Adapter (Flow-GRPO) es opcional y de alto computo; su rendimiento no esta verificado en los tiempos de produccion publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-28, sin historial de validacion por terceros.
- El pipeline no esta declarado en los metadatos de Hugging Face, por lo que la integracion con distintas librerias puede requerir scripting manual.

## Enlaces

- Hugging Face: https://huggingface.co/ModelsLab/MiniMax-H3-Native1088p-DWD
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Adaptador pi-H3: https://huggingface.co/Lakonik/pi-H3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
