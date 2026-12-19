# Impact1337/Qwen3-ASR-0.6B-Moroccan-Accent-Coding

## Resumen

Qwen3-ASR-0.6B-Moroccan-Accent-Coding es un ajuste fino del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B, publicado por el usuario Impact1337. El modelo está especializado en la transcripción de inglés hablado con acento marroquí en contextos de programación y dictado técnico de software, un dominio donde los modelos ASR genéricos suelen cometer errores en identificadores, siglas y vocabulario de ingeniería.

El ajuste se realizó con el conjunto de datos Impact1337/moroccan-accent-coding-english-speech y se distribuye como checkpoint autónomo en formato safetensors BF16, compatible con PyTorch en CUDA, ROCm y MPS, además de Apple MLX mediante mlx-audio. Con 782 millones de parámetros, es un modelo compacto pensado para ejecución en GPU de consumo y portátiles Apple Silicon.

Su relevancia actual radica en que demuestra una mejora medible en la tasa de error de palabra (WER) sobre el modelo base en un dominio muy específico, manteniendo una licencia Apache 2.0 permisiva y un tamaño que permite desplegarlo en local sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (torre de audio + decodificador Qwen3) |
| Parametros totales | 782.426.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, un sistema de reconocimiento automático del habla con una torre de audio y un decodificador basado en Qwen3. El ajuste fino se llevó a cabo descongelando por completo la torre de audio (186 millones de parámetros, con tasa de aprendizaje de 1,5e-5) y aplicando LoRA con r=16 y alpha=32 sobre las proyecciones de atención y MLP del decodificador Qwen3 (tasa de aprendizaje de 1,2e-4). Los adaptadores se fusionaron posteriormente en pesos safetensors autónomos.

El conjunto de entrenamiento consta de 160 clips de dictado de programación con acento marroquí, aumentados con perturbación de velocidad (0,95x, 1,0x y 1,05x), variación de ganancia de ±6 dB y una mezcla del 25 % de LibriSpeech para evitar el olvido catastrófico. El entrenamiento se ejecutó durante 2 épocas en una GPU NVIDIA L4, seleccionando el mejor checkpoint según el WER de validación.

## Capacidades

- Reconocimiento automático del habla en inglés con acento marroquí.
- Transcripción de vocabulario técnico de programación e ingeniería de software (identificadores, siglas, términos de dominio).
- Inferencia en GPU NVIDIA (CUDA), AMD (ROCm), Apple Silicon (MPS) y Apple MLX mediante mlx-audio.
- Integración con la librería transformers y con el paquete qwen-asr.
- Soporte de selección de idioma en la llamada de transcripción (language="English").
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado de código en entornos de desarrollo: el modelo transcribe voz con acento marroquí a texto técnico, reduciendo errores en nombres de variables, funciones y palabras clave gracias al ajuste sobre vocabulario de programación.
- Documentación técnica por voz: permite a desarrolladores dictar notas de arquitectura o comentarios de código en inglés con acento no nativo, con un WER de validación del 3,58 %.
- Accesibilidad para equipos con hablantes no nativos: facilita la transcripción de reuniones de ingeniería donde participan desarrolladores marroquíes, un escenario donde los ASR genéricos degradan su precisión.
- Transcripción local en portátiles Apple Silicon: al ejecutarse con MPS o MLX, permite dictado sin conexión en MacBook M1-M4 para flujos de trabajo confidenciales.
- Procesamiento por lotes de grabaciones de soporte técnico: el tamaño de 0,6B permite transcribir grandes volúmenes de clips en una GPU NVIDIA L4 o similar con coste reducido.
- Integración en pipelines de CI/CD para pruebas de voz: puede usarse como componente de validación de comandos dictados en herramientas internas de ingeniería.
- Despliegue en dispositivos embebidos: existe una variante para Rockchip RK3588 / Radxa ROCK 5C NPU, lo que habilita transcripción en hardware de bajo consumo.

## Benchmarks y rendimiento

Evaluación sobre particiones no vistas del conjunto Impact1337/moroccan-accent-coding-english-speech (PyTorch BF16):

| Particion | WER Qwen3-ASR-0.6B base | WER modelo ajustado | Reduccion relativa |
|---|---:|---:|---:|
| Validacion (20 clips no vistos) | 9,32 % | 3,58 % | -61,6 % (2,6x menos errores) |
| Test (20 clips no vistos) | 4,76 % | 3,30 % | -30,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,6 GB de pesos más overhead de activaciones; el tamaño del repositorio es de 1,6 GB.
- GPU recomendadas: NVIDIA L4 (hardware usado en el entrenamiento), así como A100, H100 o RTX 4090 para mayor throughput; también AMD con ROCm.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en BF16/FP16.
- Apple Silicon: soportado en M1, M2, M3 y M4 mediante PyTorch MPS (FP16) o Apple MLX con mlx-audio.
- Opciones de despliegue: transformers, qwen-asr, PyTorch (CUDA/ROCm/MPS), mlx-audio; existe una variante para NPU Rockchip RK3588.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (validacion, dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Moroccan-Accent-Coding | 782 M | No disponible | 3,58 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B (base) | 782 M | No disponible | 9,32 % | Apache 2.0 | Hugging Face |
| Qwen3-ASR-0.6B-Moroccan-Accent-Coding-RK3588 | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está restringido a inglés; no se documenta soporte para otros idiomas pese a que el modelo base podría tenerlos.
- El dominio de entrenamiento es muy acotado (160 clips de acento marroquí y vocabulario de programación), por lo que el rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Las evaluaciones se realizaron sobre solo 20 clips por partición, lo que implica alta varianza estadística en las métricas de WER.
- Riesgo de alucinación en transcripciones de audio ruidoso o con acentos distintos al marroquí; no se documentan medidas de mitigación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-0.6B debe verificarse por si impone condiciones adicionales.
- No se documentan sesgos específicos, pero al ser un ajuste sobre un acento concreto puede mostrar peor desempeño con otras variantes de inglés.
- No se especifica la longitud máxima de audio soportada ni el contexto del decodificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Impact1337/Qwen3-ASR-0.6B-Moroccan-Accent-Coding
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conjunto de datos: https://huggingface.co/datasets/Impact1337/moroccan-accent-coding-english-speech
- Variante para RK3588: https://huggingface.co/Impact1337/Qwen3-ASR-0.6B-Moroccan-Accent-Coding-RK3588
