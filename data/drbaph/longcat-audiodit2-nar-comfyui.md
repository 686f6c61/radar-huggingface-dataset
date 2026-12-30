# drbaph/LongCat-AudioDiT2-NAR-ComfyUI

## Resumen

LongCat-AudioDiT2-NAR-ComfyUI es un repositorio de conversiones comunitarias del modelo de sintesis de voz LongCat AudioDiT2 NAR 3.5B desarrollado por Meituan. Lo publica el usuario drbaph en Hugging Face y empaqueta el modelo en checkpoints unicos listos para su uso en ComfyUI, cada uno conteniendo el generador, el codificador de texto UMT5 y el WavVAE en un solo archivo safetensors.

El modelo genera voz mono a 24 kHz a partir de texto y admite clonacion de voz condicionada por un audio de referencia y su transcripcion exacta. La relevancia de esta conversion radica en que reduce la friccion de adopcion: permite cargar el modelo en un nodo de ComfyUI sin gestionar shards FP32 dispersos, y ofrece variantes cuantizadas a INT8 (4,48 GB) frente a BF16 (7,67 GB) para ajustar el consumo de memoria.

Al tratarse de una conversion de precision y reempaquetado, las capacidades, el entrenamiento y el rendimiento son los del modelo base de Meituan; el repositorio anade unicamente formatos de pesos y compatibilidad con el nodo ComfyUI-LongCat-AudioDIT-TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) no autorregresivo con codificador de texto UMT5 y WavVAE |
| Parametros totales | 3.5B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 e INT8 ConvRot (grupos de 256, escalas FP32 por canal de salida); WavVAE en FP16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints unicos: NFT BF16 7,67 GB, NFT INT8 ConvRot 4,48 GB, DMDR BF16 7,67 GB, DMDR INT8 ConvRot 4,48 GB) |

## Arquitectura y entrenamiento

El modelo base es un sistema de text-to-speech no autorregresivo (NAR) basado en un Diffusion Transformer (DiT) que sintetiza formas de onda a 24 kHz. El pipeline integra tres componentes: un generador DiT, un codificador de texto Google UMT5 y un vocoder WavVAE. Existen dos variantes de muestreo: NFT, que emplea una rejilla temporal de 16 puntos con guia APG de 4,0, y DMDR, una variante destilada de dos pasos pensada para sintesis rapida. El loader de ComfyUI selecciona el sampler correspondiente de forma automatica.

La conversion parte de los shards FP32 fusionados oficiales. En los checkpoints BF16 el generador y UMT5 se almacenan en BF16; en los INT8 ConvRot se cuantizan 320 proyecciones de atencion y feed-forward con grupos de 256 y escalas FP32 por canal de salida, mientras el resto del generador y UMT5 permanecen en BF16. WavVAE se guarda en FP16 en ambas versiones. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) mono a 24 kHz a partir de texto en ingles y chino.
- Clonacion de voz condicionada por una grabacion de referencia clara y su transcripcion exacta.
- Dos modos de muestreo: NFT (rejilla de 16 puntos con APG 4,0) y DMDR (sintesis destilada en dos pasos).
- Integracion en ComfyUI mediante nodos dedicados con carga automatica de configuraciones y tokenizer.
- Ejecucion en precision BF16 o INT8 ConvRot segun el checkpoint cargado.
- No dispone de soporte documentado de tool calling, agentes, vision, audio de entrada o modo de razonamiento extendido.

## Casos de uso

- Doblaje y localizacion en ComfyUI: generar locuciones en ingles o chino desde texto y ajustar voces mediante clonacion con una grabacion de referencia y su transcripcion, todo dentro de un flujo visual sin gestionar shards.
- Prototipado rapido de narracion: usar el checkpoint DMDR INT8 ConvRot (4,48 GB) para previsualizar locuciones con sintesis en dos pasos antes de producir la version final con BF16.
- Produccion de audiolibros y narracion larga: emplear el checkpoint NFT BF16 con muestreo de 16 puntos cuando la prioridad es el ajuste de la voz en lugar de la velocidad.
- Asistentes de voz con identidad de marca: clonar una voz corporativa autorizada y servirla desde el nodo ComfyUI-LongCat-AudioDIT-TTS, siempre con permiso de reproduccion de la voz.
- Prototipado academico de modelos TTS: cargar los pesos cuantizados en un entorno ComfyUI con Comfy Kitchen para experimentar con la rejilla temporal y la guia APG sin reentrenar.
- Pipelines automatizados de audio en ComfyUI: encadenar el nodo TTS con nodos de postprocesado (ecualizacion, mezcla, exportacion) para generar narraciones en lote a partir de guiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 8-10 GB para el checkpoint BF16 (peso de 7,67 GB) y 5-6 GB para el INT8 ConvRot (4,48 GB), sin contar el overhead de activaciones y audio.
- GPU recomendadas: A100, H100 o L40S para despliegue de produccion; RTX 4090 (24 GB) sin problemas; tarjetas consumidoras de 8-12 GB pueden ejecutar el INT8 ConvRot segun el build.
- Cabe en GPU consumidora: si, especialmente el INT8 ConvRot; el BF16 requiere al menos 10 GB efectivos.
- Opciones de despliegue: exclusivamente ComfyUI con el nodo pack ComfyUI-LongCat-AudioDIT-TTS (version 0.2.0 o superior) y Comfy Kitchen con soporte de `int8_tensorwise` y ConvRot para los checkpoints INT8. No se documenta compatibilidad con vLLM, llama.cpp, TGI u Ollama.
- Latencia y throughput: no disponibles. La variante DMDR esta orientada a sintesis rapida en dos pasos; la velocidad real depende del equipo y de la precision de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LongCat-AudioDiT2 NAR 3.5B (Meituan, original) | 3.5B | en, zh | MIT | Hugging Face y GitHub oficiales | Modelo base en FP32 shards; esta ficha corresponde a su conversion ComfyUI |
| Conversiones ComfyUI de drbaph | 3.5B | en, zh | MIT | Hugging Face (este repositorio) | Mismos pesos en BF16 e INT8 ConvRot, checkpoints unicos |
| Otras alternativas de TTS open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

## Limitaciones y advertencias

- La clonacion de voz solo debe utilizarse con voces cuya reproduccion este autorizada; el autor lo indica expresamente y existe riesgo de uso indebido.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni degradacion de calidad en frases largas o fuera de dominio.
- Solo se cubren ingles y chino; no se documenta soporte multilingue adicional.
- Los checkpoints INT8 requieren ComfyUI con Comfy Kitchen y soporte de `int8_tensorwise` y ConvRot; sin ese soporte hay que usar BF16.
- El modelo genera audio de 24 kHz y un solo canal; no se documentan salidas a mayor frecuencia ni estereo.
- Los cambios respecto al modelo original se limitan a conversion de precision y reempaquetado, por lo que cualquier defecto del base se hereda.
- La licencia MIT cubre el modelo de Meituan; los componentes UMT5 estan bajo Apache 2.0, y deben respetarse ambos avisos en redistribuciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/drbaph/LongCat-AudioDiT2-NAR-ComfyUI
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B
- Repo oficial de LongCat AudioDiT2: https://github.com/meituan-longcat/LongCat-AudioDiT2
- Nodo pack de ComfyUI: https://github.com/Saganaki22/ComfyUI-LongCat-AudioDIT-TTS
- Codificador de texto UMT5: https://huggingface.co/google/umt5-base
