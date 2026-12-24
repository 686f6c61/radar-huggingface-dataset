# index0079/Llama-3-8B-Instruct-ThinkSafe-SFT-20261224

## Resumen

Llama-3-8B-Instruct-ThinkSafe-SFT-20261224 es un ajuste fino supervisado (SFT) de parámetros completos derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, publicado por el usuario index0079 en Hugging Face. El checkpoint resulta de un entrenamiento sobre 38.464 ejemplos del conjunto ThinkSafe, con una pérdida calculada sobre la respuesta del asistente y el token de fin de turno, y pesos almacenados en BF16. El modelo se distribuye con la librería `transformers` y la licencia Llama 3.

Con 8.030.261.248 parámetros y un tamaño de repositorio de 16,1 GB, se posiciona en la categoría de modelos de 8B para generación de texto conversacional. Su interés radica en que aplica un ajuste orientado a seguridad (ThinkSafe) sobre una base instruct ya establecida, lo que permite evaluar si el SFT centrado en seguridad altera la utilidad general del modelo base.

La ficha se elabora con la información disponible en el Hub y en la model card; los datos que el autor no ha publicado se indican explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3 8B Instruct soporta 8.192 tokens) |
| Tipos de cuantización | No disponible; pesos publicados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Llama 3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3 de 8B parámetros, un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de 128.256 entradas, según los metadatos del modelo base `meta-llama/Meta-Llama-3-8B-Instruct`. No se publican detalles adicionales sobre configuración de capas, dimensiones ocultas ni precisión de atención en la model card.

El entrenamiento consiste en un ajuste fino supervisado de parámetros completos durante 3 épocas, que alcanza el paso de optimizador 14.424 sobre 38.464 ejemplos ThinkSafe. La pérdida cubre únicamente la respuesta del asistente y el token de fin de turno, un esquema estándar en SFT instructivo que evita penalizar los turnos del usuario. Todos los pesos se mantienen en BF16. No se documenta el optimizador, la tasa de aprendizaje, la composición detallada del dataset ThinkSafe ni si hubo etapas posteriores de RLHF o DPO; tampoco se menciona ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 3 8B Instruct.
- Ajuste orientado a seguridad mediante el conjunto ThinkSafe (38.464 ejemplos), aunque el autor no detalla qué comportamientos concretos cubre.
- Razonamiento y respuesta a instrucciones en formato chat, con pérdida en el token de fin de turno.
- Capacidades multilingües: no disponibles en la model card; hereda lo que ofrezca el modelo base.
- Soporte de tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Evaluación de seguridad en SFT: el checkpoint permite comparar la tasa de respuestas inseguras frente al Llama 3 8B Instruct original en un banco de pruebas propio, usando la misma tokenización y plantilla de chat.
- Chatbot de dominio acotado: con 8B parámetros en BF16 cabe en una GPU de 24 GB, lo que permite desplegar asistencia conversacional en un único servidor sin infraestructura distribuida.
- Generación de documentación técnica: el modelo sigue instrucciones en formato chat y puede redactar resúmenes y explicaciones a partir de contexto proporcionado por el usuario.
- Clasificación y extracción de información: el formato instructivo permite pedir salidas estructuradas (JSON, listas) sobre textos de entrada.
- Prototipado de asistentes con filtrado de contenido: al ser un ajuste centrado en seguridad, resulta adecuado para experimentar con pipelines de moderación en fase de investigación.
- Investigación académica sobre alineamiento: el checkpoint y la receta de SFT publicado (3 épocas, 14.424 pasos, 38.464 ejemplos) permiten reproducir y comparar experimentos de ajuste seguro.
- Destilación y cuantización: los pesos BF16 en safetensors sirven de punto de partida para generar versiones GGUF o AWQ y evaluar la degradación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K, TruthfulQA ni de seguridad.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 16 GB de pesos, más overhead de KV cache y activaciones; se recomienda un mínimo de 18-20 GB para contexto moderado.
- VRAM en cuantización 8 bits: alrededor de 8-10 GB; en 4 bits, entorno a 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para BF16.
- Caben en GPU de consumo: sí, en RTX 4090 (24 GB) con BF16 y en RTX 3090/4080 (16 GB) solo con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`); llama.cpp/vLLM/Ollama no están confirmados por el autor, aunque el formato safetensors permite convertirlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Instruct-ThinkSafe-SFT-20261224 | 8,03B | no disponible | Llama 3 | sin benchmarks publicados | Hugging Face (index0079) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03B | 8.192 tokens | Llama 3 | benchmarks publicados por Meta | Hugging Face (Meta) |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 tokens | Apache 2.0 | benchmarks públicos | Hugging Face (Mistral AI) |
| Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens | Apache 2.0 | benchmarks públicos | Hugging Face (Qwen) |

El checkpoint es directamente comparable con Llama-3-8B-Instruct, ya que comparte exactamente la arquitectura y únicamente difiere en el ajuste sobre ThinkSafe. Frente a Mistral 7B v0.3 y Qwen2.5 7B, la diferencia principal es la licencia (Llama 3 impone restricciones comerciales y de aceptación de uso, mientras que las otras usan Apache 2.0) y la falta de benchmarks publicados para este ajuste.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede producir salidas inexactas o dañinas y recomienda evaluar seguridad y utilidad antes de desplegarlo.
- La licencia Llama 3 impone restricciones de uso comercial y requiere aceptación de la Meta Llama 3 Community License y su Acceptable Use Policy.
- No se publican benchmarks de seguridad ni de utilidad; el efecto real del SFT sobre ThinkSafe no está cuantificado.
- Riesgo de alucinación: no se documenta ninguna mitigación específica más allá del ajuste SFT.
- Idiomas soportados: no disponibles; la cobertura multilingüe dependerá del modelo base.
- Longitud de contexto no especificada en la model card; hay que asumir la del modelo base (8.192 tokens) hasta verificación.
- Al ser un ajuste de parámetros completos durante 3 épocas, puede existir olvido catastrófico de capacidades del modelo original; se recomienda evaluar antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de consulta, por lo que carece de validación comunitaria.
- No hay información sobre filtros de contenido adicionales ni sobre el proceso de curación del dataset ThinkSafe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Instruct-ThinkSafe-SFT-20261224
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3 y Acceptable Use Policy: referenciada en el archivo LICENSE del repositorio
- Nota de atribución: referenciada en el archivo Notice del repositorio
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada
