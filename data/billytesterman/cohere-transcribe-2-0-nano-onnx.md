# billytesterman/cohere-transcribe-2.0-nano-ONNX

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs, con 450 millones de parametros y soporte para 14 idiomas. Este repositorio concreto, publicado por el usuario billytesterman, no es el modelo original, sino una exportacion a formato ONNX con cuantizacion de 4 bits de las capas lineales, pensada para inferencia ligera en CPU y WebGPU. El modelo base se distribuye bajo licencia Apache-2.0.

La relevancia de esta version radica en su tamano: el repositorio ocupa aproximadamente 0,5 GB, frente a los 2,3 GB del modelo Cohere Transcribe 2 completo, lo que lo convierte en una alternativa viable para despliegues con recursos limitados o en entornos de navegador. Los grafos ONNX siguen el mismo esquema que la exportacion de onnx-community, de modo que el codigo escrito para aquella funciona tambien con esta.

El modelo resuelve el problema de transcribir audio en multiples idiomas manteniendo una huella de memoria reducida, a costa de no exportar la cabeza de alineamiento que proporciona marcas de tiempo por palabra. Esta pensado para integrarse en herramientas como dcide, que lo descarga como opcion ligera frente al modelo de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (exportado a ONNX) |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada log-mel de 128 canales; frames variables) |
| Tipos de cuantizacion | 4 bits en capas lineales (MatMulNBits, bloque 32, asimetrico, nivel de precision 4); convoluciones, normalizaciones y embeddings en fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder y decoder fusionado, con ficheros `_data` externos) |

## Arquitectura y entrenamiento

La arquitectura es un modelo encoder-decoder tipo transformer orientado a reconocimiento del habla. El encoder recibe caracteristicas log-mel de 128 canales con forma `[1, frames, 128]` y produce un estado oculto de dimension 1024 proyectado al ancho del decoder. El decoder opera de forma autorregresiva codiciosa sobre una cache de clave-valor con cuatro capas, tomando `input_ids`, los estados ocultos del encoder y las claves y valores pasados para generar logits y los nuevos estados de cache.

La exportacion a ONNX mantiene el front end log-mel propio de Cohere, sin cambios respecto a Transcribe 2 (`preprocessor_config.json`). La cuantizacion aplica 4 bits unicamente a las multiplicaciones matriciales, dejando convoluciones, normalizaciones y embeddings en fp32. El decoder fusionado evita el nodo `If`: en el primer paso proyecta las claves y valores de la atencion cruzada desde los estados del encoder, y en pasos posteriores reutiliza la cache. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Inferencia en CPU y WebGPU mediante ONNX Runtime, incluyendo entornos de navegador.
- Decodificacion codiciosa autorregresiva con cache de clave-valor.
- Ejecucion en dispositivos con recursos limitados gracias a la cuantizacion de 4 bits.
- Compatibilidad con el codigo escrito para la exportacion de onnx-community.
- No incluye marcas de tiempo por palabra (la cabeza de alineamiento no se exporta).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio en texto en cualquiera de los 14 idiomas soportados, con una huella de 0,5 GB que permite ejecutarlo en portatiles sin GPU dedicada.
- Subtitulado de contenido audiovisual: al no exportar marcas de tiempo por palabra, se emplearia para generar el texto completo y combinar con un alineador externo si se necesitan tiempos precisos.
- Aplicaciones web de dictado: la exportacion ONNX funciona sobre el proveedor WebGPU de ONNX Runtime, lo que permite transcripcion en el navegador sin enviar audio a un servidor.
- Asistentes de voz en dispositivos embebidos: el tamano reducido y la inferencia en CPU lo hacen adecuado para Raspberry Pi u otros equipos de bajos recursos.
- Herramientas de linea de comandos como dcide: el modelo se integra como opcion ligera frente a Cohere Transcribe 2, con la misma interfaz de grafos.
- Procesamiento por lotes de archivos de audio multilingues: al cubrir 14 idiomas, un mismo pipeline puede transcribir contenido en distintos idiomas sin cambiar de modelo.
- Investigacion en ASR: sirve como referencia cuantizada para comparar precision entre fp32 y q4 en tareas de reconocimiento del habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, en un clip de 6 segundos en ingles, los grafos PyTorch, los ONNX en fp32 y estos grafos q4 produjeron tokens identicos, y que la precision multilingue de Nano se reporta en la model card de Cohere.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,5 GB, por lo que la memoria necesaria en inferencia sera del orden de ese tamano mas las activaciones.
- GPU recomendadas: no se especifican; al ser una exportacion ONNX con soporte de CPU y WebGPU, funciona en GPU consumer sin requisitos especiales.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo cuantizado.
- Opciones de despliegue: ONNX Runtime (proveedores CPU y WebGPU), dcide y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-ONNX (este) | 450 M | no disponible | 14 | Apache-2.0 | ONNX q4 (~0,5 GB) |
| CohereLabs/cohere-transcribe-2.0-nano | 450 M | no disponible | 14 | Apache-2.0 | pesos originales |
| Cohere Transcribe 2 | no disponible | no disponible | no disponible | no disponible | ~2,3 GB |
| onnx-community/cohere-transcribe-2.0-ONNX | no disponible | no disponible | no disponible | no disponible | ONNX |

## Limitaciones y advertencias

- No se exporta la cabeza de alineamiento, por lo que no hay marcas de tiempo por palabra.
- La cuantizacion a 4 bits puede degradar la precision en casos limite, aunque la model card reporta tokens identicos en una prueba de 6 segundos en ingles.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento en audio con ruido o acentos no representados.
- La cobertura linguistica se limita a los 14 idiomas listados; no se documenta el rendimiento por idioma en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento originales.
- El repositorio es una conversion de terceros; la responsabilidad sobre el modelo original recae en Cohere Labs.
- No se documentan requisitos de latencia ni limites de longitud de audio en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/billytesterman/cohere-transcribe-2.0-nano-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Exportacion de referencia: https://huggingface.co/onnx-community/cohere-transcribe-2.0-ONNX
- Herramienta dcide: https://github.com/xen0bit/dcide
- Script de exportacion: https://github.com/xen0bit/dcide/blob/main/internal/tools/quantize/export_cohere_asr.py
