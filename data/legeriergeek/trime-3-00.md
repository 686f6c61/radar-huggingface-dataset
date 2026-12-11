# legeriergeek/trime-3.00

## Resumen

trime-3.00 es un modelo de lenguaje de 99,6 millones de parámetros (78,7M sin embeddings) entrenado desde cero por un agente de codificación autónomo (Nexus Auto sobre OpenCode) bajo la supervisión de legeriergeek. El objetivo declarado no es competir en calidad con modelos grandes, sino medir el suelo de coste de un entrenamiento de preentrenamiento legítimo y completamente planificado: el run completo costó 3,00 dólares en una única RTX 3080 alquilada a 0,127 $/hora durante unas 19 horas, procesando 3.200 millones de tokens (aproximadamente 1 $ por cada mil millones de tokens).

La arquitectura es un transformer decoder-only estilo LLaMA con innovaciones tomadas de la línea modded-nanogpt: pre-RMSNorm, RoPE, QK-RMSNorm, MLP con activación ReLU², embeddings atados, soft-capping de logits con tanh a 30 y 16 capas de dimensión 640 con 10 cabezas. El vocabulario BPE es de 32.768 tokens y la longitud máxima de secuencia es de 2.048 tokens. El modelo está pensado como referencia reproducible de entrenamiento barato, no como un asistente de producción.

Es relevante ahora porque documenta de forma transparente y verificable el coste mínimo de un pipeline de preentrenamiento completo, con receta, hiperparámetros y factura incluidos, algo poco habitual en la literatura de modelos pequeños. La licencia Apache 2.0 permite reutilización sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (pre-RMSNorm, RoPE, QK-RMSNorm, ReLU² MLP, embeddings atados, softcap tanh 30) |
| Parametros totales | 99.637.888 (78,7M sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Inglés (según la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code` por `custom_code`) |
| Capas / dimension | 16 capas × 640 dim, 10 cabezas × 64 dim de cabeza |
| Vocabulario | 32.768 tokens BPE |
| Tokens de entrenamiento | 3.200 millones (~32 tokens/parámetro, ~1,6× Chinchilla) |
| Hardware de entrenamiento | 1× RTX 3080 20 GB a 0,127 $/h, ~19 h, 42,9k tokens/s |
| Coste total de entrenamiento | 3,00 $ (~1 $ por mil millones de tokens) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only con pre-RMSNorm, RoPE y sin sesgos (Touvron et al. 2023). Incorpora QK-RMSNorm (normalización RMS por cabeza de queries y keys antes de RoPE, tomada de ViT-22B, Chameleon y modded-nanogpt), MLP con activación ReLU² de dimensión 4× con dos matmuls, proyecciones residuales de salida con inicialización a cero, soft-capping de logits con tanh a 30 para estabilidad en fp16 y embeddings de entrada/salida atados. La configuración es de 16 capas, 640 dimensiones, 10 cabezas de 64 dimensiones y vocabulario BPE de 32.768 tokens, con secuencia máxima de 2.048.

El entrenamiento usa dos optimizadores: Muon (momentum 0,95, Nesterov, 5 iteraciones de Newton–Schulz, lr 0,03) sobre las matrices ocultas y AdamW (β 0,9/0,95, lr 1,5e-3) sobre embeddings y normas. El schedule es WSD con 250 pasos de warmup, fase estable larga y decaimiento lineal a 0,1× en el 10% final. El batch es de 262.144 tokens por paso (128 ventanas) en bf16 con `torch.compile` y sin checkpointing de gradientes, con un pico de memoria de 9,7 GB. Se aplicó un currículum de longitudes: 90% de los pasos a secuencia 1.024 y 10% final a 2.048. En total, 12.207 pasos de optimizador sin divergencias ni OOM. Los datos siguen la receta de SmolLM2 (arXiv:2502.02737): FineWeb-Edu sample-10BT al 72%, Cosmopedia-v2 al 15%, OpenWebMath al 8% y code-search-net Python al 5%, con mezcla en streaming determinista a nivel de byte. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés a nivel de modelo pequeño: gramática correcta y conocimiento factual básico (la model card cita como ejemplo que conoce la capital de Francia).
- Razonamiento limitado y respuestas conversacionales simples; el propio autor advierte que puede producir opiniones gramaticales pero incorrectas.
- Conocimiento matemático básico procedente de OpenWebMath (8% del corpus).
- Generación de código Python básica procedente de code-search-net (5% del corpus).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüe: no; el modelo está entrenado únicamente en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Referencia reproducible de entrenamiento: sirve como plantilla verificable para reproducir un preentrenamiento completo con receta, hiperparámetros y coste documentados, útil en docencia e investigación sobre eficiencia.
- Prototipado rápido de pipelines de inferencia: al ocupar 0,4 GB en safetensors, permite validar integraciones con transformers, servidores de inferencia y flujos de evaluación sin coste de GPU significativo.
- Generación de texto de relleno y aumentación de datos: puede producir texto sintético en inglés para tareas de aumento de corpus donde la corrección factual no sea crítica.
- Experimentos de alineación y fine-tuning: su tamaño permite hacer SFT o DPO completos en una sola GPU de consumo, sirviendo como banco de pruebas de metodologías antes de escalar.
- Evaluación de técnicas de cuantización y compresión: modelo pequeño y denso ideal para medir el impacto de cuantizaciones en calidad y latencia sin grandes infraestructuras.
- Educación sobre arquitecturas transformer: su configuración compacta (16 capas, 640 dim) y sus componentes documentados (QK-RMSNorm, ReLU², Muon) lo hacen adecuado para estudiar implementaciones reales.
- Pruebas de juguete de generación de texto en inglés: demostraciones, bots triviales o tests de integración donde no se requiere calidad de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 0,2 GB para los pesos (99,6M parámetros × 2 bytes), más overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU de consumo moderna.
- En cuantización de 8 bits: ~0,1 GB de pesos; en 4 bits: ~0,05 GB (estimación teórica, no se documentan pesos cuantizados).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo con soporte bf16 o fp16.
- Opciones de despliegue: transformers (requiere `trust_remote_code` por el código personalizado); no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, aunque al ser un transformer estándar podría exportarse.
- Latencia y throughput de inferencia: no disponibles. El throughput de entrenamiento documentado es de 42,9k tokens/s en una RTX 3080.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trime-3.00 | 99,6M | 2.048 | 3,2B | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8.192 | 2T | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 | ~40B (estimado, no confirmado en la información) | MIT | Hugging Face |

La comparación con SmolLM2-135M es la más directa: comparte receta de datos (FineWeb-Edu, Cosmopedia, OpenWebMath, código) pero trime-3.00 usa tres órdenes de magnitud menos cómputo (0,16% según la model card) y un contexto cuatro veces menor. No se dispone de datos de benchmarks para comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Calidad limitada por escala: con 3,2B tokens de entrenamiento y 99,6M parámetros, la precisión factual es baja y las alucinaciones son frecuentes; el propio autor reconoce que sus opiniones sobre la Luna son incorrectas aunque gramaticales.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sin alineación: no se documenta RLHF ni DPO, por lo que no hay garantías de comportamiento seguro, útil o libre de contenido problemático.
- Sesgos: al entrenarse sobre FineWeb-Edu y Cosmopedia, hereda los sesgos de esos corpus web; no se documenta ninguna mitigación.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero el modelo no está pensado para producción y no ofrece garantías.
- Código personalizado: requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar.
- No apto para tareas de razonamiento complejo, matemáticas avanzadas, código en producción ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/legeriergeek/trime-3.00
- Perfil del autor: https://huggingface.co/legeriergeek
- Paper de la receta de datos SmolLM2: https://arxiv.org/abs/2502.02737
- Nexus Auto (agente de codificación): https://fireworks.ai
- OpenCode: https://opencode.ai
