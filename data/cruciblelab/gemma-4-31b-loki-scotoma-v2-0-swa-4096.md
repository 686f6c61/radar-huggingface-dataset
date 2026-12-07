# CrucibleLab/Gemma-4-31B-Loki-Scotoma-V2.0-Swa-4096

## Resumen

Gemma-4-31B-Loki-Scotoma-V2.0-Swa-4096 es un ajuste fino (fine-tune) del modelo ReadyArt/gemma-4-31B-it-scotoma-2, publicado por el usuario independiente CrucibleLab en Hugging Face. Se trata de un modelo derivado de la familia Gemma 4 de Google, con 31.273.086.512 parámetros totales (aproximadamente 31,3 mil millones), orientado específicamente a la escritura creativa: roleplay, narrativa y storywriting. El identificador incluye la referencia "Swa-4096", que sugiere una ventana de atención deslizante (sliding window attention) de 4096 tokens, aunque el autor no detalla este aspecto en la documentación disponible.

El modelo parte de un checkpoint intermedio ("scotoma-2") ya ajustado por ReadyArt, sobre el cual CrucibleLab aplica una segunda fase de ajuste con el alias "Loki". La ficha del repositorio no incluye información sobre el dataset de entrenamiento, hiperparámetros, metodología (LoRA, full fine-tune, DPO) ni resultados de evaluación. La model card consiste fundamentalmente en una plantilla HTML con temática visual y no aporta datos técnicos verificables más allá de las etiquetas y la licencia.

Su relevancia actual es limitada pero concreta: cubre el nicho de modelos de gran tamaño (31B) especializados en generación creativa en inglés, con licencia Apache 2.0, lo que facilita su uso comercial. Con 58 descargas y 15 "likes" desde su creación en agosto de 2026, es un modelo de nicho, no un lanzamiento mainstream, y debe evaluarse con cautela por la ausencia de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4); detalles específicos no disponibles |
| Parametros totales | 31.273.086.512 (≈31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible oficialmente; el nombre sugiere ventana deslizante de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (la model card está en inglés y el enfoque es creativo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 62,6 GB) |

## Arquitectura y entrenamiento

La información disponible no permite detallar la arquitectura interna más allá de lo inferible del nombre y del modelo base. Se trata de un transformer decoder-only de la familia Gemma 4, con aproximadamente 31,3 mil millones de parámetros, derivado mediante ajuste fino de ReadyArt/gemma-4-31B-it-scotoma-2. El sufijo "Swa-4096" apunta a una configuración de atención con ventana deslizante de 4096 tokens, técnica habitual en modelos Gemma para reducir el coste computacional en contextos largos, pero el autor no confirma ni documenta este extremo.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, ni la técnica de ajuste empleada (LoRA, QLoRA o fine-tuning completo). Tampoco hay información sobre innovaciones técnicas adicionales. El tamaño del repositorio (62,6 GB) es coherente con pesos en precisión bf16/fp16 para 31,3B parámetros, lo que sugiere que se distribuyen los pesos completos y no solo adaptadores.

## Capacidades

- Generación de texto creativo: roleplay, narrativa, storywriting y ficción, según las etiquetas del autor.
- Conversación multi-turno orientada a personajes y escenarios narrativos.
- Generación de prosa en inglés (idioma principal inferido de la model card y las etiquetas; no confirmado).
- Razonamiento general y código: capacidades heredadas del modelo base Gemma 4, aunque no verificadas ni documentadas para este fine-tune.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (no documentadas).
- Modo thinking, visión o audio: no disponible (no documentado).

## Casos de uso

- Escritura de ficción interactiva: el modelo puede mantener personajes consistentes y tramas multi-turno en sesiones de roleplay, aprovechando su ajuste específico sobre datos creativos.
- Generación de borradores narrativos: útil para autores que necesitan producir capítulos, diálogos o descripciones con un tono literario concreto, dado el enfoque declarado en storywriting.
- Motores de rol por chat: integrable en aplicaciones de rol conversacional donde se requiere coherencia de personaje a lo largo de sesiones largas.
- Prototipado de videojuegos narrativos: generación dinámica de diálogos y descripciones de escenas para juegos de rol o aventuras textuales.
- Asistencia a guionistas: generación de variantes de escenas y diálogos para explorar opciones creativas antes de la escritura final.
- Fine-tuning posterior especializado: al tener licencia Apache 2.0 y pesos completos, sirve como base para ajustes adicionales en dominios creativos concretos (fantasía, ciencia ficción, etc.).
- Experimentación en investigación sobre estilos narrativos: permite estudiar cómo el ajuste fino sobre un checkpoint intermedio ("scotoma-2") altera el estilo generativo respecto al modelo Gemma 4 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-63 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda al menos 80 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~32 GB; en 4 bits: ~16-18 GB (estimaciones teóricas, no verificadas con este modelo).
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU de 24 GB (RTX 4090, L40S) con tensor parallelism.
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en bf16; en cuantización 4 bits podría intentarse, pero no hay cuantizaciones publicadas por el autor.
- Opciones de despliegue: vLLM, TGI o transformers con sharding para bf16; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Loki-Scotoma-V2.0-Swa-4096 | 31,3B | no disponible (posible SWA 4096) | Roleplay y escritura creativa | Apache 2.0 | Hugging Face, 58 descargas |
| ReadyArt/gemma-4-31B-it-scotoma-2 (modelo base) | ~31,3B | no disponible | Ajuste creativo intermedio | no disponible | Hugging Face |
| Gemma 4 31B IT (modelo original de Google) | ~31,3B | no disponible | Instrucciones generales | Gemma license | Hugging Face / Google |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: la model card es una plantilla HTML sin datos de entrenamiento, evaluación ni uso previsto.
- Riesgo de alucinación: no evaluado; los modelos creativos de este tipo pueden generar contenido plausible pero falso, especialmente fuera del dominio narrativo.
- Sesgos conocidos: no documentados; los sesgos del modelo base Gemma 4 y del checkpoint intermedio se heredan sin cuantificar.
- Idiomas: solo se infiere inglés por la model card; el soporte multilingüe no está confirmado.
- Contexto: la ventana efectiva no está confirmada; el sufijo "Swa-4096" sugiere limitaciones en la atención de largo alcance si se aplica ventana deslizante de 4096 tokens.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base ReadyArt/gemma-4-31B-it-scotoma-2 y Gemma 4 original no impongan restricciones adicionales (la licencia Gemma de Google tiene términos de uso propios).
- Producción: sin benchmarks, sin cuantizaciones oficiales y con un único autor independiente, no se recomienda su despliegue en producción sin una evaluación propia exhaustiva.
- Reproducibilidad: no se especifican hiperparámetros ni datos, por lo que el ajuste no es reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrucibleLab/Gemma-4-31B-Loki-Scotoma-V2.0-Swa-4096
- Modelo base: https://huggingface.co/ReadyArt/gemma-4-31B-it-scotoma-2
- Perfil del autor: https://huggingface.co/CrucibleLab
