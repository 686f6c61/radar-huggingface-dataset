# abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2-MLX-8bit

## Resumen

Smaug-Qwen4-35B-A3B-Faithful-v2-MLX-8bit es la build cuantizada a 8 bits en formato MLX de Smaug-Qwen4-35B-A3B-Faithful-v2, un modelo multimodal derivado de Qwen/Qwen4-35B-A3B al que Abacus.AI ha fusionado en los pesos un DIAL (Dynamic Inference-Time Activation Levels). El DIAL es un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin fine-tuning, sin adaptadores y sin system prompt.

La propuesta principal es la reduccion de alucinacion: segun el autor, la tasa HHEM en el conjunto publico de Vectara pasa de 5,49 % a 1,39 % sin copiar la fuente. Esta build MLX-8bit reporta 1,49 % (15 de 1006) en el mismo conjunto, y esta pensada para Macs con Apple silicon. El repositorio ocupa 59,9 GB y el pipeline declarado es image-text-to-text.

Es relevante porque combina tres piezas poco habituales a la vez: un metodo de control de comportamiento en tiempo de inferencia (DIAL) sin reentrenamiento, un modelo base MoE de la familia Qwen4 con etiqueta 35B-A3B, y un artefacto listo para ejecutar en MLX via mlx-vlm, incluyendo servidor compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con encoder de vision; etiqueta del repo 35B-A3B |
| Parametros totales | No disponible de forma verificada (el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afines (affine), group size 64, generada con mlx-vlm 0.8.6 y MLX 0.33.0 desde los pesos bf16; existe build MLX-4bit y builds GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repositorio MLX); el encoder de vision se mantiene en bf16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos segun la etiqueta `qwen4_moe`, y le anade capacidad de vision (pipeline image-text-to-text, encoder de vision conservado en bf16 en esta build). Sobre esos pesos, Abacus.AI fusiona un DIAL, descrito como un fichero de niveles de activacion que altera el comportamiento del modelo en tiempo de inferencia sin fine-tune, sin adaptador y sin system prompt.

Esta build concreta es una cuantizacion a 8 bits (affine, group size 64) de los pesos bf16 del repositorio principal, realizada con mlx-vlm 0.8.6 y MLX 0.33.0. No incluye la cabeza de multi-token prediction. El tokenizador es el estandar de `tokenizer-compat` del repositorio principal, por lo que no se requiere codigo remoto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor indica que la configuracion con thinking desactivado es la que produce las cifras de alucinacion destacadas.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversacional).
- Comprension de imagen y texto (image-text-to-text): descripcion de imagenes y preguntas sobre imagenes.
- Modo thinking activable y desactivable; la via de linea de comandos de mlx-vlm expone `--no-enable-thinking`.
- Tool calling: el autor indica que la build se probo con una llamada a herramienta.
- Reduccion de alucinacion orientada a resumen fiel con instrucciones tipo "Summarize using only the passage".
- Multilingue: no disponible (los idiomas no estan declarados en la ficha).
- Servidor compatible con OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Resumen fiel de documentos largos: el DIAL reduce la tasa HHEM de 5,49 % a 1,39 % (1,49 % en esta build MLX-8bit) sin copiar el texto fuente, lo que encaja en pipelines de resumen de informes, actas o articulos donde la fidelidad al pasaje es el requisito critico.
- Atencion al cliente con soporte de imagenes: el modelo acepta image-text-to-text, por lo que puede responder a consultas que incluyan capturas, etiquetas o fotos de producto usando el mismo punto de entrada conversacional.
- Asistentes en Mac con Apple silicon: al publicarse en MLX con builds de 4 y 8 bits, permite ejecucion local en un equipo de escritorio Apple sin depender de la nube.
- Extraccion y verificacion con tool calling: la build se valido con una llamada a herramienta; sirve en flujos de agentes que consultan una API o base de datos y deben devolver contenido basado solo en la evidencia recuperada.
- Integracion como servicio OpenAI-compatible: `mlx_vlm.server` expone un endpoint en el puerto configurable, lo que facilita sustituir una API propietaria en prototipos sin reescribir el cliente.
- Estandarizacion de comportamiento sin reentrenar: al ser un DIAL fusionado en los pesos, es posible desplegar una variante "faithful" concreta sin mantener adaptadores ni prompts de sistema largos, simplificando el versionado de variantes del mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Smaug-Qwen4-35B-A3B-Faithful-v2 (bf16) | Esta build MLX-8bit |
|---|---|---|
| Tasa de alucinacion HHEM (Vectara, conjunto publico) | 1,39 % (5,49 % -> 1,39 %, medida por el autor en sus propias ejecuciones) | 1,49 % (15 de 1006) |
| MMLU | No disponible | No disponible |
| HumanEval | No disponible | No disponible |
| GSM8K | No disponible | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones cuantitativas con modelos de la competencia. Las cifras destacadas corresponden a mediciones del autor sobre los pesos bf16 del repositorio principal con thinking desactivado.

## Requisitos de hardware

- Memoria pico observada en una prueba corta con MLX sobre Linux con GPU NVIDIA: 60,783 GB; el autor advierte que sera mayor con entradas largas.
- Despliegue objetivo: Macs con Apple silicon. La build MLX-4bit de la misma familia pesa 32,14 GB y la MLX-8bit 59,88 GB, por lo que la variante de 8 bits dificilmente cabe en equipos Apple de memoria unificada por debajo de 64 GB; la de 4 bits amplia el rango a equipos con 48-64 GB.
- En GPU NVIDIA no se publica una recomendacion formal; el test realizado sobre Linux con GPU NVIDIA requirio del orden de 61 GB de pico, lo que apunta a nodos con al menos 64-80 GB de memoria por GPU (clase A100 80GB o H100 80GB) para la build de 8 bits.
- Opciones de despliegue: `mlx_vlm.generate` y `mlx_vlm.server` (API OpenAI-compatible) para MLX; para llama.cpp, Ollama y LM Studio hay builds GGUF en `Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF`.
- Throughput y latencia: no disponibles en la informacion proporcionada.
- Nota explicita del autor: esta build se probo con MLX en Linux con GPU NVIDIA, no en un Mac.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Faithful-v2-MLX-8bit | MLX safetensors, 8 bits (group size 64) | No disponible | HHEM 1,49 % (15/1006) | Apache 2.0 |
| Smaug-Qwen4-35B-A3B-Faithful-v2-MLX-4bit | MLX safetensors, 4 bits (32,14 GB) | No disponible | No disponible | Apache 2.0 |
| Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF | GGUF | No disponible | No disponible | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | Segun su repositorio | No disponible | No disponible en la informacion | No disponible en la informacion |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento frente a otros modelos de la misma categoria; las alternativas listadas son variantes de cuantizacion y el modelo base del que deriva.

## Limitaciones y advertencias

- Las cifras de HHEM del titular se midieron sobre los pesos bf16 del repositorio principal en ejecuciones propias del autor, no sobre esta build MLX.
- Esta build no se ha probado en un Mac: la validacion se hizo con MLX en Linux y GPU NVIDIA.
- El consumo de memoria es alto (60,783 GB de pico en una prueba corta) y crece con la longitud de entrada; la build de 8 bits no es apta para equipos con poca memoria unificada.
- La cabeza de multi-token prediction no esta incluida, por lo que se pierde cualquier ganancia de decodificacion asociada.
- Los idiomas soportados no estan declarados: no hay garantia documentada de calidad multilingue.
- La longitud de contexto no esta publicada en la informacion disponible; los usos con documentos largos requieren medir el comportamiento real.
- El recuento de parametros y activos no esta verificado; el tamano del repo (59,9 GB) no debe interpretarse como numero de parametros.
- Riesgo de alucinacion residual: aunque la tasa HHEM baja, no es cero (1,49 % en esta build); en produccion conviene acompanar la salida con verificacion o citas.
- Licencia Apache 2.0, con la advertencia del autor de que la licencia y los avisos son los del repositorio principal (`LICENSE` y `NOTICE`), que conviene revisar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2-MLX-8bit
- Repositorio principal: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2
- Build MLX-4bit: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2-MLX-4bit
- Builds GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF
- Post de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Sitio de Abacus.AI: https://abacus.ai
