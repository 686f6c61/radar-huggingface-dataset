# ClueyLabs/ferdowsi-9b-v1.1

## Resumen

Ferdowsi 9B v1.1 es un modelo de lenguaje multimodal (texto e imagen) especializado en persa (farsi) y entrenado por Cluey Labs mediante ajuste fino sobre Qwen/Qwen3.5-9B. Su objetivo es ofrecer un modelo de pesos abiertos competitivo en persa nativo, cubriendo conversación, razonamiento, traducción, conocimiento y llamada a herramientas, sin degradar las capacidades originales del modelo base en inglés.

La versión v1.1 amplía el entrenamiento con 2,26 veces más datos persa curados únicos (15,20 M de tokens únicos frente a 6,72 M en v1), incluyendo 4,18 veces más diálogos iraníes nativos. Según la model card, encabeza su suite pública persa de cuatro benchmarks con 69,51 puntos, por delante de Qwen3.5-9B original (69,25) y de modelos como Gemma-4-E4B o gpt-oss-20b, manteniendo los pesos de visión bit a bit idénticos al modelo base.

Con 9.653.104.368 parámetros, licencia Apache 2.0 y pesos en safetensors BF16, es relevante para desarrolladores que necesitan un modelo persa de calidad en producción con soporte de tool calling, modo de razonamiento y despliegue sencillo en vLLM, SGLang o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto + visión) |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (canónico); GGUF Q8_0 y Q4_K_M; MLX 8-bit y 4-bit |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de los pesos limpios de Qwen/Qwen3.5-9B, un transformer multimodal de tipo conditional generation que procesa texto e imagen. El ajuste fino se realizó sobre un esquema dual-mode de 33,55 M de tokens, de los cuales 24,43 M son tokens únicos, con 15,20 M de tokens persa curados únicos. El conjunto incluye 5,00 M de tokens de diálogos iraníes nativos repartidos en ocho dominios cotidianos (charla casual, argot y ta'arof, consejo práctico, razonamiento y memoria multi-turno), 1,73 M de tokens de cultura creativa y cambio de registro, 952 K de tokens de calibración de conocimiento persa (7.137 ítems) y 2,02 M de tokens de calibración de incertidumbre y premisas falsas (11.119 ítems).

El entrenamiento emplea preservación KL sobre cinco flujos del modelo original con un límite de 0,008 nats, lo que según el autor evita regresiones en las capacidades del modelo base. No se usaron salidas de modelos propietarios de frontera ni hubo fuga de benchmarks. Los 333 tensores de visión se mantienen bit a bit idénticos al modelo original. No se detalla en la información disponible si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en persa e inglés, con especial énfasis en registro coloquial iraní, argot y fórmulas de cortesía (ta'arof).
- Razonamiento y modo de pensamiento (etiquetas think) activable, con resultados de tool calling del 100 % en el conjunto Tool30 en modo thinking.
- Llamada a herramientas y funciones (tool calling) estructurado, con reducción del 60 % en llamadas no autorizadas por inyección de prompts.
- Capacidades multimodales de imagen a texto, heredadas íntegramente del modelo base.
- Generación de código: 137/164 en HumanEval-164, cuatro casos más que el modelo base.
- Traducción inglés-persa (WMT24++ en→fa_IR) con 48,70 chrF++ y sin contaminación de árabe.
- Conocimiento cultural persa: refranes contextuales (MasalBench) con 95,3 % de acierto.
- Calibración de incertidumbre y rechazo de premisas falsas, con reducción de alucinaciones.
- Soporte multi-turno con memoria conversacional en los ocho dominios evaluados.
- Compatible con endpoints y despliegue en vLLM y SGLang.

## Casos de uso

- Atención al cliente en persa: el modelo gestiona conversaciones multi-turno con registro coloquial y ta'arof, adecuado para soporte en empresas iraníes que necesitan respuestas naturales y no traducciones literales.
- Asistentes con llamada a herramientas: su 100 % en Tool30 en modo thinking y la reducción de llamadas no autorizadas lo hacen apto para agentes que consultan APIs o bases de datos en producción.
- Traducción inglés-persa de contenidos: con 48,70 chrF++ en WMT24++ y cero contaminación de árabe, sirve para localización de documentación, subtítulos o artículos.
- Procesamiento de documentos con imagen: al conservar los pesos de visión del modelo base, puede extraer texto de capturas, formularios o facturas en persa y responder preguntas sobre ellas.
- Generación y revisión de código en entornos bilingües: con 137/164 en HumanEval-164, es útil en pipelines de CI/CD que requieren comentarios o documentación en persa.
- Educación y conocimiento cultural: su 95,3 % en refranes contextuales y 94,87 % en conocimiento persa lo hacen adecuado para tutores o sistemas de preguntas y respuestas sobre cultura iraní.
- Moderación y detección de premisas falsas: la calibración de incertidumbre reduce alucinaciones, útil en sistemas de verificación de afirmaciones en persa.

## Benchmarks y rendimiento

| Benchmark | Ferdowsi 9B v1.1 | Qwen3.5-9B (Stock) | Ferdowsi 9B v1 | Otras referencias |
|---|---|---|---|---|
| Media pública 4 benchmarks | 69,51 | 69,25 | no disponible | Gemma-4-E4B: +4,42 pp por debajo; gpt-oss-20b: +11,15 pp por debajo |
| MasalBench (ACL '26, 1.700) | 95,3 % | no disponible | no disponible | Qwen4-35B-A3B: 93,1 % |
| PQuAD-test (F1 / EM) | no disponible en el extracto | no disponible | no disponible | no disponible |
| WMT24++ en→fa_IR (chrF++) | 48,70 | no disponible | no disponible | Qwen4-35B-A3B: 48,01 |
| Global-MMLU-fa CS (792) | 63,64 % | 63,64 % (regresión 0,00) | 60,23 % (+3,41 pp) | no disponible |
| HumanEval-164 | 137/164 | 133/164 (+4) | no disponible | no disponible |
| Tool30 (modo thinking) | 45/45 (100 %) | no disponible | 43/45 | no disponible |
| Preferencia ciega Conv150 vs Stock | 68,3 % (8/8 dominios) | referencia | no disponible | no disponible |
| Conocimiento persa held-out (409 MCQ) | 94,87 % | 88,26 % | 90,22 % | no disponible |
| Vision-30 | 30/30 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 19,3 GB de pesos, por lo que se recomienda un mínimo de 24 GB de VRAM para inferencia con margen de contexto.
- VRAM estimada en GGUF Q8_0: aproximadamente 10-11 GB; en Q4_K_M: aproximadamente 6-7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4090 o GPUs de 8-12 GB para cuantizaciones GGUF Q4/Q8.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto moderado y en GPUs de 8-12 GB con cuantización Q4_K_M o MLX 4-bit en Apple Silicon.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp, Ollama y LM Studio (vía GGUF), mlx-lm y oMLX en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 9B v1.1 | 9,65 B | no disponible | 69,51 media 4-bench; 100 % Tool30 | Apache 2.0 | HF (BF16, GGUF, MLX) |
| Qwen3.5-9B (base) | 9 B | no disponible | 69,25 media 4-bench; 133/164 HumanEval | Apache 2.0 (según base) | HF |
| Gemma-4-E4B | no disponible | no disponible | 4,42 pp por debajo en media persa | no disponible | HF |
| gpt-oss-20b | 20 B (aprox.) | no disponible | 11,15 pp por debajo en media persa | no disponible | HF |
| Qwen4-35B-A3B | 35 B (MoE) | no disponible | 93,1 % MasalBench; 48,01 WMT24++ | no disponible | HF |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con datos iraníes, puede reflejar sesgos culturales locales.
- Riesgo de alucinación: el autor reporta mejoras en calibración de incertidumbre y premisas falsas, pero el modelo sigue siendo un LLM y puede generar contenido incorrecto, especialmente fuera del dominio persa.
- Limitaciones de idioma: soporte declarado solo para persa e inglés; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto: no se especifica en la información disponible, lo que impide planificar cargas de contexto largo sin verificación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Caveats de producción: los benchmarks provienen del propio autor y no han sido replicados de forma independiente; la preservación KL con límite de 0,008 nats es una garantía declarada, no verificada externamente.
- El modo de pensamiento (etiquetas think) puede aumentar la latencia y el consumo de tokens; debe evaluarse en cada caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1
- Repositorio GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-GGUF
- MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-MLX-8bit
- MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-MLX-4bit
- Versión v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Versión v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Versión v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Versión v1 MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 2B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Ferdowsi 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 2B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Página de la organización: https://huggingface.co/ClueyLabs
- Sitio web de Cluey Labs: https://clueylabs.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
