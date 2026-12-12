# flintglass/PrismTool-Clean-4B

## Resumen

PrismTool-Clean-4B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, desarrollado por Flintglass Labs, especializado en function calling, uso de herramientas (tool use) y abstención (abstention) en entornos de agentes. El modelo parte de una base de 4.205.751.296 parámetros y se ha entrenado exclusivamente con el corpus sintético propio `flintglass/PrismTool-Clean-Corpus`, bajo licencia Apache-2.0 y sin datos de terceros con restricciones (el autor declara cero uso de Salesforce xLAM y cero datos gated o no comerciales).

El problema que aborda es concreto: los modelos pequeños suelen fallar en dos extremos del comportamiento agéntico, o bien invocan herramientas cuando no deben, o bien no se abstienen cuando falta un parámetro obligatorio o la acción solicitada no está soportada. PrismTool-Clean-4B se entrena específicamente para llamadas simples, llamadas en paralelo, desambiguación frente a distractores y abstención ante parámetros ausentes o acciones no soportadas, manteniendo una salida JSON válida.

Es relevante por su combinación de tamaño reducido (apto para edge), licencia permisiva y foco en fiabilidad de tool calling, un aspecto crítico en pipelines de agentes en producción. El autor publica además cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0) en un repositorio separado, lo que facilita el despliegue en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2.6 GB), Q5_K_M (2.9 GB), Q8_0 (4.2 GB); pesos base en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5. El entrenamiento se realizó mediante LoRA con rango `r=64` aplicado a todas las capas lineales (all-linear), y los adaptadores se fusionaron (merged) en los pesos base en BF16 limpio. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su naturaleza sintética.

El corpus de entrenamiento, `flintglass/PrismTool-Clean-Corpus`, contiene 5.000 tareas verificadas por esquema y a ciegas, distribuidas en cinco categorías: llamada simple, llamada en paralelo, desambiguación con distractores, abstención por parámetro obligatorio ausente y abstención por acción no soportada. El autor declara que el corpus es 100% sintético y Apache-2.0, sin texto de terceros. La selección del checkpoint se hizo estrictamente sobre el conjunto de validación (n=500, exactitud 100,00%), eligiendo la época 1. No se menciona uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de instrucciones en inglés.
- Function calling y tool use: emisión de llamadas a herramientas en formato JSON estructurado.
- Llamadas en paralelo (parallel tool calls) a múltiples funciones en una sola respuesta.
- Desambiguación frente a herramientas distractoras con nombres o firmas similares.
- Abstención explícita cuando falta un parámetro obligatorio o la acción solicitada no está soportada.
- Salida JSON válida de forma consistente (100,00% en el conjunto de test reportado).
- Comportamiento orientado a agentes y razonamiento multi-paso en el contexto de selección de herramientas.
- Capacidad de desactivar el modo de razonamiento (`enable_thinking=False`) para inferencia directa y determinista.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Atención al cliente automatizada con agentes: el modelo decide cuándo consultar una API de pedidos, cuándo escalar a un humano y cuándo abstenerse si el usuario no proporciona un identificador obligatorio, reduciendo llamadas erróneas en producción.
- Orquestación de herramientas en asistentes de código: selecciona entre funciones como ejecutar tests, leer archivos o consultar documentación, y emite llamadas en paralelo cuando las operaciones son independientes.
- Pipelines de CI/CD con function calling: integrado como paso de decisión que invoca herramientas de build, despliegue o linting, con salida JSON válida que facilita el parseo automático.
- Despliegue en edge y dispositivos con recursos limitados: las cuantizaciones GGUF Q4_K_M (2,6 GB) y Q5_K_M (2,9 GB) permiten ejecución en hardware de consumo o embebido.
- Enrutamiento de consultas (query routing): clasifica la intención del usuario y decide qué herramienta invocar o si debe abstenerse ante peticiones fuera de alcance.
- Evaluación y benchmarking de fiabilidad agéntica: sirve como referencia de modelo pequeño con alta tasa de abstención correcta (98,90% en test) para comparar sistemas de agentes.
- Automatización de formularios y validación: detecta parámetros faltantes y solicita la información necesaria en lugar de inventar valores.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test sintético (n=500, cuatro dominios disjuntos), con decodificación greedy idéntica (`temperature=0.0`, `max_tokens=512`, `enable_thinking=False`):

| Modelo | Overall exacto | Tool call exacto | Abstención exacta | JSON válido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 84,60% | 95,30% | 65,75% | 98,20% | 90,6 |
| PrismTool-Clean-4B | 99,20% | 99,37% | 98,90% | 100,00% | 72,6 |
| Delta vs base | +14,60 pts | +4,07 pts | +33,15 pts | +1,80 pts | -18,0 (-20%) |

Referencias externas no ajustadas (vía OpenRouter, n=500):

| Modelo | Overall exacto | Tool call exacto | Abstención exacta | JSON válido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (referencia) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (referencia) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B (referencia) | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 (referencia) | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B (referencia) | 93,60% | 94,04% | 92,82% | 96,40% |

Nota: el autor advierte que el conjunto de test comparte la misma pipeline de generación sintética que entrenamiento y validación, aunque con dominios disjuntos. No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 8,4 GB de pesos; Q8_0 unos 4,2 GB; Q5_K_M unos 2,9 GB; Q4_K_M unos 2,6 GB (más overhead de contexto y KV cache).
- GPU recomendadas para BF16: A100, H100, L40S o RTX 4090 (24 GB) con margen amplio para contexto.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF en tarjetas de 8-12 GB (RTX 3060, RTX 4060, RTX 4070) y en hardware de 6-8 GB con Q4_K_M a contextos moderados.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para pesos safetensors en BF16; también transformers con `enable_thinking=False` para decodificación determinista.
- Latencia y throughput: no disponibles en la información proporcionada; el autor reporta una reducción del 20% en tokens medios de salida frente a la base (72,6 frente a 90,6), lo que implica menor coste por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall exacto (test autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTool-Clean-4B | 4,2B | no disponible | 99,20% | Apache-2.0 | Hugging Face + GGUF |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 84,60% | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B (referencia) | 35B (MoE, A3B activos) | no disponible | 93,60% | no disponible | OpenRouter |
| DeepSeek-V3.2 (referencia) | no disponible | no disponible | 95,80% | no disponible | OpenRouter |

La comparativa se limita a los datos publicados por el autor sobre su propio conjunto sintético; no hay resultados cruzados en benchmarks estándar que permitan una comparación independiente.

## Limitaciones y advertencias

- Idioma: solo inglés según la model card; el rendimiento en castellano u otros idiomas no está evaluado.
- Especialización estrecha: el ajuste se centra en tool calling y abstención; puede degradar capacidades generales de conversación o conocimiento respecto a la base.
- Riesgo de sobreajuste al formato del corpus sintético: el test comparte pipeline de generación con entrenamiento y validación, por lo que las cifras reportadas pueden no trasladarse a dominios reales.
- Sesgos: no se documentan análisis de sesgo; al ser un modelo pequeño entrenado con datos sintéticos, puede heredar sesgos de la base Qwen3.5-4B.
- Alucinación: aunque la abstención es alta en el conjunto evaluado, no hay garantía de abstención correcta ante esquemas de herramientas no vistos.
- Contexto: la longitud de contexto no está especificada; conviene verificarla en la configuración del modelo base antes de desplegar en producción.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar el cumplimiento de la licencia del modelo base.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTool-Clean-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismTool-Clean-4B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
