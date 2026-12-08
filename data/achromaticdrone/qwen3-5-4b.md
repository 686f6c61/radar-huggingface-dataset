# achromaticdrone/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje y vision de tipo causal con codificador visual, desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta corresponde al repositorio publicado por el usuario achromaticdrone, que redistribuye los pesos post-entrenados del modelo base Qwen/Qwen3.5-4B-Base bajo licencia Apache 2.0. El modelo integra una base unificada vision-lenguaje entrenada con fusion temprana sobre tokens multimodales, lo que le permite igualar o superar a los modelos Qwen3-VL en tareas de razonamiento, codigo, agentes y comprension visual.

La arquitectura combina Gated Delta Networks (atencion lineal) con atencion con puertas (Gated Attention) en un diseno hibrido de 32 capas, con 4.659.865.088 parametros totales (aproximadamente 4B). Soporta de forma nativa una longitud de contexto de 262.144 tokens, extensible hasta 1.010.000 tokens, lo que lo situa en la gama alta de modelos de su tamano para tareas de contexto largo.

Su relevancia actual radica en que ofrece capacidades multimodales y de contexto muy extendido en un tamano de 4B parametros, con soporte para 201 idiomas y dialectos, lo que lo hace desplegable en hardware relativamente modesto frente a alternativas de mayor escala como GPT-OSS-120B o Qwen3-Next-80B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention, con FFN y MTP (multi-step) |
| Parametros totales | 4.659.865.088 (~4B) |
| Parametros activos | no disponible (no se indica configuracion MoE en la informacion) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 32 capas organizada en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN). La dimension oculta es de 2560, con un FFN de dimension intermedia 9216. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. El embedding de tokens es de 248.320 (con padding) y esta atado a la salida del LM. Incluye un modulo MTP entrenado con multiples pasos.

El entrenamiento se realizo en dos fases (pre-entrenamiento y post-entrenamiento) con fusion temprana sobre tokens multimodales, lo que logra paridad cross-generacional con Qwen3 y supera a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual. Se aplico aprendizaje por refuerzo (RL) escalado a entornos de millones de agentes con distribuciones de tareas progresivamente complejas, junto con una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo de texto. No se especifica en la informacion el numero exacto de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante codificador visual con fusion temprana.
- Razonamiento matematico y cientifico (evaluado en MMLU-Pro y MMLU-Redux).
- Generacion y comprension de codigo.
- Capacidades de agentes y razonamiento multi-paso, con entrenamiento RL en entornos multi-agente.
- Soporte multilingue amplio: 201 idiomas y dialectos.
- Manejo de contexto largo: hasta 262.144 tokens nativos y extensible a 1.010.000.
- Compatibilidad con tool calling / function calling: no se detalla explicitamente en la informacion, pero el enfoque en agentes y la compatibilidad con vLLM/SGLang lo hacen previsible; no confirmado.
- Modo thinking: no se detalla explicitamente para esta variante en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens nativos) sin perder el hilo, adecuado para historiales extensos de soporte.
- Analisis de documentos e imagenes combinados: al ser image-text-to-text, permite extraer informacion de facturas, capturas o graficos junto con texto en un mismo flujo.
- Generacion de codigo en produccion: su rendimiento en benchmarks de codigo y su compatibilidad con vLLM y SGLang permiten integrarlo en pipelines de CI/CD y asistentes de programacion.
- Agentes autonomos multi-paso: el entrenamiento RL en entornos de millones de agentes lo hace adecuado para orquestacion de tareas complejas con herramientas externas.
- Razonamiento cientifico y STEM: util para asistencia en investigacion, resolucion de problemas matematicos y explicacion de conceptos tecnicos (MMLU-Pro 79,1).
- Despliegue multilingue global: con 201 idiomas y dialectos, sirve para plataformas de traduccion, moderacion de contenido o atencion al cliente en mercados internacionales.
- Procesamiento de contexto muy largo: analisis de contratos, libros o bases de codigo completas gracias a la extension hasta 1.010.000 tokens.

## Benchmarks y rendimiento

Datos de la model card para Qwen3.5-4B frente a modelos comparables (seccion de lenguaje; la tabla original continua pero solo se dispone de estas filas):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible | no disponible |

No se han publicado en la informacion disponible el resto de resultados de benchmarks (HumanEval, GSM8K, tareas visuales, etc.) de forma completa.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.659.865.088 parametros, en precision completa (BF16) se requieren aproximadamente 9,3 GB solo para pesos; en cuantizacion de 8 bits unos 4,7 GB y en 4 bits unos 2,4 GB (estimacion, no confirmada en la model card).
- GPU recomendadas: A100, H100 para despliegue de alta concurrencia y contexto largo; RTX 4090 o similar para inferencia individual en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB de VRAM segun cuantizacion; en 4 bits podria caber en GPUs de 8 GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (segun la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | ~4B | 262.144 (ext. 1.010.000) | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | ~9B | no disponible | 82,5 | no disponible en la informacion | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible en la informacion | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80,9 | no disponible en la informacion | no disponible |

Qwen3.5-4B ofrece un equilibrio competitivo: supera a GPT-OSS-20B en MMLU-Pro pese a tener cinco veces menos parametros, y queda por debajo de Qwen3.5-9B y Qwen3-Next-80B, como es esperable por escala.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion; todo modelo entrenado con datos web puede heredar sesgos linguisticos y culturales.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documenta mitigacion especifica.
- Limitaciones de contexto o idioma: aunque soporta 201 idiomas, el rendimiento puede variar por idioma y no se aportan metricas por lengua.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (Qwen/Qwen3.5-4B).
- El repositorio tiene 0 descargas y fue creado y actualizado en la misma fecha (2026-12-08), lo que sugiere una redistribucion sin validacion independiente.
- No se especifican tipos de cuantizacion oficiales ni resultados completos de benchmarks visuales.

## Enlaces

- Hugging Face: https://huggingface.co/achromaticdrone/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
