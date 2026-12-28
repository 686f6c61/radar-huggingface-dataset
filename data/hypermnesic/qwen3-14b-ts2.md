# hypermnesic/Qwen3-14B-TS2

## Resumen

Qwen3-14B-TS2 es una variante podada estructuralmente de Qwen/Qwen3-14B publicada por el usuario hypermnesic. Aplica una técnica propia denominada Toposynthesis (TS²), que elimina físicamente el 30 % de las unidades MLP de la red sin dejar máscaras dispersas en inferencia, preservando los ejes efectivamente utilizados por el modelo. El resultado es un checkpoint autónomo en safetensors de 22 059,7 MB en BF16, derivado de los pesos originales con modificaciones.

El modelo conserva la arquitectura transformer densa y el tokenizador del Qwen3-14B original, con 11.559.910.400 parámetros registrados en los metadatos del Hub. Su relevancia radica en que el proceso de compactación es físico y previo a la cuantización, por lo que puede combinarse después con INT8, INT4 o GGUF, lo que lo sitúa como una herramienta de reducción de huella para despliegues locales junto a RAG y QLoRA.

La ficha se basa en la información pública del Hub y la model card; la evaluación publicada se limita a una tabla de NLL y KL en un conjunto de validación retenido con presupuesto igualado (30 % de unidades MLP eliminadas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-14B, con poda estructural de unidades MLP (TS²) |
| Parámetros totales | 11.559.910.400 (metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | El checkpoint se distribuye en BF16; la model card indica compatibilidad con cuantización posterior INT8, INT4 y GGUF |
| Idiomas soportados | Francés (fr), inglés (en) |
| Licencia | Apache 2.0 (obra derivada, pesos modificados) |
| Formato de pesos | safetensors (repo de 23,1 GB; export BF16 de 22 059,7 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B y aplica Toposynthesis (TS²), un método guiado por uso de poda estructurada de anchura con compactación física directa de los tensores MLP. Se elimina el 30 % de las unidades MLP preservando los ejes realmente utilizados por la red; al ser una eliminación física, no hay máscara dispersa en tiempo de inferencia. La model card declara que la compactación se ejecuta antes de cualquier reducción de precisión numérica, de modo que la cuantización posterior (INT8, INT4, GGUF) es una operación independiente y secuencial; no se ha medido ganancia combinada.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores. La model card no menciona técnicas como decodificación especulativa ni atención lineal. El `config.json` incluye los campos `ts2_derived: true` y `ts2_variant` para trazar la filiación de derivados cuantizados.

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Razonamiento y generación de código heredados de la base Qwen3-14B, aunque no se documentan métricas propias en la model card.
- Compatibilidad con inferencia mediante `transformers` y `text-generation-inference` (etiqueta `endpoints_compatible`).
- Checkpoint autónomo listo para cuantización posterior a INT8, INT4 o GGUF sin máscaras dispersas.
- Trazabilidad de derivados mediante los campos `ts2_derived` y `ts2_variant` en `config.json`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think en la información proporcionada.

## Casos de uso

- Reducción de huella en despliegue local: sustituir Qwen3-14B por esta variante con un 30 % menos de unidades MLP permite ahorrar memoria y ancho de banda antes de aplicar cuantización INT4 o GGUF, manteniendo el formato safetensors estándar.
- Evaluación técnica de métodos de poda: la tabla NLL/KL frente a poda por magnitud lo convierte en una referencia práctica para comparar estrategias de compactación con presupuesto igualado.
- Asistentes conversacionales en inglés y francés: la etiqueta `conversational` y los idiomas declarados lo orientan a despliegues bilingües de chat, siempre que se valide la degradación introducida por la poda.
- Servicios con Text Generation Inference: las etiquetas `text-generation-inference` y `endpoints_compatible` permiten levantarlo como endpoint compatible con la API habitual de TGI sin cambios de contrato.
- Base para ajuste fino con QLoRA: al ser un checkpoint denso y cuantizable, puede cargarse en flujos de adaptación ligera sobre hardware de menor memoria que el modelo original.
- Pipelines de RAG en local: la model card lo sitúa explícitamente junto a RAG como herramienta de reducción de huella, útil cuando el presupuesto de VRAM obliga a recortar el modelo generador antes que el índice.
- Trazabilidad de derivados cuantizados: los campos `ts2_derived` y `ts2_variant` permiten auditar en producción de qué checkpoint base procede cada artefacto cuantizado.

## Benchmarks y rendimiento

La model card publica una única evaluación con presupuesto igualado (30 % de unidades MLP eliminadas, conjunto de validación retenido):

| Variante | NLL referencia completa | NLL poda por magnitud | NLL TS² | KL frente a completo | Tamaño de export |
|---|---:|---:|---:|---:|---:|
| Qwen3-14B-TS2 | 2,8423 | 8,3379 | 3,0331 | 0,2999 | 22 059,7 MB |

Valores más bajos de NLL y KL son mejores. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 22 GB de pesos, más overhead de claves y valores; con precisión completa el modelo exige GPUs de 40 GB o superiores para margen operativo.
- En INT8: aproximadamente 11-12 GB de pesos, viable en RTX 4090 (24 GB) y A6000.
- En INT4/GGUF: aproximadamente 6-8 GB de pesos, cabe en GPUs de consumo como RTX 4080 o RTX 4070 Ti, con cuantizaciones más agresivas posibles en tarjetas de 8 GB si se reduce el contexto.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para BF16 y servicio concurrente; RTX 4090 para cuantización INT8/INT4.
- Opciones de despliegue: `transformers`, Text Generation Inference (etiquetas `text-generation-inference` y `endpoints_compatible`), y, tras conversión, `llama.cpp` u Ollama mediante GGUF; vLLM no está documentado en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-TS2 | 11.559.910.400 (30 % de MLP eliminado) | No disponible | NLL 3,0331; KL 0,2999 frente a referencia | Apache 2.0 | Checkpoint safetensors en el Hub |
| Qwen/Qwen3-14B (base) | No disponible en la información proporcionada | No disponible | NLL de referencia completa 2,8423 en la misma validación | Apache 2.0 | Hugging Face |
| Poda por magnitud al 30 % de MLP | Mismo presupuesto de poda | No disponible | NLL 8,3379 en la misma validación | Depende de la base | No distribuido como checkpoint en la información disponible |

La comparativa se limita a la evaluación publicada en la model card; no hay datos propios de otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La poda elimina el 30 % de las unidades MLP, lo que degrada la calidad respecto a la referencia completa: la NLL sube de 2,8423 a 3,0331 y el KL frente al modelo original es de 0,2999.
- Solo se documentan inglés y francés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No se especifican la longitud de contexto soportada ni posibles ajustes en `config.json` respecto al Qwen3-14B original.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad, seguridad ni tasas de alucinación; la poda añade una fuente adicional de error.
- Licencia Apache 2.0 con pesos modificados: uso comercial permitido, pero conviene conservar los avisos de licencia y el rastro de filiación (`ts2_derived`, `ts2_variant`).
- No se ha medido la ganancia combinada de poda y cuantización posterior; la model card lo advierte explícitamente ("no combined gain has been measured so far").
- Publicación muy reciente (25 de diciembre de 2026) con 72 descargas y 0 likes: sin validación comunitaria ni reportes independientes.
- El autor indica que la extensión del método a otras arquitecturas es trabajo interno dedicado, por lo que no hay garantías de soporte o actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypermnesic/Qwen3-14B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Sitio del autor: https://hypermnesic.ai
