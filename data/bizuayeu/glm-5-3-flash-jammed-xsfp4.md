# Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4

## Resumen
GLM-5.3-Flash Jammed XSFP4 es un checkpoint derivado y cuantizado del modelo multimodal GLM-5.3-Flash de Z.AI, publicado por el usuario Bizuayeu. No se trata de un lanzamiento oficial de NVIDIA ni de Z.AI, sino de una requantización de los pesos del modelo base `nvidia/GLM-5.3-Flash-FP4-Local`, que a su vez deriva del modelo en BF16 `zai-org/GLM-5.3-Flash-BF16`. El objetivo es reducir el consumo de memoria en GPU para servir el modelo en clústeres de dos o tres máquinas GB10 (clase DGX Spark), liberando VRAM para el pool de KV, la caché de prompt y el sistema operativo.

El modelo conserva la arquitectura MoE del original, con 331 000 millones de parámetros totales, y mantiene intactos todos los tensores excepto los expertos enrutados de las capas 3 a 44, que se recuantizan a un formato propietario denominado XSFP4 con escalas CSF0. El resultado es un ahorro de 14,2 GB de memoria de GPU respecto al checkpoint XSFP4 del que deriva, con una pérdida medida de fidelidad frente a BF16 (KL de 0,0470 frente a 0,0410 de XSFP4 y 0,0512 de NVFP4).

Es relevante para quienes despliegan modelos de gran tamaño en hardware de gama workstation y necesitan exprimir la memoria disponible. Su principal restricción es que solo es legible por el motor nativo de TensorFold con los kernels CSF0, lo que limita su portabilidad a vLLM, llama.cpp u otros cargadores NVFP4 estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 331.033.893.726 |
| Parametros activos | no disponible (la model card indica 8 de 288 expertos enrutados por capa y token) |
| Longitud de contexto | 524.288 tokens (ventana citada para la caché de prompt) |
| Tipos de cuantizacion | XSFP4 con escalas CSF0 (4 bits en códigos, block 32); capas densas en 8 bits; NVFP4 en el modelo base |
| Idiomas soportados | ja, en |
| Licencia | nvidia-open-model-agreement (etiquetada como "other") |
| Formato de pesos | safetensors (132 archivos, 172 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer con mezcla de expertos (MoE) de 331 000 millones de parámetros totales. Cada token activa 8 de los 288 expertos enrutados por capa, lo que concentra el coste computacional en una fracción pequeña de los pesos. La model card indica que los expertos enrutados de las capas 3 a 44 son los únicos tensores modificados; el resto, incluida la capa de borrador MTP (multi-token prediction), es idéntico byte a byte al checkpoint FP4-Local de NVIDIA. Las capas densas se mantienen en 8 bits o más porque todos los tokens pasan por ellas.

La cuantización parte de los pesos BF16 de `zai-org/GLM-5.3-Flash-BF16` y aplica el suavizado de XSFP4. NVFP4 almacena cada peso como un código de 4 bits y divide cada fila en bloques que comparten una escala de un byte. Aquí los códigos conservan su tamaño y el ahorro proviene de las escalas en dos pasos: primero se comparte una escala cada 32 pesos en lugar de cada 16, y después se aplica CSF0, que mantiene un byte base por fila y codifica cada escala como un paso de 4 bits por encima de esa base. Las escalas quedan en posiciones fijas, de modo que los kernels las leen donde están y el ahorro llega a la memoria de GPU; en XSFP4 las escalas deben expandirse a bytes planos antes de llegar a la GPU, por lo que su ahorro se queda en disco. El coste es un ajuste más grueso: un peso grande fija la escala de 31 vecinos en lugar de 15, y el error cuadrático medio sube 1,22 veces en 18 matrices reales.

## Capacidades
- Generación de texto conversacional y multimodal image-text-to-text, según el pipeline declarado.
- Razonamiento multi-turno con ventanas de contexto de hasta 524.288 tokens.
- Procesamiento de imágenes junto a texto de entrada.
- Soporte de decodificación especulativa mediante la capa de borrador MTP incluida en el checkpoint.
- Capacidades multilingües limitadas a japonés e inglés según los metadatos de idioma.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso
- Despliegue en clúster de dos o tres GB10: el checkpoint está diseñado para repartirse con tensor parallelism TP=2 o TP=3, liberando 6,58 GiB por máquina en TP=2 y entre 4,1 y 4,5 GiB en TP=3 para el pool de KV y el sistema.
- Ampliación de la caché de prompt: en TP=2 la caché de prompt pasa de 6,8 a 13,4 GiB con una ventana de 524.288 tokens, lo que permite reutilizar prefijos largos en cargas de trabajo con prompts repetidos.
- Asistentes conversacionales con contexto largo: la ventana de 524.288 tokens permite mantener historiales extensos o documentos completos en memoria sin truncar.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede emplearse en tareas que combinen captura de texto e imágenes, como análisis de capturas o formularios escaneados.
- Inferencia en hardware de gama workstation: para equipos con GB10 que no pueden alojar el checkpoint XSFP4 completo, esta variante reduce la huella de memoria manteniendo la velocidad de decodificación con los borradores desactivados.
- Servicio con decodificación especulativa: la capa MTP permite acelerar la generación cuando se activan los borradores, aunque la model card solo garantiza la misma velocidad con los borradores desactivados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card proporciona métricas de fidelidad y memoria, no de rendimiento en tareas:

| Metrica | Jammed XSFP4 | XSFP4 | NVFP4 |
|---|---|---|---|
| KL frente a BF16 (menor es mejor) | 0,0470 | 0,0410 | 0,0512 |
| Memoria de GPU ahorrada (TP=2) | 6,58 GiB por máquina | referencia | no disponible |
| Memoria de GPU ahorrada (TP=3) | 4,1 a 4,5 GiB | referencia | no disponible |
| Variación de velocidad en decodificación (borradores off) | 0,4 % o menos | referencia | no disponible |
| Variación de tiempo en prefill | 0,4 a 1,4 % menos | referencia | no disponible |
| Error cuadrático medio en 18 matrices reales | 1,22 veces mayor | referencia | no disponible |

## Requisitos de hardware
- VRAM estimada: el modelo ocupa 83,43 GiB por máquina en TP=2 (frente a 90,01 GiB del mismo valor a block 16), con 6,4 GiB de pool de KV y 12,2 GiB de reserva.
- GPU recomendadas: GB10 (clase DGX Spark). El modelo requiere dos o tres máquinas; no cabe en una sola GB10.
- No cabe en GPU de consumo convencionales como RTX 4090; el tamaño del repo es de 172 GB en 132 archivos safetensors.
- Opciones de despliegue: exclusivamente el motor nativo de TensorFold con los kernels CSF0 (releases desde 1.2.3) o GLM-5.3-Flash BIZ desde 3.10.0 (por defecto en TP=2 entre 3.12.0 y 3.15.0; una línea de los archivos de rango desde 3.16.0). vLLM, otros cargadores NVFP4 y TensorFold sin los kernels CSF0 no pueden leer este checkpoint.
- Latencia y throughput: la decodificación varía un 0,4 % o menos con los borradores desactivados y el prefill tarda entre un 0,4 y un 1,4 % menos; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash Jammed XSFP4 | 331.033.893.726 | 524.288 tokens | XSFP4 + CSF0, densas 8 bits | nvidia-open-model-agreement | Hugging Face, motor TensorFold |
| GLM-5.3-Flash XSFP4 | no disponible | 524.288 tokens | XSFP4 | nvidia-open-model-agreement | Hugging Face, motor TensorFold |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | no disponible | NVFP4, densas 8 bits | nvidia-open-model-agreement | Hugging Face |
| zai-org/GLM-5.3-Flash-BF16 | no disponible | no disponible | BF16 | no disponible | Hugging Face |

## Limitaciones y advertencias
- Solo es legible por el motor nativo de TensorFold con kernels CSF0; no funciona en vLLM, llama.cpp, Ollama, TGI ni otros cargadores NVFP4 estándar.
- Requiere dos o tres máquinas GB10; no cabe en una sola.
- No es un lanzamiento oficial de NVIDIA ni de Z.AI; es un checkpoint derivado de un tercero.
- Pérdida de fidelidad medible frente a BF16: KL de 0,0470 y error cuadrático medio 1,22 veces mayor en 18 matrices reales.
- Idiomas limitados a japonés e inglés según los metadatos; no se documenta soporte de castellano.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia nvidia-open-model-agreement impone condiciones específicas para uso comercial; conviene revisar el enlace antes de desplegar en producción.
- El checkpoint base declara el pipeline image-text-to-text, pero la model card no detalla el rendimiento en tareas de visión.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4
- Modelo base NVIDIA: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Checkpoint XSFP4 del mismo autor: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-XSFP4
- Variante NZ5: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-Jammed-XSFP4-NZ5
- Modelo BF16 de referencia: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Repositorio del motor BIZ: https://github.com/Bizuayeu/GLM-5.3-Flash-DGX-Sparks-BIZ
- Explicación de Jammed XSFP4: https://claude.ai/artifact/Jmo5srGuQYCrPSUdYpbSRv
- Explicación de NVFP4, OSFP4 y XSFP4: https://claude.ai/artifact/AGG4jdSbUCtX98CExJWv16
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
