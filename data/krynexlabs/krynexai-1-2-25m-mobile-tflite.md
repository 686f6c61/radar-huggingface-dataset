# KrynexLabs/KrynexAI-1.2-25M-Mobile-TFLite

## Resumen

KrynexAI-1.2-25M-Mobile-TFLite es un modelo de lenguaje de 24,49 millones de parámetros publicado por KrynexLabs, especializado en generación de texto conversacional en inglés. Deriva de basically-ai/Pebble-25M mediante un ajuste supervisado (SFT) adicional, y combina una arquitectura híbrida entre bloques de espacio de estados Mamba2 y bloques de atención Transformer clásicos, con un patrón repetitivo de 3 bloques Mamba2 por cada bloque de atención.

El modelo se optimizó durante el preentrenamiento con un esquema de optimizadores dividido: Muon para los pesos bidimensionales ocultos y AdamW para embeddings, normalizaciones y escalares. Su vocabulario de 2.048 tokens con BPE a nivel de bytes y su ventana de contexto de 2.048 tokens lo sitúan en la categoría de modelos ultrafinitos, aptos para entornos con memoria muy restringida.

Resulta relevante ahora porque el ecosistema de modelos de menos de 50 millones de parámetros está creciendo en eficiencia lineal con modelos de estado (Mamba2) y permite despliegues en hardware muy modesto. Sin embargo, la model card avisa de que la implementación de Mamba2 depende de kernels de CUDA/Triton, por lo que, a pesar del sufijo "Mobile-TFLite" en el identificador del repositorio, no se documenta un artefacto TFLite funcional en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (3 bloques Mamba2 : 1 bloque de atención) |
| Parametros totales | ~25 millones; 24.486.710 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 0,1 GB) |
| Dimension oculta | 608 |
| Capas | 8 (6 Mamba2, 2 de atención) |
| Vocabulario | 2.048 tokens (BPE a nivel de bytes) |
| Precisión de entrenamiento | fp32 master weights con bf16 autocast |

## Arquitectura y entrenamiento

El modelo usa una arquitectura híbrida autoregresiva de 8 capas con 6 bloques Mamba2 y 2 bloques de atención, repartidos en un patrón repetitivo de 3 Mamba2 : 1 atención. La dimensión oculta es 608 y el tokenizador BPE a nivel de bytes cuenta con 2.048 entradas, un vocabulario muy reducido que abarata el coste de los embeddings y permite representaciones más compactas en disco (repo de 0,1 GB). El preentrenamiento se realizó sobre unos 25.000 millones de tokens, procedentes de una mezcla de FineWeb-Edu (30 %), DCLM (20 %), Cosmopedia-v2 (15 %), FineMath-4+ (15 %), FinePhrase (12 %) y NPset (8 %). El ajuste supervisado posterior usó unos 250 millones de tokens.

Una innovación destacable es el reparto de optimizadores: Muon aplicó aceleración de segundo orden a las matrices de pesos ocultos (2D) mientras AdamW gestionó embeddings, normalizaciones y escalares. La implementación de Mamba2 es personalizada, requiere CUDA/Triton y recomienda GPUs Ampere o superior. No se documenta RLHF ni DPO, solo SFT sobre el modelo base Pebble-25M.

## Capacidades

- Generación de texto autoregresiva y conversación de un solo turno o multiturno simple.
- Modelo de chat ajustado por SFT, con etiquetas especiales de conversación (formato no detallado en la información disponible).
- Capacidad básica de seguimiento de instrucciones y respuesta a preguntas de conocimiento general en inglés.
- Soporte limitado de razonamiento de varios pasos y matemáticas simples, condicionado por el tamaño (25 M) y la ventana de contexto (2.048 tokens).
- Tool calling / function calling: no disponible según la información proporcionada.
- Agentes y multi-step reasoning: no disponible de forma explícita; el contexto y el tamaño hacen que las trayectorias largas sean poco fiables.
- Visión, audio u otras modalidades: no disponible; el pipeline es exclusivamente text-generation.
- Multilingüe: no; solo inglés.

## Casos de uso

- Autocompletado y asistencia de escritura en dispositivos con poca memoria: al ocupar del orden de 0,1 GB en safetensors y usar capas Mamba2 de coste lineal, el modelo puede embeberse en aplicaciones locales con una GPU de gama media o incluso soluciones portátiles con kernels optimizados, aunque no se documenta artefacto TFLite.
- Clasificación, etiquetado y filtrado rápido de textos cortos en inglés: con una ventana de 2.048 tokens y un vocabulario reducido, es viable procesar grandes volúmenes de texto en pipelines batch con coste muy bajo.
- Bots de comunicación corta o formularios conversacionales (pregunta-respuesta acotada): su tamaño permite respuestas rápidas y desplegables en entornos con recursos limitados.
- Experimentación académica en arquitecturas híbridas SSM+atención: replica el patrón 3:1 y el esquema de optimizadores Muon+AdamW, útil para estudiar el impacto de las capas Mamba2 en modelos de menos de 30 M.
- Generación de código o datos sintéticos breves (plantillas, tests, prompts cortos) como generador auxiliar en pipelines de destilación o aumento de datos, aunque con fiabilidad limitada por tamaño.
- Pruebas de cuantización y despliegue extremo a extremo: sirve como banco de pruebas para medir latencia y memoria con kernels Mamba2 personalizados en GPUs Ampere o posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,1-0,5 GB en fp32/bf16 para los pesos (24,49 M de parámetros), más overhead de activaciones y buffers de estado de Mamba2; no se especifica cifra oficial.
- GPU recomendadas: la model card indica GPUs Ampere-class o superiores (p. ej., A100, RTX 3090/4090) para ejecutar los kernels CUDA/Triton de Mamba2; no se confirma funcionamiento en CPU.
- Cabida en GPU de consumo: sí, en GPUs con CUDA y soporte Ampere o superior (RTX 3090, 4090, 4070 Ti, etc.); no se garantiza en tarjetas pre-Ampere ni en Apple Silicon.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido para el modelo y el tokenizador); no se documentan pesos GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrynexAI-1.2-25M-Mobile-TFLite | 24,49 M | 2.048 | Híbrido Mamba2/Transformer | Apache 2.0 | Hugging Face |
| basically-ai/Pebble-25M (base) | ~25 M | no disponible | Misma familia híbrida | no disponible en la información | Hugging Face |
| Alternativas de 20-50 M con licencia Apache | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento comparado publicados; las diferencias se limitan al tamaño (24,49 M) y a la licencia (Apache 2.0), y el modelo base Pebble-25M es la referencia natural para comparar el impacto del SFT.

## Limitaciones y advertencias

- Tamaño muy reducido (24,49 M): la fiabilidad del razonamiento, el conocimiento factual y la coherencia a largo plazo es baja; el riesgo de alucinación es alto.
- Solo inglés; cualquier petición en otro idioma produce resultados degradados.
- Ventana de contexto corta (2.048 tokens): no apto para documentos extensos, RAG con contexto largo ni conversaciones muy prolongadas.
- Vocabulario reducido (2.048 tokens): la tokenización es más fragmentada y la calidad de generación en dominios específicos puede resentirse.
- No se documenta soporte de tool calling, agentes ni multi-step reasoning; no usar en pipelines que lo exijan.
- Implementación personalizada con `trust_remote_code=True`: revisar el código al cargar en producción y auditar dependencias de CUDA/Triton.
- No se documenta un artefacto TFLite funcional pese al sufijo "Mobile-TFLite" en el identificador del repositorio; validar el despliegue en el destino antes de asumirlo.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; el modelo base Pebble-25M debe tenerse en cuenta en la atribución.
- No hay benchmarks publicados ni comparativa de latencia/throughput, por lo que la evaluación debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.2-25M-Mobile-TFLite
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
