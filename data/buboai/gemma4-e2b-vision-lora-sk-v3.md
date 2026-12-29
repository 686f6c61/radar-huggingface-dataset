# BuboAI/gemma4-e2b-vision-lora-sk-v3

## Resumen

`BuboAI/gemma4-e2b-vision-lora-sk-v3` es un adaptador LoRA en FP16 creado por BuboAI sobre el modelo base `google/gemma-4-E2B-it`. No se distribuye como modelo completo, sino como un conjunto de pesos de bajo rango (`r=32`, `scale=1.0000`, `use_rslora=False`) pensado para ser cargado en tiempo de ejecucion y acoplado al modelo base original. El repositorio se publica con licencia Apache 2.0 y contiene 410 tensores distribuidos en 35 capas, con un tamano unificado de 96,7 MB.

El adaptador fue ajustado sobre el conjunto `BuboAI/bubo-vlm-sft-v3` y cubre capacidades concretas: llamada a herramientas con esquemas JSON de OpenAI, integracion con Home Assistant (`hyb5`), citas de recuperacion aumentada generativa (`# KNOWLEDGE`), concision en modo voz y fluidez nativa en eslovaco e ingles. La etiqueta `vision` en el nombre y el conjunto de ajuste `bubo-vlm-sft-v3` indican que el adaptador esta orientado a escenarios con vision, aunque la tarjeta del modelo no detalla la arquitectura exacta del modelo base ni la longitud de contexto.

Su interes practico radica en la portabilidad: el mismo adaptador se distribuye en un formato unificado compatible con `mlx-swift-lm` mediante `LoRAContainer`, con `BuboCoreMLRunner` sobre superficies IOSurface en la Neural Engine de Apple y con `peft` de Hugging Face mediante la subcarpeta `lora_adapter/`. Esto permite ejecutar el ajuste en Apple Silicon tanto en GPU (MLX) como en la ANE (CoreML) sin duplicar pesos ni recalibrar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformador multimodal (modelo base `google/gemma-4-E2B-it`) |
| Parametros totales | 410 tensores en 35 capas; tamano unificado FP16 de 96,7 MB (parametros exactos del modelo base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 como formato de distribucion del adaptador; cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Eslovaco (SK) e ingles (EN), segun la tarjeta del modelo; etiqueta `en` en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (raiz: `adapters.safetensors` y `adapter_config.json`; subcarpeta `lora_adapter/` para PEFT) |

Configuracion del LoRA segun la tarjeta: rango `r=32`, escala `1.0000`, `use_rslora=False`, entrenado en FP16. Metadatos adicionales: `mlx`, `coreml`, `apple-silicon`, `bubo`, `bubo-v3`, `sk`, `en`, `region:us`.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con factor de escala 1,0 (sin RS-LoRA) aplicado sobre `google/gemma-4-E2B-it`. El adaptador empaqueta 410 tensores en 35 capas, con un peso de delta de 96,7 MB en FP16. Su ajuste fino se realizo sobre `BuboAI/bubo-vlm-sft-v3`, un conjunto de datos orientado a tareas de agente: llamada a herramientas con esquemas JSON de OpenAI, interaccion con Home Assistant (`hyb5`), citas de RAG bajo la marca `# KNOWLEDGE`, respuestas breves para modo voz y fluidez en eslovaco e ingles.

La salud del subespacio SVD reportada por el autor es `HEALTHY_MULTI_SUBSPACE`, con rango efectivo `eff_rank=13.82/32`, `top1=39.1%` y norma Frobenius del delta `||dW||_F=1.1122`. El mejor valor de perdida de evaluacion es `1.2955` en el paso 450. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La innovacion principal no es arquitectonica sino de despliegue: el adaptador unico se expone de forma compatible con tres runtimes distintos (MLX Swift, CoreML ANE y PEFT).

## Capacidades

- Generacion de texto en ingles y eslovaco con fluidez nativa segun el autor.
- Llamada a herramientas y function calling con esquemas JSON de estilo OpenAI.
- Integracion con Home Assistant mediante el esquema `hyb5`.
- Recuperacion aumentada generativa con citas explicitas en bloque `# KNOWLEDGE`.
- Modo voz con respuestas breves optimizadas para transcripcion y lectura.
- Capacidades de vision heredadas del modelo base multimodal (`gemma-4-E2B-it`), con adaptador ajustado sobre un conjunto sufijado `vlm-sft`.
- Ejecucion en Apple Silicon mediante MLX (GPU) y CoreML (ANE, con `lora_pack` sobre IOSurface).
- Carga y descarga en caliente del adaptador mediante `LoRAContainer` en `mlx-swift-lm`.

## Casos de uso

- Asistente de voz en iPhone o Mac: el adaptador esta ajustado para respuestas breves en modo voz y se ejecuta sobre CoreML ANE, lo que permite inferencia local con bajo consumo y latencia estable en dispositivos Apple Silicon.
- Integracion con Home Assistant: el esquema `hyb5` y el tool calling con JSON permiten al modelo traducir peticiones en lenguaje natural a llamadas de servicio de Home Assistant en local, sin enviar datos del hogar a la nube.
- Agente conversacional con citas de RAG: el formato `# KNOWLEDGE` obliga al modelo a emitir citas verificables cuando consulta documentos recuperados, adecuado para asistentes internos que deben justificar sus respuestas.
- Soporte en eslovaco: el ajuste nativo en SK cubre atencion al cliente y documentacion en mercado eslovaco, un idioma poco representado en los modelos generativos abiertos.
- Prototipado rapido con intercambio en caliente: al ser un LoRA cargable y descargable en runtime, permite mantener un unico modelo base y alternar adaptadores especializados (voz, tool calling, RAG) sin recargar pesos completos.
- Validacion de pipelines de agentes: el adaptador se puede usar en `peft` sobre PyTorch para pruebas de evaluacion y regresion antes de desplegarlo en los runtimes MLX o CoreML, manteniendo el mismo artefacto en todas las etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta proporciona exclusivamente metricas de entrenamiento y evaluacion interna: mejor `eval_loss` de 1.2955 en el paso 450, `7/8` pruebas superadas en el smoke eval posterior al entrenamiento, rango efectivo SVD de 13,82 sobre 32 y `top1=39.1%`. No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- El adaptador LoRA pesa 96,7 MB en FP16; los requisitos de VRAM y memoria unificada estan dominados por el modelo base `google/gemma-4-E2B-it`, cuyos parametros no se detallan en la informacion disponible.
- Runtimes compatibles declarados: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` en la Neural Engine de Apple Silicon y `peft` de Hugging Face.
- No se declara soporte para vLLM, llama.cpp, Ollama ni TGI; el formato esta orientado a MLX y CoreML, no a GGUF.
- GPU recomendadas: no disponibles; el diseno apunta a Apple Silicon (series M) con GPU integrada o Neural Engine.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BuboAI/gemma4-e2b-vision-lora-sk-v3` | LoRA FP16 sobre Gemma 4 E2B IT | Adaptador de 410 tensores (96,7 MB) | No disponible | Apache 2.0 | Hugging Face, runtimes MLX/CoreML/PEFT |
| `google/gemma-4-E2B-it` | Modelo base multimodal | No disponible | No disponible | No disponible en esta informacion | Hugging Face |
| Otros LoRA para Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere `google/gemma-4-E2B-it` compatible y no puede ejecutarse por si solo.
- La tarjeta no detalla sesgos conocidos, tasa de alucinacion ni evaluaciones de robustez; el smoke eval de 7/8 indica cobertura de pruebas muy limitada.
- La fluidez eslovaca se declara por el autor, pero no se aportan evaluaciones cuantitativas que la respalden.
- La longitud de contexto y las capacidades de vision dependen integramente del modelo base y no se especifican.
- Aunque la licencia declarada es Apache 2.0, el uso comercial debe respetar tambien la licencia y los terminos del modelo base `google/gemma-4-E2B-it`.
- El repositorio registra 0 descargas y 0 me gusta, por lo que no existe validacion externa de la comunidad.
- En produccion, conviene fijar la version del adaptador y verificar la compatibilidad de `adapter_config.json` con la version del runtime MLX o CoreML empleada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-sk-v3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Conjunto de ajuste citado: `BuboAI/bubo-vlm-sft-v3` (URL exacta no disponible)
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
