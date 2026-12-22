# hledwards33/Pant-3.7B-FOCUS

## Resumen

Pant-3.7B-FOCUS es un modelo de lenguaje abierto de 3,65 mil millones de parámetros especializado en galés (cymraeg), desarrollado por hledwards33 como continuación de la familia Pant. Se construye a partir de Qwen/Qwen3.5-4B mediante una sustitución completa del vocabulario (de 248K tokens multilingües a un tokenizador BPE galés de 32K), inicialización de embeddings FOCUS, preentrenamiento continuado con todos los parámetros y un pipeline posterior de SFT y DPO regularizados con rsLoRA.

El objetivo es crear un LLM "nativo" en galés en lugar de un modelo multilingüe adaptado, reduciendo la fertilidad de tokens en galés un 41,44% (de 2,365 a 1,385 tokens por palabra). En el benchmark CymraegBench v0.1 obtiene 66,27 de puntuación global, frente a 52,52 de Qwen3.5-4B y 57,84 de Pant-4B, con un BLEU de traducción de 63,35.

Es relevante ahora porque demuestra que la sustitución de vocabulario con inicialización semántica (FOCUS) permite obtener mejoras sustanciales en lenguas de bajos recursos con un coste de cómputo muy reducido (aproximadamente 77 libras en GPUs H200, H100, L40S y L4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B, 32 capas) |
| Parametros totales | 3.653.938.176 (3,65B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluido en el repositorio); LiteRT-LM |
| Idiomas soportados | cy (galés), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LiteRT-LM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (excluyendo los pesos de visión) y aplica una arquitectura transformer decoder-only de 32 capas. La innovación principal es la sustitución del vocabulario: se entrenó un tokenizador BPE byte-level de 32K tokens sobre 150 millones de palabras en galés, conservando el normalizador, pre-tokenizador, alfabeto de bytes, plantilla de chat y tokens de control de Qwen. Esto eliminó unos 552 millones de parámetros de embedding (de 4,21B a 3,65B).

La inicialización de los 32.768 embeddings se realizó con FOCUS (Fast Overlapping Token Combinations Using Sparsemax): copias exactas para 12.209 tokens compartidos o de control, combinaciones ponderadas por sparsemax de anclas compartidas para 20.547 tokens nuevos en galés, y descomposición en bytes para los 12 tokens restantes. El entrenamiento consta de tres fases: alineación de embeddings con las 32 capas congeladas sobre 139,3 millones de tokens en galés; preentrenamiento continuado con todos los parámetros sobre 1.180 millones de tokens de texto galés curado intercalado con un 5% de conversaciones de instrucciones; y SFT y DPO regularizados con KL mediante rsLoRA (r=32, lr=3e-5, beta=0,20, nll_coef=0,10) sobre 1.650 pares de preferencia, aplicando DPO solo a las proyecciones de atención (q/k/v/o) con los 32 bloques MLP congelados. Todos los conjuntos de entrenamiento se filtraron contra los 33.657 elementos públicos de CymraegBench para garantizar cero solapamiento.

## Capacidades

- Generación de texto en galés e inglés con calidad nativa en galés.
- Traducción bidireccional galés-inglés (BLEU de 63,35 en CymraegBench).
- Razonamiento en galés (puntuación de 63,87 en la categoría Rhesymu).
- Galés práctico y de uso cotidiano (68,67 en Cymraeg Ymarferol).
- Conversación multi-turno con plantilla de chat compatible con Qwen.
- Seguimiento de instrucciones preservado mediante el 5% de datos conversacionales en el preentrenamiento continuado.
- Capacidad de razonamiento explícito controlable mediante etiquetas think (desactivada en la evaluación, enable_thinking=False).
- Procesamiento de intenciones en galés (el dataset techiaith/macsen_intent_parsing forma parte del entrenamiento).
- No se documentan capacidades de visión (los pesos de visión de Qwen3.5-4B se excluyeron).

## Casos de uso

- Traducción automática galés-inglés en producción: el modelo alcanza un BLEU de 63,35 en CymraegBench y reduce la fertilidad de tokens un 41,44%, lo que abarata el coste por palabra traducida frente a modelos multilingües genéricos.
- Atención al cliente en galés: puede gestionar conversaciones multi-turno con plantilla de chat compatible con Qwen, útil para administraciones públicas y servicios galeses que requieren atención en lengua propia.
- Generación de contenido editorial en galés: la baja fertilidad de tokens (1,385 tokens/palabra) permite generar artículos, resúmenes y documentación con menos tokens de contexto consumidos y mayor coherencia ortográfica.
- Procesamiento de documentación legal y administrativa galesa: el entrenamiento incluye legislation-gov-uk_en-cy y bancos terminológicos (bydtermcymru, cardiff-university), lo que lo hace adecuado para resumir y traducir textos normativos.
- Análisis de intenciones y parsing en galés: el dataset macsen_intent_parsing en el entrenamiento permite construir asistentes de voz o chatbots con detección de intención en galés.
- Despliegue en dispositivos y edge: los formatos GGUF y LiteRT-LM incluidos permiten ejecutar el modelo en hardware de consumo y dispositivos móviles, útil para aplicaciones educativas o de accesibilidad lingüística sin conexión.
- Investigación sobre lenguas de bajos recursos: el pipeline de sustitución de vocabulario con FOCUS y el coste de cómputo documentado (~77 libras) sirven como referencia reproducible para adaptar modelos multilingües a otras lenguas minorizadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en CymraegBench v0.1 (2.053 casos emparejados en 26 suites, --max-cases 100 --seed 1 --workers 4, temperature=0, enable_thinking=False), sin solapamiento con los datos de entrenamiento:

| Modelo | Parametros | Overall | Razonamiento (Rhesymu) | Galés practico (Ymarferol) | BLEU traduccion | Rechazos | Invalidos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pant-3.7B-FOCUS | 3,65B | 66,27 | 63,87 | 68,67 | 63,35 | 0,00% | 0,00% (0) |
| Pant-4B | 4,21B | 57,84 | 54,01 | 61,67 | 46,93 | 0,00% | 0,05% (1) |
| Qwen/Qwen3.5-4B | 4,21B | 52,52 | 49,14 | 55,89 | 29,81 | 0,00% | 0,10% (2) |

Mejoras declaradas: +13,75 puntos sobre Qwen3.5-4B y +8,43 puntos sobre Pant-4B en la puntuación global. Los resultados están marcados como no verificados en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,3 GB en FP16 (3,65B × 2 bytes); alrededor de 4 GB en cuantización de 8 bits y 2-2,5 GB en cuantizaciones de 4 bits (GGUF Q4).
- GPU recomendadas para entrenamiento o inferencia a gran escala: NVIDIA H200, H100, L40S y L4 (el autor usó estas GPUs vía Modal para todo el entrenamiento y evaluación).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) usando GGUF cuantizado; en FP16 requiere al menos 8-10 GB.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF incluido en el repositorio), LiteRT-LM (biblioteca declarada), vLLM y TGI (compatibles con safetensors y arquitectura Qwen). El repositorio está marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall CymraegBench | BLEU traduccion | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Pant-3.7B-FOCUS | 3,65B | no disponible | 66,27 | 63,35 | Apache 2.0 | Hugging Face (safetensors, GGUF, LiteRT-LM) |
| Pant-4B | 4,21B | no disponible | 57,84 | 46,93 | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B | 4,21B | no disponible | 52,52 | 29,81 | no disponible | Hugging Face |

Pant-3.7B-FOCUS es el modelo con menor número de parámetros de los tres y el mejor rendimiento en todas las métricas declaradas, con un BLEU de traducción 33,54 puntos superior al de Qwen3.5-4B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento incluye google/civil_comments, lo que puede introducir sesgos de ese corpus.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual fuera de CymraegBench; el modelo puede generar contenido plausible pero incorrecto, especialmente fuera de dominio galés.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información disponible; no se debe asumir la ventana de Qwen3.5-4B sin verificación.
- Limitaciones de idioma: el vocabulario se redujo a 32K tokens centrado en galés e inglés; el rendimiento en otros idiomas (incluido el español) será previsiblemente degradado respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con atribución y conservación del aviso de licencia.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados (verified: false); la evaluación se realizó con enable_thinking=False y temperature=0, por lo que el rendimiento en modo thinking o con temperatura alta no está medido.
- El modelo excluye los pesos de visión de Qwen3.5-4B, por lo que no procesa imágenes.
- Solo se han publicado 747 descargas y 1 like en el Hub, con fecha de creación en diciembre de 2026; el ecosistema de usuarios y pruebas independientes es reducido.

## Enlaces

- Hugging Face: https://huggingface.co/hledwards33/Pant-3.7B-FOCUS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pant-4B: https://huggingface.co/hledwards33/Pant-4B
- Articulo de blog sobre code-switching en Pant-4B: https://hledwards33.github.io/attention-is-all-ewe-need/articles/ai-code-switching/
- Benchmark CymraegBench: https://huggingface.co/datasets/BangorAI/cymraeg-bench
