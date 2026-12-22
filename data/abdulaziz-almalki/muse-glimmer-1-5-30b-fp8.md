# abdulaziz-almalki/Muse-Glimmer-1.5-30B-FP8

## Resumen

Muse-Glimmer-1.5-30B-FP8 es un checkpoint cuantizado en FP8 del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario abdulaziz-almalki. Se trata de una cuantizacion post-entrenamiento weight-only: los pesos lineales 2-D de las 52 capas del decodificador de texto se almacenan en FP8 e4m3 con una escala BF16 por bloque de 128x128, mientras que los embeddings, la cabeza de salida, las normalizaciones y el codificador de vision permanecen en BF16. El pipeline es image-text-to-text, por lo que el modelo acepta imagenes y texto como entrada.

El checkpoint reduce el almacenamiento un 42,2 % respecto al original en BF16 (34,39 GB frente a 59,55 GB, es decir, 1,73 veces mas pequeno) con una perdida de fidelidad medida muy baja: la perplejidad en wikitext-2 pasa de 8,6501 a 8,6771 (+0,31 %) y la coincidencia top-1 entre checkpoints es del 97,19 % sobre 15.345 posiciones evaluadas. Es relevante ahora porque permite desplegar un modelo de 29,78 mil millones de parametros en GPUs de 24 GB (16,94 GB de pesos por GPU segun los logs de carga en SGLang) sin recalibrar ni reentrenar.

La advertencia principal es de soporte de motores: el soporte upstream de Muse Glimmer 1.5 aun no ha llegado a una release estable, y las rutas verificadas dependen de transformers 5.27.1, una imagen dev de SGLang 1.5 en Ada y una rama PR de vLLM sobre un wheel nightly en Ampere. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + torre de vision con adaptador y proyeccion); familia `muse_glimmer` |
| Parametros totales | 29.776.626.688 (29,78 B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 e4m3 weight-only, block 128x128 con escala BF16 por bloque (formato `compressed-tensors` `FP8_BLOCK`); resto de tensores en BF16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las pruebas funcionales incluyen generaciones en arabe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1436 tensores BF16 + 416 tensores FP8; 26 archivos, ~34,42 GB totales) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con un decodificador de texto de 52 capas y una torre de vision seguida de adaptador y proyeccion. La cuantizacion afecta a las 416 matrices lineales 2-D dentro de las 52 capas del decodificador: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `self_attn.gate_proj`, `mlp.gate_proj`, `mlp.up_proj` y `mlp.down_proj`. Cada una se cuantiza a FP8 e4m3 con una unica escala BF16 por bloque de 128x128. Los 9,23 GB restantes en BF16 corresponden a `embed_tokens`, `lm_head`, todas las normalizaciones y la torre de vision completa con su adaptador y proyeccion.

No hubo datos de calibracion, ni entrenamiento, ni cambios en el codigo del modelo: es una cuantizacion post-entrenamiento puramente weight-only. El error de peso medido frente al BF16 original es de un 2,646 % de rel-L2 medio por tensor (minimo 2,635 %, maximo 2,652 %, n=416), uniforme en todas las capas. La evaluacion de coherencia sobre `Salesforce/wikitext` (wikitext-2-raw-v1, split test, primeros 8192 tokens, ventanas deslizantes de 1024 con stride 512, 15 ventanas y 15.345 posiciones puntuadas, logits en float32) da una perplejidad de 8,6501 en BF16 y 8,6771 en FP8 de-cuantizado a BF16, con una KL media de 0,00565 nats por token. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text: acepta imagenes y texto como entrada y produce texto.
- Razonamiento y matematicas: las pruebas funcionales de paridad incluyen generaciones greedy de 64 tokens en matematicas, logica y aritmetica con respuestas identicas entre el BF16 original y el FP8.
- Generacion de codigo: incluida en las pruebas de paridad funcional (coincidencia de prefijo de 55 tokens en la prueba de codigo).
- Capacidad multilingue: se verifico una generacion en arabe con coincidencia de prefijo de 3 tokens y respuesta identica; no hay lista oficial de idiomas declarada.
- Comprension de imagenes: la prueba de humo con una imagen mitad izquierda roja y mitad derecha azul devuelve la descripcion correcta ("Image: left half red, right half blue").
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; la model card menciona "identical reasoning and answers" en las generaciones de prueba, sin detallar modo de razonamiento ni etiquetas think.

## Casos de uso

- Despliegue multimodal en GPU de 24 GB: con 16,94 GB de pesos por GPU confirmados en los logs de SGLang sobre tarjetas de 24 GB, el checkpoint permite servir un modelo de 30 B con entrada de imagen en una RTX 4090 o similar, algo inviable con el BF16 de 59,55 GB sin sharding.
- Atencion al cliente con imagenes adjuntas: el pipeline image-text-to-text permite procesar capturas, fotos de producto o documentos escaneados junto con la consulta del usuario en un unico modelo, reduciendo la necesidad de un pipeline OCR separado.
- Asistente de codigo en local: las pruebas de paridad muestran coincidencia de 55 tokens en generaciones de codigo, por lo que es adecuado para autocompletado y explicacion de codigo en entornos con GPU consumer, siempre que se acepte la divergencia de redaccion tras el prefijo comun.
- Clasificacion y descripcion de imagenes en lote: la prueba de humo de vision confirma la capacidad de describir contenido visual; sirve para etiquetado automatico de imagenes o generacion de descripciones alternativas.
- Razonamiento matematico y logico asistido: las pruebas de aritmetica, logica y matematicas mantienen respuestas identicas al BF16, lo que lo hace util para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Evaluacion comparativa de cuantizacion: el checkpoint incluye metricas reproducibles (perplejidad, acuerdo top-1, KL, error rel-L2) y el script `dequant_to_bf16.py`, por lo que sirve como referencia para estudiar el impacto de FP8 block-128x128 en modelos multimodales.
- Servido con motores de inferencia de bajo nivel: en Ada con SGLang 1.5 dev se ejecutan kernels nativos `fp8_w8a8` block-128x128; en Ampere con vLLM y `--linear-backend marlin` se selecciona `MarlinFp8LinearKernel` para las 260 lineales cuantizadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad BF16 (wikitext-2-raw-v1, 15.345 posiciones) | 8,6501 |
| Perplejidad FP8 de-cuantizado a BF16 | 8,6771 (+0,31 %) |
| Acuerdo top-1 entre checkpoints | 97,19 % |
| KL media (fuente ‖ cuantizado) | 0,00565 nats/token |
| Error rel-L2 medio de pesos (n=416) | 2,646 % (min 2,635 %, max 2,652 %) |
| Similitud coseno de logits (2 prompts fijos) | 0,99992 / 0,99974; top-1 100 % |
| Coincidencia de prefijo en 5 generaciones greedy de 64 tokens | 43 / 55 / 3 / 51 / 3 tokens (matematicas, codigo, arabe, logica, aritmetica) |
| Prueba de humo de vision | "Image: left half red, right half blue" |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son medidas de fidelidad de la cuantizacion, no de capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,94 GB de pesos por GPU con el checkpoint FP8, segun los logs de carga de SGLang en tarjetas de 24 GB; el repositorio completo ocupa 34,42 GB en disco.
- GPU recomendadas: Ada (RTX 4090) con SGLang 1.5 dev y kernels nativos `fp8_w8a8` block-128x128; Ampere (RTX 3090) con vLLM nightly mas el archivo `muse_glimmer.py` del PR #75696 y `--linear-backend marlin`; A100 verificada con transformers 5.27.1 (sin computo FP8 nativo, carga los pesos en `float8_e4m3fn` en el dispositivo).
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 4090 (verificado en SGLang) y la RTX 3090 (verificado en vLLM con Marlin W8A16).
- Opciones de despliegue: transformers 5.27.1 via `AutoModelForImageTextToText.from_pretrained` con la ruta `compressed-tensors` (verificado); SGLang 1.5 dev con `quant=compressed-tensors` (verificado en Ada); vLLM nightly `0.36.0rc1.dev396+g60ff48ebf` mas el PR #75696 (verificado en Ampere); `dequant_to_bf16.py` incluido en el repo para reconstruir un checkpoint BF16 estandar en motores sin soporte FP8.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FP8 (este) | 29,78 B | no disponible | safetensors FP8 block-128x128 (`compressed-tensors`), 34,39 GB | Apache-2.0 | Hub de Hugging Face, 385 descargas |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 29,78 B | no disponible | safetensors BF16, 59,55 GB | Apache-2.0 | Hub de Hugging Face |
| Alternativas de 30 B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa solida disponible es frente al checkpoint BF16 del que deriva: mismo numero de parametros, mismo pipeline, 42,2 % menos de almacenamiento y un incremento de perplejidad del 0,31 %. No se dispone de datos para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Soporte de motores incompleto: el soporte upstream de Muse Glimmer 1.5 aun no esta en una release; la guia del autor original apunta a PRs en borrador (vLLM #75696, SGLang #59492, llama.cpp #35153/#35154).
- SGLang sobre Ampere (sm_86) no es compatible con este checkpoint: su ruta Marlin FP8 solo admite escalas per-channel o per-tensor y lanza `Unsupported weight strategy=block`.
- La imagen dev de SGLang 1.5 requiere un parche manual en `sglang/kernels/ops/layernorm/__init__.py` (importar `register_kernel` y `KernelSpec`) para arrancar.
- vLLM en Ampere exige un wheel nightly concreto instalado con `--no-deps`, copiar el `muse_glimmer.py` del PR y anadir dependencias pure-Python (`openai>=2.25`, `model-hosting-container-standards`); el backend por defecto (`humming`) falla con `ImportError: cannot get_stream_k_locks_numel` y hay que forzar `--linear-backend marlin`.
- Divergencia de redaccion: en generaciones greedy, tras el prefijo comun las palabras difieren entre el BF16 y el FP8, aunque el razonamiento y las respuestas son identicos; en la prueba en arabe y aritmetica la coincidencia de prefijo fue de solo 3 tokens.
- Riesgo de alucinacion y sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo multimodal de 30 B, deben asumirse los riesgos habituales de generacion libre y descripcion de imagenes.
- Longitud de contexto e idiomas soportados no declarados: no hay datos para planificar despliegues con ventanas largas ni para garantizar cobertura multilingue mas alla del arabe verificado.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base y las rutas de despliegue dependen de PRs no fusionados, lo que afecta a la estabilidad en produccion.
- La cuantizacion es weight-only: no hay aceleracion de computo FP8 en GPUs sin soporte nativo (A100, Ampere), donde el beneficio se limita al ahorro de memoria.

## Enlaces

- Checkpoint FP8: https://huggingface.co/abdulaziz-almalki/Muse-Glimmer-1.5-30B-FP8
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de vLLM #75696: https://github.com/vllm-project/vllm/pull/75696
- PR de SGLang #59492: https://github.com/sgl-project/sglang/pull/59492
- PR de llama.cpp #35153: https://github.com/ggml-org/llama.cpp/pull/35153
- PR de llama.cpp #35154: https://github.com/ggml-org/llama.cpp/pull/35154
