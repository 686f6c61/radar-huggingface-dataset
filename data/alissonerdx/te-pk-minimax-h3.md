# Alissonerdx/TE-PK-Minimax-H3

## Resumen

TE-PK-Minimax-H3 es un conjunto de adaptadores de codificador de texto (text encoder) empaquetados en archivos `.safetensors` que permiten usar modelos de lenguaje y visión-lenguaje modernos (Qwen 3.5, Qwen 3.8, Google Gemma 4, Inkling-2-Mini o cualquier modelo de HuggingFace `transformers`) como codificador de condicionamiento para el modelo generativo MiniMax-H3 dentro de ComfyUI. Lo desarrolla el autor independiente Alissonerdx y se distribuye con licencia Apache 2.0. El problema que resuelve es concreto: MiniMax-H3 espera un codificador de texto concreto, y este proyecto permite sustituirlo por LLM/VLM de propósito general sin tocar el DiT del modelo generativo.

La técnica central, denominada "Plato's Key", combina una proyección lineal en forma cerrada (Ridge Regression) con una segmentación forzada de tokens tipo Qwen y, en las variantes más recientes, un LoRA ligero de proyección y un LoRA del codificador de texto de rango 32, todo empaquetado en un único archivo. Las variantes `*_pk_lora_vision_*.safetensors` añaden además una matriz de proyección visual calibrada y un LoRA de torre de visión de rango 16, lo que habilita el condicionamiento con imágenes de referencia (RefPacks, keyframes) en flujos T2VA, FL2VA y Ref2VA.

El repositorio ocupa 152,2 GB y acumula más de 22.000 descargas y 131 likes, lo que indica una adopción notable en la comunidad de ComfyUI. Es relevante ahora porque permite reutilizar LLM/VLM de última generación como encoders de condicionamiento para generación de vídeo y audio sin reentrenar el modelo base ni modificar sus pesos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyección (Ridge lineal en forma cerrada) + LoRA de proyección y LoRA de codificador de texto; variantes con torre de visión y LoRA visual |
| Parametros totales | No disponible (depende del codificador donante: Qwen 3.5 9B, Qwen 3.8, Gemma 4 E4B/E2B, Inkling-2-Mini) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos compatibles con `bf16`, `fp8`, `int8`, `nvfp4` |
| Idiomas soportados | Calibración en 25 idiomas (dataset de calibración); variantes con visión calibradas en EN, ZH, PT, ES, RU |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El proyecto no es un modelo generativo autónomo, sino una capa de adaptación entre un codificador de texto donante y el modelo MiniMax-H3. La base es "Plato's Key", una proyección lineal calculada en forma cerrada mediante Ridge Regression que alinea el espacio de representaciones del donante con el que espera MiniMax-H3. Sobre esa base, las variantes `pk_lora` añaden una segmentación forzada de tokens tipo Qwen y un LoRA ligero de proyección más un LoRA de rango 32 sobre el codificador de texto, entrenados para mejorar la calidad de audio hablado y de prompts multi-plano, especialmente en tokenizadores de otra familia como Gemma 4.

Las variantes `pk_lora_vision` incorporan además una matriz de proyección visual `W_vision` calibrada y un LoRA de torre de visión de rango 16 (`vis_lora.*`) en los modelos Qwen 3.5/3.8 y Gemma 4 E4B/E2B, calibrado sobre 420 prompts y 1.002 imágenes que cubren RefPacks de 1 a 9 imágenes multi-imagen, prompts multi-shot y cinco idiomas. El sistema enruta las imágenes por la torre de visión nativa del donante, proyecta los tokens visuales con `W_vision` y los de texto con `pk_lora`, y emite las etiquetas `minimax_token_tags` correspondientes. La calibración puede realizarse localmente con el nodo `PlatosKeyCalibrateCLIP` usando objetivos precalculados de Qwen3-VL-32B capa 50 (25 idiomas × 250 prompts + 250 escenas visuales + 1.024 muestras SMD T2VA), lo que permite calibrar en GPUs de 8 GB de VRAM sin descargar el modelo de 32B.

## Capacidades

- Adaptación de codificadores de texto de propósito general (Qwen 3.5, Qwen 3.8, Gemma 4, Inkling-2-Mini, modelos `transformers` arbitrarios) como encoder de condicionamiento para MiniMax-H3.
- Condicionamiento de texto para generación de vídeo-audio (T2VA), vídeo de primer/último fotograma (FL2VA) y vídeo con referencias (Ref2VA).
- Condicionamiento visual mediante torre de visión nativa del donante, con soporte de RefPacks multi-imagen (1 a 9 imágenes), keyframes y prompts multi-shot.
- Mejora de calidad de audio hablado y de prompts multi-plano mediante LoRA de codificador de texto de rango 32.
- Corrección automática del inicio de habla en vídeo mediante la inyección del vector Token-0 Attention Sink de Qwen3-VL-32B (`inject_token0_sink`).
- Calibración local de claves para cualquier LLM/VLM en GPUs de 8 GB de VRAM.
- Compatibilidad con `bf16`, `fp8`, `int8` y `nvfp4` sin cambios en el DiT.
- Soporte multilingüe en la calibración (25 idiomas) y en las variantes con visión (EN, ZH, PT, ES, RU).

## Casos de uso

- Sustitución del codificador de texto de MiniMax-H3 en ComfyUI: el usuario conecta un LLM/VLM moderno como donante y carga el archivo `.safetensors` correspondiente, obteniendo condicionamiento de texto sin reentrenar el modelo generativo.
- Generación de vídeo con audio hablado (T2VA): las variantes `pk_lora` mejoran la inteligibilidad y la sincronización del habla generada, especialmente al usar donantes de familia distinta a la nativa.
- Generación de vídeo condicionada por imágenes de referencia (Ref2VA / RefPacks): las variantes `pk_lora_vision` enrutan las imágenes de referencia por la torre de visión del donante y proyectan los tokens visuales, permitiendo mantener la identidad de personajes u objetos entre planos.
- Interpolación y animación entre fotogramas clave (FL2VA / FLF2V): el condicionamiento visual permite usar keyframes como anclas de generación en flujos de imagen a vídeo.
- Prompts multi-shot: la segmentación forzada de tokens y el LoRA de codificador permiten describir varias escenas en un mismo prompt con una separación más fiable.
- Calibración de claves personalizadas: un equipo puede generar su propia clave Plato's Key para un LLM/VLM propietario o interno usando el nodo de calibración y el dataset publicado, sin depender de las claves precalculadas.
- Experimentación con cuantizaciones bajas: al funcionar en `fp8`, `int8` y `nvfp4`, permite desplegar el pipeline en GPUs de consumo con memoria limitada.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de calibración y alineación, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se recogen a continuación tal como aparecen:

| Metrica | Valor reportado |
|---|---|
| Similitud coseno texto (Qwen 3.5/3.8, `pk_lora`) | Hasta 98,0% |
| Similitud coseno visual (Qwen 3.5/3.8, `pk_lora_vision`) | Hasta 89,5% |
| Similitud coseno visual (Gemma 4 / Inkling-2-Mini, `pk_lora_vision`) | Hasta 86,8% |
| Citas exactas (`quotes`, Qwen 3.5/3.8 `pk_lora`) | 96,4% |
| Coeficiente de determinación R² (Ridge cero-entrenamiento) | 0,985–0,992 |

No se han publicado resultados de benchmarks de tareas generativas (calidad de vídeo, FVD, sincronización audio-vídeo) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: depende del codificador donante. Un Qwen 3.5 9B en `bf16` requiere aproximadamente 18 GB solo para pesos, más overhead; en `fp8`/`int8` baja a unos 9-10 GB, y en `nvfp4` a unos 5-6 GB.
- Calibración local: el nodo `PlatosKeyCalibrateCLIP` con objetivos precalculados de Qwen3-VL-32B capa 50 funciona en GPUs de 8 GB de VRAM sin descargar el modelo de 32B.
- GPU recomendadas: A100/H100 para despliegue en `bf16` con codificadores grandes; RTX 4090 (24 GB) para `bf16` con codificadores de hasta ~9B o `fp8` con modelos mayores; RTX 3090/4080 (16-24 GB) en `fp8`/`int8`.
- Cabe en GPU de consumo: sí, con cuantización `fp8`, `int8` o `nvfp4` y codificadores de tamaño moderado (Gemma 4 E4B/E2B, Qwen 3.5 9B cuantizado).
- Opciones de despliegue: ComfyUI con el nodo personalizado `ComfyUI-H3-Text-Encoders` (v0.4.2+ para `vis_lora` y visión en el loader HF); requiere actualización vía `git pull` o ComfyUI Manager. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la documentación proporcionada. El proyecto es una capa de adaptación específica para MiniMax-H3 y no un modelo generativo autónomo, por lo que la comparación con LLM o VLM de propósito general no resulta homogénea. La siguiente tabla recoge las alternativas de codificador donante que el propio proyecto soporta:

| Codificador donante | Familia | Variantes soportadas | Uso previsto |
|---|---|---|---|
| Qwen 3.5 9B | Qwen | `pk_lora_vision`, `pk_lora`, `pk_ridge` | Codificador de referencia, máxima similitud reportada |
| Qwen 3.8 | Qwen | `pk_lora_vision`, `pk_lora`, `pk_ridge` | Alternativa de misma familia con tokenizador compatible |
| Gemma 4 E4B/E2B | Gemma | `pk_lora_vision`, `pk_lora`, `pk_ridge_charov`, `pk_ridge_4layer` | Familia distinta, requiere segmentación forzada |
| Inkling-2-Mini | Inkling | `pk_lora_vision`, `pk_lora` | Alternativa ligera con soporte de visión |

## Limitaciones y advertencias

- No es un modelo generativo: es un conjunto de adaptadores; su calidad final depende del codificador donante y del pipeline MiniMax-H3 subyacente.
- Los datos de rendimiento publicados son métricas de alineación (similitud coseno, R²) y no benchmarks de calidad generativa; no hay evidencia publicada de FVD, sincronización audio-vídeo ni evaluación humana.
- La calibración con visión solo cubre cinco idiomas (EN, ZH, PT, ES, RU); el rendimiento fuera de ese conjunto no está documentado.
- El dataset de calibración de 25 idiomas se usa para las claves de texto, pero no se detalla la cobertura por idioma ni la calidad relativa entre ellos.
- Requiere el nodo personalizado `ComfyUI-H3-Text-Encoders` en versión v0.4.2 o superior para `vis_lora` y visión en el loader HF; versiones anteriores no funcionarán correctamente.
- Riesgo de alucinación y de degradación de condicionamiento cuando el donante y el tokenizador de MiniMax-H3 difieren mucho (por ejemplo, Gemma 4), motivo por el que se introdujo la segmentación forzada y el LoRA de codificador.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los codificadores donantes (Qwen, Gemma, Inkling) y de MiniMax-H3, que pueden tener restricciones adicionales.
- El repositorio ocupa 152,2 GB, lo que implica requisitos de almacenamiento considerables si se descargan todas las variantes.
- No se documentan sesgos específicos del proyecto; los sesgos heredados provienen de los modelos donantes y del modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Repositorio del nodo personalizado: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders
- Workflows de ejemplo: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/tree/main/workflows
- Documentación PK_LORA: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/blob/main/docs/PK_LORA.md
- Documentación CHAR_OVERLAP_V6: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/blob/main/CHAR_OVERLAP_V6.md
- Notas de ingeniería: https://github.com/alisson-anjos/ComfyUI-H3-Text-Encoders/blob/main/docs/ENGINEERING_NOTES.md
- Dataset de calibración: https://huggingface.co/datasets/Alissonerdx/PlatosKey-H3-Calibration-Dataset
