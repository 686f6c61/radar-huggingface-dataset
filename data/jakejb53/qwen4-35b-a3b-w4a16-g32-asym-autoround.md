# jakejb53/Qwen4-35B-A3B-W4A16-G32-asym-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-G32-asym-AutoRound es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B, publicada por el usuario jakejb53 (no por el equipo de Qwen). El objetivo declarado es conservar la máxima precisión posible con la ventana de contexto completa de más de 500K tokens, permitiendo cuatro peticiones concurrentes en dos RTX 3090 con vLLM. Se trata, por tanto, de un artefacto de despliegue orientado a reducir el coste de VRAM de un modelo grande sin sacrificar las partes sensibles del mismo.

El modelo base es un transformer híbrido de tipo MoE (Qwen4MoeForConditionalGeneration) con 40 capas: 30 de atención lineal (Gated DeltaNet) y 10 de atención dispersa. Contiene 256 expertos con 8 activos por token, además de una tabla de n-gramas de 20,5B parámetros, una torre de visión y una cabeza MTP (multi-token prediction). El checkpoint cuantizado ocupa 28.911.376.275 parámetros en safetensors, con un peso en disco de unos 68 GB frente a los 113,7 GB del BF16 original.

La relevancia de esta ficha es práctica: demuestra una estrategia de cuantización selectiva (solo los expertos enrutados se comprimen a 4 bits, todo lo demás permanece en BF16) que permite servir un modelo multimodal de gran contexto en hardware de consumo profesional. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal (Gated DeltaNet) y atención dispersa; multimodal (image-text-to-text) |
| Parámetros totales | 28.911.376.275 (checkpoint cuantizado); modelo base Qwen4-35B-A3B |
| Parámetros activos | 8 de 256 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | Más de 500K tokens (objetivo declarado de la cuantización) |
| Tipos de cuantización | W4A16 asimétrica, grupo de 32, escalas FP16, ~4,6 bpw; packing AWQ GEMM |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards + archivo MTP), transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida de 40 capas: 30 capas de atención lineal basada en Gated DeltaNet y 10 capas de atención dispersa con su propio indexador. El tamaño oculto es 2048, con 256 expertos y 8 activos por token. Incorpora componentes poco habituales: una tabla de n-gramas de 20,5B parámetros distribuida en 128 shards (38 GiB en BF16), una torre de visión para entrada de imagen, una cabeza MTP de 797 tensores (1,6 GB) y mezcladores de hiperconexión y proyecciones PLE.

La cuantización se realizó con AutoRound 0.17.0-dev, usando el algoritmo SignRoundV2 con inicialización NeUQI, 600 iteraciones de ajuste por bloque, batch de 8 y tasa de aprendizaje 1/600 con decaimiento lineal. Solo se cuantizaron las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados (30.720 módulos: 40 × 256 × 3). Todo lo demás permanece en BF16: atención lineal, atención dispersa e indexador, experto compartido, router, gates, mezcladores de hiperconexión, proyecciones PLE, normas, tabla de n-gramas, embeddings, lm_head, torre de visión y cabeza MTP.

La calibración usó 512 secuencias de 2.048 tokens: 256 de ultrachat_200k, 192 de OpenCodeInstruct y 64 de pile-10k. Los conjuntos de chat se renderizaron con el tokenizador nativo de Qwen4 a esfuerzo de razonamiento alto y sin system prompt por defecto; pile-10k se usó como texto en bruto. El ajuste completo tardó 2 h 09 min en dos RTX PRO 6000 Blackwell, con un pico de 57 GB de RAM y 71 GB y 48 GB de VRAM respectivamente.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento con etiquetas think (el modelo base lo soporta; la calibración se hizo a esfuerzo alto).
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Generación de código: el conjunto de calibración incluye OpenCodeInstruct, lo que preserva el rendimiento en tareas de programación.
- Contexto extremadamente largo (más de 500K tokens), apto para documentos completos, repositorios o conversaciones muy extensas.
- Predicción multi-token (cabeza MTP) que puede habilitar decodificación especulativa en el modelo base.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente: no confirmadas explícitamente en la información disponible.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Análisis de repositorios completos: con más de 500K tokens de contexto, el modelo puede ingerir un proyecto de código entero y responder preguntas sobre dependencias, arquitectura o errores, manteniendo la calidad de los expertos cuantizados gracias a la calibración con OpenCodeInstruct.
- Asistencia sobre documentación extensa: procesar manuales técnicos, contratos o normativas de cientos de miles de tokens en una sola pasada, sin trocear el documento, para extraer cláusulas o resúmenes.
- Despliegue económico en dos RTX 3090: el objetivo declarado de cuatro peticiones concurrentes con contexto completo lo hace adecuado para prototipos de investigación y equipos pequeños que no disponen de A100/H100.
- Razonamiento sobre capturas y diagramas: la torre de visión en BF16 permite combinar entrada de imagen con preguntas de texto, por ejemplo para interpretar diagramas de arquitectura o gráficos.
- Generación de código en pipelines internos: el modelo puede integrarse en flujos de revisión o generación de parches, aunque la licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.
- Evaluación de cuantizaciones: sirve como referencia para comparar la pérdida de precisión de W4A16 frente al BF16 en tareas de razonamiento y código, dado que el autor documenta el esquema completo.
- Investigación en decodificación especulativa: la cabeza MTP conservada en BF16 permite experimentar con predicción multi-token sobre un modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta el proceso de cuantización (4,6 bpw, 600 iteraciones, 512 muestras de calibración) y los requisitos de hardware del ajuste, sin métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa unos 68 GB en disco; en BF16 el original requiere 113,7 GB. Para cargar los pesos cuantizados se necesita al menos esa cantidad de VRAM agregada, más overhead de activaciones y caché KV para el contexto largo.
- Configuración de referencia del autor: dos RTX 3090 (24 GB cada una) para cuatro peticiones concurrentes con contexto completo, según el objetivo declarado.
- GPU recomendadas: RTX 3090 en pareja, RTX PRO 6000 Blackwell (usadas en el ajuste), A100 80 GB o H100 para despliegues de una sola GPU.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU de 24 GB o superiores; no cabe en una única GPU de consumo de 24 GB por el tamaño del checkpoint.
- Opciones de despliegue: vLLM (objetivo explícito del autor), transformers; llama.cpp, Ollama y TGI no están confirmados para esta arquitectura.
- Latencia y throughput estimados: no disponibles; el autor solo indica la meta de cuatro peticiones concurrentes en dos RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-G32-asym-AutoRound (esta ficha) | 28,9B en checkpoint | Más de 500K | W4A16, ~4,6 bpw | Apache 2.0 | Hugging Face, 120 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (nominal) | Más de 500K | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada; solo se puede contrastar con el modelo base, que ofrece la misma arquitectura y contexto pero requiere 113,7 GB frente a los 68 GB de esta versión.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se debe asumir buen rendimiento en castellano u otros idiomas.
- Es una cuantización de terceros (jakejb53), no oficial de Qwen; no hay garantías de paridad con el modelo base ni benchmarks publicados.
- La cuantización W4A16 introduce pérdida de precisión en los expertos enrutados; las partes sensibles se conservan en BF16, pero el impacto exacto en tareas de razonamiento no está medido.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta versión.
- El contexto de más de 500K tokens exige caché KV muy grande; en dos RTX 3090 el margen es ajustado y puede degradar el throughput con concurrencia alta.
- La tabla de n-gramas de 38 GiB en BF16 domina el uso de memoria y no se puede cuantizar sin romper el esquema del autor.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datasets de calibración.
- Solo 120 descargas y 1 like en el momento de la consulta: comunidad pequeña, sin validación independiente conocida.
- El autor advierte que el ajuste se hizo en hardware Blackwell; el comportamiento en RTX 3090 es el objetivo, pero no está verificado con métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakejb53/Qwen4-35B-A3B-W4A16-G32-asym-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibración OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset de calibración pile-10k: https://huggingface.co/datasets/NeelNanda/pile-10k
