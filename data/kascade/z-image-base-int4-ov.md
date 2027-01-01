# kascade/z-image-base-int4-ov

## Resumen

Z-Image Base INT4 OV es una conversion no oficial a formato OpenVINO del modelo de generacion de imagenes Z-Image Base, desarrollado originalmente por Tongyi-MAI (laboratorio Tongyi de Alibaba). El modelo original es un transformer de difusion de 6,15B de parametros con arquitectura DiT de flujo unico (S3-DiT), no destilado y con soporte completo de CFG y prompts negativos. Esta variante, publicada por el usuario kascade, aplica cuantizacion de pesos INT4 asimetrica (group_size=128) al transformer y al text_encoder (Qwen3-4B), reduciendo el repositorio a unos 5,25 GB.

La relevancia de esta conversion radica en que permite ejecutar un modelo text-to-image de 6,15B parametros en equipos con CPU y memoria moderada mediante OpenVINO GenAI, algo inviable con los pesos fp16 originales (18,95 GB). No obstante, el autor advierte que la variante cuantizada solo es recomendable en CPU: en GPU Intel el calculo fp16 provoca desbordamiento numerico y el modo bf16 no soporta los operadores de cuantizacion dinamica de pesos. El modelo no ha sido reentrenado; solo se ha convertido el formato y cuantizado los pesos sin datos (data-free).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de flujo unico (S3-DiT, text-to-image); transformer de 6,15B + text_encoder Qwen3-4B + VAE |
| Parametros totales | 6,15B en el transformer (el text_encoder Qwen3-4B anade ~4B; no se indica el total agregado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 asimetrico (group_size=128, ratio=1.0, group_size_fallback=ADJUST) en transformer y text_encoder; VAE en fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (dinamico) |
| Tamano del repositorio | ~5,6 GB (~5,25 GB en pesos) |
| Resolucion de generacion | 512–2048 (multiplos de 16) |
| Pasos de muestreo recomendados | 28–50; guidance_scale 3,0–5,0 (recomendado 4,0) |
| Requisito de libreria | openvino-genai >= 2026.5.1 |

Desglose de precision y tamano por componente:

| Componente | Precision | Tamano |
|---|---|---|
| transformer (6,15B) | INT4 (asym, group_size=128) | 3,20 GB |
| text_encoder (Qwen3-4B) | INT4 (asym, group_size=128) | 2,24 GB |
| vae_decoder / vae_encoder | fp16 | 0,09 / 0,07 GB |
| tokenizer (OpenVINO IR) | — | ~7 MB |

## Arquitectura y entrenamiento

El modelo original Z-Image Base emplea una arquitectura DiT (Diffusion Transformer) de flujo unico denominada S3-DiT, con 6,15B de parametros en el transformer. Es la version completa no destilada del modelo, lo que implica soporte de classifier-free guidance (CFG) y de prompts negativos, y requiere un numero mayor de pasos de muestreo (28–50 recomendados) frente a variantes destiladas. El text_encoder es Qwen3-4B y el decodificador/encoder latente es un VAE.

Esta conversion no introduce entrenamiento ni fine-tuning: las modificaciones se limitan a la conversion de pesos de diffusers a OpenVINO IR con formas dinamicas, la descomposicion de las GroupNorm del VAE en operadores basicos equivalentes de media/varianza compatibles con bf16, la inclusion de tokenizer y detokenizer en IR, y la compresion de pesos con NNCF INT4 sin datos (data-free) sobre transformer y text_encoder. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens de imagen/texto ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural, con resoluciones entre 512 y 2048 (multiplos de 16).
- Soporte de prompt negativo para excluir artefactos o elementos no deseados.
- Control de fidelidad al prompt mediante guidance_scale (CFG), con rango recomendado de 3,0 a 5,0.
- Generacion reproducible con semilla (rng_seed).
- Encoder de texto basado en Qwen3-4B, lo que aporta comprension de prompts complejos y detallados segun la arquitectura del modelo base.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento (thinking) en la informacion disponible.

## Casos de uso

- Validacion funcional de pipelines text-to-image en CPU: el modelo permite probar flujos de OpenVINO GenAI en equipos sin GPU con 32 GB de RAM, usando pocos pasos (por ejemplo, 4 pasos a 512x512) para comprobar integracion y formato de salida.
- Generacion offline por lotes en entornos sin aceleradores: al ejecutarse en CPU con 5,25 GB de pesos, encaja en tareas programadas donde la latencia no es critica, como la creacion nocturna de ilustraciones o variaciones de assets.
- Prototipado de prompt engineering y evaluacion de CFG: el soporte de prompt negativo y de guidance_scale ajustable permite comparar configuraciones (pasos 28–50, CFG 3–5) antes de migrar a la version fp16 en GPU.
- Experimentacion academica con modelos de difusion en hardware de consumo: investigadores pueden estudiar el comportamiento de un DiT de 6,15B cuantizado a INT4 y medir el impacto de la cuantizacion data-free en la calidad de imagen.
- Despliegue en entornos Intel con CPU Core Ultra: el modelo esta pensado para plataformas como Core Ultra 5 338H con 32 GB de RAM, donde la inferencia se ejecuta integramente en CPU sin GPU dedicada.
- Integracion en aplicaciones de escritorio o servicios internos con OpenVINO: al distribuirse como IR con libreria openvino-genai, puede embeberse en aplicaciones que ya usan el stack de Intel para otras tareas de inferencia.
- Referencia para conversion y cuantizacion de modelos de difusion: los scripts incluidos (exportacion por componentes, descomposicion del VAE, cuantizacion INT8/INT4) sirven de plantilla para convertir otros modelos diffusers a OpenVINO IR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son mediciones de latencia en CPU (Intel Core Ultra 5 338H, 32 GB de RAM, OpenVINO GenAI 2026.5.1): 192,6 s para 4 pasos a 512x512 con CFG 4,0 (48,1 s por paso). El autor estima unos 22 minutos para 28 pasos a 512x512, sin haber completado esa ejecucion.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos suman ~5,25 GB (transformer INT4 3,20 GB + text_encoder INT4 2,24 GB + VAE fp16 ~0,16 GB + tokenizer ~7 MB); el autor indica que 32 GB de RAM son suficientes para exportar componente a componente y ejecutar en CPU.
- GPU recomendadas: el autor advierte explicitamente de que la version cuantizada no debe usarse en GPU Intel (desbordamiento numerico en fp16; el modo bf16 no soporta los operadores de cuantizacion dinamica de pesos). Para GPU deben usarse las variantes fp16 (bf16) o int8 segun el caso.
- Cabe en GPU de consumo: no de forma recomendada en esta variante; para consumo con GPU se remite a las variantes alternativas del mismo autor.
- Opciones de despliegue: OpenVINO GenAI (Text2ImagePipeline) con openvino-genai >= 2026.5.1; variantes disponibles en fp16 (GPU bf16), int8 (CPU) y GGUF (stable-diffusion.cpp).
- Latencia y throughput: 48,1 s por paso a 512x512 en CPU Core Ultra 5 338H; ~22 minutos estimados para 28 pasos a 512x512. No hay datos de throughput en GPU para esta variante.
- NPU: no probado; el plugin NPU de OpenVINO exige formas estaticas y este repositorio usa IR con formas dinamicas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / precision | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| kascade/z-image-base-int4-ov (este) | 6,15B (transformer) | OpenVINO IR, INT4 asym | ~5,25 GB | Apache-2.0 | Solo recomendado en CPU |
| kascade/z-image-base-int8-ov | 6,15B (transformer) | OpenVINO IR, INT8 | 9,58 GB | Apache-2.0 | Pensado para CPU |
| kascade/z-image-base-fp16-ov | 6,15B (transformer) | OpenVINO IR, fp16/bf16 | 18,95 GB | Apache-2.0 | Recomendado para GPU en modo bf16 |
| kascade/z-image-base-gguf | 6,15B (transformer) | GGUF | No disponible | Apache-2.0 | Para stable-diffusion.cpp |
| Tongyi-MAI/Z-Image (base original) | 6,15B (transformer) | diffusers | No disponible | Apache-2.0 | Modelo fuente, version completa no destilada |

## Limitaciones y advertencias

- Solo se recomienda su ejecucion en CPU: en GPU Intel el calculo fp16 desborda numericamente y produce artefactos o ruido, y el modo bf16 no admite los operadores de cuantizacion dinamica de pesos (`Unsupported data type of dynamic_quantize: bf16`).
- Rendimiento muy lento en CPU: unos 48 s por paso a 512x512; 28 pasos implican aproximadamente 22 minutos. Apto solo para validacion funcional o tareas offline.
- La cuantizacion de pesos data-free introduce perdida de calidad de imagen; el unico ejemplo publicado se genero en CPU con 4 pasos.
- No se ha probado en NPU: los plugins NPU de OpenVINO requieren formas estaticas y este IR es dinamico.
- Es una conversion no oficial de la comunidad, sin respaldo del autor original (Tongyi-MAI / Alibaba); el autor indica que eliminara el repositorio si el autor original lo solicita.
- No se dispone de informacion sobre sesgos del modelo, idiomas soportados de los prompts ni evaluaciones de alucinacion o calidad visual; al ser un modelo de generacion de imagenes, el riesgo de artefactos o contenido no deseado debe considerarse en produccion.
- Licencia Apache-2.0 permite uso comercial segun los terminos del modelo original, pero no hay confirmacion adicional del autor original sobre la redistribucion de esta conversion.
- Requiere versiones concretas de software (openvino-genai >= 2026.5.1; en la reproduccion, openvino 2026.5.1, optimum-intel 2.4.1, nncf >= 3.5.0, diffusers 0.42.0, transformers 5.15.1).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kascade/z-image-base-int4-ov
- Modelo base original: https://huggingface.co/Tongyi-MAI/Z-Image
- Variante fp16: https://huggingface.co/kascade/z-image-base-fp16-ov
- Variante int8: https://huggingface.co/kascade/z-image-base-int8-ov
- Variante GGUF: https://huggingface.co/kascade/z-image-base-gguf
