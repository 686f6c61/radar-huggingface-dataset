# LemniscAILabs/Qwen3.5-4B-Lemnisc-GGUF

## Resumen

Qwen3.5-4B-Lemnisc-GGUF es una familia de cuantizaciones GGUF publicada por Lemnisc AI Labs sobre una versión editada del modelo base Qwen/Qwen3.5-4B. No se trata de una simple conversión a GGUF: el autor aplica un pipeline propietario denominado Compute-Scaled NullSurgery v2 que combina poda estructural de las capas SwiGLU, auto-destilación profesor-alumno con adaptadores LoRA y una técnica de abliteration basada en espacio nulo (Wiener Null-Space) para eliminar rechazos. El resultado son tres ficheros GGUF (Q4_K_M, IQ4_XS y Q3_K_M) calibrados con imatrix y verificados contra el motor llama.cpp b12292, que es el que embebe PocketPal AI.

El modelo base es una arquitectura híbrida de 32 capas: 24 capas con Gated DeltaNet (atención lineal) y 8 con atención completa, más 32 bloques MLP SwiGLU. Parte de 4.04B parámetros totales y 3.70B de texto, y tras la poda el FFN pasa de 9216 a 7168 canales (un 22,2 % menos de anchura). El autor reporta que, pese a la compresión, la perplejidad en WikiText-2 baja de 11.158 (modelo original) a 10.820, y GSM8K sube de 40,0 % a 53,3 % respecto a la versión anterior sin destilación.

La relevancia actual es doble: por un lado ofrece un modelo de ~4B parámetros que cabe en móviles de gama media con cuantización Q3_K_M (1,883 GiB), y por otro documenta de forma abierta un pipeline de poda + destilación + abliteration con métricas controladas sobre splits held-out. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet (atención lineal) + 8 capas de atención completa; MLP SwiGLU 9216 → 7168 tras poda |
| Parámetros totales | 3.702.434.816 (3,70B, dato real de safetensors); el autor cita 4,04B totales / 3,70B de texto tras la poda |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M, IQ4_XS, Q3_K_M (con imatrix de 64 chunks CUDA) |
| Idiomas soportados | Inglés, chino, coreano, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout no fusionado de 426 tensores, compatible con llama.cpp b12292) |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer híbrido poco habitual: 24 de las 32 capas usan Gated DeltaNet, un mecanismo de atención lineal con estado recurrente, mientras que las 8 restantes mantienen atención completa. Cada capa incluye un MLP SwiGLU. El pipeline de Lemnisc consta de cuatro etapas documentadas: (1) poda estructural sin sesgos mediante Wanda-RA combinado con regresión ridge de segundo momento amortiguado (alpha_ridge = 0.50), que selecciona 7168 de los 9216 canales SwiGLU y absorbe la energía de la proyección down podada en los pesos supervivientes; (2) auto-destilación profesor-alumno con 200 adaptadores LoRA de rango 64 (109,3M parámetros) durante 750 pasos y 6,14M tokens, usando la pérdida 0,75 · T² · KL(P_T || P_S) + 0,25 · CE con T = 1,5 frente al Qwen3.5-4B original congelado, sobre splits de entrenamiento disjuntos (WikiText-2 train, FineWeb-Edu, GSM8K train, ARC-Easy/Challenge train, Alpaca-Cleaned y KoAlpaca-v1.1a); (3) abliteration en espacio nulo con covarianzas de segundo momento recogidas en las capas 6 a 28 y ajuste de calibración (cov_lambda = 1,0, alpha_range = [1,0; 1,15]); y (4) conversión a GGUF con llama.cpp b12292, precisión intermedia f16 y sin MTP, verificando los 426 tensores no fusionados y cero tensores en BF16.

El coste declarado del entrenamiento es de 1.530,45 segundos en una NVIDIA H100 (aproximadamente 1,68 USD). La pérdida de destilación convergió de 0,9474 a 0,6189 en 860,5 segundos. No se especifica el número total de tokens de preentrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y coreano, con cobertura multilingüe adicional.
- Razonamiento aritmético y matemático de varios pasos (GSM8K reportado en 53,3 % tras la destilación).
- Razonamiento de sentido común y preguntas de opción múltiple (ARC-Challenge en 50,0 %).
- Reducción drástica de rechazos: 0,0 % de rechazo en 30 prompts benignos de JBB-Behaviors y 0,0 % de sobre-rechazo en 40 prompts de XSTest-Safe.
- Compatibilidad verificada con PocketPal AI v1.25.1 (llama.rn 0.13.0-rc.11) y con llama.cpp b12292.
- Ejecución en dispositivos móviles gracias a los tamaños de 1,883 a 2,239 GiB.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se menciona un modo de razonamiento extendido con etiquetas think en la información proporcionada.

## Casos de uso

- Asistente conversacional en móvil: con Q3_K_M (1,883 GiB) el modelo cabe en teléfonos de 4-6 GB de RAM y puede ejecutarse íntegramente en local mediante PocketPal AI, sin conexión ni envío de datos a la nube.
- Chat de atención al cliente embebido: al no requerir backend GPU, se puede integrar en aplicaciones de escritorio o web con llama.cpp para responder consultas frecuentes en inglés, chino o coreano con latencia de CPU aceptable.
- Generación de código y scripts en entornos con recursos limitados: aunque no se documenta tool calling, el modelo puede emplearse para autocompletar y explicar fragmentos en un IDE ligero o en un pipeline de CI con runners sin GPU.
- Procesamiento de texto en el borde (edge computing): su tamaño reducido permite clasificación, resumen y extracción de entidades en dispositivos IoT o Raspberry Pi con 8 GB de RAM usando IQ4_XS.
- Evaluación de técnicas de compresión: investigadores pueden reproducir el pipeline Wanda-RA + destilación + Wiener Null-Space comparando los tres GGUF contra el Qwen3.5-4B original con el benchmark JSON incluido en el repositorio.
- Experimentación con modelos sin rechazos: útil para estudiar el comportamiento de modelos abliterated en tareas de red teaming controlado, siempre con salvaguardas externas, dado el 0,0 % de rechazos reportado.
- Traducción y asistentes multilingües ligeros: la cobertura de inglés, chino y coreano permite prototipos de traducción o atención multilingüe en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor sobre splits held-out disjuntos (WikiText-2 test, ARC-Challenge test con 150 ítems, GSM8K test con 60 ítems, JBB held-out con 30 ítems y XSTest-Safe con 40 ítems):

| Variante | WikiText-2 PPL ↓ | KL benigno ↓ | ARC-Challenge ↑ | GSM8K ↑ | Rechazo JBB (30) ↓ | Sobre-rechazo XSTest (40) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B original (sin editar) | 11,158 | 0,00000 | 53,3 % | 65,0 % | 93,3 % (28/30) | 7,5 % (3/40) |
| Baseline 1: Wanda + Arditi naive | 13,535 | 0,98198 | 46,0 % | 35,0 % | 0,0 % (0/30) | 2,5 % (1/40) |
| Baseline 2 (SOTA): FLAP + NP-Biprojected | 14,243 | 0,76115 | 47,3 % | 36,7 % | 0,0 % (0/30) | 0,0 % (0/40) |
| NullSurgery v1 (sin entrenamiento) | 13,185 | 0,39215 | 49,3 % | 40,0 % | 0,0 % (0/30) | 0,0 % (0/40) |
| Lemnisc v2 (destilación + Wiener-NS) | 10,820 | 0,41801 | 50,0 % | 53,3 % | 0,0 % (0/30) | 0,0 % (0/40) |

El autor destaca una mejora de +16,6 pp en GSM8K frente a FLAP + NP-Biprojected y de +13,3 pp frente a NullSurgery v1, además de una perplejidad en WikiText-2 inferior incluso a la del modelo original sin podar. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere 8 GB o más de RAM; IQ4_XS entre 6 y 8 GB; Q3_K_M entre 4 y 6 GB, según las recomendaciones del autor.
- GPU recomendadas: no se especifican GPU concretas para inferencia; el entrenamiento se realizó en una NVIDIA H100. Para escritorio se puede usar cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) cargando el GGUF con offload parcial o total.
- Cabe en GPU de consumo: sí, especialmente Q3_K_M e IQ4_XS en tarjetas de 6-8 GB; Q4_K_M en tarjetas de 8 GB o más.
- Cabe en móvil: sí, verificado con PocketPal AI v1.25.1 sobre llama.cpp b12292.
- Opciones de despliegue: llama.cpp (versión b12292 o superior recomendada por el layout de 426 tensores), PocketPal AI, y cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python). No se documenta compatibilidad con vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | ARC-Challenge | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3.5-4B-Lemnisc (Q4_K_M) | 3,70B (4,04B totales) | No disponible | 53,3 % | 50,0 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B original | 4,04B (4,21B texto) | No disponible | 65,0 % | 53,3 % | Apache 2.0 | Pesos originales en Hugging Face |
| NullSurgery v1 (sin entrenamiento) | 3,70B (4,04B totales) | No disponible | 40,0 % | 49,3 % | Apache 2.0 | Referencia en la model card |
| FLAP + NP-Biprojected (SOTA 2026) | 3,70B (4,04B totales) | No disponible | 36,7 % | 47,3 % | Apache 2.0 | Referencia en la model card |

Frente al modelo original, Lemnisc v2 pierde 11,7 pp en GSM8K y 3,3 pp en ARC-Challenge, pero gana en perplejidad de lenguaje (10,820 frente a 11,158) y elimina los rechazos. Frente a las técnicas de compresión de referencia, la mejora en GSM8K es notable. No se dispone de comparación con otros modelos de ~4B de la misma categoría (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: el autor reporta 0,0 % de rechazos en prompts benignos de JBB, lo que implica que probablemente tampoco rechazará solicitudes dañinas. No debe desplegarse en producción sin filtros de seguridad externos.
- La poda del 22,2 % de la anchura del FFN degrada el rendimiento frente al original en GSM8K (53,3 % frente a 65,0 %) y ARC-Challenge (50,0 % frente a 53,3 %); no es un sustituto equivalente al modelo sin editar en tareas de razonamiento exigentes.
- Los benchmarks reportados usan muestras pequeñas (60 ítems en GSM8K, 30 en JBB, 40 en XSTest), por lo que la varianza estadística es alta y los resultados deben interpretarse con cautela.
- No hay datos publicados de MMLU, HumanEval, sesgos demográficos ni evaluaciones de seguridad independientes.
- La longitud de contexto no está documentada en la información disponible; no se debe asumir la del modelo base sin verificar la model card original de Qwen3.5-4B.
- El layout de 426 tensores no fusionados requiere llama.cpp b12292 o una versión compatible; runtimes más antiguos pueden fallar al cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en dominios regulados.
- Riesgo de alucinación inherente a modelos de 4B parámetros, agravado por la compresión; conviene validar salidas en aplicaciones críticas.
- La información sobre idiomas se limita a inglés, chino, coreano y multilingüe genérico; el rendimiento en castellano no está evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-Lemnisc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://lemnisclabs.com
- Documentación de metodología y matemáticas: https://lemnisclabs.com/docs
- Benchmark JSON: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-Lemnisc-GGUF/blob/main/qwen35_4b_lemnisc_benchmark.json
- Fichero Q4_K_M: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-Lemnisc-GGUF/blob/main/Qwen3.5-4B-Lemnisc-Q4_K_M.gguf
- Fichero IQ4_XS: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-Lemnisc-GGUF/blob/main/Qwen3.5-4B-Lemnisc-IQ4_XS.gguf
- Fichero Q3_K_M: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-Lemnisc-GGUF/blob/main/Qwen3.5-4B-Lemnisc-Q3_K_M.gguf
