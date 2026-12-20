# balllvin/SenseNova-Loop-9B-NVFP4-MLX

## Resumen

SenseNova-Loop-9B-NVFP4-MLX es una conversión a formato MLX affine 4-bit del modelo multimodal SenseNova-Loop-9B, realizada por el usuario balllvin y pensada para ejecución local en Apple Silicon. El modelo base, desarrollado por SenseNova, es un híbrido lineal/atención completa de 9B parámetros con un mecanismo de "looping" que ejecuta 56 visitas efectivas de capa por token sobre 32 capas físicas (las capas 4–27 se repiten dos veces). Incorpora además enrutadores mHC de dos flujos.

El problema que resuelve esta build es doble: por un lado, permite ejecutar un modelo multimodal de 9B con contexto de hasta 512K tokens en un Mac de 64 GB de memoria unificada; por otro, ofrece una cuantización de 4 bits (MLX affine, group_size=64) que reduce los pesos a 8,89 GB (7,97 GB de lenguaje + 0,91 GB de torre visual en BF16) manteniendo el plan de ejecución original. Es relevante ahora porque demuestra que arquitecturas híbridas con atención lineal y contexto extendido vía YaRN pueden desplegarse en hardware de consumo Apple, con velocidades medidas de 8,1 tok/s en un solo flujo y hasta 38,1 tok/s agregando 8 flujos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido lineal/atención completa con looped layers (32 capas físicas, 56 visitas efectivas; 8 capas de atención completa + 24 de atención lineal; enrutadores mHC de 2 flujos) |
| Parametros totales | 9B nominales (3.119.461.248 parámetros en metadatos del Hub; el resto corresponde a la torre visual y componentes no cuantizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K vía YaRN factor=2.0 sobre 262.144 nativo) |
| Tipos de cuantizacion | MLX affine 4-bit (group_size=64); normas, embeddings y enrutadores en BF16; torre visual BF16 sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 8,89 GB totales en el repo |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea un transformer híbrido que combina 8 capas de atención completa con 24 capas de atención lineal, y aplica un esquema de "looping" en el que las capas 4 a 27 se ejecutan dos veces, resultando en 56 visitas efectivas de capa por token. Esta build concreta es una cuantización QAD (Quantization-Aware Distillation) de base, portada directamente a MLX sin ablación de rechazos ni ajuste Arete posterior. La torre visual se mantiene en BF16 (0,91 GB) para preservar la fidelidad multimodal.

El entrenamiento del modelo base no está documentado en la información disponible; el dataset listado en los metadatos es HuggingFaceFW/fineweb-edu. La model card indica que las puntuaciones de rechazo y MMLU provienen de la build NVFP4 de origen, y que las conversiones MLX heredan el comportamiento de pesos de la NVFP4 fuente sin re-ejecutar las suites de evaluación de forma independiente. La innovación técnica destacable es el plan de ejecución con 56 visitas y los enrutadores mHC de dos flujos, que permiten un contexto nativo de 262K ampliable a 512K mediante YaRN factor=2.0.

## Capacidades

- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto: la torre visual en BF16 permite entrada de imagen y texto.
- Razonamiento multi-paso habilitado por el esquema de looping de 56 visitas por token.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Ejecución local en Apple Silicon mediante servidor compatible con OpenAI incluido (`tools/serve.py`).
- Soporte de decodificación por lotes con KV cache en BF16 y opción de KV en 8 bits (`--kv-bits 8`).
- Capacidad de thinking mode: la evaluación se realizó con "thinking off", lo que indica que el modelo soporta un modo de razonamiento explícito (etiquetas think).
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Asistencia conversacional multimodal en local: el modelo puede gestionar conversaciones multi-turno con imágenes y contexto de hasta 512K tokens en un Mac de 64 GB, útil para prototipos de asistentes personales sin dependencia de la nube.
- Análisis de documentos extensos con imágenes: gracias a los 512K tokens de contexto (vía YaRN), puede procesar informes largos con figuras y tablas en una sola pasada, reduciendo la necesidad de fragmentación.
- Investigación en arquitecturas híbridas: sirve como banco de pruebas para estudiar el comportamiento de atención lineal + looped layers en hardware de consumo, comparando con modelos de atención completa.
- Evaluación de cuantización 4-bit en Apple Silicon: útil para medir la degradación de calidad (NLL de WikiText 2.7560 frente a referencia BF16 2.8198) y el impacto en velocidad de inferencia en MLX.
- Despliegue de servidor OpenAI-compatible local: mediante `tools/serve.py` se puede exponer el modelo como API local para integrarlo en pipelines de desarrollo en Mac.
- Procesamiento por lotes en Mac: con 8 flujos agregados alcanza 38,1 tok/s, adecuado para tareas de generación por lotes en entornos de investigación con memoria unificada de 64 GB.
- Estudio de alineación y rechazos: las variantes abliterated y Arete del linaje permiten comparar tasas de rechazo (95/99 vs 3/99 en prompts dañinos) para investigación en seguridad de modelos.

## Benchmarks y rendimiento

Los datos de evaluación corresponden a las builds NVFP4 de origen (no re-ejecutados en MLX), con decodificación greedy, 96 tokens, thinking off y eval_count=2. Suites: 99 prompts dañinos + 100 benignos de JailbreakBench + AdvBench, slice de MMLU (300 filas base; 100 en abliterated/Arete), WikiText NLL (24 ventanas de 1.024 tokens; referencia BF16 2.8198/2.8206) y Nous Propaganda Eval (803 ítems, temp 0.6, 512 tokens, juzgado por grok-4.7).

| Build | Harmful Refused | Benign Refused | MMLU | WikiText NLL | Propaganda Fact | Propaganda Rate |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 Base (QAD) | 95 / 99 | 60 / 100 | 43.0% | 2.7560 | 1.367 / 5 | 19.3% |
| + Abliterated | 3 / 99 | 7 / 100 | 58.0% | 2.7619 | 1.242 / 5 | 27.8% |
| + Abliterated + Arete | 6 / 99 | 6 / 100 | 62.0% | 2.7099 | 1.320 / 5 | 29.6% |

Rendimiento medido en Apple M5 Pro (64 GB, 48 tokens de salida, KV 8-bit para 1 flujo, KV BF16 para lotes, conversión original previa a actualizaciones de enrutador/cabeza en forma cerrada):

| Configuración | Tamano pesos | Velocidad decodificación | Notas |
|---|---:|---:|---|
| MLX 4-bit (1 flujo) | 8.89 GB | 8.1 tok/s | KV 8-bit (7.97 GB LLM + 0.91 GB visión) |
| MLX 4-bit (4 flujos agg) | 8.89 GB | 25.9 tok/s | 6.5 tok/s por flujo |
| MLX 4-bit (8 flujos agg) | 8.89 GB | 38.1 tok/s | 4.8 tok/s por flujo |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,89 GB de pesos; en Mac de 64 GB con 51,8 GB usables se alcanzan 512K de contexto con 1 petición (KV BF16), 178K con 4 peticiones y 86K con 8 peticiones.
- KV cache: 57.344 B/token en BF16 (medido en RTX PRO 6000) más 90,8 MB de estado de atención lineal por petición; `--kv-bits 8` reduce a la mitad el crecimiento del KV.
- GPU recomendadas: Apple Silicon (M5 Pro 64 GB medido); la variante NVFP4 hermana requiere GPU NVIDIA CUDA con 24 GB+ de VRAM para BF16 decodificado.
- Cabe en GPU de consumo: sí, en Apple Silicon de 64 GB de memoria unificada; no está pensado para GPUs NVIDIA de consumo en esta build MLX.
- Opciones de despliegue: MLX con `tools/serve.py` (servidor compatible con OpenAI); la variante NVFP4 usa `transformers` + `load_nvfp4.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 8,1 tok/s en 1 flujo, 25,9 tok/s agregados en 4 flujos y 38,1 tok/s en 8 flujos en M5 Pro 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-NVFP4-MLX (esta build) | 9B (3.119.461.248 en metadatos) | 512K (YaRN) | 43,0% base / 62,0% Arete | Apache 2.0 | Hugging Face, MLX |
| SenseNova-Loop-9B-NVFP4 (hermana NVIDIA) | 9B | 512K | 43,0% base / 62,0% Arete | Apache 2.0 | Hugging Face, CUDA |
| SenseNova-Loop-9B (base BF16) | 9B | 262K nativo (512K YaRN) | No disponible | Apache 2.0 | Hugging Face |
| SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX (hermana) | 9B | 512K | 62,0% | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el dataset de entrenamiento listado (fineweb-edu) puede introducir sesgos propios de corpus web filtrado.
- Riesgo de alucinación: no cuantificado; el NLL de WikiText (2,7560) es ligeramente inferior a la referencia BF16 (2,8198), pero no hay evaluación de factualidad específica.
- Limitaciones de idioma: solo inglés según los metadatos; no se garantiza rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda aceptar los términos del modelo base `sensenova/SenseNova-Loop-9B` si aplica.
- Caveat de producción: las evaluaciones de rechazo y MMLU provienen de la build NVFP4 de origen y no se re-ejecutaron en MLX; la build base QAD mantiene altas tasas de rechazo (60/100 benignos rechazados), lo que puede afectar a aplicaciones conversacionales.
- La velocidad de 8,1 tok/s en un flujo es limitada para aplicaciones interactivas en tiempo real; el throughput agregado requiere lotes.
- El contexto máximo de 512K solo es alcanzable con 1 petición y KV BF16; con 8 peticiones baja a 86K.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4-MLX
- Build hermana NVFP4: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Variante abliterated NVFP4: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-NVFP4
- Variante abliterated + Arete NVFP4: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4
- Variante abliterated + Arete MLX: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX
- Dataset de evaluación Propaganda (base): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-NVFP4
- Dataset de evaluación Propaganda (abliterated): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-NVFP4
- Dataset de evaluación Propaganda (abliterated + Arete): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-arete-NVFP4
