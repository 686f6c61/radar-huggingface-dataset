# CK0607/terminal-wrench-qwen

## Resumen

terminal-wrench-qwen es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario CK0607 en Hugging Face. Se trata de un checkpoint de tipo `Qwen3_5ForConditionalGeneration` en precisión completa bf16, identificado internamente como `S4-R9-q4b-r9d`, con un total de 4.539.265.536 parámetros. El repositorio ocupa 9,1 GB y emplea la librería transformers con pesos en safetensors.

El modelo se presenta con pipeline de generación de texto y etiquetas que incluyen image-text-to-text, lo que indica que conserva la torre de visión del modelo base multimodal de Qwen3.5, aunque las notas de servicio del autor recomiendan servir únicamente el decodificador de lenguaje para tareas de texto, OCR y transcripción. La model card es extremadamente escueta: no documenta el corpus de entrenamiento, el proceso de ajuste ni los datos de evaluación.

Su relevancia actual es limitada pero concreta: ofrece un checkpoint de 4B parámetros derivado de una familia reciente (Qwen3.5) que puede desplegarse en hardware de consumo y en vLLM con un ahorro documentado de aproximadamente 0,46B parámetros (0,92 GB de VRAM) al omitir el codificador visual. Al carecer de licencia declarada y de benchmarks publicados, debe tratarse como un artefacto experimental a evaluar antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Qwen3_5ForConditionalGeneration), con torre de vision y decodificador de lenguaje |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion del repositorio; los pesos se publican en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-4B y mantiene la clase `Qwen3_5ForConditionalGeneration`, es decir, una arquitectura de transformer decoder-only con un codificador de visión acoplado para entrada image-text-to-text. El identificador interno `S4-R9-q4b-r9d` sugiere una iteración de entrenamiento concreta, pero la model card no detalla la composición del dataset, el número de tokens de ajuste, ni si se aplicaron técnicas de RLHF, DPO o supervisión específica.

La única innovación operativa documentada por el autor es la posibilidad de omitir la torre de visión al servir el modelo en vLLM mediante el flag `--language-model-only`, lo que elimina unos 0,46B parámetros y 0,92 GB de VRAM sin pérdida de precisión declarada para tareas de texto. No se aportan datos sobre atención, decodificación especulativa ni otras optimizaciones internas.

## Capacidades

- Generación de texto conversacional, con plantilla de chat propia del ecosistema Qwen.
- Procesamiento image-text-to-text heredado del modelo base, con codificador visual incluido en el checkpoint.
- Tareas de OCR y transcripción, según las notas de servicio del autor.
- Modo de razonamiento configurable: el autor recomienda `enable_thinking=False` en la plantilla de chat, lo que implica soporte de etiquetas think en el modelo base.
- Decodificación greedy recomendada (`temperature=0.0`) para un comportamiento determinista.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Extracción de texto en documentos escaneados: el modelo conserva el codificador visual y puede procesar imágenes para OCR, sirviéndose en vLLM con el codificador activo cuando la tarea lo requiera.
- Transcripción y post-procesado de texto: con `--language-model-only` se obtiene un decodificador de 4B parámetros ligero, adecuado para limpiar, estructurar o resumir transcripciones sin cargar la torre de visión.
- Asistente conversacional de bajo coste: los 4,54B parámetros permiten ejecución en una sola GPU de consumo, con decodificación greedy para respuestas reproducibles en entornos de prueba.
- Servicio de generación de texto en vLLM: la recomendación explícita de `--language-model-only` reduce la huella de VRAM en 0,92 GB, lo que facilita el despliegue en GPUs con memoria ajustada.
- Prototipado de pipelines multimodales: al ser un checkpoint image-text-to-text, sirve para validar flujos de entrada imagen-salida texto antes de migrar a modelos mayores.
- Evaluación comparativa de fine-tunes: útil como referencia de ajuste sobre Qwen3.5-4B en experimentos internos, siempre que se validen sus salidas contra el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,1 GB solo para pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada con `--language-model-only`: alrededor de 8,2 GB para pesos del decodificador (ahorro declarado de 0,92 GB).
- Cuantización a 8 bits: unos 4,5 GB de pesos; a 4 bits: unos 2,3 GB, aunque el repositorio no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 o H100 para servicio concurrente en bf16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas de memoria.
- GPU de consumo: cabe en tarjetas con 12 GB o más en bf16; en 8 GB requeriría cuantización no publicada por el autor.
- Despliegue: transformers de forma nativa; vLLM con el flag `--language-model-only` para texto; llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| terminal-wrench-qwen | 4,54B | no disponible | no disponible | safetensors bf16 | Fine-tune de Qwen3.5-4B, sin benchmarks |
| Qwen/Qwen3.5-4B | 4B (aprox.) | no disponible | no disponible | safetensors | Modelo base del que deriva; referencia directa |
| Modelos de 4B de la familia Qwen3 | no disponible | no disponible | no disponible | safetensors, GGUF | Alternativa de misma escala, sin datos verificados en esta ficha |

La comparación con alternativas externas no puede completarse con datos verificados en la información disponible; la referencia más fiable es el propio modelo base Qwen/Qwen3.5-4B.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; es un riesgo legal directo para producción.
- Sin benchmarks ni evaluación publicada: no hay evidencia de que el ajuste fino mejore al modelo base en ninguna tarea.
- Model card mínima: no se documentan datos de entrenamiento, sesgos, idiomas ni composición del corpus, lo que impide auditar el modelo.
- Riesgo de alucinación inherente a un modelo de 4B parámetros sin evaluación de fidelidad.
- El modo de razonamiento debe desactivarse según el autor; activarlo sin validación puede degradar la calidad de las respuestas.
- La recomendación de decodificación greedy limita la diversidad; usos creativos requieren ajuste manual no documentado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- El checkpoint incluye la torre de visión; servirla innecesariamente desperdicia 0,92 GB de VRAM.
- Solo 51 descargas y 0 likes en el momento de la consulta: comunidad de validación prácticamente inexistente.
- Fecha de creación futura en los metadatos (2026-12-11), lo que sugiere posibles inconsistencias en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CK0607/terminal-wrench-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
