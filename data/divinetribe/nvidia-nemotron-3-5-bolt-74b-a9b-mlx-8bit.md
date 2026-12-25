# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B (MLX, 8 bits) es una conversion comunitaria, realizada por el usuario `divinetribe`, del checkpoint oficial `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16` para Apple Silicon usando el framework MLX y la libreria `mlx-vlm`. El modelo original es un sistema multimodal de NVIDIA (texto, imagen y video) con arquitectura hibrida denominada `nemotron_h_omni`: combina capas Mamba2, atencion y MoE con un numero distinto de expertos por capa, mas un codificador visual RADIO. El nombre indica 74.000 millones de parametros totales y unos 9.000 millones activos por token, segun la convencion de nomenclatura de NVIDIA.

La relevancia de esta publicacion concreta es de infraestructura: el `mlx-vlm` de serie no puede cargar el modelo, por lo que el autor incluye en el repositorio una implementacion propia (`nemotron_h_omni`) y un script `install_port.py` que la integra en la instalacion local. La conversion mapea los 28.725 tensores del checkpoint original (1.863 tensores tras la conversion a 8 bits en afin con grupo de 64) y mantiene la torre de vision, el proyector y la cabeza de salida en bf16.

El modelo esta pensado para inferencia local en Macs de 128 GB de memoria unificada, con velocidades declaradas de 37 a 41 tokens/s en un M5 Max y procesamiento de prompt de 550 a 950 tokens/s con imagenes. El repositorio ocupa 80,9 GB en disco y la licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `nemotron_h_omni`: capas Mamba2, atencion y MoE con numero variable de expertos por capa, mas codificador visual RADIO |
| Parametros totales | 74B (segun nomenclatura; el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | 9B (segun nomenclatura A9B; no verificado) |
| Longitud de contexto | 128K tokens (probado en el build por el autor; no se documenta limite oficial en la informacion disponible) |
| Tipos de cuantizacion | 8 bits, afin con grupo de 64; torre de vision, proyector y cabeza de salida en bf16 |
| Idiomas soportados | No disponible de forma exhaustiva; se han probado espanol, japones y chino en el build |
| Licencia | OpenMDW 1.1 (heredada del modelo base de NVIDIA) |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

La arquitectura `nemotron_h_omni` es hibrida: de las 88 capas que componen el modelo, solo 8 son de atencion; el resto combina capas Mamba2 (modelo de estado espacial) y capas MoE. El numero de expertos varia segun la capa, lo que implica que el patron de activacion no es uniforme. Esta combinacion explica que con 74B de parametros totales solo se activen unos 9B por token, y que una cache de 128K de contexto ocupe apenas unos 1 GB. La parte visual utiliza un codificador RADIO seguido de un proyector al espacio del modelo de lenguaje; el tratamiento de video usa la poda de tokens de NVIDIA (tasa por defecto 0,7, configurable con `video_pruning_rate=`).

La informacion disponible no incluye el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO; remite a la model card del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16` para esos datos. La conversion no altera el comportamiento ni el alineamiento del modelo original. El autor verifico fidelidad numerica frente al codigo de referencia de NVIDIA: todos los tensores mapean por nombre y forma en ambos sentidos, el procesador coincide exactamente en plantilla y token ids (300 tokens de imagen en la foto de prueba), la torre visual alcanza coseno 0,99998 frente a una referencia fp32, el proyector 0,99995, y comparando capa a capa (las 88) el coseno se mantiene en 0,9993 o superior, con coseno 0,999997 en los logits finales y KL de 0,00075. En video, la coincidencia es 0,99981 tras la poda, con la mascara de poda coincidiendo en el 100 % de los tokens.

## Capacidades

- Generacion de texto y razonamiento: acerto el problema del bate y la pelota (0,05 USD) tanto con el modo de razonamiento activado como desactivado.
- Modo de pensamiento conmutables mediante la plantilla de chat (`enable_thinking`); si se mencionan etiquetas think, se refiere a la capacidad de activar o desactivar ese modo.
- Vision de imagen: conteo de objetos (tres imagenes con circulos, triangulos y cuadrados), descripcion de fotos, OCR de documentos (factura con siete campos leidos exactamente) y lectura de graficos de barras (cinco valores, maximo, minimo y suma).
- Video: identificacion de tarjetas numeradas en un clip de 12 s, deteccion de movimiento y direccion, lectura de un clip de 90 s con 180 fotogramas localizando un fotograma concreto.
- Tool calling: genera llamadas `tool_call` bien formadas con argumentos correctos, usa el resultado de la herramienta en la respuesta y omite herramientas cuando no son necesarias.
- Salida JSON valida a la primera, sin bloque de codigo.
- Multilingue: responde correctamente preguntas en espanol, japones y chino segun las pruebas del autor.
- Multi-turno con imagen: mantiene referencias a la imagen dos turnos despues.
- Contexto largo: localiza un numero oculto a 32K y a 128K tokens.
- Sin torre de audio: el modelo no procesa audio.

## Casos de uso

- Analisis de documentos y facturas en local: el modelo lee campos de forma estructurada (JSON valido) y toda la inferencia ocurre en el Mac del usuario, lo que lo hace adecuado para documentos con datos sensibles que no deben salir de la organizacion.
- Asistente de accesibilidad para imagenes y video: descripcion de fotos, conteo de objetos y lectura de graficos con contexto de hasta 128K tokens permiten construir utilidades de descripcion automatica sobre librerias de archivos locales.
- Agentes de codigo en Apple Silicon: el soporte de tool calling bien formado y el modo de razonamiento permiten integrarlo como backend en flujos tipo Claude Code Local (proyecto del mismo autor), con 37-41 tokens/s generando.
- Inspeccion de video de vigilancia o de produccion: la poda de tokens de video (0,7 por defecto) y la capacidad de procesar 180 fotogramas permiten resumir clips o localizar eventos concretos sin infraestructura en la nube.
- Automatizacion de backoffice con extraccion de datos: combinando OCR de imagen con salida JSON, es viable un pipeline de digitalizacion de facturas y formularios ejecutado en un unico equipo con 128 GB de memoria.
- Preguntas y respuestas sobre contenido visual largo: la ventana de 128K con cache de apenas 1 GB permite conversaciones donde se alternan imagenes, preguntas y respuestas multi-turno sin perder el contexto visual.
- Investigacion de razonamiento multimodal: el modo de pensamiento on/off y la transparencia del puerto MLX lo hacen util para comparar trayectorias de razonamiento sobre tareas visuales y de logica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card describe 16 comprobaciones cualitativas de capacidades, no puntuaciones de benchmark. Ademas, el autor reporta fidelidad numerica frente a NVIDIA (ver seccion de arquitectura). Los datos de velocidad son:

| Metrica | Valor |
|---|---|
| Generacion | 37-41 tokens/s en M5 Max de 128 GB |
| Procesamiento de prompt (con imagenes) | 550-950 tokens/s |
| Procesamiento de prompt (128K) | ~755 tokens/s |
| Memoria cargada | 81 GB |
| Pico con 90 s de video | ~89 GB |
| Pico con 128K de contexto | ~91 GB |
| Cache a 128K | ~1 GB (solo 8 capas de atencion de 88) |

## Requisitos de hardware

- Memoria: 128 GB de memoria unificada de Apple Silicon es requisito practico; el modelo cargado ocupa 81 GB y los picos medidos llegan a 89-91 GB.
- GPU: solo Apple Silicon; el autor probo en un M5 Max de 128 GB. No se han publicado pruebas en otros chips.
- Compatibilidad con GPU de consumo x86 (RTX 4090, etc.): no disponible, el formato es MLX y no se distribuye una conversion GGUF en este repositorio.
- Despliegue: `mlx-vlm` 0.7.8 o superior con `install_port.py` para instalar el modelo `nemotron_h_omni` y registrar su formato de chat; el script es idempotente y se podra omitir cuando `mlx-vlm` soporte el modelo de forma nativa.
- Latencias y throughput: 37-41 tokens/s de generacion y 550-950 tokens/s de prefill con imagenes en M5 Max; no disponible en otro hardware.
- Opciones de cuantizacion adicionales (4 bits, etc.): no distribuidas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Nemotron-3.5 Bolt 74B-A9B MLX 8b (este) | 74B totales / 9B activos segun nombre | 128K probado | Texto, imagen, video | OpenMDW 1.1 | Hugging Face, MLX | 37-41 tok/s en M5 Max |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (base) | 74B totales / 9B activos segun nombre | No disponible | Texto, imagen, video | OpenMDW 1.1 | Hugging Face, bf16 | No disponible |
| Otras variantes MLX de Nemotron-3.5 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la referencia natural es el checkpoint BF16 original de NVIDIA, que este build replica con cuantizacion de 8 bits y soporte MLX para Apple Silicon.

## Limitaciones y advertencias

- La conversion es comunitaria y no oficial de NVIDIA; el comportamiento debe validarse antes de llevar a produccion, aunque el autor documenta fidelidad numerica alta frente al checkpoint original.
- Requiere 128 GB de memoria unificada de Apple Silicon; no funciona en equipos con menos memoria ni en GPUs NVIDIA en este formato.
- `mlx-vlm` de serie no carga el modelo: hay que instalar el puerto incluido en el repositorio, con riesgo de roturas ante actualizaciones de `mlx-vlm`.
- Cada prompt admite imagenes o un video, pero no ambos a la vez, lo que coincide con la referencia de NVIDIA.
- Los clips de video de mas de 180 fotogramas no han sido probados.
- No hay torre de audio: el modelo no procesa audio.
- Riesgo de alucinacion no cuantificado en la informacion disponible; conviene revisar salidas de OCR y de lectura de graficos antes de automatizar decisiones.
- Sesgos: la informacion remite a la model card base de NVIDIA; no hay evaluacion detallada en este repositorio.
- Cobertura idiomatica verificada solo en espanol, japones y chino; no se garantiza calidad en otros idiomas.
- Licencia OpenMDW 1.1: revisar sus terminos antes de un uso comercial, pues las condiciones y obligaciones no vienen resumidas en la informacion disponible.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para estimar tamano de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
