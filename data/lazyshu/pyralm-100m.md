# Lazyshu/PyraLM-100M

## Resumen

PyraLM-100M es un modelo de lenguaje de tipo decoder-only en ingles, desarrollado por Lazyshu (publicado tambien bajo la organizacion EmotionMachine), con 99.546.839 parametros y entrenado desde cero. Emplea una arquitectura propia denominada PyraLMNext, de 18 capas, con un vocabulario de 16.384 tokens y una ventana de contexto nativa de 2.048 tokens. Es un modelo de la categoria SLM (small language model), pensado para investigacion y para tareas de continuacion de texto, no para despliegues de produccion de alta exigencia.

El checkpoint liberado es un modelo de investigacion que incorpora post-entrenamiento con objetivos mixtos (contrastivos y generativos) orientado a tareas concretas. El propio autor advierte que las mejoras obtenidas en benchmarks publicos no se trasladaron suficientemente a conjuntos de evaluacion ocultos, y que la submission al leaderboard BETU fue retirada voluntariamente tras no superar los conjuntos ocultos. La puntuacion de 45,87 en BETU corresponde a una ejecucion reproducible del runner publico, no a un resultado aceptado en el leaderboard.

Por su tamano y contexto, PyraLM-100M es relevante como banco de pruebas de bajo coste para experimentar con arquitecturas personalizadas (GQA con QK-Norm, mezcla local y residual, RoPE parcial) y para estudiar el desajuste entre rendimiento en benchmarks publicos y generalizacion real. No es un modelo adecuado para tareas de razonamiento complejo, codigo o uso comercial sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PyraLMNext, decoder-only Transformer de 18 capas, inferencia de una sola pasada |
| Parametros totales | 99.546.839 (embeddings de entrada/salida atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; evaluacion reportada en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

PyraLMNext es un Transformer decoder-only de 18 capas con hidden size de 640 y atencion GQA de 10 cabezas de consulta y 2 cabezas KV (head_dim 64), con QK-Norm y puerta de salida por cabeza. La capa 0 aplica una ventana local de 16. La FFN SwiGLU tiene anchura 2.080 en las 5 primeras capas y 2.048 en las 13 restantes. Incorpora Peri-LN, Block AttnRes en bloques de 3 capas, Layer-0 Value Residual, TokenSmear y un mecanismo de mezcla causal con mascara de documento (Canon A/C, k=4). El codificado posicional es RoPE parcial (fraccion 0,5, theta 10.000). El tokenizador es un BPE a nivel de byte personalizado de 16.384 tokens, con PAD=0 y EOS=1, sin BOS ni insercion automatica de BOS/EOS.

El modelo se entrena desde cero y el checkpoint liberado corresponde a una unica trayectoria de entrenamiento, sin fusion de pesos, EMA ni SWA. Sobre el preentrenamiento se aplico un post-entrenamiento con objetivos mixtos (contrastivos y generativos) centrado en tareas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor reconoce que el enfasis excesivo en puntuaciones de leaderboards publicos durante el desarrollo del recipe no se tradujo en generalizacion a conjuntos ocultos.

## Capacidades

- Generacion de texto y continuacion de texto en ingles.
- Razonamiento basico de sentido comun y respuesta a preguntas de opcion multiple (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Aritmetica basica a nivel de tarea (evaluado en ArithMark-3.0).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia de una sola pasada, sin capas recurrentes ni MCTS.

## Casos de uso

- Investigacion de arquitecturas personalizadas: el modelo permite estudiar el efecto de componentes como QK-Norm, Block AttnRes o RoPE parcial en un presupuesto de ~100M parametros, con un coste de entrenamiento e inferencia muy bajo.
- Experimentos de continuacion de texto controlada: con 2.048 tokens de contexto y un tokenizador BPE propio, sirve para probar tecnicas de prompting y decodificacion en textos cortos en ingles.
- Banco de pruebas de evaluacion: util para reproducir pipelines de evaluacion tipo Open SLM o BETU y analizar la brecha entre benchmarks publicos y conjuntos ocultos, tal como documenta el autor.
- Educacion y docencia: modelo lo bastante pequeno para ejecutarse en hardware modesto y explicar el funcionamiento interno de un Transformer con variantes arquitectonicas.
- Prototipado de tareas de clasificacion por opcion multiple: el formato de evaluacion (acc_norm en 0-shot) sugiere su uso para experimentos de seleccion de respuestas en ingles.
- Generacion de texto de bajo coste en entornos con recursos limitados: al caber en CPU o GPU de gama baja, puede emplearse para demos y pruebas de integracion con transformers.
- Estudio de sesgos y alucinacion en modelos pequenos: su tamano reducido facilita auditorias reproducibles de comportamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluacion FP32 reportada por el autor, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (validation) | acc_norm | 42,621 |
| ARC-Easy (test) | acc_norm | 65,3199 |
| ARC-Challenge (test) | acc_norm | 37,4573 |
| PIQA (validation) | acc_norm | 69,4233 |
| ArithMark-3.0 (test) | acc_norm | 69,1 |
| BETU Overall (runner publico) | puntuacion agregada | 45,87 |

El autor indica que la puntuacion de 45,87 en BETU es un resultado reproducible del runner publico y no un resultado aceptado en leaderboard, ya que el modelo no supero los conjuntos ocultos de BETU. La submission a Open SLM (#383) fue retirada voluntariamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (99,5M parametros x 4 bytes) y alrededor de 0,2 GB en FP16/BF16; el repo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (arquitectura personalizada con custom_code). No se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible; al ser una arquitectura custom, la conversion a GGUF requeriria trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con otros modelos de la familia PyraLM, segun datos del autor:

| Modelo | Parametros | Contexto | BETU Overall | Licencia |
|---|---:|---:|---:|---|
| PyraLM-100M | 99,55M | 2.048 | 45,87 | MIT |
| PyraLM-50M | 49,81M | 1.024 | 35,64 | MIT |
| PyraLM-10M-v2 | 9,97M | 1.024 | 27,21 | MIT |
| PyraLM-10M | 9,99M | 512 | 22,55 | MIT |
| PyraLM-3M | 2,97M | 1.024 | 14,59 | MIT |

No se dispone en la informacion proporcionada de comparativas verificadas con modelos de otros desarrolladores de tamano similar (por ejemplo, variantes de ~100M de otras familias). Cualquier comparacion externa queda como no disponible.

## Limitaciones y advertencias

- Modelo de investigacion: el autor advierte explicitamente que es un checkpoint de investigacion y que no supero la evaluacion en conjuntos ocultos de BETU.
- Brecha entre benchmark publico y generalizacion: las mejoras en tareas publicas no se trasladaron a evaluacion independiente, por lo que los resultados de la tabla deben interpretarse con cautela.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo elevado de alucinacion y de incoherencia en generaciones largas, propio de un modelo de ~100M parametros.
- Sin soporte documentado de tool calling, agentes ni modo thinking.
- Arquitectura personalizada con custom_code: requiere `trust_remote_code=True` y puede no ser compatible con herramientas estandar de cuantizacion o servidores de inferencia.
- Tokenizador sin BOS ni insercion automatica de BOS/EOS: hay que gestionar manualmente los tokens especiales en produccion.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de calidad ni de idoneidad para produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al entrenarse en ingles, probablemente hereda sesgos de los datos de preentrenamiento no especificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-100M
- Coleccion de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- ModelScope (espejo): https://modelscope.cn/models/Lazyshu/PyraLM-100M
- Discusion BETU sobre el modelo: https://huggingface.co/spaces/BananaMind/BETU-SLM-Leaderboard/discussions/53
- Submission retirada en Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/discussions/383
