# Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit

## Resumen

Qwen4-35B-A3B-Korean-v2-Splash-4bit es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por Corpus-Lab y publicado bajo licencia Apache 2.0. Está especializado en tareas de extracción de evidencia documental en coreano, cumplimiento estricto de reservas designadas y trazabilidad de historiales de revisión, orientado a un uso profesional en documentos. El modelo se distribuye en formato MLX cuantizado a 4 bits (MXFP4) y está optimizado para Apple Silicon, con un harness de ejecución incluido que expone una API compatible con OpenAI en un único puerto.

La arquitectura es de tipo MoE (mixture of experts) heredada del modelo base, con un total de 35B parámetros y 3B activos, y una ventana de contexto operativa de 32.768 tokens según la configuración por defecto del harness. El ajuste se realizó en dos etapas (SFT y DPO) sobre un adaptador LoRA de 390 módulos y 46,4 millones de parámetros, con 1.479 pares y 93 pasos de entrenamiento, seguido de una fusión en precisión BF16.

Su relevancia actual radica en que combina un ajuste especializado en coreano con un empaquetado listo para producción: incluye un servidor proxy compatible con OpenAI, scripts de ejecución de una línea, pruebas de seguridad y regresión, y decodificación especulativa mediante DFlash 2, lo que permite alcanzar velocidades de streaming de 122,81 tok/s en un Mac Studio M4 Max. No obstante, el propio autor lo etiqueta como experimental y recomienda usarlo solo en tareas documentales, manteniendo el modelo original para código y ensayos libres.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tipo qwen4_moe |
| Parámetros totales | 35B (35.000 millones, según nombre del modelo) |
| Parámetros activos | 3B (3.000 millones, según nombre del modelo) |
| Longitud de contexto | 32.768 tokens (configuración por defecto del harness) |
| Tipos de cuantización | 4-bit MXFP4 (MLX); el repositorio incluye variantes GGUF Q4_K_M, Basalt MXFP8+NVFP4 y Splash MLX 8-bit |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato nativo de Apple Silicon) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos. El ajuste fino se realizó sobre este modelo base en dos etapas: primero una etapa de SFT (supervised fine-tuning) y después una etapa de DPO (direct preference optimization). El adaptador LoRA utilizado consta de 390 módulos y 46,4 millones de parámetros, entrenado con 1.479 pares y 93 pasos, tras lo cual se fusionó en precisión BF16. El objetivo del ajuste es especializar el modelo en extracción de evidencia documental en coreano, cumplimiento de reservas designadas y seguimiento de historiales de revisión.

La innovación técnica destacable es la integración de decodificación especulativa mediante DFlash 2 (modelo drafter externo `incoai/Qwen4-35B-A3B-DFlash2`, revisión `c5a91526`), que permite alcanzar entre 5,0 y 6,8 tokens por ciclo en tareas de generación de JSON. El repositorio incluye un harness de ejecución (`splash_ko_serve.py` v4.6) que añade un proxy compatible con OpenAI, fijación de temperatura 0 por defecto en el perfil documental, endurecimiento de seguridad y una guarda opcional de higiene para prosa coreana. No se han publicado detalles sobre la composición exacta del dataset de entrenamiento ni sobre el número total de tokens utilizados.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Extracción de evidencia documental con citas verbatim y cumplimiento de reservas designadas.
- Trazabilidad de historiales de revisión y rollback de versiones documentales.
- Generación de JSON estructurado para extracción de campos documentales.
- Capacidades de imagen a texto (pipeline `image-text-to-text`), aunque el autor indica que la visión está integrada en la variante Basalt y no se detalla su disponibilidad en esta variante MLX 4-bit.
- Soporte de decodificación especulativa mediante DFlash 2 para acelerar la inferencia.
- Servidor compatible con OpenAI API incluido en el repositorio, con perfiles de ejecución (`document`, `writing`).
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Extracción de evidencia documental en coreano: el modelo está ajustado para citar verbatim fragmentos de documentos y cumplir reservas designadas, con una tasa de coincidencia verbatim del 99,44% en la evaluación interna, lo que lo hace adecuado para tareas de auditoría y verificación documental.
- Seguimiento de historiales de revisión: con una precisión del 100% en la evaluación interna de revisiones y rollback, puede utilizarse para reconstruir cambios en documentos versionados y detectar valores obsoletos.
- Generación de JSON estructurado para pipelines documentales: el harness fija temperatura 0 por defecto en el perfil `document`, lo que facilita la extracción determinista de campos en flujos de procesamiento automatizado.
- Atención al cliente o asistencia documental en coreano: con 32.768 tokens de contexto y soporte multi-turno conversacional, puede gestionar consultas sobre documentos extensos en un entorno de Apple Silicon.
- Procesamiento de documentos en local para entornos con requisitos de privacidad: al ejecutarse en Apple Silicon con MLX y un harness offline (`QWEN4_OFFLINE=1`), permite desplegar el modelo sin conexión a servicios externos.
- Evaluación de calidad documental: las métricas internas de KorQuAD (EM 80,94 / F1 93,23) y Belebele (89,0% en modo libre) lo hacen útil como base para tareas de comprensión lectora en coreano dentro de un flujo de validación.
- Aceleración de inferencia en Mac Studio: con DFlash 2 y cuantización 4-bit, alcanza 122,81 tok/s en streaming de prosa coreana y picos de 362,8 tok/s en JSON, adecuado para prototipado rápido en hardware Apple.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación interna del autor sobre el mismo peso BF16 `Step D-93` en formato GGUF Q4_K_M, no de mediciones directas sobre este artefacto MLX 4-bit. Se presentan como referencia de la línea de desarrollo.

| Benchmark / métrica | Modelo original Q4 | Temporada 1 (imatrix) | Temporada 2 (Step D-93) |
|---|---:|---:|---:|
| H1 Verbatim (coincidencia literal) | 95,56% | 96,11% | 99,44% (179/180) |
| H1 Full (JSON documental) | 61,67% | 71,67% | 78,33% (47/60) |
| H5 Revision (historial de revisiones) | 92,5% | 95,0% | 100,0% (40/40) |
| H2 strict (reservas designadas) | 17,5% | 100,0% | 100,0% (40/40) |
| H3 (restricciones de relación / enlace de entidades) | 100,0% / 92,5% | 95,0% / 93,75% | 100,0% / 85,0% |
| KorQuAD (EM / F1, subconjunto 278) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 |
| Belebele (libre / forzado, subconjunto 200) | 87,0% / 77,5% | 87,5% / 86,5% | 89,0% / 87,5% |
| LongSum (reproducción factual / fundamentación numérica) | 24,07% / 83,33% | 25,00% / 80,56% | 32,41% / 91,67% |

Mediciones directas sobre este artefacto MLX 4-bit (Mac Studio M4 Max, Splash 1.8.0 + DFlash 2):

| Métrica | Valor |
|---|---|
| Tiempo de carga | 1,71 s |
| Streaming de prosa coreana (media) | 122,81 tok/s |
| TTFT | 0,074 s |
| Pico JSON H1 | 362,8 tok/s (5,0–6,8 tok/ciclo) |
| QA en vivo H1 / H2 / H5 / pureza de prosa | 4/4 · 3/3 · 3/3 · 4/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 30,4 GB y el formato MLX 4-bit pesa 28,31 GiB, por lo que se requiere al menos 48–64 GB de memoria unificada en Apple Silicon según el autor.
- GPU recomendadas: Apple Silicon con 48–64 GB de memoria unificada (Mac Studio M4 Max es el entorno medido). Para otras plataformas, el autor ofrece variantes: GGUF Q4_K_M para llama.cpp en Mac/Linux/Windows, Basalt MXFP8+NVFP4 para NVIDIA Blackwell (DGX Spark, RTX 5090, PRO 6000) y Splash MLX 8-bit para Apple Silicon de 96 GB o más.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con 48–64 GB de memoria unificada. No se indica compatibilidad con GPUs de consumo NVIDIA en esta variante concreta.
- Opciones de despliegue: MLX con el harness incluido (`splash_ko_serve.py` v4.6, `run.sh`), que expone una API compatible con OpenAI en `http://127.0.0.1:18480/v1`. Para otras plataformas, el autor remite a las variantes GGUF (llama.cpp) y Basalt.
- Latencia y throughput estimados: carga en 1,71 s, TTFT de 0,074 s, 122,81 tok/s en streaming de prosa coreana y hasta 362,8 tok/s en picos de JSON, medidos en Mac Studio M4 Max con DFlash 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-v2-Splash-4bit (este) | 35B totales / 3B activos | 32.768 tokens (por defecto) | Apache 2.0 | Hugging Face, MLX | Ajuste coreano documental, harness incluido, 4-bit MXFP4 |
| Qwen4-35B-A3B-Korean-v2-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M | Misma línea, formato universal para llama.cpp |
| Qwen4-35B-A3B-Korean-v2-Basalt | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face, Basalt | Misma línea, optimizado para NVIDIA Blackwell, incluye visión |
| Qwen4-35B-A3B-Korean-v2-Splash-8bit | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face, MLX | Misma línea, 8-bit, mayor calidad y 89,71 tok/s en M4 Max |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Hugging Face | Modelo base sin ajuste coreano documental |

## Limitaciones y advertencias

- El autor etiqueta el modelo como experimental y recomienda usarlo solo en tareas documentales; para ensayos libres recomienda la temporada 1 y para código el modelo original.
- Los conjuntos de evaluación sellados (Blind-v2.0, Blind-Hard-v2.1) no han sido abiertos ni medidos, por lo que no hay validación independiente de rendimiento general.
- El drafter DFlash 2 debe descargarse por separado y configurarse mediante la variable `QWEN4_DRAFT_MODEL`; sin él no se obtienen las velocidades de decodificación especulativa indicadas.
- Se ha observado un fallo de determinismo (`FAIL`) en repeticiones con `temp=0` cuando se reutiliza la caché de prefijo con `--kv-format int8`.
- La evaluación interna muestra una caída de 8,75 puntos porcentuales en el enlace de entidades (H3) respecto a la temporada 1, con un 85,0% frente al 93,75% anterior.
- El modelo solo declara soporte para coreano e inglés; no se ha evaluado su rendimiento en otros idiomas.
- No se detalla si la capacidad de visión está operativa en esta variante MLX 4-bit; el pipeline se declara `image-text-to-text`, pero la visión se menciona explícitamente en la variante Basalt.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre sesgos o alucinaciones en dominios distintos al documental coreano.
- No se han publicado datos sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Variante GGUF Q4_K_M: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Basalt MXFP8 + NVFP4: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2 (revisión `c5a9152602aa9af9165e518f1df3aa09688217fe`)
