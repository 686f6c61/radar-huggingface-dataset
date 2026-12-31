# hletrd/Qwen3-4B-Uncensored-MLX-4bit

## Resumen

hletrd/Qwen3-4B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen3-4B de Alibaba Qwen, modificada mediante la técnica de "abliteration" para eliminar los mecanismos de rechazo (refusals) del modelo original. El resultado es un modelo de 4.000 millones de parámetros orientado a generación de texto conversacional sin filtros de contenido, empaquetado específicamente para ejecutarse en el framework MLX de Apple (Apple Silicon).

El modelo parte de Qwen3-4B, un transformer denso de la familia Qwen3 con soporte de modo de razonamiento (thinking mode), tool calling y una ventana de contexto nativa de 32.768 tokens extensible hasta 131.072. La cuantización a 4 bits reduce el repositorio a 2,3 GB, lo que permite inferencia local en equipos con memoria unificada moderada (Mac con chip M-series).

Su relevancia actual es doble: por un lado, ofrece una alternativa sin censura para investigación en seguridad de modelos, evaluación de sesgos y generación de contenido creativo sin restricciones; por otro, demuestra el ecosistema de cuantización MLX aplicado a modelos recientes de Qwen. El acceso está restringido (gated) en Hugging Face y requiere aceptar las condiciones del repositorio. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a 4 bits en formato MLX |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B); recuento sin verificar en el repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; extensible hasta 131.072 en el modelo base (no confirmado tras cuantización) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Inglés (según metadatos del repo); el modelo base Qwen3-4B soporta más de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de la familia Qwen3, entrenada por Alibaba Qwen con un pipeline que combina preentrenamiento a gran escala, ajuste supervisado y optimización por preferencias. Qwen3 introduce un modo de razonamiento híbrido (thinking mode) que permite alternar entre respuestas directas y cadenas de razonamiento más largas mediante etiquetas think. El modelo soporta tool calling nativo y fue entrenado con datos multilingües aunque el repositorio derivado declara únicamente inglés en sus metadatos.

Sobre este modelo base, el autor hletrd aplicó una cuantización MLX a 4 bits y una modificación de tipo abliteration: una técnica de edición de pesos que identifica la dirección en el espacio de activaciones asociada al rechazo de peticiones y la proyecta fuera de las matrices de pesos, reduciendo la probabilidad de respuestas negativas sin reentrenamiento completo. No se dispone de información sobre el proceso exacto de abliteration (número de capas intervenidas, dataset de calibración, métricas de daño colateral). Los tags del repo referencian los papers arXiv:2309.00071 (técnica de abliteration) y arXiv:2505.09388 (Qwen3).

## Capacidades

- Generación de texto conversacional multi-turno sin filtros de contenido, gracias a la modificación de abliteration.
- Modo de razonamiento híbrido (etiquetas think) heredado de Qwen3, con cadena de pensamiento opcional.
- Tool calling y function calling nativo para integración con agentes.
- Razonamiento multi-paso y soporte de flujos agénticos.
- Generación de código y resolución de problemas matemáticos (capacidades heredadas del base).
- Capacidades multilingües del modelo base (más de 100 idiomas), aunque el repo declara solo inglés en metadatos.
- Ejecución local optimizada para Apple Silicon mediante el framework MLX.

## Casos de uso

- Investigación en seguridad de IA: uso del modelo para evaluar cómo la abliteration altera la tasa de rechazos, medir sesgos residuales y estudiar la robustez de las salvaguardas. Adecuado por ser una variante controlada del mismo base.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas sensibles que el modelo original rechazaría. Adecuado por la eliminación de refusals.
- Red teaming y pruebas de robustez: generar prompts adversarios y respuestas límite para validar sistemas de moderación. Adecuado por su comportamiento permisivo.
- Asistentes conversacionales locales en Mac: despliegue en Apple Silicon con MLX, contexto de 32K tokens y 2,3 GB de pesos, viable en portátiles con memoria unificada.
- Agentes con tool calling: integración en flujos automatizados que requieren function calling y razonamiento multi-paso, mediante el modo think del base.
- Generación de código en entornos aislados: uso offline para autocompletado y scripting en pipelines locales sin conexión, aprovechando la cuantización 4 bits.
- Evaluación comparativa de cuantizaciones: benchmark de degradación de calidad entre el base en BF16 y esta variante 4 bits MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 2,3 GB de pesos en 4 bits más overhead de contexto KV. En Apple Silicon comparte la memoria unificada del sistema.
- GPU recomendadas: chips Apple M-series (M1/M2/M3/M4) con al menos 8 GB de memoria unificada para contexto moderado; 16 GB o más para contexto de 32K tokens.
- No está diseñado para GPU NVIDIA: el formato MLX es específico de Apple Silicon. No cabe en consumer GPU NVIDIA sin reconversión a GGUF o safetensors estándar.
- Opciones de despliegue: framework MLX (mlx-lm / mlx_lm.generate, mlx_lm.server); el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI tras reconversión, pero esta variante MLX no es directamente compatible con esas herramientas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-4bit | 4B (dense) | 32K nativos (base) | MLX 4 bits | Apache 2.0 | Abliterated, solo Apple Silicon |
| Qwen/Qwen3-4B | 4B (dense) | 32K nativos, 131K extensible | safetensors BF16 | Apache 2.0 | Modelo base con filtros |
| Otras variantes abliterated de Qwen3-4B | 4B (dense) | 32K | GGUF/MLX/safetensors | Apache 2.0 | Disponibilidad variable; no verificado en esta búsqueda |

No se dispone de benchmarks comparativos publicados en la información disponible que permitan evaluar la degradación de calidad de la abliteration o de la cuantización 4 bits frente al base.

## Limitaciones y advertencias

- Riesgo de contenido dañino: la abliteration elimina los rechazos, por lo que el modelo puede generar contenido ilegal, peligroso u ofensivo sin advertencia. No apto para aplicaciones de cara al público sin moderación externa.
- Alucinación: al igual que modelos de 4B parámetros, presenta alucinaciones sustanciales y menor fiabilidad factual que modelos mayores.
- Degradación por doble intervención: la cuantización 4 bits y la abliteration pueden degradar de forma acumulada capacidades de razonamiento, código y matemáticas respecto al base BF16. No hay datos publicados de esta degradación.
- Idioma: el repositorio declara únicamente inglés; aunque el base Qwen3-4B es multilingüe, la cuantización y abliteration podrían afectar idiomas no verificados.
- Contexto: la extensión a 131K tokens es una propiedad del base; no está confirmado que la variante 4 bits MLX mantenga esa capacidad.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el autor puede imponer condiciones adicionales al tratarse de un repo gated; conviene revisar los términos de acceso antes de uso comercial.
- Plataforma: requiere Apple Silicon y framework MLX; no es portable a GPU NVIDIA ni AMD sin reconversión.
- Repo gated: el acceso requiere aprobación en Hugging Face, lo que puede limitar la reproducibilidad en entornos automatizados.
- Etiquetas think: el modelo puede emitir etiquetas think sin control si no se gestiona el modo de razonamiento en el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper de abliteration: https://arxiv.org/abs/2309.00071
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Framework MLX: https://github.com/ml-explore/mlx
