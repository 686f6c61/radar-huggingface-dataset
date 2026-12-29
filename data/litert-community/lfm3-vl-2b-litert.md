# litert-community/LFM3-VL-2B-LiteRT

## Resumen

LFM3-VL-2B-LiteRT es la conversion a LiteRT-LM del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, publicada por la comunidad litert-community para ejecucion en dispositivo (on-device) y entornos edge. El modelo base tiene 1.92B parametros y combina un decodificador de texto LFM3 de 1.73B, un codificador visual de 164M y un proyector de 25M. Lee texto e imagenes (el video no esta incluido en esta conversion) y por defecto razona con etiquetas think antes de responder.

La relevancia de esta publicacion radica en que ofrece artefactos `.litertlm` cuantizados (int4 y fp16) de ~2 GB que caben y se ejecutan en la GPU de un movil o en la CPU de un ordenador, con throughput medido de 37.88 tokens/s tras un prefill de 1,024 tokens en una Galaxy S26 GPU (int4) frente a 14.96 tokens/s del archivo fp16. Ademas se distribuyen paquetes precompilados para NPU (Qualcomm SM8850, Google Tensor G6) y variantes con contexto de 2,048 o 4,096 tokens.

Es util ahora porque permite desplegar comprension visual local sin envio de datos a la nube, con licencia lfm1.0 y soporte oficial de LiteRT-LM 0.21.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje hibrida: decodificador de texto LFM3 con 24 capas (13 convoluciones cortas con compuerta, 5 atencion de ventana deslizante, 6 atencion global); codificador visual de 14 capas (8 convoluciones 2D con compuerta separables por profundidad, 6 atencion bidireccional); proyector |
| Parametros totales | 1.92B (1.73B lenguaje + 164M vision + 25M proyector) |
| Parametros activos | No es MoE (no aplica) |
| Longitud de contexto | 2,048 tokens (archivos base) o 4,096 tokens (archivo `ctx4096`); una imagen a 512x512 consume 256 tokens |
| Tipos de cuantizacion | int4 (bloques de 32, proyeccion de salida int8, tabla de embeddings int8, codificador vision fp32 y adaptador fp16), fp16 (decodificador fp16), y dynamic-int8 en paquete CPU |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite); repo de 47.7 GB con multiples artefactos y paquetes AOT NPU/Cpu |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B usa una arquitectura hibrida que combina convoluciones cortas con compuerta con atencion de ventana deslizante y atencion global, en lugar de un transformer puramente atencional. El decodificador de texto tiene 24 capas: 13 son convoluciones cortas con compuerta, 5 son atencion de ventana deslizante y 6 son atencion global. El codificador visual de 164M parametros tiene 14 capas: 8 convoluciones 2D con compuerta (separables por profundidad) y 6 capas de atencion bidireccional. Un proyector de 25M parametros alinea las representaciones visuales con el espacio del decodificador.

Esta conversion concreta anade la cuantizacion a LiteRT-LM. Los archivos int4 usan pesos int4 en bloques de 32 con proyeccion de salida int8 y tabla de embeddings int8; el codificador visual permanece en fp32 y el adaptador en fp16. La conversion se realizo con litert-torch (release 0.10.0 para el codificador visual, commit f61d0b7 de main para el decodificador) y litert-lm-builder 0.18.1, mas un archivo especifico para GPU con LiteRT-LM 0.21.0 (`LFM3-VL-2B_int4_gpu_composite_v0210.litertlm`). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni metodos de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y comprension de imagenes: entrada de texto e imagen (un imagen a 512x512 equivale a 256 tokens); cada archivo admite una imagen por prompt segun la descripcion de tokens por imagen indicada en la model card.
- Razonamiento con modo "thinking": por defecto el modelo genera un bloque de etiquetas think antes de responder; puede activarse o desactivarse, y la version de contexto 4,096 tokens reduce los cortes por falta de espacio en tareas de razonamiento largo.
- Comprension visual: preguntas sobre imagenes con respuesta unica, localizacion de objetos en una foto (donde colocar un objeto), segun los tests descritos en la model card.
- Ejecucion en dispositivo: modelos cuantizados int4 y fp16 para GPU de movil, GPU de Mac y CPU; paquetes AOT para NPU de movil (Snapdragon SM8850 y Google Tensor G6) y CPU dynamic-int8.
- Multilingue: solo ingles; no se declaran otros idiomas.
- Tool calling, agentes y capacidades de audio: no disponible en la informacion proporcionada.
- Video: el modelo base lo contempla, pero esta conversion solo incluye texto e imagenes (el video no esta incluido).

## Casos de uso

- Asistencia visual en el movil sin conexion: el modelo corre en la GPU del telefono (37.88 tokens/s int4 en Galaxy S26 tras prefill de 1,024 tokens), permitiendo preguntas sobre fotos del carrete o de la camara sin enviar imagenes a la nube.
- Accesibilidad para personas con discapacidad visual: descripcion de escenas y localizacion de objetos en imagenes capturadas por la camara, con procesado local que evita latencia de red y problemas de privacidad.
- Reconocimiento de productos y etiquetas en tienda: el usuario fotografia un producto o una etiqueta y el modelo responde preguntas concretas en ingles, usando el paquete NPU (Tensor G6/SM8850) para mayor eficiencia energetica.
- Inspeccion visual en campo (obra, agricultura, mantenimiento): en dispositivos rugged o moviles sin cobertura, el modelo identifica y localiza objetos en fotos; el archivo `ctx4096` evita cortes en respuestas con razonamiento largo.
- Filtrado y moderacion de imagenes en el propio dispositivo: clasificacion de contenido visual con inferencia local antes de subir archivos, reduciendo coste de backend y cumplimiento de privacidad.
- Asistente de documentos y fotos personales en escritorio Mac: uso del archivo `gpu_composite_v0210` con LiteRT-LM 0.21.0+ para CPU/GPU de escritorio, respondiendo preguntas sobre capturas y fotos locales.
- Educacion: tutor de comprension de figuras, diagramas y fotos para estudiantes de habla inglesa, ejecutado en un movil o tableta sin coste de API por consulta.

## Benchmarks y rendimiento

La model card no publica puntuaciones de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Se dispone de mediciones de rendimiento y pruebas internas descritas por el autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion GPU Galaxy S26, int4 `LFM3-VL-2B_int4.litertlm` | 37.88 tokens/s | Tras prefill de 1,024 tokens (2026-10-31) |
| Decodificacion GPU Galaxy S26, fp16 | 14.96 tokens/s | Misma serie de ejecuciones |
| Decodificacion GPU Galaxy S26, int4 ctx4096 | 34.35 tokens/s | Tras prefill de 1,024 tokens (2026-11-01) |
| Decodificacion GPU Galaxy S26, int4 ctx2048 | 37.65 tokens/s | Misma serie de ejecuciones |
| Acierto en preguntas visuales con respuesta unica | 7/7 en Galaxy S26, 7/7 en Pixel 8a, 18/18 en Mac | Con thinking off y thinking on |
| Localizacion de objeto (donde colocarlo en una foto), contexto 4,096 | 21/30 aciertos, 0 cortes de espacio | Mac GPU, 2026-11-01 |
| Localizacion de objeto, contexto 2,048 | 17/30 aciertos, 7 cortes antes de responder | Mac GPU, 2026-11-01 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: int4 ~2.07 GB en disco; fp16 ~4.44 GB en disco. La memoria en ejecucion depende del runtime y del backend, no disponible.
- GPU recomendadas: GPU de movil (Galaxy S26 como referencia con int4; Pixel 8a), NPU de movil (Qualcomm SM8850, Google Tensor G6 mediante paquetes AOT), GPU de Mac (int4 con LiteRT-LM 0.21.0+ para el archivo gpu_composite; en versiones 0.20.2 o anteriores se indica usar la CPU del Mac).
- Cabe en GPU consumer: si, en moviles y en Mac; en GPU de escritorio dedicada no se aportan datos en la informacion disponible.
- Opciones de despliegue: LiteRT-LM (0.18.1 para los archivos base y 0.21.0 o superior para `gpu_composite_v0210`), paquetes AOT NPU y CPU dynamic-int8 del mismo repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 37.88 tokens/s (int4, Galaxy S26 GPU, prefill 1,024), 34.35 tokens/s (int4 ctx4096, misma GPU), 14.96 tokens/s (fp16, misma GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-LiteRT (esta ficha) | 1.92B | 2,048 / 4,096 tokens | LiteRT-LM (int4, fp16) | lfm1.0 | Hugging Face, 4,713 descargas, 5 likes |
| LFM3-VL-2B (modelo base, LiquidAI) | 1.92B | No indicado en la informacion disponible | Pesos originales de LiquidAI | lfm1.0 | Hugging Face |
| Alternativas vision-lenguaje on-device de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo solo en ingles; no se declara soporte de castellano ni de otros idiomas.
- Contexto limitado a 2,048 tokens en los archivos base; con thinking activado y tareas de razonamiento largo puede agotar el espacio y cortar la respuesta (7 cortes de 30 en el test de localizacion con contexto 2,048). Para esos casos se recomienda el archivo `ctx4096`.
- Una imagen a 512x512 consume 256 tokens, reduciendo el espacio efectivo para texto en el contexto de 2,048.
- El video no esta incluido en esta conversion aunque el modelo base lo soporte.
- Riesgo de alucinacion: no se aportan tasas medidas; como modelo vision-lenguaje de 1.92B cuantizado a int4, cabe esperar imprecisiones en tareas de lectura de texto en imagen o conteo, aunque no hay datos publicados en la informacion disponible.
- La cuantizacion int4 puede degradar la precision frente al fp16; no se publican comparativas de exactitud entre archivos.
- Licencia lfm1.0: es una licencia "other" con condiciones especificas; consultar el archivo LICENSE del repositorio antes de uso comercial.
- El archivo `LFM3-VL-2B_int4_ctx4096.litertlm` fue reemplazado el 2026-12-09 (UTC); descargas parciales anteriores deben eliminarse y repetirse para evitar mezclar versiones.
- Dependencia de version del runtime: `gpu_composite_v0210` requiere LiteRT-LM 0.21.0 o superior; el resto se construyo para LiteRT-LM 0.18.1.
- Advertencia de seguridad: la model card recomienda no ejecutar el modelo como codigo de confianza sin auditar los archivos proporcionados.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LICENSE
- Archivo int4: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LFM3-VL-2B_int4.litertlm
- Archivo int4 GPU composite: https://huggingface.co/litert-community/LFM3-VL-2B-LiteRT/blob/main/LFM3-VL-2B_int4_gpu_composite_v0210.litertlm
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
