# ahrazzle/Dory-2.0-4B-CrystalSpec-v2

## Resumen

Dory-2.0-4B-CrystalSpec-v2 es una versión cuantizada en precisión mixta (4 y 8 bits) del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario ahrazzle en Hugging Face. El modelo base de NVIDIA es un transformer de 4B parámetros con una arquitectura peculiar: reutiliza 24 de sus 52 capas hasta cuatro veces en un bucle de inferencia, lo que proporciona capacidades de razonamiento iterativo con un coste de memoria reducido.

La innovación principal de CrystalSpec v2 radica en su estrategia de cuantización selectiva: todas las proyecciones de salida de atención se mantienen en 8 bits (para evitar la propagación de errores a través de los bucles), mientras que las proyecciones de feed-forward y las capas de embedding se cuantizan a 4 bits. Según las mediciones publicadas, esta configuración reduce el peso del modelo un 60 % respecto al BF16 original con pérdida mínima de calidad.

Es relevante ahora porque explora una dirección poco común en cuantización de modelos con arquitecturas recurrentes/looped, donde la propagación de errores iterativa es crítica y las técnicas estándar de cuantización uniforme no funcionan bien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de capas (looped language model), reutilización de 24 de 52 capas hasta 4 veces |
| Parametros totales | 2.256.060.736 (~2.26B, según metadatos del Hub; el modelo base BF16 tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se ha probado con éxito en tareas de key retrieval a 8.192 tokens) |
| Tipos de cuantizacion | Precisión mixta 4-bit/8-bit con escalas de media precisión por grupo de 128 pesos; activaciones en BF16 |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW 1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | Safetensors (custom_code, mixed-precision) |

## Arquitectura y entrenamiento

El modelo base es un transformer de NVIDIA con una arquitectura de bucle: de sus 52 capas, 24 se reutilizan cuatro veces durante la inferencia. Esto permite aumentar la profundidad efectiva sin incrementar el número de parámetros, pero introduce un riesgo específico: cualquier error de cuantización en las capas del bucle se amplifica en cada iteración. CrystalSpec v2 mitiga ese problema manteniendo en 8 bits todas las proyecciones de salida de atención (29 proyecciones) y 16 proyecciones de salida de feed-forward.

La cuantización se realizó mediante búsqueda de escalas de recorte por grupo de 128 pesos, con estadísticas de segundo momento de activación (añadiendo 0.60 veces el segundo momento medio de entrada antes de seleccionar los umbrales de recorte). Se calibró con 5.120 tokens de prosa, texto técnico, WikiText-2, C4 y matemáticas. El modelo incorpora también una opción de cabeza lateral para predicción de cuatro tokens futuros, aunque los helpers de decodificación funcionan sin ella.

No se asoció información sobre RLHF o DPO en la model card. El modelo base Dory2.0-4B pertenece al proyecto NVIDIA Nemotron Labs.

## Capacidades

- Generación de texto en inglés con razonamiento iterativo mediante el bucle de capas (cuatro pasadas).
- Razonamiento multi-paso: la arquitectura de bucle permite procesar el contexto en múltiples pasadas, útil para tareas que requieren reflexión iterativa.
- Modo "thinking" nativo: la plantilla del modelo produce respuestas correctas en 12 de 12 pruebas de aritmética y código con límite de 1.024 tokens, cerrando su sección de razonamiento y deteniéndose correctamente.
- Recuperación de clave de seis dígitos en contextos de 8.192 tokens (key retrieval), tanto con caché compartido entre bucles como con caché completo.
- Decodificación con predicción de tokens futuros opcional (cuatro cabezas laterales).
- Generación de código y respuestas a problemas aritméticos breves (según la muestra de 12/12).
- No se ha documentado explícitamente soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Razonamiento iterativo en local: el modelo puede ejecutarse en un portátil con una GPU consumer (5.6 tokens/s en decodificación greedy), lo que lo hace útil para prototipos de razonamiento multi-paso sin necesidad de infraestructura en la nube.
- Procesamiento de documentos largos con recuperación de información: la capacidad de recuperar una clave de 6 dígitos en 8.192 tokens lo hace adecuado para pipelines de extracción de campos en documentos extensos.
- Investigación en cuantización de modelos con bucles: el modelo sirve como referencia para estudiar cómo la precisión selectiva afecta a la propagación de errores en arquitecturas recurrentes (el modelo documenta exponentes de Lyapunov de -0.049 en el bucle 8 y +0.34 al rescalar a ocho bucles).
- Generación de respuestas de razonamiento breve en modelos de juguete: para aplicaciones de educación o demostración de cadenas de pensamiento en entornos con recursos muy limitados.
- Benchmarking de cuantización y comparación de técnicas: útil como caso de estudio para comparar cuantización mixta frente a cuantización uniforme en modelos de 2-4B.
- Investigación de estabilidad de bucle: la documentación de estabilidad de Lyapunov permite usar el modelo como banco de pruebas para estudiar la propagación de perturbaciones en inferencia con bucles.

## Benchmarks y rendimiento

| Métrica | BF16 base | Stage-1B prototype | CrystalSpec v2 | v2 vs BF16 | v2 vs Stage-1B |
|---|---:|---:|---:|---|---|
| Peso tensor principal ↓ | 8.232.405.632 B | 3.049.760.000 B | 3.266.815.232 B | Win | Loss |
| Perplejidad WikiText-2 ↓ | 10.55871 | 10.34564 | 10.29816 | Win | Win |
| Perplejidad C4 ↓ | 19.29083 | 18.99907 | 19.14160 | Win | Loss |
| Perplejidad Maths ↓ | 2.27661 | 2.20774 | 2.18411 | Win | Win |
| WikiText-2 1.024 perplejidad ↓ | 8.22694 | 8.28304 | 8.18914 | Win | Win |
| Media geométrica (tres corpus) ↓ | 7.74016 | 7.57087 | 7.55099 | Win | Win |
| NLL agrupado ↓ | 2.25913 | 2.25559 | 2.25130 | Win | Win |
| NLL prosa ↓ | 2.73507 | 2.76544 | 2.74418 | Loss | Win |
| NLL STEM ↓ | 1.78070 | 1.74306 | 1.75583 | Win | Loss |
| KL agrupado vs BF16 ↓ | 0.00000 | 0.08107 | 0.05578 | Loss | Win |
| Top-1 agrupado vs BF16 ↑ | 100,00 % | 86,26 % | 88,50 % | Loss | Win |
| Tokens/s greedy ↑ | 1,519 | 6,438 | 5,653 | Win | Loss |
| Respuestas de generación ↑ | 12/12 | 12/12 | 12/12 | Tie | Tie |
| Passkey 8K (per-loop / compartido) | hit / hit | hit / hit | hit / hit | Tie | Tie |

Notas: las métricas de NLL, KL y top-1 cubren 2.679 predicciones en 12 pasajes. La fila BF16 se midió en el mismo protocolo local con algunas capas en CPU, por lo que su velocidad refleja transferencias de CPU. Las mediciones greedy usan un prompt de 64 tokens y 64 tokens generados. CrystalSpec v2 es 207 MiB más grande que Stage-1B (217.055.232 B), pero mejora la media geométrica, el NLL agrupado y la concordancia con BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,3 GB en pesos (payload de 3.266.815.232 B = 3,042 GiB) más activaciones y caché KV en BF16; en una GPU de 8 GB debería caber con contexto moderado.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, A100, H100. Con 2.26B parámetros y cuantización a 4/8 bits, cabe holgadamente en GPUs consumer de 8 GB o más.
- Cabe en consumer GPU: sí, en cualquier GPU con 6-8 GB de VRAM (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, etc.).
- Opciones de despliegue: transformers (librería declarada) con custom_code; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible, y dado que usa custom_code y precisión mixta, la integración con esos motores no está garantizada.
- Latencia y throughput: 5,653 tokens/s en decodificación greedy en las pruebas del autor (en un portátil, configuración no especificada). El BF16 base rindió 1,519 tokens/s (limitado por transferencias de CPU), y Stage-1B 6,438 tokens/s.
- Almacenamiento: el repo ocupa 3,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory-2.0-4B-CrystalSpec-v2 | ~2,26B (cuantizado) | No disponible (probado 8K) | Perplejidad WikiText-2 10,30; 5,65 tok/s | OpenMDW 1.1 | Hugging Face (0 descargas, 0 likes) |
| NVIDIA-Dory2.0-4B-BF16 (base) | ~4B | No disponible | Perplejidad WikiText-2 10,56; 1,52 tok/s (con offload CPU) | OpenMDW 1.1 | Hugging Face (nvidia) |
| Dory-2.0-4B-CrystalSpec-W4A16-Prototype | ~3,05 GB payload | No disponible | Perplejidad WikiText-2 10,35; 6,44 tok/s | OpenMDW 1.1 | Hugging Face (ahrazzle) |

No se dispone de datos de modelos de terceros (p. ej. Llama 3.2 3B, Qwen2.5 3B) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto Dory.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- La cuantización a 4 bits en proyecciones de feed-forward y embeddings produce pérdida de calidad: NLL de prosa empeora frente a BF16 (2,744 frente a 2,735) y la concordancia top-1 con BF16 es del 88,50 %.
- La perplejidad en C4 y el NLL en STEM son peores que los del prototipo Stage-1B, aunque mejores que BF16.
- El rendimiento en tokens/s medido (5,65 tok/s) es inferior al del prototipo Stage-1B (6,44 tok/s) por el mayor tamaño del payload (207 MiB extra).
- El modelo base tiene una arquitectura de bucle con riesgo de inestabilidad: el exponente de Lyapunov es de -0,049 en el bucle 8 con conditioning fijo, pero de +0,34 al rescalar a ocho bucles, lo que indica que la estabilidad depende críticamente de la configuración del bucle.
- La calibración usó texto matemático con repeticiones, lo que puede introducir sesgos en la selección de escalas de recorte para ese dominio.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- El modelo tiene 0 descargas y 0 likes: es un experimento de investigación sin validación comunitaria.
- Requiere custom_code en transformers, lo que implica confiar en código remoto del autor (no auditado).
- Los benchmarks publicados son de protocolo local (12 pasajes, 2.679 predicciones), no de suites estándar como MMLU, HumanEval o GSM8K; los resultados deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Dory-2.0-4B-CrystalSpec-v2
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Prototipo Stage-1B: https://huggingface.co/ahrazzle/Dory-2.0-4B-CrystalSpec-W4A16-Prototype
- Métricas de entrenamiento: ./TRAINING_METRICS.json (en el repositorio del modelo)
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper asociado (arXiv:2610.12582): https://arxiv.org/abs/2610.12582
