# Nanthasit/sakthai-context-3b-merged-v2

## Resumen
SakThai Context 3B Merged v2 es un modelo de generación de texto de 3.000 millones de parámetros orientado a tool calling y function calling, desarrollado por Nanthasit (House of Sak). Consiste en la fusión de pesos completos de Qwen2.5-3B-Instruct con un adaptador QLoRA (rango 16) entrenado sobre el conjunto de datos SakThai Cycle Suite v1.4.0, en idioma inglés. El objetivo es ofrecer una alternativa especializada en agentes y llamadas a funciones que pueda ejecutarse en hardware modesto.

El modelo se publicó en diciembre de 2026 y ha acumulado 1.926 descargas. Su relevancia técnica radica en el ajuste específico para selección de herramientas y generación de argumentos en esquema, tareas críticas en pipelines de agentes. Sin embargo, su propia model card lo marca como version anterior y reemplazada por la variante 3b-merged-v8.1, y una corrección posterior reconoce que no supera a su modelo base en el benchmark BFCL v3 cuando este último usa su plantilla nativa.

La licencia es Qwen Research, restringida a uso no comercial. El repositorio ocupa 6,2 GB y se distribuye en formato safetensors.

## Especificaciones tecnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, modelo base Qwen2.5-3B-Instruct) |
| Parámetros totales | 3B (según model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en fp16 safetensors; merge realizado en fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo es una fusión de pesos completos de Qwen2.5-3B-Instruct con un adaptador QLoRA de rango 16 (sakthai-context-3b-tools-sft-v2). El merge se realizó en CPU, en precisión fp16. La arquitectura subyacente es la de Qwen2 (transformer denso con atención completa y mecanismos estándar de Qwen2.5), sin modificaciones estructurales declaradas.

El entrenamiento del adaptador se realizó sobre SakThai Cycle Suite v1.4.0, un conjunto verificado contra fugas de datos, con 2 épocas en una GPU Kaggle T4. El enfoque es SFT (fine-tuning supervisado) con QLoRA, sin que se documenten fases de RLHF, DPO u otros métodos de alineación adicionales. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset en la información disponible.

## Capacidades
- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos en esquema.
- Razonamiento multi-paso orientado a agentes.
- Soporte de llamadas paralelas (según la comparativa de la familia, aunque no documentado específicamente para esta versión).
- Capacidades multilingües limitadas al inglés (único idioma declarado).
- No se documentan capacidades de visión, audio, matemáticas avanzadas o modo de razonamiento extendido.
- Integración con text-generation-inference y endpoints compatibles (según tags del repositorio).

## Casos de uso
- Orquestación de agentes con selección de herramientas: el modelo puede decidir qué función invocar y construir sus argumentos, con una precisión declarada de 93,38% en selección BFCL v3 non-live.
- Automatización de flujos de trabajo en backend: integración como motor de function calling en pipelines que requieran enrutar peticiones a APIs externas (búsqueda, bases de datos, servicios web) sin depender de modelos de mayor tamaño.
- Asistentes conversacionales con acceso a funciones: atención al cliente en inglés con capacidad de ejecutar acciones (consultas de pedidos, reservas) mediante llamadas a funciones.
- Prototipado en hardware de consumo: al tener 3B parámetros, puede desplegarse en GPU de gama media o incluso CPU cuantizado para pruebas de integración de agentes.
- Evaluación comparativa de pipelines de tool calling: útil como línea base de 3B en experimentos de selección de herramientas y generación de argumentos.
- Generación de esquemas JSON a partir de instrucciones en lenguaje natural: tareas de transformación estructurada que aprovechan la capacidad de generación de argumentos en formato de esquema.
- Fine-tuning posterior (no comercial): al ser un modelo fusionado de pesos completos, sirve como punto de partida para experimentos de investigación con licencia Qwen Research.

## Benchmarks y rendimiento
Los datos proceden del model-index oficial del autor (no verificados externamente).

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 (n=500) | Overall Selection | 88,4% |
| SakThai Bench v2 | Overall Strict | 33,0% |
| SakThai Bench v2 | Partial | 50,4% |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4% |
| SakThai Bench v2 | Degeneraciones | 0 |
| Official BFCL v3 (n=1240) | Non-Live Selection (macro) | 93,38% |
| Official BFCL v3 | Non-Live AST (macro) | 70,38% |
| Official BFCL v3 | Overall AST (micro) | 70,65% |
| Official BFCL v3 | Overall | 87,74% |

Corrección publicada por el autor el 25 de diciembre de 2026: el modelo base Qwen2.5-3B-Instruct, con su plantilla de chat nativa, alcanza 84,1% AST en BFCL v3 frente al 70,4% de este modelo. Por tanto, este modelo no supera a su base en llamadas a herramientas cuando el base usa su plantilla propia.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 3B parámetros, la estimación orientativa sería aproximadamente 6-7 GB en fp16, 3-4 GB en cuantización 8 bits y 2-3 GB en cuantización 4 bits; estos valores no están confirmados en la documentación del autor.
- GPU recomendadas: no especificadas para esta versión. El entrenamiento del adaptador se realizó en Kaggle T4 (16 GB). Para inferencia en fp16 se requeriría una GPU con al menos 8 GB.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc., siempre que se cuantice o se disponga de suficiente VRAM.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible). No se documentan GGUF, Ollama, vLLM ni llama.cpp para esta versión concreta, aunque al ser safetensors compatible con transformers podría convertirse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
Datos declarados en la model card del propio autor para la familia SakThai:

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 (recomendado) | 3B | pesos completos | 86,5% | 86,0% | 30,3% |
| sakthai-context-3b-merged-v6 | 3B | pesos completos | 77,3% | 89,4% | 34,0% |
| sakthai-context-3b-merged-v2 (este modelo) | 3B | pesos completos | 70,38% | 88,4% | 33,0% |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | adaptador LoRA | 65,6% | 90,6% | no disponible |
| sakthai-context-0.5b-merged-v8 | 0,5B | pesos completos | 47,6% | 84,4% | no disponible |
| Qwen2.5-3B-Instruct (base, plantilla nativa) | 3B | pesos completos | 84,1% | no disponible | no disponible |

Este modelo está reemplazado por 3b-merged-v8.1, que obtiene 86,5% AST frente al 70,38% de la versión v2, y por v6, que obtiene 77,3%.

## Limitaciones y advertencias
- Estado obsoleto: la model card indica explícitamente que este modelo está reemplazado por sakthai-context-3b-merged-v8.1.
- Rendimiento inferior al modelo base: con su plantilla nativa, Qwen2.5-3B-Instruct obtiene 84,1% AST en BFCL v3 frente al 70,4% de este modelo. El autor lo reconoce en una corrección de la propia model card.
- Licencia no comercial: Qwen Research License, uso comercial prohibido. La propia card advierte que una versión anterior indicaba erróneamente Apache 2.0.
- Idiomas: solo inglés; no hay soporte declarado de español ni otros idiomas.
- Longitud de contexto: no documentada en la información disponible.
- Riesgo de alucinación: no cuantificado en los benchmarks proporcionados; la tasa de respuestas estrictas en bench-v2 es baja (33%), lo que indica que la precisión estricta en argumentos es limitada.
- Tareas de selección frente a generación: aunque la precisión de selección es alta (88-93%), la precisión estricta de argumentos es considerablemente menor, lo que puede afectar a producción si se exige formato exacto.
- Sin métricas de seguridad, sesgos u alineación documentadas.
- Repositorio con pocas interacciones (1 like), lo que dificulta la validación por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador origen del merge: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Versión recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Dataset de evaluación SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
