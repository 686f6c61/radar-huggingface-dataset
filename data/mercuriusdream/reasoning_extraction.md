# MercuriusDream/reasoning_extraction

## Resumen

`reasoning_extraction` es un modelo de lenguaje causal decoder-only de 97,6 millones de parámetros desarrollado por MercuriusDream, entrenado exclusivamente en inglés y publicado bajo licencia CC-BY-4.0. Su propósito no es ser un asistente generalista, sino servir como banco de pruebas controlado para una pregunta de investigación concreta: si cambiar únicamente la pregunta formulada hace que el modelo cite una frase distinta y relevante del mismo pasaje. El modelo genera texto directamente, sin trazas intermedias de razonamiento.

La arquitectura emplea dos mecanismos propietarios etiquetados como `block-attnres` (atención con residuales por bloques) y `muonclip` (una variante de optimización basada en Muon con recorte de gradiente), implementados mediante código personalizado (`custom_code`) que requiere cargar los archivos Python del repositorio. El checkpoint `main` se seleccionó sobre un conjunto de desarrollo antes de abrir el test ciego, y en esa evaluación citó la frase correcta para ambas preguntas en 162 de 768 pares (21,09 %), frente a 0/768 de la rama `base`; además devolvió texto idéntico para ambas preguntas en 440 de 768 pares (57,29 %).

Su relevancia es metodológica más que de producto: documenta de forma inusualmente transparente el historial de entrenamiento (checkpoints Foundation-001 a Foundation-005, curvas de pérdida de 21 etapas, presupuesto de cómputo y dataset de mediciones público), lo que lo convierte en un caso de estudio reproducible sobre extracción de evidencia y fidelidad a la instrucción en modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con bloques `block-attnres` y optimización `muonclip` (código personalizado) |
| Parámetros totales | 97.573.632 (97,6 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens de prompt más 64 tokens de generación (256 en total); el runner rechaza prompts de más de 192 tokens |
| Tipos de cuantización | FP32, FP16, BF16, FP8 escalado (SafeTensors); Q8_0, Q6_K y Q4_0 (GGUF); 3, 4, 6 y 8 bits (MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | SafeTensors (repo principal), GGUF (repo `reasoning-extraction-gguf`), MLX (repo `reasoning-extraction-mlx`) |

## Arquitectura y entrenamiento

El modelo es un decoder causal de 97,6 M de parámetros con dos innovaciones técnicas declaradas en los tags: `block-attnres`, un esquema de conexiones residuales organizadas por bloques en lugar de residuales por capa, y `muonclip`, un optimizador derivado de Muon con recorte (*clipping*) de actualizaciones. Ambas están documentadas con diagramas en el repositorio de GitHub del autor y en una nota técnica (`mechanisms.md`). Los embeddings permanecieron fijos durante las dos etapas de citación, según indica la model card.

El entrenamiento se organiza en una secuencia numerada de checkpoints denominada Foundation, del Foundation-001 al Foundation-005. La rama `base` contiene el checkpoint Foundation-005, entrenado con DPO (Direct Preference Optimization). A partir de él, cuatro ramas adicionales se continúan entrenando con ejemplos sintéticos de citación de pasajes. El autor publica el historial completo: curvas de pérdida de 21 etapas (`stages.json`), datos de entrenamiento y evaluación (`training.json`), presupuesto de cómputo (`compute.json`) y el dataset `MercuriusDream/foundation-measurements`. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición del corpus más allá de describirlo como pasajes y pares de preguntas ficticios.

## Capacidades

- Generación de texto causal en inglés, orientada a la tarea específica de extraer y citar una frase de un pasaje dado en respuesta a una pregunta.
- Extracción de evidencia condicionada por la pregunta: el comportamiento evaluado es si dos preguntas distintas sobre el mismo pasaje producen citas distintas y relevantes.
- Generación directa sin trazas de razonamiento intermedias (no hay modo de pensamiento ni cadena de razonamiento explícita).
- Ejecución offline en CPU mediante un runner propio en Python 3.12 que no requiere Transformers ni PyTorch.
- Ejecución en Apple Silicon mediante un runner MLX propio que lee los SafeTensors FP32 originales sin conversión.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Evaluación de fidelidad a la instrucción en investigación: el modelo sirve como sujeto de prueba controlado para medir si la variación de la pregunta altera la evidencia citada, con métricas publicadas (21,09 % de acierto en ambos pares, 57,29 % de respuestas idénticas) que permiten replicar el experimento.
- Banco de pruebas de extracción de evidencia (*evidence extraction*): útil para comparar estrategias de prompting o de ajuste fino en una tarea acotada de citación literal de frases sobre pasajes cortos de menos de 192 tokens.
- Estudio de formatos de almacenamiento y precisión: el autor publica mediciones de seis formatos de almacenamiento por rama sobre 24 pasajes abiertos nuevos, lo que permite usar el modelo para analizar el impacto de la cuantización en tareas de copia literal.
- Docencia y reproducción de pipelines de entrenamiento: al publicar curvas de pérdida de 21 etapas, presupuesto de cómputo y checkpoints intermedios, es adecuado para enseñar el ciclo completo de preentrenamiento, DPO y ajuste posterior en un modelo que cabe en un portátil.
- Validación de infraestructura de inferencia propia: los runners nativos (CPU y MLX) permiten verificar que un entorno Python 3.12 sin dependencias pesadas reproduce las salidas de referencia antes de integrar el modelo en un pipeline mayor.
- Análisis de sesgo de copia (*copying bias*): el 57,29 % de respuestas idénticas ante preguntas distintas lo convierte en un caso práctico para estudiar cuándo un modelo pequeño ignora la condición de la pregunta y se limita a copiar texto del contexto.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las métricas de la tarea propia de citación, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica (tarea propia de citación) | `main` | `base` |
|---|---|---|
| Pares con la frase correcta para ambas preguntas | 162/768 (21,09 %) | 0/768 (0 %) |
| Pares con texto idéntico para ambas preguntas | 440/768 (57,29 %) | No disponible |
| Tamaño del conjunto de evaluación | 768 pares de preguntas ficticias | 768 pares de preguntas ficticias |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (97,6 M de parámetros), unos 0,2 GB en FP16/BF16 y menos de 0,1 GB en cuantizaciones de 4 bits, sin contar el overhead del runtime.
- GPU recomendadas: no se especifica ninguna; el modelo está pensado para ejecutarse en CPU y en Apple Silicon. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada en memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: runner nativo en CPU (`run.py` + `native_model.py`), runner MLX para Apple Silicon (`run_mlx.py`) y un adaptador opcional para `mlx-lm` que usa `generate_step` en lugar de `mlx_lm.load`. Los pesos no cargan de forma nativa en llama.cpp estándar; para los archivos GGUF comprimidos hay que usar el runner del repositorio `reasoning-extraction-gguf`. Existe una herramienta para LM Studio que ejecuta Python por separado. El campo `inference: false` de la model card indica que no se admite la carga estándar con Transformers.
- Latencia y throughput estimados: no disponibles. El tamaño del repositorio es de 2,4 GB, correspondiente a los pesos en FP32 y a los artefactos de documentación.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia estructural, el modelo se sitúa en la franja de decoders causales de ~100 M de parámetros en inglés (categoría de GPT-2 small o Pythia-160M), pero con una finalidad de investigación acotada y sin resultados de benchmarks estándar que permitan una comparación de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `MercuriusDream/reasoning_extraction` | 97,6 M | 256 tokens (192 prompt + 64 generación) | CC-BY-4.0 | Publicado, 541 descargas |
| Alternativas de ~100 M en inglés | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no es un asistente generalista: está entrenado y evaluado para una única tarea de citación de frases en pasajes cortos, y su rendimiento fuera de ese dominio no está caracterizado.
- Ventana de contexto muy reducida: 192 tokens de prompt y 64 de generación; el runner rechaza entradas más largas.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo elevado de copia literal: en el 57,29 % de los pares evaluados devolvió el mismo texto para dos preguntas distintas, lo que indica que la condición de la pregunta no siempre condiciona la salida. El propio autor advierte de comprobar si la salida responde realmente a la pregunta aunque copie palabras exactas.
- Requiere código personalizado: la carga depende de `custom_code`, `native_model.py` y runners propios; no funciona con `transformers` estándar ni con llama.cpp estándar. Hay que revisar el código y las dependencias antes de ejecutarlo en un entorno limpio.
- Los logits en GPU con MLX pueden diferir de la referencia en PyTorch.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no incluye garantías ni cláusulas de responsabilidad; conviene revisar las obligaciones de atribución en productos derivados.
- Los resultados de evaluación provienen de pasajes y preguntas ficticios generados por el autor, no de corpus reales, por lo que la generalización a datos de producción no está demostrada.
- El modelo está marcado con `inference: false` en la model card, señal de que no se garantiza la carga mediante la API estándar de Transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MercuriusDream/reasoning_extraction
- Pesos GGUF: https://huggingface.co/MercuriusDream/reasoning-extraction-gguf
- Pesos MLX: https://huggingface.co/MercuriusDream/reasoning-extraction-mlx
- Dataset de mediciones: https://huggingface.co/datasets/MercuriusDream/foundation-measurements
- Repositorio GitHub: https://github.com/MercuriusDream/reasoning_extraction
- Sitio del proyecto: https://extraction.mercuriusdream.com/
- Paper: https://extraction.mercuriusdream.com/paper/ (PDF: https://huggingface.co/MercuriusDream/reasoning_extraction/resolve/main/paper.pdf)
- Deep dive: https://extraction.mercuriusdream.com/deep-dive/ (PDF: https://huggingface.co/MercuriusDream/reasoning_extraction/resolve/main/deep-dive.pdf)
- Foundation: https://extraction.mercuriusdream.com/deep-dive/#foundation (PDF: https://huggingface.co/MercuriusDream/reasoning_extraction/resolve/main/foundation.pdf)
- System card: https://extraction.mercuriusdream.com/system-card/ (PDF: https://huggingface.co/MercuriusDream/reasoning_extraction/resolve/main/system-card.pdf)
- Model card: https://extraction.mercuriusdream.com/model-card/ (PDF: https://huggingface.co/MercuriusDream/reasoning_extraction/resolve/main/model-card.pdf)
- Informe de investigación (PDF): https://huggingface.co/MercuriusDream/reasoning_extraction/resolve/main/report.pdf
- Métodos y resultados (PDF): https://huggingface.co/MercuriusDream/reasoning_extraction/resolve/main/supplement.pdf
- Referencias BibTeX: https://huggingface.co/MercuriusDream/reasoning_extraction/resolve/main/references.bib
- Nota técnica de mecanismos: https://huggingface.co/MercuriusDream/reasoning_extraction/blob/main/mechanisms.md
- Diagramas de Block AttnRes y MuonClip: https://github.com/MercuriusDream/reasoning_extraction/tree/main/docs/mechanisms
- Adaptador mlx-lm: https://github.com/MercuriusDream/reasoning_extraction/tree/main/tools/mlx_lm_adapter.md
- Comprobaciones y limitaciones de MLX: https://github.com/MercuriusDream/reasoning_extraction/tree/main/tools/mlx.md
- Artículos referenciados en los tags: arXiv:2603.15031 y arXiv:2507.20534
