# ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo WarCollarIndustries/Nanbeige4.3-3B-Chiseled, una variante ajustada del modelo base Nanbeige/Nanbeige4.3-3B. La cuantización la publica ggufvault con su metodología i1 (iMatrix), orientada a reducir el tamaño de los pesos manteniendo la calidad mediante protección de tensores críticos (embeddings y salida en Q8_0) y calibración multi-dominio.

El modelo base tiene 4,17 mil millones de parámetros, arquitectura NanbeigeForCausalLM y una ventana de contexto máxima de 524.288 tokens, con soporte de inglés y chino. La variante Chiseled está optimizada para razonamiento eficiente: según las cifras publicadas por el autor, mejora la precisión en 2,63 puntos porcentuales sobre el base y reduce un 33,4 % los tokens por respuesta correcta en un conjunto combinado de 2.691 ítems.

Es relevante porque ofrece capacidades de razonamiento, código, matemáticas y uso de herramientas en un modelo de 4B que cabe en GPUs de consumo, con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M listas para llama.cpp, Ollama y LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal) |
| Parámetros totales | 4.169.800.704 (4,17B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con versiones originales en safetensors en el modelo base) |

Datos adicionales: plantilla de chat ChatML (Qwen / thinking-ready), compatible con `--jinja`; configuración de muestreo por defecto `temperature=0.6`, `top_p=0.95`, `top_k=20`; tamaño del repositorio 8,3 GB; descargas 710.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estándar (NanbeigeForCausalLM) de 4,17B parámetros, sin mezcla de expertos. El modelo deriva de Nanbeige/Nanbeige4.3-3B y pasa por un ajuste posterior que da lugar a la variante Chiseled de WarCollarIndustries, orientada a eficiencia en razonamiento (menos tokens de cadena de pensamiento, menos fallos por límite de tokens y mayor tasa de respuestas correctas por token). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base en la información proporcionada.

La cuantización de este repositorio emplea el método i1-GGUF de ggufvault: cuantizaciones no lineales IQ* con protección de tensores críticos (perfil `sota_protect`, embeddings y capa de salida en Q8_0) y calibración con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, código y chain-of-thought). La composición de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se ha publicado información sobre RLHF, DPO u otras técnicas de alineación en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think) y cadena de pensamiento.
- Generación y comprensión de código; el modelo base obtiene 92,7 % en HumanEval según cifras del autor.
- Matemáticas y problemas de competición (AIME, MATH-500, GSM8K en calibración).
- Soporte de tool calling / function calling, indicado por la calibración y las etiquetas `agentic`.
- Razonamiento multi-paso y uso en agentes (etiquetas `agentic`, evaluación en repos multi-turno).
- Capacidades multilingües limitadas a inglés y chino.
- Eficiencia de razonamiento: reducción de tokens por respuesta correcta y de fallos por límite de tokens respecto al modelo base.
- No se indica soporte de visión ni audio.

## Casos de uso

- Asistentes de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para generar y revisar código, con 92,7 % en HumanEval y cuantizaciones que caben en GPUs de consumo.
- Agentes de razonamiento multi-paso: la ventana de 512K tokens y el soporte de tool calling permiten mantener contexto de repositorios o conversaciones largas en tareas agénticas.
- Atención al cliente en inglés y chino: la plantilla ChatML y el entrenamiento conversacional permiten gestionar diálogos multi-turno con contexto extenso.
- Resolución de problemas matemáticos y científicos: el modelo base alcanza 90 % en AIME y 73,23 % en GPQA Diamond (16K) según el autor, adecuado para asistencia educativa o análisis técnico.
- Procesamiento de documentos largos: con 524.288 tokens de contexto puede resumir o consultar manuales, contratos o bases de código extensas en una sola pasada.
- Despliegue en estaciones de trabajo sin GPU dedicada: las versiones IQ3_M e IQ4_XS permiten ejecutar el modelo en CPU con llama.cpp u Ollama para prototipado y pruebas.
- Evaluación de instrucciones y cumplimiento de formatos: 84 % en IFEval según el autor, útil para generar salidas estructuradas o JSON en pipelines automatizados.

## Benchmarks y rendimiento

Cifras publicadas por el autor del modelo base (FP16, antes de cuantizar). No hay benchmarks específicos de las cuantizaciones GGUF en la información disponible.

| Benchmark | Base | Chiseled (FP16) | Ahorro de tokens |
|---|---:|---:|---:|
| HumanEval (164) | 91,5 % | 92,7 % | -28,6 % |
| ARC-Challenge (319) | 94,4 % | 95,9 % | -40,2 % |
| MMLU-Pro (200) | 67,0 % | 70,0 % | -36,6 % |
| BBH (200) | 84,5 % | 87,5 % | -49,3 % |
| IFEval (200) | 75,0 % | 84,0 % | -28,1 % |
| TruthfulQA (200) | 77,0 % | 76,5 % | -38,1 % |
| AIME (60) | 85,0 % | 90,0 % | -10,9 % |
| ML Single-Turn Hard (102) | 45,1 % | 53,9 % | -21,8 % |
| Multi-Turn Hard ML Repos (22) | 31,8 % | 59,1 % | tasa de acierto 1,86x |
| GPQA Diamond 16K (198) | 71,72 % | 73,23 % | -20,2 % TPC |

Agregados: 5-Suite Combined (2.691 ítems) pasa de 82,65 % a 85,28 % (+2,63 pp); fallos por límite de tokens bajan un 51,5 %; tokens por respuesta correcta bajan un 33,4 % (2.155,7 frente a 3.237,6).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB en IQ3_M, 3-3,5 GB en IQ4_XS y 3,5-4 GB en IQ4_NL (sin contar overhead de contexto KV, que crece con la ventana de 512K).
- GPU recomendadas: modelos de 8 GB o más (RTX 3060/4060/4070/4090) para cuantizaciones IQ4; para contexto muy largo conviene 16-24 GB (RTX 4090, A10, L4) por el coste del KV cache.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6-8 GB o más usando IQ4_NL o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled (este, cuantizado) | 4,17B | 512K | apache-2.0 | GGUF en Hugging Face |
| Nanbeige4.3-3B (base) | ~3B (nombre comercial) | no disponible | no disponible | Hugging Face |
| Qwen2.5-3B | ~3B | 32K (versión base) | Apache 2.0 | Hugging Face, GGUF |
| Llama 3.2 3B | ~3B | 128K | Llama 3.2 Community License | Hugging Face, GGUF |

La ventaja principal de este modelo frente a alternativas de tamaño similar es la ventana de 512K tokens y el ajuste Chiseled orientado a eficiencia de razonamiento. No hay datos comparativos de benchmarks entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 4B; TruthfulQA se mantiene en 76,5 %, sin mejora respecto al base.
- La ventana de 512K implica un coste de memoria KV elevado; en GPUs de consumo habrá que limitar el contexto efectivo.
- Las cifras de benchmarks provienen del autor del modelo base y no han sido verificadas de forma independiente; las cuantizaciones IQ* pueden degradar ligeramente la precisión frente a FP16.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Nanbeige4.3-3B por si imponen restricciones adicionales.
- El repositorio tiene pocas descargas (710) y ningún like; la validación comunitaria es escasa.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Modelo base Chiseled: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Nanbeige4.3-3B-Chiseled-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
