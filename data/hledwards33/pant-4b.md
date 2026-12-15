# hledwards33/Pant-4B

## Resumen

Pant-4B es un modelo de lenguaje de pesos abiertos de 4,21 mil millones de parámetros especializado en galés (cymraeg) e inglés, desarrollado por hledwards33 y construido sobre Qwen/Qwen3.5-4B y Qwen/Qwen3.5-4B-Base. Su objetivo principal es ofrecer un modelo ligero que pueda ejecutarse localmente en teléfonos móviles y servir como motor para herramientas de aprendizaje y uso del galés, como el proyecto CR Language Teacher de Google.

El modelo combina adaptación del tokenizador (añadiendo los caracteres galeses ŵ y ŷ al vocabulario), preentrenamiento continuado sobre 400 millones de tokens de corpus galeses y bilingües del sector público, ajuste supervisado regularizado con especialistas en galés práctico y traducción, y calibración de preferencias mediante DPO. Se distribuye con licencia Apache 2.0 en formatos safetensors, GGUF y litert-lm, lo que facilita su despliegue tanto en servidores como en dispositivos.

Su relevancia actual radica en que demuestra que es posible mejorar sustancialmente el rendimiento en una lengua de recursos limitados como el galés (+5,32 puntos en CymraegBench respecto al modelo base) sin degradar las capacidades de razonamiento e instrucción del modelo original, y con un coste de cómputo muy reducido (70 libras en GPUs H100, L40S y L4 vía Modal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, con adaptadores rsLoRA) |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones verificadas en llama.cpp/Ollama), litert-lm, safetensors en BF16 |
| Idiomas soportados | cy (galés), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, litert-lm |

## Arquitectura y entrenamiento

Pant-4B parte de la arquitectura transformer de Qwen/Qwen3.5-4B y Qwen/Qwen3.5-4B-Base. El entrenamiento se estructuró en tres etapas. En la primera, se adaptó el tokenizador de Qwen3.5-4B añadiendo los dos caracteres galeses que faltaban en minúscula (ŵ y ŷ) a los 243 slots de embedding sin usar que ya existían en el vocabulario nativo de 248.077 tokens; se entrenaron únicamente los vectores de embedding nuevos sobre texto galés con el resto de pesos congelados, y después se descongelaron los adaptadores rsLoRA y los embeddings para un preentrenamiento continuado conjunto sobre 400 millones de tokens de corpus galeses y bilingües del sector público. El delta de pesos resultante se integró en el modelo instructivo con un factor alfa de 0,625.

En la segunda etapa se aplicó ajuste supervisado con regularización por divergencia KL contra el modelo de la etapa 1 y replay de preentrenamiento continuado, entrenando por separado un especialista en galés práctico (4.000 ejemplos) y otro en traducción (16.000 ejemplos), cuyos pesos se interpolaron linealmente al 60/40. La tercera etapa consistió en DPO regularizado con KL y anclaje NLL estilo RPO sobre pares de clasificación de toxicidad traducidos al galés, ejemplos de registro y traducción, seguido de un segundo pase de DPO sobre 600 pares de preferencia centrados en paradigmas de eco verbal galés y ejemplos del léxico galés; los dos checkpoints de DPO se promediaron linealmente al 50/50. Todos los conjuntos de entrenamiento se filtraron contra los 33.657 ítems públicos de CymraegBench mediante hash SHA-256 normalizado, coincidencia exacta de 13-gramas y MinHash LSH con Jaccard >= 0,5, sin solapamiento en ninguna etapa.

## Capacidades

- Generación de texto en galés e inglés con registro y fluidez mejorados respecto al modelo base.
- Traducción bidireccional galés-inglés (BLEU de 46,93 en CymraegBench frente a 29,81 del modelo base).
- Razonamiento en galés (puntuación de 54,01 en la suite Rhesymu de CymraegBench).
- Galés práctico: paradigmas de eco verbal, análisis de intenciones y usos cotidianos del idioma (puntuación de 61,67 en CymraegBench).
- Clasificación de toxicidad con pares traducidos al galés, calibrada mediante DPO para corregir el sesgo de etiqueta positiva posterior al SFT.
- Capacidades de instrucción y conversación heredadas de Qwen3.5-4B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): la evaluación se realizó con enable_thinking=False; no se detalla su comportamiento con el modo activado.

## Casos de uso

- Aprendizaje del galés en dispositivos móviles: el modelo está diseñado para ejecutarse localmente en teléfonos mediante litert-lm y servir como motor principal de herramientas como CR Language Teacher, permitiendo práctica conversacional y corrección de texto sin conexión a la nube.
- Traducción galés-inglés en el sector público: con un BLEU de 46,93 en CymraegBench y entrenamiento sobre corpus legislativos y terminológicos galeses (legislation-gov-uk, bydtermcymru, Cardiff University), es adecuado para traducir documentos administrativos y legislativos con terminología especializada.
- Atención al cliente en galés: el modelo puede gestionar conversaciones multi-turno en galés con registro adecuado, gracias al ajuste supervisado sobre ejemplos de registro y al análisis de intenciones entrenado con el dataset macsen_intent_parsing.
- Moderación de contenido en galés: la calibración DPO sobre pares de toxicidad traducidos al galés permite clasificar comentarios tóxicos en este idioma, un caso poco cubierto por los modelos multilingües genéricos.
- Generación de contenido educativo: puede producir ejercicios, explicaciones gramaticales y paradigmas de eco verbal galés, aprovechando los 600 pares de preferencia y el léxico galés usados en la etapa de DPO.
- Procesamiento de documentos bilingües galés-inglés: con soporte para ambos idiomas y entrenamiento sobre corpus de HPLT2.0, FineWeb-2 y Wikipedia, puede resumir, extraer información y reformatear textos bilingües en flujos de trabajo documentales.
- Investigación en lingüística computacional del galés: el artículo de interpretabilidad del autor analiza cómo emergen los tokens de respuesta en inglés y galés a través de las capas del modelo, lo que lo convierte en una herramienta para estudiar bilingüismo artificial y code-switching.

## Benchmarks y rendimiento

Resultados declarados por el autor en CymraegBench v0.1 (BangorAI/cymraeg-bench, 2.053 casos emparejados en 26 suites, --max-cases 100 --seed 1, BF16, vLLM, temperature=0, enable_thinking=False):

| Modelo | Params | Overall | Reasoning (Rhesymu) | Practical Cymraeg (Ymarferol) | Translation BLEU | Refusals | Invalids |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B | 4,21B | 52,52 | 49,14 | 55,89 | 29,81 | 0,00% | 0,10% (2) |
| Pant-4B | 4,21B | 57,84 | 54,01 | 61,67 | 46,93 | 0,00% | 0,05% (1) |

Las builds cuantizadas GGUF también se verificaron con el mismo arnés oficial (2.053 casos, --max-cases 100 --seed 1, llama-server, enable_thinking=False), aunque los valores numéricos de esa tabla no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,21B parámetros, en BF16 se requieren aproximadamente 8,4 GB solo para pesos, y en cuantizaciones GGUF de 4 bits el requisito baja a unos 2,5-3 GB.
- GPU recomendadas: el autor entrenó y evaluó en NVIDIA H100, L40S y L4 (vía Modal), con un coste total de 70 libras.
- Compatibilidad con GPU de consumo: por tamaño, cabe en GPUs de consumo con 8 GB o más en cuantización de 4 bits; no se especifican modelos concretos en la información proporcionada.
- Opciones de despliegue: vLLM (usado en la evaluación BF16), llama.cpp y llama-server (verificado con GGUF), Ollama (mencionado para GGUF), litert-lm (formato incluido en el repo para ejecución local en dispositivos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | CymraegBench Overall | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen/Qwen3.5-4B | 4,21B | no disponible | 52,52 | no disponible | Hugging Face |
| Pant-4B | 4,21B | no disponible | 57,84 | apache-2.0 | Hugging Face (safetensors, GGUF, litert-lm) |

No se dispone de datos de otros modelos especializados en galés de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste DPO se aplicó en parte para corregir un sesgo de etiqueta positiva en clasificación de toxicidad posterior al SFT; pueden persistir sesgos en otras tareas de clasificación.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas; como todo LLM de 4B, puede generar contenido plausible pero incorrecto, especialmente en temas especializados en galés.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la información disponible; el modelo está orientado a galés e inglés, y su rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index); la evaluación se realizó con enable_thinking=False, por lo que el comportamiento con el modo de pensamiento activado no está caracterizado; el tamaño del repo (31,4 GB) incluye múltiples formatos y cuantizaciones, por lo que conviene descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/hledwards33/Pant-4B
- Artículo de interpretabilidad: https://hledwards33.github.io/pant-4b/articles/pant-4b-interpretability/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base (Base): https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Benchmark CymraegBench: https://huggingface.co/BangorAI/cymraeg-bench
- Datasets de entrenamiento (referenciados en la model card): techiaith/cofnodycynulliad_en-cy, techiaith/llyw-cymru-en-cy-ogl, techiaith/legislation-gov-uk_en-cy, techiaith/bydtermcymru-tm-en-cy, techiaith/cardiff-university-tm-en-cy, techiaith/banc-trawsgrifiadau-bangor, techiaith/macsen_intent_parsing, wikimedia/wikipedia, HPLT/HPLT2.0_cleaned, HuggingFaceFW/fineweb-2, google/civil_comments
