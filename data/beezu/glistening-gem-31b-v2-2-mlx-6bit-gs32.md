# beezu/Glistening-Gem-31B-v2.2-mlx-6bit-gs32

## Resumen

Glistening-Gem-31B-v2.2-mlx-6bit-gs32 es una conversión al formato MLX (Apple Silicon) del modelo Glistening-Gem-31B-v2.2, un merge creativo de 31B parámetros construido por sophosympatheia sobre google/gemma-4-31B-it. El modelo original combina cinco ingredientes mediante mergekit: Artemis-31B-v1.2 de TheDrummer, su variante experimental Artemis-31B-v1p (recuperada de una cuantización GGUF y dequantizada a bf16), G4-MeroMero-v2-31B y G4-LuneLight-31B de zerofata, y gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic de llmfan46. El objetivo declarado es maximizar creatividad y coherencia en escritura y conversación, no el razonamiento analítico.

Esta versión concreta, publicada por beezu, aplica cuantización de 6 bits con group size 32 mediante mlx-lm 0.32.2, lo que reduce el peso del repositorio a 26,9 GB frente a los aproximadamente 61 GB que ocuparía el modelo en bf16. Está pensada exclusivamente para inferencia en Macs con Apple Silicon mediante el framework MLX, no para GPU NVIDIA ni para despliegues en servidores convencionales.

El modelo es relevante para quien busque un modelo de escritura creativa de tamaño medio (30.697.345.280 parámetros reales según safetensors) que quepa en memoria unificada de un Mac de gama alta y que pueda ejecutarse localmente sin depender de la nube. Su licencia Apache 2.0 facilita el uso comercial, aunque la model card advierte de que el modo de razonamiento (etiquetas think de Gemma 4) no funciona bien en este merge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4), pesos fusionados mediante mergekit |
| Parámetros totales | 30.697.345.280 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Gemma 4 31B) |
| Tipos de cuantización | 6 bits con group size 32 (MLX); el modelo base ofrece otras cuantizaciones GGUF y bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Gemma 4 31B, cuyo entrenamiento original corrió a cargo de Google. Sobre esa base, sophosympatheia aplicó una fusión de pesos con mergekit combinando cinco modelos afinados: Artemis-31B-v1.2, Artemis-31B-v1p, G4-MeroMero-v2-31B, G4-LuneLight-31B y gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic. El ingrediente Artemis-31B-v1p nunca se publicó en el Hub, por lo que se recuperó a partir de la cuantización GGUF de BeaverAI y se dequantizó a bf16 para poder participar en el merge. No se especifican en la información disponible los detalles del método de fusión (por ejemplo, si se usó SLERP, TIES o DARE), ni el número de tokens de entrenamiento adicional, ni si hubo etapas de RLHF o DPO posteriores al merge.

La conversión a MLX la realizó beezu con mlx-lm 0.32.2, aplicando cuantización de 6 bits con group size 32. Esta configuración busca un equilibrio entre calidad y tamaño: 6 bits preserva mejor la fidelidad que 4 bits, a costa de un mayor consumo de memoria. La model card del autor original advierte de que el merge prioriza la creatividad sobre la coherencia del razonamiento, y recomienda ajustes de sampler conservadores (subir Min-P) para evitar artefactos en la generación.

## Capacidades

- Generación de texto conversacional y creativo en inglés: ficción, diálogo, prosa y reescritura estilística.
- Escritura creativa de formato largo, con énfasis en coherencia narrativa y variedad léxica según el autor del merge.
- Conversación multi-turno con rol y persona, orientada a asistentes de escritura y entretenimiento.
- Generación de texto sin censura reforzada: el merge incluye ingredientes etiquetados como uncensored y heretic, lo que reduce los rechazos en temas sensibles.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso; de hecho, el autor desaconseja el modo de razonamiento (etiquetas think).
- Capacidades multilingües limitadas: la model card solo declara inglés.
- No se documentan capacidades de visión ni audio, aunque la base Gemma 4 pudiera tenerlas en su variante multimodal; esta conversión es solo de texto.

## Casos de uso

- Escritura creativa local en Mac: un escritor puede ejecutar el modelo en un Mac Studio o MacBook Pro con memoria unificada suficiente para generar borradores de ficción, diálogos y descripciones sin enviar texto a servicios externos, gracias al formato MLX optimizado para Apple Silicon.
- Generación de contenido de rol y narrativa interactiva: el modelo está afinado para creatividad y coherencia conversacional, lo que lo hace adecuado para motores de aventuras de texto y personajes con personalidad estable a lo largo de turnos.
- Asistente de reescritura y edición de estilo: se puede usar para reformular pasajes manteniendo tono y voz, aprovechando el ajuste fino creativo de los ingredientes del merge.
- Prototipado de aplicaciones de chat sin censura: para proyectos que requieran respuestas sin rechazos en ficción adulta o temas controvertidos, el merge incluye ingredientes uncensored que reducen las negativas automáticas.
- Investigación sobre merges de modelos: sirve como caso de estudio reproducible de fusión de pesos con mergekit y de conversión a MLX con cuantización de 6 bits y group size 32.
- Generación de datos sintéticos creativos: útil para producir corpus de texto variado en inglés para fine-tuning o evaluación, siempre que no se requiera precisión factual.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con MLX, permite procesar texto sensible sin salir del dispositivo, algo relevante para guiones o material confidencial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 26,9 GB en cuantización de 6 bits con group size 32; se recomienda al menos 32 GB de memoria unificada para cargar el modelo con margen para el contexto y el runtime de MLX.
- GPU compatibles: exclusivamente Apple Silicon (series M1, M2, M3 y M4, incluidas variantes Pro, Max y Ultra). No es compatible con GPU NVIDIA ni AMD en su formato actual.
- ¿Cabe en GPU de consumo? Sí, en Macs con 32 GB o más de memoria unificada (por ejemplo, MacBook Pro M2 Pro/M3 Pro con 32 GB, Mac Studio M2 Max con 32-64 GB). No cabe en GPUs de consumo NVIDIA de 24 GB en este formato MLX; para esas tarjetas habría que usar las cuantizaciones GGUF del modelo base.
- Opciones de despliegue: mlx-lm (librería nativa del formato), y a través de ella servidores compatibles con la API de OpenAI; también puede usarse con herramientas que integren MLX como LM Studio en su backend MLX. No es compatible con vLLM, TGI ni llama.cpp en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Glistening-Gem-31B-v2.2-mlx-6bit-gs32 | 30,7B | no disponible | MLX safetensors 6-bit | Apache 2.0 | Merge creativo, solo Apple Silicon, solo inglés |
| sophosympatheia/Glistening-Gem-31B-v2.2 | 30,7B | no disponible | safetensors bf16 | Apache 2.0 | Modelo original sin cuantizar, requiere ~61 GB |
| google/gemma-4-31B-it | 31B (aprox.) | no disponible | safetensors | Gemma license (no Apache 2.0) | Base instruct oficial, más equilibrado y con modo de razonamiento funcional |
| TheDrummer/Artemis-31B-v1.2 | 31B (aprox.) | no disponible | safetensors | no disponible | Ingrediente del merge, orientado a rol y creatividad |

## Limitaciones y advertencias

- El modo de razonamiento (etiquetas think) de Gemma 4 no funciona bien en este merge según el autor, que desaconseja explícitamente su uso.
- El modelo está optimizado para creatividad, no para precisión factual: riesgo elevado de alucinaciones en tareas de conocimiento, matemáticas o código.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La etiqueta not-for-all-audiences y la inclusión de ingredientes uncensored implican que el modelo puede generar contenido adulto o sensible sin filtros; requiere moderación en producción.
- El autor recomienda ajustes de sampler conservadores (subir Min-P) para evitar artefactos en la generación.
- Aunque la licencia es Apache 2.0, los modelos ingredientes pueden tener condiciones propias; conviene revisar las licencias de cada componente antes de un uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni safetensors estándar en este repositorio.
- El modelo tiene muy poca tracción (70 descargas, 0 likes) y no se han publicado benchmarks, por lo que su calidad relativa no está verificada de forma independiente.
- La fecha de creación del repositorio (2026-12-02) es posterior a la información de referencia habitual; verificar la vigencia de los enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/Glistening-Gem-31B-v2.2-mlx-6bit-gs32
- Modelo base: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2
- Base original de Google: https://huggingface.co/google/gemma-4-31B-it
- Ingrediente Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Ingrediente Artemis-31B-v1p (GGUF): https://huggingface.co/BeaverAI/Artemis-31B-v1p-GGUF
- Ingrediente G4-MeroMero-v2-31B: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Ingrediente G4-LuneLight-31B: https://huggingface.co/zerofata/G4-LuneLight-31B
- Ingrediente Ortenzya Creative Wordsmith: https://huggingface.co/llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic
- Paper de referencia del merge (arXiv:2406.11617): https://arxiv.org/abs/2406.11617
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mergekit: https://github.com/arcee-ai/mergekit
