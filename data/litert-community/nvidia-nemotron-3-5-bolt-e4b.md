# litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B es un modelo de lenguaje pequeno (SLM) desarrollado por NVIDIA a partir de Gemma-4-E4B-it, sometido a un post-entrenamiento adicional orientado a mejorar el uso de herramientas multi-turno, el seguimiento de instrucciones y el anclaje de entrada (grounding). El repositorio que nos ocupa no contiene los pesos originales en BF16, sino una conversion al formato LiteRT-LM (`.litertlm`) realizada por la comunidad litert-community mediante `litert-torch` 0.10.0, pensada para inferencia en dispositivo (on-device) en telefonos moviles y equipos de borde.

La arquitectura subyacente es la de Gemma 4 E4B: 42 capas de decodificador (35 con ventana deslizante de 512 tokens y 7 con atencion completa), tamano oculto de 2560, 8 cabezas de consulta y 2 cabezas clave-valor, un vocabulario de 262.144 tokens y una segunda tabla de embeddings que otorga a cada capa sus propios 256 valores por token. Las ultimas 18 capas leen las claves y valores de capas anteriores.

La relevancia de esta ficha reside en que ofrece un modelo capaz de razonar y usar herramientas ejecutandose localmente en un telefono, con cuantizacion int4 para CPU/GPU y una variante compilada para la NPU Snapdragon SM8850, manteniendo una precision en GSM8K practicamente identica a la referencia BF16 (92/100 frente a 93/100). Los archivos publicados omiten los codificadores de imagen y audio de Gemma 4, por lo que la modalidad efectiva es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B), atencion hibrida: 35 capas con sliding window de 512 tokens y 7 capas con atencion completa |
| Parametros totales | no disponible (el repo pesa 18,3 GB en total; el archivo int4 ocupa 4,40 GB y el de NPU 5,04 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; la cache KV de los archivos publicados es de 2.048 tokens |
| Tipos de cuantizacion | int4 (bloques de 32 en capas fully connected, escalas de bloque con suelo en 2^-14; embeddings int4 per-channel) para CPU/GPU; int8 per-channel + int4 en gate/up de MLP y lm_head, activaciones int16 estaticas, para NPU |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (Open Model Development Weights) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base esta en BF16 safetensors en `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Gemma 4 E4B, con 42 capas, hidden size 2560, 8 cabezas de consulta y 2 cabezas clave-valor (GQA con ratio 4:1). Emplea una atencion hibrida: 35 capas usan una ventana deslizante de 512 tokens y 7 capas mantienen atencion completa, lo que reduce el coste de la cache KV en contextos largos. Incorpora una segunda tabla de embeddings que asigna a cada capa 256 valores propios por token, y las ultimas 18 capas reutilizan las claves y valores de capas anteriores. El vocabulario es de 262.144 tokens.

NVIDIA describe Bolt-E4B como un post-entrenamiento adicional sobre Gemma-4-E4B-it centrado en uso de herramientas multi-turno, seguimiento de instrucciones y grounding de entrada, orientado a asistentes de voz y dispositivo, personas interactivas e interfaces embebidas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La model card menciona un modo de razonamiento opcional activado mediante etiquetas think, con un presupuesto configurable (`--thinking-budget`).

La conversion a LiteRT-LM introduce innovaciones de despliegue: firmas de prefill de 128, 512 y 1.024 tokens, composites de GPU para escrituras de cache KV y productos de matriz de atencion, y una variante compilada ahead-of-time para la NPU Qualcomm con QNN. El archivo int4 mantiene las tablas de embeddings en secciones propias y usa una cache KV de 2.048 tokens compartida entre prompt, pensamiento y respuesta.

## Capacidades

- Generacion de texto en ingles con razonamiento aritmetico y de sentido comun (GSM8K, preguntas de cultura general, comparaciones, traduccion simple).
- Modo de razonamiento opcional (thinking) desactivado por defecto; se activa con `--thinking true` y se limita con `--thinking-budget`. El pensamiento se devuelve como canal separado (`<|channel>thought`), con etiquetas think declaradas en el template.
- Uso de herramientas multi-turno (tool calling / function calling), uno de los focos del post-entrenamiento de NVIDIA.
- Seguimiento de instrucciones y grounding de entrada para asistentes de dispositivo.
- Capacidades multilingues limitadas: solo ingles declarado.
- No incluye vision ni audio en estos archivos, aunque el checkpoint base de Gemma 4 si lleva codificadores de imagen y audio que aqui se han omitido.
- Ejecucion on-device en CPU, GPU y NPU de movil mediante LiteRT-LM.

## Casos de uso

- Asistentes de voz y dispositivo en el propio telefono: el modelo corre en la GPU del Galaxy S26 a 15,2 tokens/s de decodificacion sostenida y en la NPU a 12,2 tokens/s, suficiente para respuestas conversacionales sin enviar datos a la nube.
- Extraccion de entidades y fechas en local: la model card demuestra la extraccion de fechas de una frase ("The meeting moved from May 3 to May 17") en 2,4 s en un Mac M4 Max con 4,3 GB de pico de memoria, util para agendas y notas offline.
- Agentes de dispositivo con tool calling: el post-entrenamiento de NVIDIA mejora el uso de herramientas multi-turno, lo que permite encadenar llamadas a APIs locales (calendario, contactos, ajustes) en un asistente embebido.
- Personas interactivas y interfaces conversacionales embebidas: el modelo esta disenado para interfaces de borde con latencia baja y memoria contenida (4,3 GB en Mac, 4,40 GB de archivo int4).
- Razonamiento aritmetico en el dispositivo: con GSM8K en 92/100 en la variante int4 y 92/99 en la NPU, es adecuado para calculos y problemas verbales sencillos sin conexion.
- Prototipado y evaluacion de modelos en movil: investigadores pueden desplegar el archivo `.litertlm` con `litert-lm` 0.18.0 y medir latencia, precision y consumo en hardware real (Galaxy S26, Snapdragon SM8850).
- Aplicaciones de privacidad estricta: al ejecutarse integramente en el dispositivo, evita el envio de texto sensible a servidores externos.

## Benchmarks y rendimiento

| Configuracion | GSM8K, thinking off |
|---|---|
| Referencia BF16 (transformers 5.14.1, CPU) | 93 / 100 |
| Archivo int4, GPU Mac M4 Max (activaciones fp16) | 92 / 100 |
| Archivo int4, GPU Galaxy S26, primeras 52 preguntas | 48 / 52 (referencia: 49 / 52) |
| Archivo NPU, NPU Galaxy S26, primeras 99 preguntas | 92 / 99 (referencia: 92 / 99) |

Las diferencias no son estadisticamente significativas: McNemar exacto p = 1,0 en las tres comparaciones. Ademas, ocho preguntas cortas (suma, producto, capital, opuesto, dias de la semana, traduccion, comparacion de decimales, rima) fueron respondidas correctamente por la referencia BF16 y por ambos archivos en Mac CPU/GPU, GPU del Galaxy S26 y NPU del Galaxy S26. Dos preguntas al final de prompts de 444 y 450 tokens tambien se respondieron correctamente en el Galaxy S26.

Rendimiento de inferencia medido en la model card: en la GPU del Galaxy S26, el archivo int4 hace prefill de 1.024 tokens a 868 tokens/s y decodifica a 15,2 tokens/s (valores sostenidos, con reloj de GPU reducido por temperatura). En la NPU Snapdragon SM8850, la decodificacion es de 12,2 tokens/s. En Mac M4 Max, una consulta completa tarda 2,4 s incluyendo la creacion del motor, con 4,3 GB de pico de memoria.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo int4 ocupa 4,40 GB en disco y alcanza 4,3 GB de pico de memoria en Mac M4 Max; el archivo de NPU ocupa 5,04 GB. La cache KV es de 2.048 tokens.
- GPU recomendadas: GPU integrada del Snapdragon del Galaxy S26 (medida), GPU de Mac M4 Max (medida). No se especifican requisitos para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, segun las mediciones en Mac M4 Max y Galaxy S26; no hay datos para RTX 4090 u otras GPU de escritorio.
- Opciones de despliegue: LiteRT-LM 0.18.0 (CPU y GPU), LiteRT-LM con ejecutor NPU y librerias QNN de QAIRT 2.47.0 (build de main `3dbb23e1` o v0.19.1 con `litert_lm_advanced_main`), flag `--use_hw_cache_update_for_npu=true`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill 868 tokens/s y decodificacion 15,2 tokens/s en GPU Galaxy S26; 12,2 tokens/s en NPU Galaxy S26; 2,4 s por consulta completa en Mac M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B (int4 LiteRT-LM) | no disponible (base Gemma 4 E4B) | cache KV 2.048 tokens | 92/100 (Mac GPU), 92/99 (NPU) | openmdw-1.1 | Hugging Face (litert-community) |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (original) | no disponible | no disponible | 93/100 (referencia) | openmdw-1.1 | Hugging Face (nvidia) |
| Gemma-4-E4B-it (modelo del que deriva) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de otros modelos comparables de la misma categoria, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Los archivos publicados omiten los codificadores de imagen y audio del checkpoint base, por lo que no hay capacidades multimodales.
- La cache KV de 2.048 tokens limita el contexto efectivo en estos archivos, muy por debajo del contexto nativo de Gemma 4; prompts, pensamientos y respuestas comparten ese presupuesto.
- Riesgo de alucinacion inherente a los SLM; la model card no documenta sesgos conocidos.
- El modo thinking esta desactivado por defecto y su activacion consume parte de la cache de 2.048 tokens.
- La licencia openmdw-1.1 permite uso comercial segun la model card de NVIDIA ("ready for commercial or non-commercial use"), pero conviene revisar los terminos completos en el enlace de licencia.
- El archivo de NPU requiere un build de LiteRT-LM no incluido en releases hasta v0.18.1 (commit `3dbb23e1`) y las librerias QNN de QAIRT 2.47.0; la integracion en produccion exige verificar compatibilidad de versiones.
- Las mediciones en telefono se realizaron con el reloj de GPU reducido por temperatura; el rendimiento sostenido puede variar segun el dispositivo y la carga termica.
- La model card advierte de problemas conocidos en tiempo de ejecucion para el paso de resultados de herramientas; es necesario consultar la seccion "Known runtime issues" antes de implementar tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Bolt-E4B
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
