# attentionlab/bayon-it-ggufs

## Resumen

Bayon Instruct GGUF es la distribución cuantizada en formato GGUF de `attentionlab/bayon-it`, un modelo de lenguaje causal decoder-only de aproximadamente 109 millones de parámetros especializado en jemer (khmer), el idioma oficial de Camboya. Lo desarrolla el equipo AttentionLab y sigue la arquitectura Gemma (`GemmaForCausalLM`), con 28 capas, dimensión oculta de 512 y atención con cabezas agrupadas (GQA) en proporción 8/2. El repositorio que nos ocupa no contiene los pesos originales en FP32, sino tres conversiones listas para `llama.cpp`: BF16 (209 MB), Q8_0 (111 MB) y Q4_K_M (64 MB).

El modelo resuelve un problema concreto de la comunidad: la escasez de modelos abiertos con calidad aceptable para un idioma de bajos recursos como el jemer. Se entrenó sobre 1.361 millones de tokens en jemer extraídos de FineWeb-2 y se afinó por instrucciones con 18.000 ejemplos destilados de Gemini mediante LoRA (r=16, α=32). El resultado es un modelo pequeño, de licencia Apache-2.0, que cabe en cualquier equipo modesto y que puede desplegarse sin GPU dedicada.

La relevancia de esta revisión de los GGUF radica en las correcciones aplicadas: las conversiones anteriores tenían los tokens BOS/EOS intercambiados, el prefijo de espacio de SentencePiece desactivado y los pesos de RMSNorm desplazados en +1, lo que producía logits distintos a los del modelo original. La versión actual corrige los tres problemas y añade una plantilla de chat de un solo turno. El contexto real es de 2.048 tokens, no 8.192 como indicaban versiones previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GemmaForCausalLM), 28 capas, hidden 512, GQA 8/2 cabezas |
| Parametros totales | 109.019.648 (~109M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 (16,00 BPW), Q8_0 (8,51 BPW), Q4_K_M (4,85 BPW) |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (V3); originales en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con la implementación Gemma de Hugging Face: 28 capas, dimensión oculta de 512, atención con cabezas agrupadas (8 cabezas de consulta y 2 de clave/valor) y tokenizador BPE específico para jemer con vocabulario de 5.000 tokens y fallback a bytes. El preentrenamiento consumió 1.361 millones de tokens en jemer procedentes de FineWeb-2. Sobre esa base se aplicó un ajuste por instrucciones con LoRA (r=16, α=32) usando 18.000 ejemplos de SFT en jemer destilados de Gemini, publicados en el dataset `attentionlab/bayon-sft`.

La conversión a GGUF se realizó con `convert_hf_to_gguf.py` y `llama-quantize` (build 0.5.0-dev), generando primero un BF16 y derivando de él las cuantizaciones Q8_0 y Q4_K_M con mezcla de tipos por tensor (los 57 tensores de normalización se conservan en F32). La revisión actual aplica tres parches críticos: BOS/EOS corregidos a 1/2, `add_space_prefix` activado y sustracción de 1,0 en los pesos de RMSNorm para reproducir los logits de `bayon_it.pt`. La plantilla de chat es de un solo turno, sin tokens de rol ni prompt de sistema: el formato exacto es `{pregunta} || ` (espacio, dos barras verticales, espacio) y el modelo continúa directamente con la respuesta.

## Capacidades

- Generación de texto en jemer con calidad ajustada por instrucciones.
- Conversación de un solo turno: responde a una pregunta y finaliza con `<eos>`.
- Seguimiento de instrucciones sencillas gracias al ajuste LoRA sobre datos destilados.
- Tokenizador nativo de jemer con fallback a bytes, lo que evita fallos ante caracteres fuera del vocabulario.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explícito.
- No soporta visión, audio ni otras modalidades.
- No es multilingüe: está entrenado exclusivamente en jemer y el sangrado a otros idiomas es una de las métricas evaluadas por los autores.

## Casos de uso

- Atención al cliente en jemer: el modelo puede gestionar respuestas a preguntas frecuentes de un solo turno con un contexto de 2.048 tokens, suficiente para incorporar instrucciones breves y la consulta del usuario en el mismo prompt.
- Generación de contenido editorial en jemer: redacción de párrafos, resúmenes o descripciones de producto para sitios web y aplicaciones locales, con despliegue en CPU mediante `llama-server`.
- Prototipado de asistentes conversacionales: al ser un modelo de 64 MB en Q4_K_M, permite iterar rápidamente en entornos de desarrollo sin GPU y validar flujos de conversación antes de invertir en modelos mayores.
- Educación y práctica del idioma: generación de ejemplos de frases, definiciones o explicaciones sencillas en jemer para herramientas de aprendizaje, con la ventaja de que el modelo cabe en dispositivos de gama baja.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible para experimentos de ajuste fino, cuantización o evaluación de sangrado lingüístico en jemer.
- Despliegue en entornos con recursos limitados: integración en aplicaciones de escritorio o móviles mediante `llama.cpp`, con latencia baja gracias al reducido número de parámetros y a la cuantización Q4_K_M.
- Filtrado y clasificación de texto en jemer: generación de etiquetas o categorías breves para pipelines de moderación o enrutamiento, siempre que la tarea se formule como una única pregunta cerrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo original (`attentionlab/bayon-it`) y a un blog externo para consultar las evaluaciones de rendimiento (historia y cultura jemer, ratio de sangrado lingüístico), pero no se incluyen cifras en el repositorio de GGUF.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones. Q4_K_M ocupa 64 MB, Q8_0 111 MB y BF16 209 MB; el consumo real de memoria incluye el contexto de 2.048 tokens y el overhead de `llama.cpp`.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere hardware de datacenter. Funciona en iGPU y en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores; también en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: `llama.cpp` (requiere versión reciente con soporte GGUF V3 y arquitectura `gemma`), `llama-server` con API compatible con OpenAI, `llama-cli` en modo conversación (`-cnv`) o completación (`-p`). No se mencionan integraciones con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El tamaño reducido del modelo y la cuantización Q4_K_M sugieren latencias muy bajas en CPU, pero no se aportan cifras medidas.
- Ajustes de generación recomendados: contexto 2.048, `temp` 0,3, `top-p` 0,9, `repeat-penalty` 1,2 y máximo de 128 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| attentionlab/bayon-it (GGUF) | ~109M | 2.048 | Jemer | Apache-2.0 | GGUF, safetensors |
| attentionlab/bayon (base) | ~109M | 2.048 | Jemer | Apache-2.0 | safetensors |
| Modelos Gemma pequeños (referencia arquitectónica) | 2B en adelante | 8.192 | Multilingüe | Términos Gemma | safetensors, GGUF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Bayon con alternativas de la misma categoría. La comparación con la familia Gemma es únicamente arquitectónica: Bayon reutiliza la implementación `GemmaForCausalLM` pero con un tamaño mucho menor y entrenamiento específico en jemer. No se conocen en la información proporcionada otros modelos abiertos de menos de 200M de parámetros especializados en jemer con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de un solo turno: no mantiene conversaciones multi-turno ni acepta prompt de sistema; cada interacción debe formularse como una pregunta independiente con el separador ` || `.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado exclusivamente en jemer: el sangrado a otros idiomas es un riesgo conocido y evaluado por los autores; no debe usarse como modelo multilingüe.
- Riesgo de alucinación inherente a un modelo de 109M de parámetros con ajuste por destilación; las respuestas factuales deben verificarse.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero los datos de FineWeb-2 y la destilación de Gemini pueden introducir sesgos propios de esas fuentes.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución y verificar las condiciones del modelo base y del dataset de SFT.
- Los GGUF requieren una versión reciente de `llama.cpp`; versiones antiguas pueden no interpretar correctamente los parches de tokenizador y RMSNorm.
- La cuantización Q4_K_M introduce una pérdida mínima pero no nula respecto a BF16; para aplicaciones sensibles a la fidelidad de los logits, usar Q8_0 o BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/attentionlab/bayon-it-ggufs
- Modelo original: https://huggingface.co/attentionlab/bayon-it
- Modelo base de preentrenamiento: https://huggingface.co/attentionlab/bayon
- Dataset de ajuste por instrucciones: https://huggingface.co/datasets/attentionlab/bayon-sft
- Pesos originales: https://huggingface.co/attentionlab/bayon-it/blob/main/model.safetensors
- Tokenizador: https://huggingface.co/attentionlab/bayon-it/blob/main/tokenizer.model
- Vocabulario: https://huggingface.co/attentionlab/bayon-it/blob/main/tokenizer.vocab
- Plantilla de chat: https://huggingface.co/attentionlab/bayon-it-ggufs/blob/main/chat_template.jinja
- Blog con resultados: https://panha-ai.vercel.app/news/2026-07-02
- Documentación de GGUF en llama.cpp: https://github.com/ggml-org/llama.cpp/docs/gguf.md
