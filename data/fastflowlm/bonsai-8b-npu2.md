# FastFlowLM/Bonsai-8B-NPU2

## Resumen

Bonsai-8B-NPU2 es una redistribución en formato GGUF Q1_0 de 1 bit del modelo Bonsai-8B, publicada por FastFlowLM a partir del modelo base `prism-ml/Bonsai-8B-unpacked` de Prism ML. Se trata de un modelo de lenguaje denso de 8,19B de parámetros (unos 6,95B sin contar embeddings) derivado de la arquitectura Qwen3-8B, con cuantización end-to-end a 1 bit aplicada a embeddings, proyecciones de atención, proyecciones MLP y cabeza LM.

La propuesta técnica es reducir el peso en memoria de 16,38 GB en FP16 a 1,15 GB (una reducción del 93 %, ratio de 14,2x) manteniendo, según el autor, un rendimiento medio de 70,5 puntos en seis categorías de benchmark, comparable a modelos de 8B en precisión completa. El formato Q1_0 asigna un bit de signo por peso más un factor de escala FP16 compartido cada 128 pesos, lo que da 1,125 bits efectivos por peso.

Es relevante ahora porque permite ejecutar un modelo de 8B en GPU de consumo, Apple Silicon, Android y CPU, con kernels de dequantización inline que evitan materializar pesos en FP16. La ficha corresponde a la variante NPU2 de FastFlowLM, publicada en diciembre de 2026, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso Qwen3-8B: GQA (32 cabezas query / 8 KV), SwiGLU MLP, RoPE, RMSNorm |
| Parametros totales | 8,19B (~6,95B no-embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q1_0 (g128), 1,125 bits efectivos por peso; version MLX 1-bit g128 como companera |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF Q1_0 (1,16 GB en disco; 1,15 GB de parametros) |
| Capas | 36 bloques decoder |
| Vocabulario | 151.936 tokens |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-8B: 36 bloques decoder con atención de queries agrupadas (GQA, 32 cabezas de query y 8 de clave/valor), MLP con activación SwiGLU, codificación posicional rotatoria (RoPE) y normalización RMSNorm. Sobre esa base, Prism ML aplica una cuantización end-to-end a 1 bit que cubre embeddings, proyecciones de atención, proyecciones MLP y la cabeza LM, no solo las capas lineales internas.

El esquema Q1_0 codifica cada peso como un único bit: `0` se mapea a `−scale` y `1` a `+scale`, con una escala FP16 compartida por cada grupo de 128 pesos. El coste efectivo es de 1,125 bits por peso (1 bit de signo más 16 bits de escala amortizados). Los kernels de llama.cpp del fork de PrismML realizan la dequantización inline, sin materializar tensores FP16 intermedias, lo que explica la ganancia de velocidad y de consumo energético anunciada (6,2x más rápido en RTX 4090 y 4-5x menos energía por token frente a FP16). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, con plantilla de chat embebida en el GGUF.
- Razonamiento de múltiples pasos y seguimiento de instrucciones complejas, heredado del modelo base Qwen3-8B.
- Generación de código y tareas de matemáticas, según el rendimiento reportado por el autor en benchmarks de seis categorías.
- Contexto largo de hasta 65.536 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Ejecución on-device en CUDA (RTX y datacenter), Metal (macOS), Android y CPU mediante llama.cpp.
- Compatibilidad con el ecosistema llama.cpp: `llama-cli`, `llama-server` y servidores compatibles con la API de llama.cpp.
- Versión companera en MLX 1-bit g128 para inferencia nativa en Apple Silicon, con forks de mlx y mlx-swift para iOS y macOS.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente local en portátil o sobremesa: con 1,15 GB de pesos, el modelo cabe en cualquier GPU de consumo y en Apple Silicon, permitiendo un asistente conversacional privado sin conexión a la nube.
- Despliegue en móvil y dispositivos embebidos: la variante MLX y los forks de mlx-swift permiten inferencia en iPhone y macOS, y la build de llama.cpp cubre Android, útil para asistentes offline en aplicaciones móviles.
- Procesamiento de documentos largos: la ventana de 65.536 tokens permite resumir contratos, informes o expedientes completos en una sola pasada sin troceado agresivo.
- Servidor de inferencia de bajo coste: `llama-server` con el GGUF Q1_0 ofrece una API compatible con OpenAI sobre hardware modesto, adecuado para prototipos y entornos de desarrollo con presupuesto limitado.
- Generación de código asistida en IDE local: el modelo puede integrarse en extensiones de editor que consuman llama.cpp, manteniendo el código en la máquina del desarrollador.
- Clasificación y extracción de información en pipelines de datos: el bajo consumo de memoria permite ejecutar el modelo en paralelo con otros procesos en la misma GPU para tareas de etiquetado, resumen y extracción estructurada.
- Investigación sobre cuantización extrema: el modelo sirve como referencia reproducible para estudiar el impacto de la cuantización a 1 bit en modelos de 8B, con whitepaper y notebook de Colab disponibles.

## Benchmarks y rendimiento

El autor reporta una puntuación media de 70,5 en seis categorías de benchmark, afirmando que iguala a modelos de 8B en precisión completa con 1/14 del tamaño. No se detallan en la información proporcionada los benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) ni los modelos de comparación concretos.

| Metrica | Valor reportado |
|---|---|
| Puntuacion media (6 categorias) | 70,5 |
| Reduccion de tamano vs FP16 | 14,2x (93,0 %) |
| Velocidad vs FP16 en RTX 4090 | 6,2x |
| Energia por token vs FP16 | 4-5x menor |

No se han publicado resultados de benchmarks detallados por tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,15 GB de pesos en Q1_0, más overhead de contexto KV y runtime; el archivo en disco ocupa 1,16 GB.
- GPU recomendadas: RTX 4090 (referencia del autor, 6,2x más rápida que FP16), GPUs de datacenter CUDA (A100, H100) y Apple Silicon con Metal.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM libre, y en Mac con Metal.
- Opciones de despliegue: fork de llama.cpp de PrismML con kernels Q1_0 (CUDA y Metal), `llama-cli` y `llama-server`; fork de MLX para Apple Silicon; mlx-swift para iOS y macOS; soporte Android y CPU.
- Latencia y throughput estimados: no disponibles de forma absoluta; solo se reporta la mejora relativa de 6,2x frente a FP16 en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia |
|---|---|---|---|---|
| Bonsai-8B-NPU2 (Q1_0) | 8,19B | 65.536 | GGUF Q1_0, 1,15 GB | Apache 2.0 |
| Qwen3-8B (FP16/BF16) | 8,19B | 65.536 (hasta 128K en algunas variantes) | safetensors, ~16 GB | Apache 2.0 |
| Bonsai-8B-mlx-1bit | 8,19B | 65.536 | MLX 1-bit g128, 1,28 GB | Apache 2.0 |
| Modelos 8B en Q4_K_M (p. ej. Qwen3-8B GGUF) | ~8B | variable | GGUF Q4_K_M, ~5 GB | según modelo base |

La ventaja diferencial de Bonsai-8B-NPU2 frente a un Qwen3-8B en Q4_K_M es el tamano (1,15 GB frente a unos 5 GB) y la velocidad en GPU de consumo, a costa de una precision inferior por la cuantizacion a 1 bit. Frente a la variante MLX, el GGUF Q1_0 es ligeramente más pequeno (1,15 GB frente a 1,28 GB) y cubre CUDA, Metal, Android y CPU, mientras que MLX está orientado a Apple Silicon.

## Limitaciones y advertencias

- La cuantizacion a 1 bit introduce pérdida de precision frente a FP16; el autor afirma paridad con modelos de 8B, pero no se publican resultados por benchmark que permitan verificarlo.
- Riesgo de alucinacion inherente a los modelos de 8B, potencialmente amplificado por la cuantizacion agresiva.
- Requiere el fork de llama.cpp de PrismML para los kernels Q1_0; las builds estandar de llama.cpp pueden no soportar el formato sin actualizar.
- Idiomas soportados no documentados; el comportamiento multilingue no está garantizado más allá de lo heredado de Qwen3-8B.
- Licencia Apache 2.0 permite uso comercial, pero la redistribución debe mantener los avisos de licencia y atribución.
- El modelo base es `prism-ml/Bonsai-8B-unpacked`; conviene revisar la model card original para detalles de entrenamiento y limitaciones no recogidos en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- Parámetros de generación recomendados: temperatura 0,5-0,7, top-k 20-40, top-p 0,85-0,95; valores fuera de rango pueden degradar la coherencia.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Bonsai-8B-NPU2
- Modelo base: https://huggingface.co/prism-ml/Bonsai-8B-unpacked
- Version MLX 1-bit: https://huggingface.co/prism-ml/Bonsai-8B-mlx-1bit
- Web de Prism ML: https://prismml.com
- Whitepaper: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/1-bit-bonsai-8b-whitepaper.pdf
- Repo de demo: https://github.com/PrismML-Eng/Bonsai-demo
- Notebook de Colab: https://colab.research.google.com/drive/1EzyAaQ2nwDv_1X0jaC5XiVC3ZREg9bdG?usp=sharing
- Discord: https://discord.gg/prismml
- Fork de llama.cpp: https://github.com/PrismML-Eng/llama.cpp
- Fork de MLX: https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift: https://github.com/PrismML-Eng/mlx-swift
- Locally AI: https://locallyai.app/
