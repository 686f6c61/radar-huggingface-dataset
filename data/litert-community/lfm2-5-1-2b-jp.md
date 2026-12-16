# litert-community/LFM2.5-1.2B-JP

## Resumen

LFM2.5-1.2B-JP en formato LiteRT-LM es la conversión de LiquidAI/LFM2.5-1.2B-JP, un modelo de 1.2B parámetros de arquitectura híbrida conv-atencion optimizado para conversación en japonés, empaquetado en el formato `.litertlm` de Google para inferencia en dispositivo (on-device) con el runtime LiteRT-LM. Lo publica la comunidad `litert-community`, no Liquid AI, y mantiene la licencia LFM Open License v1.0 del modelo base.

El modelo resuelve el problema de ejecutar un chat en japonés de calidad aceptable sin conexión a red y sin GPU dedicada: según la model card, funciona íntegramente en la CPU de un portátil a unos 100 tok/s, y en una Raspberry Pi 5 con 4 hilos alcanza 9,2 tok/s de decodificación en la variante int4 y 7,0 tok/s en int8. La longitud de contexto máxima del KV cache es de 4096 tokens.

Su relevancia actual radica en que demuestra que una arquitectura híbrida (convoluciones cortas más atención) sobrevive a la cuantización int8 sin pérdida apreciable de precisión (65 % en GSM8K frente al 63 % de la referencia bf16), lo que habilita despliegues en móviles Android, Raspberry Pi y navegadores vía WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida conv-atencion (familia Liquid; etiquetada como hybrid y liquid) |
| Parametros totales | 1.2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache máximo) |
| Tipos de cuantizacion | int8 dinámica (linears + embedding, convs en float); int4 blockwise-32 + OCTAV linears con embedding int8 y convs en float |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | LFM Open License v1.0 (licencia "other" en HF) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura es híbrida conv-atencion de la familia Liquid, con capas de convolución corta (ShortConv) combinadas con atención. La model card no detalla el número de capas, la dimensión oculta ni la composición exacta del bloque, y tampoco indica el número de tokens de entrenamiento ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de esta conversión es el pipeline de cuantización: la variante int8 aplica cuantización dinámica a las capas lineales y al embedding dejando las convoluciones en float, mientras que la int4 usa cuantización blockwise de bloque 32 con linears OCTAV. El resultado es que la versión int8 iguala o supera ligeramente a la referencia bf16 en GSM8K (65 % frente a 63 %), lo que indica una fidelidad de cuantización alta. Las exportaciones `_v0200` añaden composites de GPU con canales de estado ShortConv en formato channels-last para LiteRT-LM 0.20.0.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con plantilla de chat incluida en el propio archivo `.litertlm`.
- Razonamiento matemático básico: 65 % en GSM8K (inglés, greedy, 0-shot CoT, max-tokens 1024, n=100) en la variante int8.
- Soporte de tool calling / function calling, según la model card ("full chat template, tool-calling supported").
- Extracción de información estructurada: la model card muestra un ejemplo verificado de extracción de fechas de una frase en inglés.
- Ejecución en dispositivo sin conexión: CPU, GPU (WebGPU en macOS con LiteRT-LM 0.20.0) y Android/iOS.
- La plantilla de chat acepta tanto la forma de cadena como la forma content-parts de la versión 0.18.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional offline en japonés en smartphone: el modelo cabe en 736 MB (int4) o 1,24 GB (int8) y corre en CPU de móvil, por lo que puede integrarse en una app Android vía LiteRT sin enviar datos a la nube.
- Chat local en Raspberry Pi 5: con 4 hilos y la variante int8 obtiene 7,0 tok/s de decodificación y 3,56 s de TTFT, suficiente para un asistente de voz o un bot de consulta en un dispositivo embebido.
- Extracción de datos en inglés y japonés: el ejemplo de la model card (extraer fechas de una frase) ilustra el uso como extractor de entidades en pipelines locales donde no se puede usar una API externa.
- Prototipado en navegador con WebGPU: la variante `_v0200` ejecutada con `--backend gpu` en LiteRT-LM 0.20.0 permite probar el modelo en un Mac sin instalar CUDA ni dependencias nativas pesadas.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, es adecuado para procesar texto sensible (notas médicas, mensajes personales) que no debe salir del terminal.
- Evaluación de cuantización en pipelines de ML: las seis recetas publicadas (int8, int4, variantes GPU y `_v0200`) permiten comparar fidelidad frente a tamaño en un mismo modelo y script de evaluación.
- Integración en AI Edge Gallery: la model card indica que basta importar el archivo para probarlo en la app de Google, lo que sirve para demos y validación rápida en dispositivo.

## Benchmarks y rendimiento

GSM8K en inglés (greedy, 0-shot CoT, max-tokens 1024, n=100, mismo script para todas las filas):

| Variante | Tamaño | GSM8K |
|---|---|---|
| Referencia bf16 (PyTorch) | no disponible | 63 % |
| `LFM2.5-1.2B-JP_int8.litertlm` | 1,24 GB | 65 % |
| `LFM2.5-1.2B-JP_int4.litertlm` | 736 MB | 55 % |
| `LFM2.5-1.2B-JP_int4_gpu.litertlm` | 736 MB | igual que int4 |
| `LFM2.5-1.2B-JP_int8_gpu.litertlm` | 1,24 GB | 65 % (medido cara a cara) |
| `LFM2.5-1.2B-JP_int8_v0200.litertlm` | 1,25 GB | no medido |
| `LFM2.5-1.2B-JP_int4_v0200.litertlm` | 737 MB | no medido |

Mediciones en dispositivo (edge-compat):

| Dispositivo | Variante | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Raspberry Pi 5, 4 hilos | int4 | CPU | 9,2 tok/s | 54 tok/s | 4,83 s |
| Raspberry Pi 5, 4 hilos | int8 | CPU | 7,0 tok/s | 75 tok/s | 3,56 s |
| Galaxy S26 | int8 | CPU | 41,3 tok/s | 485 tok/s | 450 ms |
| Galaxy S26 | int4 | GPU | no ejecutó (`engine_create_failed`) | no disponible | no disponible |
| Galaxy S26 | int8 | GPU | no ejecutó (`engine_create_failed`) | no disponible | no disponible |

La model card advierte que el GSM8K en inglés subestima un ajuste optimizado para japonés y que la calidad conversacional en japonés se verificó por inspección, no con una métrica automática.

## Requisitos de hardware

- VRAM/RAM: 736-737 MB para las variantes int4 y 1,24-1,25 GB para las int8, más el KV cache para hasta 4096 tokens.
- GPU recomendadas: no hay lista oficial; la model card solo verifica ejecución en GPU con LiteRT-LM 0.20.0 en macOS (WebGPU) y en Android vía LiteRT-LM.
- Cabe en GPU de consumo: sí, por tamaño, aunque la ruta de despliegue documentada es LiteRT-LM, no vLLM ni llama.cpp.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`, librería `com.google.ai.edge.litert:litert` en Android), AI Edge Gallery, y conversión desde PyTorch con `litert-torch` (`litert_torch.convert`).
- Latencia y throughput: ver tabla de benchmarks (9,2 tok/s en Raspberry Pi 5 int4; 41,3 tok/s en Galaxy S26 int8 CPU; ~100 tok/s en CPU de portátil según la model card).
- En iOS hay que fijar `maxNumTokens` a 1024; un valor distinto rompe la creación del motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| litert-community/LFM2.5-1.2B-JP (este) | 1.2B | 4096 | LFM Open License v1.0 | Variante japonesa, formato `.litertlm` |
| litert-community/LFM2.5-1.2B-Instruct | 1.2B | no disponible | LFM Open License v1.0 (modelo base) | Misma familia, orientada a inglés |
| LiquidAI/LFM2.5-1.2B-JP | 1.2B | no disponible | LFM Open License v1.0 | Modelo base en PyTorch/safetensors |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Contexto limitado a 4096 tokens de KV cache, insuficiente para documentos largos o conversaciones muy extensas.
- Solo japonés e inglés; no hay soporte documentado de otros idiomas.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de fidelidad factual ni de seguridad.
- La licencia LFM Open License v1.0 es "other": hay que revisar sus términos antes de uso comercial; no es una licencia permisiva estándar.
- En GPU con LiteRT-LM 0.19.2, los archivos `_v0200` producen texto corrupto sin error y con código de salida 0; hay que usar LiteRT-LM 0.20.0 con esos archivos.
- Los archivos `_v0200` no se han probado en teléfono con LiteRT-LM 0.20.0 ni en iOS.
- El CLI de litert-lm puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-1.2B-JP/` y reutilizarlas sin comprobar el tamaño, lo que provoca fallos (bus error, código 138, o error `too large for file size`); hay que borrar el archivo y reintentar.
- En Galaxy S26 con LiteRT-LM 0.16.0 el backend GPU falló con `engine_create_failed`; la ruta GPU no es fiable en todas las versiones.
- El repo ocupa 26,2 GB por incluir seis variantes cuantizadas; hay que descargar solo el archivo necesario.
- La evaluación publicada se limita a GSM8K en inglés (n=100); no hay benchmarks de japonés ni de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-JP
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP
- Variante Instruct de la misma familia: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int8/CARD.md
- Benchmark de runtimes en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
