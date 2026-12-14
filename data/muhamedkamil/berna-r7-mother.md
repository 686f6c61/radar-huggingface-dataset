# muhamedkamil/berna-r7-mother

## Resumen

Berna R7 Mother es un modelo de lenguaje de 1,06 mil millones de parámetros desarrollado por Muhammed Kamil (Berna Labs) como implementación a gran escala de la arquitectura DNA-Kernel Plexus, presentada previamente en Berna R5. Se trata de un transformer decoder-only con atención de cabezas agrupadas (GQA), normalización RMSNorm, activación SwiGLU y embeddings atados, entrenado desde cero en una única RTX 5090 de 32 GB.

El modelo se plantea como un experimento de investigación sobre aprendizaje continuo y redes neuronales en crecimiento, con una estructura modular de seis capas (sensores, médula, plexus, células de conocimiento, DNA Kernel y registro). Su relevancia actual es limitada: el repositorio indica que el entrenamiento está en curso y que los pesos se subirán alrededor del 5 de octubre de 2026, por lo que a fecha de esta ficha no hay artefactos descargables ni resultados de benchmarks publicados.

Con 4.096 tokens de contexto, vocabulario BPE de 32.000 tokens y entrenamiento sobre 2,66B tokens (inglés, matemáticas y código), el modelo está claramente infraentrenado (~2,5 tokens por parámetro) y no ha recibido ajuste de instrucciones. Su uso previsto es la investigación y el fine-tuning como modelo base, no el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Berna), 28 capas, hidden size 1536, intermediate size 6144, 16 cabezas de atención con GQA (4 KV heads), RoPE theta 500.000, RMSNorm, SwiGLU, embeddings atados |
| Parametros totales | 1.056.265.728 (1,06B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (precisión de entrenamiento BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (datos de entrenamiento: inglés, matemáticas y código) |
| Licencia | Berna Research License v1.0 (uso de investigación gratuito; uso comercial requiere licencia separada) |
| Formato de pesos | no disponible (pesos aún no publicados; se esperan alrededor del 5 de octubre de 2026) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 28 capas, dimensión oculta de 1536, dimensión intermedia de 6144 y 16 cabezas de atención con 4 cabezas KV (GQA). Usa RoPE con theta 500.000, RMSNorm, activación SwiGLU, embeddings atados y precisión BF16. Sobre esta base se superpone la implementación R5 de DNA-Kernel Plexus, una estructura de seis capas: sensores, médula espinal, plexus (grafo dinámico con aristas actualizadas por coactivaciones), células de conocimiento (112 células, 4 por capa MLP en 28 capas), DNA Kernel (100 cromosomas × 4 genes: a, s, p, pi) y un registro SQL con UUIDs y tokens de conexión. Cada célula de conocimiento mantiene un vector 6D K = [L, W, H, D, T, E] con saturación S = ||K||_omega y un umbral S* = 0,85.

El entrenamiento se realizó sobre 2,66B tokens (inglés, matemáticas y código) durante 1 época, en una única RTX 5090 de 32 GB durante aproximadamente 6,5 días, con optimizador AdamW8bit, learning rate 3e-4 con decaimiento coseno y 500 pasos de warmup, batch de 64 × 4096 = 262.144 tokens por paso y gradient checkpointing activado. No se documenta RLHF, DPO ni ajuste de instrucciones. Según la tabla de cumplimiento R5 de la model card, el router (médula espinal) está diferido y el olvido acotado (H2) aún no se ha probado; la federación, el registro con UUIDs, los connection tokens, las 112 células de conocimiento, el DNA Kernel 100×4 y el plexus están implementados.

## Capacidades

- Generación de texto autoregresiva en inglés, con datos de entrenamiento que incluyen matemáticas y código.
- Contexto de 4.096 tokens, suficiente para documentos cortos y conversaciones de pocos turnos.
- Capacidad multilingüe limitada: la model card se describe como "multilingual" en el título, pero la etiqueta de idioma es únicamente `en` y los datos son inglés, matemáticas y código.
- Sin ajuste de instrucciones: no se garantiza seguimiento de instrucciones, formato de chat ni modo de razonamiento.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de visión, audio ni agente multi-paso.
- Sin modo de pensamiento ni etiquetas think documentadas.

## Casos de uso

- Investigación en aprendizaje continuo: el modelo sirve como referencia ejecutable de la arquitectura DNA-Kernel Plexus, con células de conocimiento, plexus dinámico y registro SQL, para estudiar crecimiento de redes y olvido acotado en un entorno controlado de 1B de parámetros.
- Fine-tuning como modelo base: al ser un modelo preentrenado sin ajuste de instrucciones, es adecuado como punto de partida para adaptación supervisada en tareas de dominio (clasificación, extracción, generación técnica) con datasets propios en inglés.
- Reproducción de experimentos: los hiperparámetros completos (AdamW8bit, lr 3e-4, batch 262.144 tokens, 6,5 días en RTX 5090) permiten reproducir el entrenamiento en hardware de consumo y validar la implementación R5.
- Estudio de eficiencia en hardware de consumo: con 1,06B parámetros y BF16, el modelo cabe en una GPU de 32 GB y permite medir throughput y latencia de un transformer de este tamaño en una única tarjeta.
- Evaluación de mecanismos de federación y registro: los componentes de registro con UUIDs, connection tokens y federación implementados permiten probar protocolos de conexión entre instancias del modelo en un entorno de laboratorio.
- Generación de código y matemáticas en bruto: aunque sin garantías de calidad por el infraentrenamiento, el modelo puede usarse para estudiar la evolución de la pérdida en tareas de código y matemáticas durante el preentrenamiento.
- Docencia y divulgación: como implementación abierta y documentada de una arquitectura modular, sirve para explicar componentes de transformers (GQA, RoPE, SwiGLU, RMSNorm) y su integración con estructuras externas de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que MMLU, GSM8K y HumanEval están pendientes, y que el modelo no reclama ser estado del arte en ningún benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1,06B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contexto completo de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,1 GB de pesos; en 4 bits, alrededor de 0,6 GB (cuantizaciones no publicadas oficialmente, pero viables con herramientas estándar una vez disponibles los pesos).
- GPU recomendadas: RTX 5090 (32 GB, hardware de entrenamiento declarado), RTX 4090, RTX 3090, A100, H100; cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) en BF16 o cuantizado.
- Opciones de despliegue: transformers (librería declarada en la model card); vLLM, llama.cpp, Ollama y TGI son compatibles en principio con transformers decoder-only, pero no hay confirmación oficial ni pesos publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Berna R7 Mother | 1,06B | 4.096 | Berna Research License v1.0 (comercial con licencia aparte) | Pesos pendientes (~5 oct 2026) | Arquitectura DNA-Kernel Plexus; sin benchmarks |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Disponible | Ajustado a instrucciones, multilingüe, benchmarks publicados |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Disponible | Multilingüe, ajustado a instrucciones, amplia adopción |
| SmolLM2 1.7B | 1,7B | 8.192 | Apache 2.0 | Disponible | Entrenado con más tokens, benchmarks publicados |

La comparativa es estructural: Berna R7 Mother es un experimento de investigación sin pesos ni evaluaciones, mientras que las alternativas son modelos de producción con licencias permisivas y resultados medidos. No se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- Infraentrenado: 1 época sobre 2,66B tokens equivale a ~2,5 tokens por parámetro, muy por debajo de lo habitual en modelos de 1B (decenas o cientos de tokens por parámetro).
- Sin ajuste de instrucciones: no seguirá instrucciones de forma fiable ni mantendrá formatos de chat.
- Solo texto: sin visión ni audio.
- Cobertura lingüística restringida: datos únicamente en inglés, matemáticas y código; el título "multilingual" no está respaldado por la etiqueta de idioma ni por los datos.
- Contexto corto: 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin benchmarks publicados: no hay evidencia empírica de calidad en MMLU, GSM8K, HumanEval ni otras tareas.
- Riesgo de alucinación elevado por el infraentrenamiento y la ausencia de ajuste.
- Pesos no disponibles: el repositorio declara que se subirán alrededor del 5 de octubre de 2026; a fecha de esta ficha no hay artefactos descargables.
- Licencia restrictiva: Berna Research License v1.0 permite uso de investigación gratuito, pero el uso comercial requiere licencia separada (contacto: info@bernalabs.com).
- Componentes incompletos: el router (médula espinal) está diferido y el olvido acotado (H2) no se ha probado; el modelo no reclama escalabilidad más allá de 1,5B parámetros ni completitud teórica.
- No apto para producción sin evaluación previa ni para aplicaciones críticas de seguridad, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/muhamedkamil/berna-r7-mother
- Repositorio GitHub: https://github.com/Berna-Labs/berna-r7
- Licencia: https://github.com/Berna-Labs/berna-r7/blob/main/LICENSE
- Paper DNA-Kernel Plexus (Zenodo): https://zenodo.org/records/23015308
- DOI Zenodo Berna R7: https://doi.org/10.5281/zenodo.23037065
- DOI Mendeley: https://doi.org/10.17632/k24wwx6tp6.1
