# litert-community/LFM2-2.6B

## Resumen

LFM2-2.6B es un modelo de lenguaje de 2.569.272.320 parámetros desarrollado por Liquid AI, diseñado específicamente para ejecución en dispositivo (on-device) y entornos edge. Esta ficha corresponde a la conversión realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), el runtime de Google para inferencia optimizada en hardware móvil y de escritorio. El modelo base emplea una arquitectura híbrida poco convencional: 30 capas en las que 22 son convolucionales y solo 8 son de atención, lo que reduce el coste computacional frente a un transformer denso equivalente.

La relevancia de esta conversión radica en que permite desplegar un modelo de 2.6B parámetros en GPUs integradas, móviles Android (probado en Snapdragon Galaxy S26) y CPUs de portátiles, con archivos cuantizados de 1,53 GB en int4. Liquid AI posiciona LFM2 para tareas agénticas, extracción de datos, RAG, escritura creativa y conversaciones multi-turno, y desaconseja explícitamente su uso en tareas intensivas en conocimiento o programación. Es el único modelo de la familia LFM2 que incorpora razonamiento híbrido dinámico mediante etiquetas think.

El contexto declarado por Liquid AI es de 32.768 tokens, aunque los archivos de esta conversión están limitados a 4.096 tokens. La licencia es LFM1.0 (lfm1.0), una licencia propia de Liquid AI con posibles restricciones para uso comercial que conviene revisar antes de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 30 capas (22 convolucionales + 8 de atención) |
| Parámetros totales | 2.569.272.320 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) / 4.096 tokens en estos archivos |
| Tipos de cuantización | int4 (blockwise-32 + OCTAV en lineales, int8 en lm_head y embedding), int8 (dinámica en lineales + embedding int8, convoluciones en float) |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, japonés, coreano y español |
| Licencia | lfm1.0 (other) |
| Formato de pesos | .litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

LFM2-2.6B emplea una arquitectura híbrida que combina capas convolucionales (ShortConv) con capas de atención: de las 30 capas totales, 22 son convolucionales y 8 de atención. Este diseño busca reducir el coste de atención cuadrática manteniendo capacidad de modelado de secuencias largas, algo especialmente relevante para inferencia en dispositivo donde el ancho de banda de memoria y el consumo energético son limitantes. Los archivos de esta conversión aplican recetas de cuantización específicas: int4 blockwise con tamaño de bloque 32 y OCTAV en las capas lineales, con lm_head y embedding en int8; en la variante int8, las convoluciones ShortConv mantienen filtros en float y el estado en formato channels-last.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. Liquid AI indica que LFM2-2.6B es el único modelo de la familia que usa razonamiento híbrido dinámico, generando una traza de razonamiento entre etiquetas think para prompts complejos o multilingües. La conversión a LiteRT-LM se realizó con litert-torch e incluye variantes con composites GPU para distintos backends.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento híbrido dinámico: genera traza de razonamiento entre etiquetas think en prompts complejos o multilingües.
- Extracción de datos estructurados (probado con extracción de fechas en texto).
- Soporte multilingüe en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Capacidad para tareas agénticas y RAG según las recomendaciones de Liquid AI.
- Escritura creativa.
- No está recomendado por el autor para tareas intensivas en conocimiento ni programación.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Extracción de datos en dispositivo: el modelo puede procesar texto localmente para extraer entidades, fechas o campos estructurados sin enviar datos a la nube; la model card documenta precisamente una prueba de extracción de fechas, y su tamaño int4 de 1,53 GB lo hace viable en móviles.
- Asistentes conversacionales offline en aplicaciones Android: con 4.096 tokens de contexto en estos archivos y decodificación de 31,1 tok/s en GPU de Galaxy S26, permite conversaciones multi-turno locales con latencia aceptable.
- RAG ligero en edge: combinado con un índice vectorial local, el modelo puede responder preguntas sobre documentación privada manteniendo los datos en el dispositivo, un escenario para el que Liquid AI lo posiciona explícitamente.
- Escritura creativa y generación de borradores en herramientas de escritorio: su naturaleza on-device permite integración en editores sin dependencia de API externa.
- Procesamiento multilingüe en movilidad: al soportar ocho idiomas, sirve para aplicaciones de traducción o asistencia en viaje que funcionen sin conexión.
- Filtrado y clasificación de texto en pipelines locales: tareas de extracción y transformación de datos donde no se requiere conocimiento profundo pero sí baja latencia y privacidad.
- Prototipado de agentes en hardware de consumo: permite validar flujos agénticos multi-paso en un Mac o portátil antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card reporta que en GSM8K (n=100) e IFEval-lite (n=120) los archivos int8 e int4 quedan a menos de dos ítems del modelo bf16. No se publican los valores absolutos de dichos benchmarks en la información disponible.

Datos de rendimiento medidos:

| Métrica | Valor |
|---|---|
| Decodificación, Mac M4 Max GPU, litert-lm 0.20.0, int4_v0200 | 219,9 tok/s |
| Decodificación, Mac M4 Max GPU, litert-lm 0.20.0, int4 anterior | 174,0 tok/s |
| Decodificación, Galaxy S26 GPU, LiteRT-LM 0.19.1, int4_gpu_composite_v0190 | 31,1 tok/s |
| Decodificación, Galaxy S26 GPU, LiteRT-LM 0.19.1, int4 anterior | 26,8 tok/s |
| Prefill + decodificación (1024 + 256 tokens, contexto 2048) | tabla de tiempos no incluida completamente en la información disponible |
| Reducción de tamaño int4 frente a bf16 | 43,8 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,53 GB para la variante int4 y 2,72-2,73 GB para la variante int8.
- GPU recomendadas: probado en GPU de Mac M4 Max y en GPU Snapdragon de Galaxy S26; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con 1,53 GB en int4 es viable en GPUs integradas y móviles; no se especifican requisitos para GPUs dedicadas de escritorio.
- Opciones de despliegue: runtime LiteRT-LM (versiones 0.17.1 a 0.20.0 documentadas), invocable vía `uvx --from litert-lm==0.20.0 litert-lm run`. Requiere Python 3.10 o superior.
- Latencia y throughput: 219,9 tok/s en Mac M4 Max GPU (int4_v0200) y 31,1 tok/s en Galaxy S26 GPU (int4_gpu_composite_v0190).
- Compatibilidad por backend: para GPU en LiteRT-LM 0.20.0 usar `LFM2-2.6B_int4_v0200.litertlm`; para GPU en 0.19.0-0.19.2 usar `LFM2-2.6B_int4_gpu_composite_v0190.litertlm`; para CPU, `LFM2-2.6B_int4.litertlm` o `LFM2-2.6B_int8.litertlm`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| LFM2-2.6B (esta conversión) | 2,57B | 32.768 (4.096 en estos archivos) | lfm1.0 | .litertlm, LiteRT-LM | Híbrido conv+attention, razonamiento think |
| LiquidAI/LFM2-2.6B (original) | 2,57B | 32.768 | lfm1.0 | safetensors (formato original) | Modelo base sin conversión |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de comparación en la información disponible |

## Limitaciones y advertencias

- El autor desaconseja su uso en tareas intensivas en conocimiento y en programación.
- Contexto limitado a 4.096 tokens en estos archivos frente a los 32.768 del modelo base.
- Riesgo de alucinación inherente a modelos de 2.6B; no apto para tareas que requieran precisión factual alta sin verificación.
- Licencia lfm1.0 propia de Liquid AI: es necesario revisar los términos para uso comercial antes de desplegar en producción.
- Problemas de compatibilidad documentados: en LiteRT-LM 0.19.0-0.19.2 con GPU, los archivos `_v0200` producen texto corrupto sin error (exit status 0); en 0.20.0 la GPU rechaza el archivo `_v0190`.
- En litert-lm 0.17.1, la versión anterior de int8 respondió a una pregunta como si no se hubiera formulado.
- El archivo `LFM2-2.6B_int4_v0200.litertlm` no se probó en iOS ni en teléfonos con LiteRT-LM 0.20.0; en Galaxy S26 requirió una build con el PR LiteRT #11565.
- No se documentan sesgos específicos en la información disponible.
- El repositorio ocupa 18,6 GB por incluir múltiples variantes; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/LFM2-2.6B
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM2-2.6B
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2-2.6B/blob/main/LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- PR LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
