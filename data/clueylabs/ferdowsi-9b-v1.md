# ClueyLabs/ferdowsi-9b-v1

## Resumen

Ferdowsi 9B v1 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por ClueyLabs, obtenido mediante ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B. Su objetivo principal es mejorar el rendimiento en persa iraní cotidiano (farsi), un idioma en el que los modelos multilingües abiertos suelen producir traducciones poco naturales, perder el hilo en conversaciones multi-turno o divagar hasta truncar respuestas. El modelo se distribuye como research preview con pesos BF16 en safetensors y licencia Apache 2.0.

Con 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) y una arquitectura Qwen3.5 de tipo transformer multimodal (clase Qwen3_5ForConditionalGeneration, texto y visión), el modelo se entrena sobre 33,6 millones de tokens persas curados y mantiene las capacidades del modelo base: razonamiento, generación de código, visión, tool calling y modo de pensamiento opcional. La propuesta de valor es doble: mejora sustancial en persa conversacional y preservación verificada de las capacidades originales (código, visión y herramientas) sin necesidad de RAG en tiempo de ejecución.

La relevancia actual radica en que ofrece una alternativa abierta y bilingüe (persa e inglés) para aplicaciones dirigidas al mercado iraní, con garantías explícitas de no olvido (zero-forgetting) frente al modelo base, lo que facilita su adopción en producción sin sacrificar rendimiento en tareas generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal (Qwen3_5ForConditionalGeneration, texto y visión) |
| Parámetros totales | 9.653.104.368 (aproximadamente 9,65B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (canónico), GGUF (Q8_0, Q4_K_M con mmproj para visión), MLX 8-bit y 4-bit |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal que procesa texto e imágenes (pipeline image-text-to-text). ClueyLabs realiza un ajuste fino sobre 33,6 millones de tokens persas curados, obtenidos íntegramente de corpus abiertos en persa y de profesores locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni fuga de datos de evaluación. La composición del dataset incluye: conocimiento iraní y prosa limpia (7,6M tokens, con normalización estricta de ZWNJ), preguntas y respuestas factuales multiángulo (9,7M), diálogos multi-turno naturales en ocho dominios iraníes (3,1M), incertidumbre honesta y abstención (1,0M) y trazas de razonamiento bilingües con retención de tool calling (12,1M).

La innovación técnica destacable es la preservación de capacidades del modelo base tras el ajuste fino: el autor reporta que el modelo iguala o supera al Qwen3.5-9B original en HumanEval (136/164 frente a 133), mantiene la precisión de visión (30/30) y conserva el modo de pensamiento dual (NOTHINK rápido y modo think opcional). No se especifican detalles sobre el uso de RLHF o DPO, ni sobre técnicas como decodificación especulativa o atención lineal. El modelo mantiene las etiquetas think del modelo base para el razonamiento explícito.

## Capacidades

- Generación de texto en persa e inglés con registro natural, incluyendo expresiones coloquiales, ta'arof y abreviaturas de Toman/Rial.
- Razonamiento multi-turno con memoria conversacional en conversaciones persas de 9 a 16 turnos.
- Generación de código en Python, con rendimiento superior al modelo base en HumanEval-164 (136/164 en BF16).
- Comprensión y razonamiento matemático y STEM.
- Capacidades de visión: procesamiento de imágenes y texto combinados (image-text-to-text), con precisión de 30/30 en el conjunto Vision-30.
- Tool calling y function calling estructurado, con seguridad frente a inyección de prompts (51/60 frente a 46/60 del base) y cero acciones fabricadas.
- Modo de pensamiento dual: modo rápido NOTHINK y modo think opcional con trazas de razonamiento.
- Abstención ante premisas falsas o prompts ambiguos (1,0M tokens dedicados a incertidumbre honesta).
- Capacidades multilingües limitadas a persa e inglés.

## Casos de uso

- Atención al cliente en persa: el modelo gestiona conversaciones multi-turno con contexto conversacional prolongado (hasta 16 turnos evaluados) y registro coloquial iraní, lo que permite automatizar soporte en farsi sin sonar a traducción automática.
- Generación de código en producción: soporta tool calling y generación de Python con rendimiento superior al modelo base en HumanEval, adecuado para integrarse en pipelines de CI/CD o asistentes de desarrollo para equipos iraníes.
- Asistentes conversacionales bilingües persa-inglés: útil para organizaciones que atienden a usuarios iraníes y necesitan cambiar de idioma dentro de una misma conversación manteniendo el contexto.
- Análisis de documentos e imágenes en persa: gracias a sus capacidades de visión, puede extraer información de capturas, formularios o documentos escaneados en farsi y responder preguntas sobre ellos.
- Automatización con agentes y herramientas: el modelo emite llamadas a funciones estructuradas con bajo riesgo de acciones fabricadas, apto para flujos de agentes que consultan APIs o bases de datos.
- Sistemas de razonamiento con modo think: para tareas STEM o problemas complejos, el modo de pensamiento opcional permite activar trazas de razonamiento cuando se requiere mayor precisión, y desactivarlo para respuestas rápidas.
- Educación y conocimiento iraní: el entrenamiento incluye historia, geografía, literatura y cine iraníes, lo que lo hace adecuado para tutores o asistentes culturales en persa.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Ferdowsi 9B v1 con el modelo base y otros modelos de la familia:

| Modelo | Params | MasalBench (ACL '26, 1.700) | PQuAD-test (F1 / EM) | WMT24++ (chrF++) | Global-MMLU-fa (CS, 792) | Persian Conv (5-dim) | Truncs (@640) | Loops | Thinking (120) | HumanEval (164) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ferdowsi 9B v1 | 9B | 82,1% (ctx 95,7%) | 85,5% / 61,8% | 48,2 (0,0 bleed) | 60,2% | 43,6% (8/8 dom) | 1,2% | 9,3% | 85,0% | 136 (+3) |
| Ferdowsi 4B v1 | 4B | 76,8% (ctx 90,3%) | 85,2% / 63,0% | 46,9 (0,0 bleed) | 53,9% | 33,0% (2,0x) | 1,0% | 14,7% | 79,2% | 128 |
| Ferdowsi 2B v1 | 2B | 62,5% (+6,7 pp) | 69,5% / 32,8% | 41,4 (0,0 bleed) | 41,0% | 16,5% (5,0x) | 2,0% | 11,3% | 53,3% | 84 |

Datos adicionales reportados por el autor: HumanEval-164 en cuantizaciones MLX-8bit (137/164) y MLX-4bit (135/164), frente a 129 del modelo base en 4-bit; Thinking Gate 120 con 85,0% (+14,2 pp, +40 pp en conversaciones persas de 9 a 16 turnos); Tool30 con 44/45 en modo NOTHINK y 43/45 en modo think; Tool-Inject-60 con 51/60 frente a 46/60 del base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,3 GB en BF16 (tamaño del repo), alrededor de 10 GB en GGUF Q8_0 y unos 6 GB en Q4_K_M, más el componente de visión mmproj.
- GPU recomendadas: A100, H100 o L40S para BF16 en producción; RTX 4090 o RTX 3090 para cuantizaciones GGUF/MLX.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q8_0 o BF16 ajustado, y en GPUs de 8-12 GB con Q4_K_M.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp, Ollama, LM Studio y MLX (Apple Silicon con mlx-lm u oMLX).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 9B v1 | 9,65B | no disponible | MasalBench 82,1%, Persian Conv 43,6% | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen3.5-9B (base) | 9B | no disponible | Inferior en persa conversacional (2,15x menor según el autor); HumanEval 133 | Apache 2.0 | Hugging Face |
| Ferdowsi 4B v1 | 4B | no disponible | MasalBench 76,8%, Persian Conv 33,0% | Apache 2.0 | Hugging Face |
| Ferdowsi 2B v1 | 2B | no disponible | MasalBench 62,5%, Persian Conv 16,5% | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es una research preview: el autor la etiqueta como primera publicación pública, por lo que puede contener inestabilidades no documentadas.
- Riesgo de alucinación: aunque se entrenó con 1,0M de tokens para abstención honesta, no se garantiza la eliminación total de respuestas inventadas.
- Idiomas limitados a persa e inglés; el rendimiento en otros idiomas no está evaluado.
- Longitud de contexto no especificada; las evaluaciones de truncamiento se realizaron a 640 tokens, lo que sugiere respuestas largas pueden truncarse si no se controla la generación.
- Sesgos: el entrenamiento se centra en persa iraní, por lo que puede tener sesgos culturales y de registro hacia variantes iraníes frente a otros dialectos persas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-9B conviene revisar las condiciones del modelo base.
- El modo think puede aumentar la latencia y el consumo de tokens; se recomienda usar NOTHINK en producción cuando no se requiera razonamiento explícito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX-8bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 2B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Ferdowsi 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 2B v1 MLX-8bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Página de la organización: https://huggingface.co/ClueyLabs
- Sitio web de Cluey Labs: https://clueylabs.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
