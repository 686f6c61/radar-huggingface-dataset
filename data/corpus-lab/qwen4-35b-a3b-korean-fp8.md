# Corpus-Lab/Qwen4-35B-A3B-Korean-FP8

## Resumen

Qwen4-35B-A3B-Korean-FP8 (también denominado Corpus-v2) es un ajuste fino del modelo Qwen/Qwen4-35B-A3B-FP8 desarrollado por Corpus-Lab. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con capacidades multimodales de imagen-texto, orientado a mejorar el rendimiento en coreano sin degradar las capacidades originales de matemáticas, código y llamada a herramientas del modelo base. El ajuste se centra en tres frentes: comprensión lectora en coreano, extracción precisa de fragmentos y supresión de caracteres extranjeros no intencionados (hanzi simplificado, kana, cirílico).

El modelo parte del checkpoint oficial de Qwen con actualización MTP del 7 de diciembre de 2026 (revisión aeea6b3) y aplica un ajuste LoRA de dos etapas (rank 32, alpha 64) sobre únicamente 190 módulos de proyección lineal BF16 en las 40 capas del decodificador, lo que representa 22,6 millones de parámetros entrenables sobre un total de 56.823 millones (0,0404%). El resto de pesos, incluidos los expertos enrutados en FP8 y las tablas de embedding por capa, se preserva bit a bit respecto al original.

La relevancia de este modelo radica en que demuestra que un ajuste fino quirúrgico sobre un porcentaje mínimo de pesos puede producir mejoras medibles en benchmarks oficiales coreanos (KorQuAD, Belebele, KMMLU) manteniendo intacta la estructura de cuantización FP8 del modelo base, lo que facilita su despliegue en infraestructura NVIDIA con vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención lineal y completa, multimodal imagen-texto, base Qwen4 |
| Parametros totales | 56.823.261.843 (56,82 mil millones) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn con escalas de bloque 128×128 float32); versión GGUF disponible en repositorio hermano (Q4_K_M, Q2_K) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B, que combina capas de atención completa (10 capas) con capas de atención lineal (30 capas), sumando 40 capas de decodificador. Incluye un codificador visual (model.visual.*) para entrada de imágenes, un cabezal de predicción multi-token (MTP) actualizado en la revisión del 7 de diciembre, y tablas de embedding por capa (PLE) en FP8. Los expertos enrutados mantienen su cuantización FP8 original con escalas de bloque de 128×128 en float32, sin recuantización.

El entrenamiento consistió en un ajuste LoRA de dos etapas sobre 190 módulos BF16: proyecciones de atención completa (q, k, v, o) en 10 capas, proyección de salida de atención lineal en 30 capas y proyecciones de expertos compartidos (gate, up, down) en 40 capas. Se empleó una combinación de SFT y ORPO para corregir la distribución de probabilidad hacia sintaxis coreana y límites de frase precisos. Los pesos ajustados se fusionaron en float32 y se redondearon a bfloat16, con reproducibilidad bit a bit verificada en NVIDIA GB10 usando precisión de matmul alta. No se especifica el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Comprensión lectora en coreano mejorada: KorQuAD 1.0 EM del 70,09% y Belebele 4 opciones del 89,69%.
- Extracción precisa de fragmentos (span extraction) con límites de frase exactos.
- Conocimiento especializado coreano (KMMLU): 50,0-50,3% en 400 preguntas.
- Capacidades multimodales imagen-texto heredadas del modelo base (codificador visual intacto).
- Matemáticas y código preservados del modelo original (sin degradación reportada).
- Llamada a herramientas (tool calling) y function calling.
- Supresión de caracteres extranjeros no intencionados: reducción del 84% en fugas de hanzi fuera de paréntesis en textos largos de alto riesgo.
- Modo de pensamiento (etiquetas think) heredado del modelo base.
- Soporte de despliegue en vLLM y SGLang con FP8 nativo.

## Casos de uso

- Atención al cliente en coreano: el modelo gestiona conversaciones multi-turno con comprensión lectora mejorada (Belebele +11,14 puntos), adecuado para sistemas de soporte que requieren respuestas precisas sobre documentación en coreano.
- Extracción de respuestas en sistemas RAG: con KorQuAD EM del 70,09% y F1 del 88,14, es adecuado para pipelines de pregunta-respuesta sobre documentos coreanos donde se necesita identificar el fragmento exacto.
- Generación de código en producción: mantiene las capacidades de código y tool calling del modelo base, integrándose en pipelines de CI/CD y asistentes de programación sin degradación por el ajuste coreano.
- Procesamiento de documentos con imágenes: al conservar el codificador visual, puede procesar formularios, capturas o documentos escaneados combinando texto e imagen.
- Agentes multi-paso en coreano: soporta razonamiento multi-step y llamada a herramientas, útil para automatización de flujos que requieren consultas a APIs y razonamiento intermedio.
- Construcción de datasets y corpus: con el arnés de post-corrección opcional (harness/), puede emplearse en pipelines por lotes donde no se tolera ni un carácter extranjero, reduciendo la tasa de fuga de 6.120 a 968-985 caracteres en textos de alto riesgo.
- Despliegue en DGX Spark o servidores con GPU Blackwell: el formato FP8 nativo permite servir el modelo en NVIDIA DGX Spark (128 GB), H100/H200 o RTX PRO 6000 sin conversión adicional.

## Benchmarks y rendimiento

Resultados medidos en NVIDIA DGX Spark GB10 con contenedor vLLM/vllm-openai:qwen4, comparando modelo oficial, experimento interno v1 y Korean-FP8 v2:

| Evaluación (muestras) | Oficial | v1 (interno) | Korean-FP8 v2 | v2 + harness |
|---|---|---|---|---|
| KorQuAD 1.0 dev EM / F1 (5.774) | 67,44% / 86,06 | no medido | 70,09% / 88,14 | 70,09% / 88,14 |
| KorQuAD 1.0 dev muestra EM / F1 (255) | 68,63% / 87,49 | 63,14% / 85,34 | 70,59-70,98% / 89,30-89,55 | 70,59-70,98% / 89,30-89,55 |
| Belebele coreano 4 opciones (359) | 78,55% (282/359) | 91,64% (329/359) | 89,69% (322/359) | 89,69% (322/359) |
| KMMLU conocimiento coreano (400) | 46,0% | no medido | 50,0-50,3% | no disponible |
| Fuga de caracteres extranjeros en 24 textos largos (menor es mejor) | 16/24 | 4/24 | 8-12/24 | no disponible |
| Fuga de hanzi fuera de paréntesis en 130 textos de alto riesgo | 6.120 caracteres | no medido | 968-985 caracteres (-84%) | no disponible |

No se han publicado resultados de benchmarks de visión ni de matemáticas/código en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 57 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB.
- GPU recomendadas: NVIDIA DGX Spark (128 GB), H100, H200, RTX PRO 6000 (80-96 GB), o 2× RTX 5090 / L40S con tensor parallelism 2.
- No cabe en GPU de consumo individual de 24-32 GB en formato FP8; para RTX 3090/4090/5090 o configuraciones híbridas de 8-16 GB + 32 GB RAM se debe usar la versión GGUF (Q4_K_M, Q2_K) del repositorio hermano.
- Mac con memoria unificada de 32 GB o más: usar GGUF con LM Studio, Ollama o llama.cpp.
- Opciones de despliegue: vLLM y SGLang con soporte FP8 nativo; llama.cpp/Ollama solo para la variante GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-FP8 | 56,82B totales, 3B activos | no disponible | Apache 2.0 | vLLM, SGLang (FP8) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,82B totales, 3B activos | no disponible | Apache 2.0 | vLLM, SGLang (FP8) |
| Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF | 56,82B totales | no disponible | Apache 2.0 | llama.cpp, Ollama, LM Studio |

El modelo base oficial sirve como referencia directa: mismo tamaño y arquitectura, pero sin las mejoras en coreano (KorQuAD EM 67,44% frente a 70,09%). La variante GGUF del mismo autor ofrece el mismo ajuste en formato cuantizado para hardware de consumo. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se limita a coreano e inglés; el rendimiento en otros idiomas no está evaluado y puede degradarse respecto al modelo base.
- No se han publicado benchmarks de visión, matemáticas ni código tras el ajuste; aunque el autor afirma que se preservan, no hay mediciones que lo confirmen.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se reportan medidas específicas de mitigación.
- La supresión de caracteres extranjeros no es total: en textos largos de alto riesgo persisten 968-985 caracteres de hanzi fuera de paréntesis, lo que puede requerir el arnés de post-corrección en entornos estrictos.
- El arnés de post-corrección no es compatible con streaming en tiempo real; solo aplica a pipelines por lotes no interactivos.
- La licencia Apache 2.0 permite uso comercial, pero se debe incluir el aviso de modificaciones (MODIFICATIONS.md) conforme al artículo 4(b) de la licencia.
- El formato FP8 requiere GPU NVIDIA con soporte nativo; no es desplegable en hardware sin FP8.
- No se especifica la longitud de contexto soportada, lo que impide evaluar su idoneidad para tareas de contexto muy largo.
- El modelo base tiene fecha de creación futura (2026-12-07) según los metadatos, lo que puede indicar que la información disponible es preliminar o presenta inconsistencias en las fechas.

## Enlaces

- Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio GGUF hermano: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Revisión del modelo base (MTP): aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c
- Script de fusión LoRA: training/merge_lora_to_fp8.py (incluido en el repositorio)
- Script de reproducción de benchmarks: eval/reproduce_benchmarks.py (incluido en el repositorio)
- Aviso de modificaciones: MODIFICATIONS.md (incluido en el repositorio)
