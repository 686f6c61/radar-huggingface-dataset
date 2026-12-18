# litert-community/MiniCPM-V-4.7-1B

## Resumen

MiniCPM-V-4.7-1B es un modelo de vision-lenguaje (VLM) de 1.000 millones de parametros desarrollado por OpenBMB, publicado el 12 de octubre de 2026 y pensado para comprension de imagen unica, multiples imagenes y video en dispositivos moviles. Esta ficha corresponde a la conversion de litert-community al formato LiteRT-LM (`.litertlm`) para el runtime LiteRT-LM de Google AI Edge, orientada a inferencia on-device en Android, iOS y macOS.

El bundle empaqueta el decodificador de texto en int8 y el codificador visual en fp16 (o int8 en la variante `int8vis`), con cuatro ficheros que cubren desde 1,22 GB para chat de solo texto hasta 2,21 GB para vision completa. La arquitectura combina un decodificador de texto hibrido estilo Qwen3.5 (18 capas GatedDeltaNet de atencion lineal mas 6 capas de atencion completa, hidden 1024, vocabulario de 248.094 tokens) con un codificador visual SigLIP de 27 capas que comprime tokens visuales dentro del propio encoder.

Su relevancia actual radica en que demuestra que un VLM de 1B puede ejecutarse en telefonos de gama media-alta con latencias de subsegundo para el primer token sobre imagen y decodificacion de texto a 36,5 tokens/s en CPU, sin necesidad de GPU dedicada ni de conexion a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: decodificador de texto con 18 capas GatedDeltaNet (atencion lineal) + 6 capas de atencion completa, estilo Qwen3.5; codificador visual SigLIP de 27 capas con window-attention merger |
| Parametros totales | 1B (aproximadamente 1.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica per-channel para el decodificador de texto (36 proyecciones decay/gate de GatedDeltaNet permanecen en float), tabla de embeddings int8, codificador visual fp16 o int8, adaptador visual fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en Hugging Face: openbmb/MiniCPM-V-4.7-1B |

## Arquitectura y entrenamiento

El decodificador de texto es un transformer hibrido con dos tipos de capa: 18 capas GatedDeltaNet (atencion lineal con estado recurrente) y 6 capas de atencion completa, con dimension oculta de 1024 y un vocabulario de 248.094 tokens. Las 36 proyecciones de decay y gate de las capas GatedDeltaNet se mantienen en punto flotante durante la cuantizacion int8, lo que preserva la estabilidad numerica del mecanismo recurrente. El codificador visual es un SigLIP de 27 capas que aplica un merger de atencion por ventanas 2x2 despues de la capa 6 y un segundo merger 2x2, comprimiendo los tokens visuales antes de entregarlos al decodificador.

El bundle LiteRT-LM implementa el contrato `fast_vlm`: acepta una imagen por mensaje, la redimensiona a 448x448, ejecuta el codificador visual y el adaptador, e inserta 64 tokens de imagen en el prompt mediante la plantilla de chat con etiquetas `<image_id>0</image_id><image>…</image>`. Dos diferencias respecto al pipeline de Transformers estan medidas sobre el modelo fp32 antes de la conversion: las imagenes mayores se redimensionan al cuadrado 448x448 en lugar de dividirse en miniaturas y hasta nueve recortes, y el runtime alimenta posiciones 1-D planas, por lo que el canvas M-RoPE del modelo colapsa a RoPE ordinario sobre los tokens de imagen. En ambos casos, sobre un conjunto de tres fixtures por tres preguntas con 64 tokens nuevos, las respuestas fueron parafrasis del mismo contenido en 9 de 9 casos, sin errores factuales.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Comprension de imagen unica en modo Instruct (respuestas directas, sin modo thinking), con soporte de descripcion, colores, localizacion de objetos y preguntas sobre el contenido.
- Generacion de texto conversacional multirrorno mediante la plantilla de chat del bundle.
- Capacidad multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Soporte de modo thinking desactivado en este bundle; el modelo base lo contempla pero la conversion expone solo la ruta Instruct.
- Ejecucion on-device en Android, iOS y macOS a traves de LiteRT-LM y Google AI Edge Gallery.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso agentico, audio ni video dentro de este bundle (aunque el modelo base se posiciona para video, este bundle cubre la ruta de imagen unica).

## Casos de uso

- Descripcion de imagenes en aplicaciones moviles de accesibilidad: el bundle procesa una foto de 448x448 y devuelve texto descriptivo en el dispositivo; en un Galaxy S26 el primer token llega 0,93 s despues de la peticion usando la GPU, lo que permite narrar escenas a usuarios con discapacidad visual sin enviar imagenes a la nube.
- Asistente de compras en tienda fisica: el usuario fotografia un producto y pregunta por caracteristicas, colores o comparaciones; el modelo responde en local, preservando la privacidad de las imagenes y funcionando sin cobertura.
- Clasificacion y etiquetado de fotos en galerias locales: con 36,5 tokens/s de decodificacion en CPU en un Galaxy S26, se pueden generar descripciones y etiquetas de forma masiva en segundo plano sin coste de API.
- Chat de solo texto en dispositivos de gama baja: el fichero `MiniCPM-V-4.7-1B_int8.litertlm` de 1,22 GB permite conversacion de texto pura en telefonos con 8 GB de RAM, utiles para asistentes offline de productividad.
- Soporte remoto en campo para tecnicos: el tecnico fotografia un componente o error en un panel y el modelo, ejecutandose en el telefono, sugiere diagnostico o pasos siguientes sin depender de conectividad.
- Integracion en Google AI Edge Gallery para prototipado rapido: un desarrollador puede importar el modelo con soporte de imagen activado y evaluar la calidad de respuestas sobre sus propios casos antes de integrarlo en una app Android nativa.
- Verificacion de documentos o recibos en movilidad: el modelo puede leer una imagen de un ticket o etiqueta y extraer informacion basica, con la ventaja de que los datos sensibles no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento medidos son de inferencia on-device:

| Dispositivo | Fichero | Metrica | Valor |
|---|---|---|---|
| Galaxy S26 | `MiniCPM-V-4.7-1B-VL_int8.litertlm` | Primer token sobre foto 448x448 (GPU) | 0,93 s |
| Galaxy S26 | `MiniCPM-V-4.7-1B-VL_int8.litertlm` | Decodificacion de texto (CPU) | 36,5 tokens/s |
| Mac M4 Max | Primeros tres ficheros | Probado con litert-lm 0.18.0 | sin cifra publicada |
| Pixel 8a | `MiniCPM-V-4.7-1B-VL_int8vis.litertlm` | Probado en CPU | sin cifra publicada |
| iPhone 18 Pro | `MiniCPM-V-4.7-1B-VL_int8.litertlm` | Probado | sin cifra publicada |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 1,22 GB (solo texto int8) y 2,21 GB (vision int8 + encoder fp16) de pesos; el pico de memoria depende del runtime y del contexto, no disponible con precision.
- GPU recomendadas: no requiere GPU dedicada; el bundle esta disenado para GPU integradas de moviles (Arm Mali, GPU de Apple Silicon) y CPU. Se ha probado en Mac M4 Max, Galaxy S26, Pixel 8a e iPhone 18 Pro.
- Cabe en consumer GPU: si, en cualquier GPU de escritorio con al menos 4 GB de VRAM, aunque el formato `.litertlm` esta orientado a LiteRT-LM y no a CUDA.
- Opciones de despliegue: LiteRT-LM 0.18.0 (ficheros `int8` y `int8vis`) y LiteRT-LM 0.20.1 / 0.20.2 para el fichero `gpu_composite_v0200`; Google AI Edge Gallery 1.0.24 o superior en Android. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 0,93 s hasta el primer token sobre imagen en GPU de Galaxy S26 y 36,5 tokens/s en CPU del mismo dispositivo.
- Nota de memoria: en telefonos Android de 8 GB con GPU Arm Mali, el codificador visual fp16 provoco reinicios en conversiones anteriores, por lo que se recomienda la variante `int8vis` (1,70 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| litert-community/MiniCPM-V-4.7-1B | 1B | no disponible | Apache 2.0 | LiteRT-LM (`.litertlm`) | Conversion on-device del modelo base; probado en moviles y Mac |
| openbmb/MiniCPM-V-4.7-1B | 1B | no disponible | Apache 2.0 | Pesos originales en Hugging Face (formato no especificado) | Modelo base de OpenBMB, pensado para imagen unica, multi-imagen y video |
| Otros VLM on-device de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El bundle solo expone el modo Instruct (thinking desactivado) y la ruta de imagen unica del contrato `fast_vlm`; no cubre multi-imagen ni video pese a que el modelo base los contempla.
- Las imagenes mayores de 448x448 se redimensionan al cuadrado en lugar de dividirse en recortes, lo que puede perder detalle en imagenes de alta resolucion o con texto pequeno.
- El colapso de M-RoPE a RoPE ordinario sobre tokens de imagen introduce diferencias respecto al pipeline de Transformers (parafrasis en 9 de 9 casos medidos), sin errores observados pero sin respuestas identicas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; al ser un modelo de 1B, la fiabilidad en preguntas complejas o de conocimiento factual es limitada.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; conviene verificar la licencia del modelo base openbmb/MiniCPM-V-4.7-1B.
- Problema conocido del runtime: el fichero de solo texto toma token ids en lugar de embeddings, lo que afecta a prompts que contienen el caracter `!`.
- En Android con 8 GB de RAM y GPU Arm Mali, usar el fichero `int8vis` para evitar reinicios causados por el codificador visual fp16.
- El fichero `gpu_composite_v0200` requiere LiteRT-LM 0.20.1 o 0.20.2; con versiones anteriores puede no funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MiniCPM-V-4.7-1B
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Manifest con hechos legibles por maquina: https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/litertlm_manifest.json
- Reproduccion de la conversion: https://github.com/john-rocky/hf-to-litertlm/blob/main/REPRODUCE.md
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Google AI Edge Gallery (abrir modelo): https://developers.google.com/edge/gallery/open?url=https://huggingface.co/litert-community/MiniCPM-V-4.7-1B&task=ask-image
