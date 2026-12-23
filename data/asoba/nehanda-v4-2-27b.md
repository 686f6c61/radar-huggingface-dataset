# asoba/nehanda-v4.2-27B

## Resumen

Nehanda v4.2 27B es un modelo de lenguaje causal de 27.781 millones de parámetros desarrollado por asoba, construido mediante un ajuste fino de cinco etapas (QLoRA + DPO) sobre `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una variante abliterada de la familia Qwen3.8. Su propósito declarado es la síntesis de información basada en evidencia: el modelo lee registros de fuentes ordenados por credibilidad y redacta una tesis factual que corrige premisas falsas, pondera las fuentes según su fiabilidad, preserva los conflictos no resueltos y declara explícitamente cuándo las fuentes no contienen la respuesta.

El modelo emplea una arquitectura multimodal heredada de Qwen3.8, aunque el ajuste fino se realizó únicamente sobre texto y la torre de visión no fue adaptada. Se distribuye en formato Transformers con pesos fusionados en BF16 (safetensors), requiere `transformers>=5.8.0` y es compatible con vLLM. La licencia es Apache 2.0.

Es relevante ahora porque propone un enfoque poco habitual: partir de una base abliterada (sin rechazos heredados del desarrollador original) y sustituir ese comportamiento por disciplina epistémica aprendida mediante currículo supervisado y DPO, orientado a flujos de investigación y RAG con citas y gestión explícita de la incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal (base Qwen3.8); ajuste fino solo de texto |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens máximo durante el entrenamiento (2.048 en etapas 1, 2 y 5; 4.096 en etapas 3 y 4); contexto nativo de inferencia no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 fusionado; el entrenamiento usó QLoRA 4-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers, BF16 fusionado); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una variante abliterada de Qwen3.8 de 27B parámetros con arquitectura multimodal (image-text-to-text), aunque Nehanda se entrenó exclusivamente con texto y no adaptó la torre de visión. El ajuste se realizó con QLoRA (base en 4-bit durante el entrenamiento), un único linaje de LoRA con rango 64, alpha 128 y dropout 0, aplicado a los módulos `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` del modelo de lenguaje. El adaptador se fusionó posteriormente en los pesos base en BF16.

El entrenamiento consistió en cinco etapas secuenciales sobre un mismo adaptador, con optimizador `paged_adamw_8bit`, bf16 y semilla 3407: (1) fundación epistémica con SFT a 2e-4 y 1 época sobre texto empaquetado completo; (2) endurecimiento epistémico con SFT a 8e-5 y 1 época; (3) síntesis RAG con SFT a 2e-5, 2 épocas, longitud máxima 4.096 y pérdida solo en la respuesta; (4) SFT constitucional a 2e-5, 2 épocas, con un 30 % de replay de datos de las etapas 2 y 3; y (5) DPO constitucional con β = 0,1, learning rate 2,7e-7 y hasta 600 pasos. Las etapas 1, 3 y 4 estuvieron controladas por compuertas de evaluación (18 ítems con media ≥ 0,70 en la etapa 1; holdouts de 16 ítems en las etapas 3 y 4, con la de la etapa 4 bloqueante). El DPO incorporó parada temprana por colapso (margen > 5,0), agotamiento de señal (loss < 0,05) o convergencia limpia (margen entre 1,5 y 4,0 durante 20 pasos consecutivos); un intento previo con learning rate 5e-6 colapsó en el paso 32. El hardware de entrenamiento fue una única GPU CUDA con al menos 40 GiB de VRAM, con torch 2.10.0, transformers 5.5.0, unsloth 2026.8.18, trl 0.24.0, peft 0.18.1 y bitsandbytes 0.49.2.

El formato de prompt usado en entrenamiento es texto plano sin plantilla de chat ni token BOS, con estructura `{system_prompt}\n\n### Task:\n{input}\n\n### Response:\n{output}{EOS}`. Las etapas 4 y DPO comparten un mismo system prompt, que también se usó en toda la evaluación final; las etapas 1 a 3 emplearon variantes anteriores más cortas.

## Capacidades

- Generación de texto con disciplina epistémica: corrige premisas falsas o no respaldadas antes de responder y separa lo conocido, lo inferido y lo desconocido.
- Síntesis RAG ponderada por credibilidad: procesa registros de fuentes ordenados con metadatos (fecha, extracto, credibilidad, fuente) y cita títulos de fuente en línea entre corchetes.
- Preservación de conflictos: cuando las fuentes discrepan, presenta ambas posiciones con sus pesos de credibilidad en lugar de colapsarlas en una sola respuesta.
- Antisicofancia: corrige afirmaciones incorrectas del usuario en vez de validarlas.
- Abstención explícita: declara cuándo las fuentes no contienen la respuesta, evitando inventar hechos, citas, fechas, estadísticas o niveles de confianza.
- Capacidad multimodal heredada de la arquitectura base (image-text-to-text), aunque la torre de visión no fue adaptada en el ajuste fino.
- Sin rechazos integrados: la base abliterada elimina el comportamiento de rechazo heredado del desarrollador original; el control de acceso y el alcance los define el operador.
- Soporte de tool calling y agentes: no documentado en la información disponible para este modelo base (la variante Research añade un bucle de investigación con herramientas y contexto largo).

## Casos de uso

- Síntesis de informes de investigación con RAG: el modelo recibe registros de fuentes con metadatos de credibilidad y redacta una tesis que cita títulos en línea y pondera la evidencia, adecuado para pipelines donde las fuentes tienen calidad heterogénea.
- Verificación de afirmaciones y corrección de premisas: en tareas de fact-checking, el modelo detecta y corrige premisas falsas antes de responder, lo que reduce la propagación de errores en flujos de análisis.
- Asistentes de análisis documental con conflictos de fuentes: cuando dos documentos discrepan, el modelo presenta ambas posiciones con sus pesos de credibilidad en lugar de elegir una, útil en due diligence, análisis legal o revisión científica.
- Sistemas de preguntas y respuestas con abstención controlada: en dominios regulados donde inventar datos es costoso, el modelo declara explícitamente cuándo las fuentes no contienen la respuesta.
- Evaluación de literatura científica: con registros de papers ordenados por credibilidad, el modelo sintetiza hallazgos y marca incertidumbres, apropiado para revisiones exploratorias.
- Investigación con contenido sensible sin restricciones del proveedor: al carecer de rechazos heredados, el operador define el alcance y las políticas de acceso, lo que encaja en entornos de investigación que requieren control propio sobre los límites.
- Generación de borradores con trazabilidad de fuentes: al citar títulos de fuente entre corchetes, facilita la auditoría de afirmaciones en documentos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no reporta puntuaciones de benchmark y que el tooling de evaluación se ejecutó sobre el modelo, pero sin cifras publicadas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 fusionado ocupan aproximadamente 52 GiB (observado en una A100 80 GB con vLLM 0.25.1 para la familia Nehanda v3.1, que comparte arquitectura). En cuantización 4-bit podría reducirse a unos 14-16 GiB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: A100 80 GB o H100 para BF16; GPU con ≥ 40 GiB de VRAM para entrenamiento según la model card.
- GPU de consumo: no cabe en BF16 en GPU de consumo; en cuantización 4-bit podría caber en RTX 4090 (24 GB) o similares, aunque no está verificado en la información disponible.
- Opciones de despliegue: vLLM (compatibilidad declarada), Hugging Face Transformers con `transformers>=5.8.0`. No se documentan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nehanda v4.2 27B | 27,8B | 4.096 en entrenamiento | Síntesis RAG con disciplina epistémica, base abliterada | Apache 2.0 | Hugging Face (62 descargas) |
| Qwen3.8 27B (original) | ~27B | No disponible | Modelo general multimodal | No disponible en la información | Hugging Face |
| Huihui-Qwen3.8-27B-abliterated | ~27B | No disponible | Variante abliterada sin rechazos | No disponible en la información | Hugging Face |
| Nehanda v4.2 27B Research | ~27B | No disponible | Añade bucle de investigación con herramientas y contexto largo | Apache 2.0 | Hugging Face (`asoba/nehanda-v4-27B`) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; la base abliterada elimina rechazos, por lo que el operador debe asumir el control de contenido y alcance.
- Riesgo de alucinación: el modelo está entrenado para abstenerse y citar fuentes, pero no se publican métricas que cuantifiquen la tasa de alucinación.
- Limitaciones de contexto: el entrenamiento usó ventanas de 2.048 y 4.096 tokens; el contexto nativo de inferencia no está documentado y podría ser menor que el de la base original.
- Limitaciones de idioma: no se especifican los idiomas soportados; el formato de prompt de entrenamiento es en inglés, lo que puede degradar el rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la base abliterada puede conllevar obligaciones o consideraciones adicionales no documentadas.
- Ausencia de rechazos: al no tener rechazos integrados, el modelo puede generar contenido sensible o inapropiado si el operador no aplica filtros y políticas propias.
- Formato de prompt específico: requiere el formato de texto plano con `### Task:` y `### Response:` sin plantilla de chat ni BOS; usar una plantilla de chat estándar puede degradar el comportamiento.
- Madurez: 62 descargas y 0 likes en el momento de la consulta; no hay benchmarks publicados que permitan validar las afirmaciones de la model card.
- Torre de visión no adaptada: aunque la arquitectura base es multimodal, las capacidades de visión no fueron entrenadas y su rendimiento no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/asoba/nehanda-v4.2-27B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Variante Research: https://huggingface.co/asoba/nehanda-v4-27B
- Homepage: https://asoba.co
- Discord: https://discord.com/invite/v4vD5EXSUD
- Substack: https://asobapowerbrief.substack.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
