# DALabCommunity/Haidass-2.0-146M-Translate

## Resumen

Haidass-2.0-146M-Translate es un modelo de traduccion automatica bidireccional ingles-chino simplificado desarrollado por DALabCommunity. Con 146.420.938 parametros, se posiciona como un modelo de traduccion "on-device" de muy baja huella, disenado para ejecutarse en hardware limitado manteniendo una calidad competitiva frente a modelos hasta 12 veces mas grandes. La version 2.0 mejora sobre la 1.0 con incrementos de +3,37 BLEU (en→zh) y +5,19 BLEU (zh→en) en FLORES+ devtest.

El modelo emplea una arquitectura propia etiquetada como "Haidass" (no un transformer estandar de tipo LLM generico), con una longitud de contexto nativa de 2.048 tokens. Se distribuye bajo licencia Apache 2.0 y esta pensado especificamente para traduccion, no como modelo de proposito general.

Su relevancia actual radica en demostrar que un modelo de 146M puede superar en BLEU a Qwen3-0.6B (4 veces mas grande) en ambas direcciones y a HY-MT1.5-1.8B (12 veces mas grande) en zh→en, lo que lo hace atractivo para despliegues en movil, navegador o dispositivos embebidos donde el espacio y la latencia son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haidass (arquitectura propia, definida via custom_code) |
| Parametros totales | 146.420.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 (original), INT8, INT4 (versiones PyTorch cuantizadas publicadas) |
| Idiomas soportados | Ingles (en), chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code; requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como "Haidass", una arquitectura propia del autor que se carga mediante `trust_remote_code=True`. No se especifica si se trata de un transformer denso, un hibrido o una variante con atencion modificada; la etiqueta `custom_code` en Hugging Face confirma que la definicion del modelo no es estandar. El modelo es bidireccional en la practica (traduce en ambos sentidos) mediante prompts de instruccion distintos segun la direccion.

Respecto al entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona un modelo de control, "Drafter-143M", con configuracion, datos y receta identicos a la version 1.0 pero entrenado desde inicializacion aleatoria, cuyo rendimiento muy inferior (10,93 BLEU en→zh en devtest) cuantifica la contribucion del preentrenamiento de un modelo base. Esto sugiere que la version 2.0 parte de un modelo base preentrenado y se afina para traduccion, aunque el modelo base concreto no se identifica en la informacion disponible. La decodificacion recomendada es greedy pura (`do_sample=False`, `num_beams=1`), lo que indica que el modelo esta optimizado para inferencia determinista y de baja latencia.

## Capacidades

- Traduccion bidireccional ingles ↔ chino simplificado (en→zh y zh→en).
- Generacion de texto condicionada por plantilla de chat (`apply_chat_template`).
- Manejo de entradas de hasta 2.048 tokens de contexto nativo.
- Inferencia determinista con decodificacion greedy, adecuada para produccion reproducible.
- Versiones cuantizadas INT8 (145 MiB) e INT4 (94 MiB) con perdida de calidad minima (INT8 practicamente sin perdida; INT4 con ~0,5 BLEU de caida).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, zh).

## Casos de uso

- Traduccion en dispositivo movil: con 146M de parametros y una version INT4 de 94 MiB, el modelo cabe en memoria de telefonos de gama media y permite traduccion offline sin conexion, usando la ventana de 2.048 tokens para parrafos completos.
- Extension de navegador para traduccion de paginas: la version INT8 de 145 MiB puede cargarse en WebAssembly o en un runtime local, traduciendo fragmentos de texto en tiempo real sin enviar datos a un servidor.
- Traduccion de documentacion tecnica en→zh: el modelo resuelve nombres propios y terminos geograficos que la version 1.0 mistraducia (por ejemplo, Santorini → 圣托里尼), lo que lo hace util para localizar manuales y articulos.
- Preprocesado en pipelines de NLP: como traductor rapido y barato para normalizar corpus bilingues antes de tareas posteriores (analisis de sentimiento, indexacion, busqueda semantica).
- Atencion al cliente bilingue en entornos con recursos limitados: integrado en un backend ligero, traduce mensajes de usuario entre en y zh en tiempo real, con latencia baja gracias a la decodificacion greedy.
- Traduccion de subtitulos y contenido audiovisual: la ventana de 2.048 tokens permite procesar dialogos completos de una escena, y la cuantizacion INT8 mantiene la calidad necesaria para subtitulos.
- Despliegue en dispositivos embebidos o edge (Raspberry Pi, NPU de bajo consumo): el tamano reducido y la ausencia de dependencias extra en las versiones cuantizadas facilitan la integracion.

## Benchmarks y rendimiento

Resultados en FLORES+ devtest (1.012 frases por direccion, decodificacion greedy, SacreBLEU 2.6.0):

| Modelo | Parametros | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B (w8a8) | 27B | 45,59 | 29,49 | 30,08 | 57,33 |
| HY-MT1.5-1.8B | 1800M | 37,36 | 26,08 | 20,33 | 51,48 |
| Haidass-2.0-146M-INT8 | 146M | 33,83 | 24,19 | 21,10 | 50,47 |
| **Haidass-2.0-146M (FP32)** | **146M** | **33,69** | **24,10** | **21,21** | **50,55** |
| Haidass-2.0-146M-INT4 | 146M | 33,18 | 23,74 | 19,89 | 49,55 |
| Qwen3-0.6B | 600M | 31,76 | 21,48 | 19,66 | 48,14 |
| Haidass-1.0-143M | 143M | 30,32 | 20,63 | 16,02 | 44,53 |
| Qwen2.5-0.5B-Instruct | 500M | 29,32 | 19,95 | 18,04 | 46,00 |
| M2M-100-418M | 418M | 28,29 | 20,60 | 19,52 | 47,87 |
| NLLB-200-distilled-600M | 600M | 23,07 | 16,94 | 24,30 | 51,48 |
| Drafter-143M (control) | 143M | 10,93 | 9,00 | 5,82 | 26,83 |

Resultados en FLORES-200 dev (997 frases por direccion):

| Modelo | Parametros | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B (w8a8) | 27B | 44,37 | 29,08 | 30,00 | 57,37 |
| HY-MT1.5-1.8B | 1800M | 44,65 | 30,98 | 27,68 | 57,96 |
| **Haidass-2.0-146M (FP32)** | **146M** | **34,20** | **23,98** | **22,61** | **51,63** |
| Haidass-2.0-146M-INT8 | 146M | 34,16 | 24,00 | 22,57 | 51,55 |
| Haidass-2.0-146M-INT4 | 146M | 33,17 | 23,35 | 22,01 | 50,90 |
| Qwen3-0.6B | 600M | 30,94 | 21,10 | 20,21 | 48,62 |
| Haidass-1.0-143M | 143M | 30,36 | 20,97 | 17,04 | 45,32 |
| Qwen2.5-0.5B-Instruct | 500M | 28,96 | 19,65 | 18,09 | 45,85 |
| M2M-100-418M | 418M | 28,04 | 20,53 | 20,58 | 48,79 |
| NLLB-200-distilled-600M | 600M | 22,44 | 16,74 | 25,71 | 52,28 |

## Requisitos de hardware

- VRAM estimada para inferencia FP32: ~0,6 GB (146M parametros × 4 bytes).
- VRAM estimada para INT8: ~145 MiB; para INT4: ~94 MiB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100, pero tambien en GPUs integradas y aceleradores edge.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: `transformers` (verificado con 4.57+ y 5.2+), con `trust_remote_code=True`. Las versiones INT8/INT4 son PyTorch cuantizadas de inferencia directa con `transformers`, sin dependencias extra. No se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras concretas. La decodificacion greedy (`num_beams=1`) y el tamano reducido sugieren latencias de pocos milisegundos por frase en GPU y de decenas a cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU (devtest) | zh→en BLEU (devtest) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Haidass-2.0-146M | 146M | 2.048 | 33,69 | 21,21 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | no disponible | 31,76 | 19,66 | no disponible | Hugging Face |
| HY-MT1.5-1.8B | 1800M | no disponible | 37,36 | 20,33 | no disponible | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 23,07 | 24,30 | no disponible | Hugging Face |
| M2M-100-418M | 418M | no disponible | 28,29 | 19,52 | no disponible | Hugging Face |

Haidass-2.0-146M ofrece el mejor equilibrio calidad/tamano de la comparativa: supera a Qwen3-0.6B en ambas direcciones con 4 veces menos parametros, y en zh→en supera a HY-MT1.5-1.8B (12 veces mas grande). NLLB-200-distilled-600M sigue siendo superior en zh→en (24,30 frente a 21,21), pero con 4 veces mas parametros.

## Limitaciones y advertencias

- Solo soporta dos idiomas (en, zh); no es un modelo multilingue general.
- Longitud de contexto limitada a 2.048 tokens; textos mas largos deben fragmentarse.
- La arquitectura "Haidass" requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; revisar el codigo antes de desplegar en produccion.
- No se documentan sesgos especificos, pero al entrenarse presumiblemente con corpus en/zh puede heredar sesgos culturales y de genero de dichos datos.
- Riesgo de alucinacion en nombres propios y terminos especializados, aunque la version 2.0 corrige casos documentados de la 1.0.
- Calidad inferior a modelos grandes (Qwen3.8-27B) en ambos sentidos; no apto para traduccion de alta fidelidad en dominios legales o medicos sin revision humana.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso; es un traductor, no un asistente general.
- Las cifras de benchmarks provienen del propio autor; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate
- Version INT8: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- Version INT4: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/umeiko/haidass-translate-app
- Version 1.0: https://huggingface.co/DALabCommunity/Haidass-Translate-143M
