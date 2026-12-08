# Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT

## Resumen
Prime6-3.5GB es un modelo de resumen de actas de reunion especializado en chino tradicional (zh-TW), disenado para ejecutarse en la CPU de un telefono movil Android mediante LiteRT/TFLite. Lo desarrolla el autor independiente Luigi como parte de la serie Prime, y sustituye al anterior Prime4 dentro de la aplicacion Prime Minutes. Su proposito es leer en una sola pasada transcripciones de reunion con marcas de tiempo de hasta 32k tokens y producir un acta compacta de 3 a 6 secciones tematicas, con un limite de 2.000 caracteres por salida.

El modelo parte de `google/gemma-4-E4B-it` a traves de una cadena de derivacion intermedia (`Nvidia Nemotron 3.5 Bolt 4GB`, a su vez derivado de `Gemma 4 E4B Mobile`). El checkpoint publicado (`ltD2S12K8ML07Gm6NL`) emplea una arquitectura de grafo dividido con cache partida: 12 capas `down_proj` en INT8 y 30 capas GPTQ INT4, con cache KV INT8 por token. El grafo principal ocupa 2,66 GB y utiliza un vocabulario reducido de 31.735 tokens.

Es relevante ahora porque demuestra un caso de compresion agresiva para inferencia en dispositivo con contexto largo real (32k) en hardware movil de 2019, con un pico de memoria de proceso (`VmHWM`) de 3,32-3,33 GB en un Galaxy Note 10+. No es un modelo de proposito general: es un componente vertical para resumen de reuniones en chino tradicional, con un contrato de ejecucion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B (via Nemotron 3.5 Bolt 4GB); grafo dividido LiteRT/TFLite con cache partida D2_S12 y SWA de 512 tokens |
| Parametros totales | no disponible (el repo pesa 4,5 GB; el grafo principal 2,66 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (32k); ventana deslizante de 512 tokens con buffer circular |
| Tipos de cuantizacion | 12 capas `down_proj` INT8 + 30 capas GPTQ INT4; cache KV INT8 por token y por cabeza; embeddings cuantizados |
| Idiomas soportados | zh (zh-TW principalmente), en (terminos tecnicos residuales) |
| Licencia | OpenMDW-1.1, ademas sujeta a los terminos de uso de Gemma por derivar de dicha arquitectura |
| Formato de pesos | `.tflite` (LiteRT), con `.ids` de vocabulario reducido, embedders cuantizados y grafo auxiliar; no es un paquete `.litertlm` |

## Arquitectura y entrenamiento
El modelo es un transformer derivado de Gemma 4 E4B, pero no se distribuye como un unico grafo LiteRT convencional. Se publica como un conjunto de grafos `.tflite` con firmas `prefill_128`, `prefill_512`, `prefill_1024` y `decode`, mas un grafo auxiliar para RoPE y mascaras de atencion. La atencion usa cache KV cuantizada a INT8 por token y por cabeza, con escalas FP32, y una ventana deslizante de 512 tokens implementada como buffer circular sobre una capacidad de cache de 32.768 posiciones (la constante `32003` del grafo se mapea a `C = 32768`).

El vocabulario se reduce a 31.735 tokens y los logits se reasignan al vocabulario completo mediante el fichero `.ids` (el resto de posiciones se fijan a `-inf`). El motor no aplica logit softcap: la aplicacion debe aplicar `30 · tanh(x / 30)` antes del muestreo. Incluye control de longitud minima de decodificacion (`ML07G`), fusion `merge6` y salida sin vinetas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card solo describe el proceso de cuantizacion y evaluacion.

## Capacidades
- Resumen de actas de reunion en una sola pasada sobre transcripciones de hasta 32k tokens con marcas de tiempo en formato `[m:ss] S1: contenido`.
- Generacion de actas estructuradas en 3 a 6 secciones tematicas, con limite de 2.000 caracteres por salida.
- Generacion de titulos a partir de un esquema de resumen (`title_prompt.txt`).
- Cumplimiento de longitud: 96,3% de las salidas dentro del limite (52 de 54 casos evaluados).
- Manejo de contexto largo con ventana deslizante de 512 tokens.
- Soporte de chino tradicional (zh-TW) como idioma principal, con terminos tecnicos en ingles.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso
- Resumen automatico de reuniones en la app Prime Minutes: el modelo procesa la transcripcion completa con marcas de tiempo en una sola pasada y devuelve un acta de 3-6 secciones, sustituyendo al anterior Prime4 de 4k con ventanas.
- Actas para equipos que trabajan en chino tradicional: adecuado para organizaciones en Taiwan o Hong Kong que necesitan resumenes en zh-TW sin enviar transcripciones a la nube, ya que la inferencia ocurre en el telefono.
- Procesamiento offline en movilidad: al ejecutarse en CPU movil con 3,32 GB de pico de memoria, permite resumir reuniones en dispositivos sin conectividad o con requisitos de privacidad estrictos.
- Integracion en aplicaciones Android existentes: el contrato del motor `Prime6-mfa-engine` (`libmfa.so` para arm64) permite incorporar el resumen como componente nativo en apps de notas o productividad.
- Generacion de titulos de reunion: con `title_prompt.txt` y el esquema de resumen, se pueden etiquetar automaticamente actas para su indexacion y busqueda posterior.
- Escenarios de memoria limitada: como alternativa al modelo de 3,5 GB, la version Prime6-2GB (1,98 GB de pico) cubre dispositivos con menos RAM a costa de mayor tasa de contradiccion (4,44 por mil caracteres frente a 2,23).
- Evaluacion de pipelines de resumen en dispositivo: util como referencia para comparar tecnicas de cuantizacion (GPTQ INT4, INT8) y cache KV INT8 en hardware movil.

## Benchmarks y rendimiento

Evaluacion de calidad sobre un conjunto de 54 segmentos (juez: Gemini Hydrogen):

| Metrica | Prime6-3.5GB | Prime4 |
|---|---|---|
| Contradicciones por mil caracteres (ali20 / msdev / q12) | 4,63 / 2,89 / 3,16 | 6,35 / 4,69 / 3,59 (-26%) |
| Media unificada Radar 2 (contradicciones por mil caracteres / tasa por unidad) | 2,23 / 7,64% | 2,90 / 9,04% |
| Afirmaciones sin respaldo (ali20 / msdev / q12; media) | 0 / 0,34 / 0,25% (0,14%) | 0,12% |
| Cumplimiento de longitud (<= 2.000 caracteres) | 96,3% (52/54) | no disponible |
| Tasa de finalizacion completa | 54/54 | no disponible |
| Cobertura de informacion (d3 MCQ, media de tres conjuntos) | 0,698 (0,677 / 0,682 / 0,735) | 0,694 |

Rendimiento en Galaxy Note 10+ (Snapdragon 855, 4 hilos):

| Metrica | 4k contexto | 32k contexto |
|---|---|---|
| Prefill | 39,1 tok/s | 19,3 tok/s |
| Decode | 4,67 tok/s | 1,83 tok/s |
| Pico de memoria (`VmHWM`) | 3,32-3,33 GB | 3,32-3,33 GB |

Datos historicos en Galaxy A53: prefill/decode de 29,4/3,61 tok/s a 4k y 14,8/1,69 tok/s a 32k, con pico de 3,39-3,41 GB.

## Requisitos de hardware
- VRAM/RAM estimada: pico de proceso de 3,32-3,33 GB en Galaxy Note 10+; el grafo principal ocupa 2,66 GB en disco.
- Hardware objetivo: CPU de telefono Android arm64 (probado en Snapdragon 855 y Galaxy A53); no se documenta soporte de GPU.
- No cabe en GPUs de consumo como RTX 4090 en su formato actual: el motor es especifico para LiteRT y arm64 Android, no para CUDA.
- Despliegue: exclusivamente mediante el motor propio `Luigi/Prime6-mfa-engine` (`mfa_host` de escritorio o `libmfa.so` para Android arm64). No es compatible con LiteRT-LM estandar (la perdida de precision con el layout fusionado de atencion alcanza una KL de 3,53 frente al grafo dividido), ni con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 19,3 tok/s y decode de 1,83 tok/s a 32k en Note 10+; prefill de 39,1 tok/s y decode de 4,67 tok/s a 4k.
- Requiere aplicar logit softcap en la app (`30 · tanh(x / 30)`) antes del muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pico de memoria | Contradicciones (por mil caracteres) | Cobertura d3 | Licencia |
|---|---|---|---|---|---|---|
| Prime6-3.5GB | no disponible | 32k | 3,32-3,33 GB | 2,23 | 0,698 | OpenMDW-1.1 + terminos Gemma |
| Prime6-2GB | no disponible | 32k | 1,98 GB | 4,44 | 0,6145 | OpenMDW-1.1 + terminos Gemma |
| Prime4 | no disponible | 4k (ventanas) | 2,65 GB (Reno7) | 2,90 | 0,694 | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo vertical: no es de proposito general; solo genera actas de reunion y titulos, sin tool calling ni razonamiento multi-paso.
- Idioma limitado a chino tradicional (zh-TW) con residual en ingles; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion: la model card reporta un 0,14% de afirmaciones sin respaldo de media, pero existe y puede aumentar fuera del dominio evaluado.
- Tasa de contradiccion no nula (2,23 por mil caracteres), superior a la de Prime4 en algunos conjuntos (Prime4 logra 0,12% de afirmaciones sin respaldo frente a 0,14%).
- La puerta de regresion `ReaderRegressionGate` (Check A/B y pares `move`/`weiya`) no se ha ejecutado en el entorno real de la app.
- No compatible con LiteRT-LM estandar; requiere el motor propio y aplicar softcap manualmente, lo que anade complejidad de integracion.
- Licencia OpenMDW-1.1 heredada del modelo base, con restricciones adicionales de los terminos de uso de Gemma; revisar antes de uso comercial.
- El rendimiento depende fuertemente del hardware: en un A53 historico el decode a 32k baja a 1,69 tok/s.
- El modelo base indicado en Hugging Face (`google/gemma-4-E4B-it`) difiere de la cadena descrita en la model card (Nemotron 3.5 Bolt 4GB); conviene verificar la procedencia exacta de los pesos.

## Enlaces
- Hugging Face: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Version ligera Prime6-2GB: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Modelo anterior Prime4: https://huggingface.co/Luigi/gemma-4-E4B-meeting-agent-zh-LiteRT
- Motor de inferencia: https://huggingface.co/Luigi/Prime6-mfa-engine
- Repositorio del proyecto: https://github.com/vieenrose/meeting-summarizer
- Documentacion de integracion: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
- Grafico comparativo Radar 2: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/img/radar2.svg
