# EugeneEvstafev/cevra-citation-decisions

## Resumen

Cevra Citation Decisions es un modelo de decisión binaria derivado de Qwen3-0.6B, publicado por Eugene Evstafev (Evgenii Evstafev). Su propósito es asistir en la revisión editorial de textos académicos en inglés: dada una frase o pasaje, el modelo estima si el fragmento original contenía una cita bibliográfica. No es un modelo de lenguaje causal al uso, sino un clasificador de elección (choice model) que emite puntuaciones sobre dos opciones mutuamente excluyentes.

El modelo se distribuye como un adaptador LoRA de rango 8 junto con una cabeza de decisión propietaria (Unsloth Clef) y un módulo de runtime residual en FP32 obligatorio (`cevra_fp32_residual.py`). El paquete completo ocupa 4,5 GB e incluye pesos en safetensors, aunque la inferencia se realiza con la base cuantizada a 4 bits. La longitud máxima de renderizado es de 4096 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un modelo experimental de nicho con un pipeline de carga no estándar; por otro, ilustra un caso de etiquetado automático (las etiquetas se derivaron de la presencia real de citas en preprints de arXiv, no de juicio editorial humano), lo que conviene tener presente antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA rango 8 y cabeza de decisión Clef |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-0.6B); el adaptador LoRA añade parámetros no especificados |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (límite del renderizador; no se deben pasar entradas truncadas) |
| Tipos de cuantización | Base en 4 bits en inferencia; runtime residual FP32 obligatorio |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador + cabeza + tokenizer); paquete MLX experimental adicional |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-0.6B` (revisión `db4e90b8359f816f09bf5c944797ce116f26da3c`) y se entrena mediante un adaptador LoRA de rango 8 más una cabeza de decisión de Unsloth (Clef). No se trata de un checkpoint de generación causal ni de un modelo de generación JSON ordinario: la salida es una distribución sobre opciones discretas definidas en el objeto `question` (tipo `choice`, con criterios numerados). La carga y la inferencia exigen ejecutarse dentro del contexto `qwen3_fp32_residual()` proporcionado por el autor, y el runtime probado es Apple Silicon con Unsloth 2026.11.4, unsloth-zoo 2026.11.4, MLX 0.32.4, mlx-lm 0.32.2 y transformers 5.5.0.

El dataset se construyó de forma determinista a partir de preprints de arXiv en formato legible por máquina, eliminando los marcadores de cita de la entrada y usando la presencia real de citas bibliográficas en el fragmento original como etiqueta. Los splits se separaron por fuente. La consecuencia metodológica es importante: el modelo aprende un proxy imperfecto de la necesidad de cita (las prácticas de citación de los autores no equivalen a un juicio experto independiente), y su capacidad para determinar necesidad de cita no ha sido validada de forma independiente. No se documentan en la información disponible detalles sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de decisión sobre texto en inglés: emite puntuaciones para dos opciones (por ejemplo, "hay cita" / "no hay cita").
- Detección de presencia de cita bibliográfica en un fragmento, con los marcadores de cita eliminados de la entrada.
- Pregunta exploratoria de necesidad de cita ("Does this passage need a citation to a source?"), smoke-testeada solo con el modelo Ollama publicado, no con el runtime nativo.
- Procesamiento de pasajes de hasta 4096 tokens mediante el renderizador Clef.
- Salida de probabilidades por opción, apta para umbralizar y priorizar revisiones editoriales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio según la información disponible.
- Multilingüismo limitado al inglés.

## Casos de uso

- Triaje editorial de manuscritos: procesar por lotes los pasajes de un preprint y marcar aquellos con alta probabilidad de requerir cita, para que un editor humano revise solo los casos positivos. El modelo no localiza ni verifica la fuente, solo señala el fragmento.
- Control de calidad en revistas y repositorios: integrar el clasificador en un pipeline previo a la revisión por pares para detectar afirmaciones que los autores presentaron sin respaldo bibliográfico.
- Auditoría de documentación técnica y científica interna: revisar informes de I+D donde se exige trazabilidad de fuentes, usando la salida probabilística como ranking de prioridad.
- Investigación sobre prácticas de citación: analizar corpus de preprints de arXiv y comparar la predicción del modelo con la presencia real de citas para estudiar sesgos de citación por disciplina o autor.
- Filtrado previo en sistemas de revisión asistida: descartar rápidamente pasajes claramente no problemáticos y reservar el esfuerzo humano para los casos dudosos, dado el bajo coste computacional de un modelo de 0,6B.
- Prototipado en Apple Silicon: gracias al soporte MLX y al paquete merged experimental, se puede desplegar localmente en un Mac para experimentar con flujos de revisión sin infraestructura GPU dedicada.
- Generación de datasets de entrenamiento: usar las puntuaciones como señal débil para etiquetar pasajes en la construcción de corpus de revisión editorial, siempre con validación humana posterior.

## Benchmarks y rendimiento

La model card menciona métricas sobre un conjunto de test de 5800 ejemplos, pero no se incluyen los valores numéricos en la información disponible. El paquete merged experimental solo se comparó con el modelo original en ocho ejemplos retenidos, sin evaluación sobre el split de test completo.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con base de 0,6B en 4 bits y runtime residual FP32, la huella debería situarse en el rango de pocos GB, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el runtime probado es Apple Silicon (MLX), no CUDA.
- Compatibilidad con GPU de consumo: no establecida; la compatibilidad con otros loaders distintos del stack Unsloth/MLX no ha sido verificada.
- Opciones de despliegue: stack Unsloth + MLX (versiones exactas indicadas), paquete merged MLX experimental y una variante Ollama (`ollama-mlx-f32/README.md`) cuyo rendimiento no ha sido benchmarkeado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cevra Citation Decisions | 0,6B + LoRA r8 | 4096 | Clasificación binaria de presencia/necesidad de cita | no disponible | Hugging Face (MLX) |
| Qwen3-0.6B (base) | 0,6B | según configuración de Qwen3 | Generación causal general | según Qwen3 | Hugging Face |
| Clasificadores de necesidad de cita basados en BERT | no disponible | típicamente 512 | Clasificación de frases | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son un proxy automático (presencia de cita en el original de arXiv), no un juicio experto; el modelo aprende prácticas de citación de los autores, no necesidad de cita fundamentada.
- La capacidad para determinar necesidad de cita no ha sido validada de forma independiente; la pregunta exploratoria de necesidad de cita no tiene métricas publicadas.
- El modelo no localiza, verifica ni sugiere fuentes; un resultado positivo solo debe interpretarse como señal para revisión humana.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido.
- El pipeline de carga es no estándar: requiere el módulo `qwen3_fp32_residual.py`, versiones concretas de Unsloth, unsloth-zoo, MLX y transformers, y no se ha establecido compatibilidad con otros loaders.
- El límite de 4096 tokens del renderizador implica que las entradas truncadas no deben pasarse al modelo; el código de ejemplo lanza error si hay truncamiento.
- Solo soporta inglés; no hay evidencia de generalización a otros idiomas.
- El paquete merged experimental solo se validó en ocho ejemplos, por lo que no debe usarse como sustituto del adaptador original sin evaluación adicional.
- Riesgo de alucinación no aplica en el sentido generativo habitual (no genera texto libre), pero sí existe riesgo de falsos positivos y falsos negativos sistemáticos derivados del sesgo del dataset de arXiv.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EugeneEvstafev/cevra-citation-decisions
- Modelo base: https://huggingface.co/unsloth/Qwen3-0.6B
- System card (Zenodo): https://doi.org/10.5281/zenodo.24273818
- Paquete merged MLX experimental: https://huggingface.co/EugeneEvstafev/cevra-citation-decisions/tree/main/experimental-merged-mlx
- Ejemplo Ollama: https://huggingface.co/EugeneEvstafev/cevra-citation-decisions/blob/main/ollama-mlx-f32/README.md
