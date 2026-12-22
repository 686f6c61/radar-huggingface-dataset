# HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive es una variante "uncensored" del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por HauhauCS. Se distribuye exclusivamente en formato GGUF (rango completo K_P e IQ) junto con el proyector multimodal `mmproj` en F16 para comprensión de imagen y vídeo, y un borrador especulativo DFlash-2 de 2,8B para acelerar la decodificación en `llama.cpp` estándar. El modelo base tiene 27.854.794.240 parámetros (denso, no MoE) y pipeline `image-text-to-text`.

La propuesta del autor es eliminar los rechazos del modelo original (afirma "0/465 refusals") sin alterar datasets ni capacidades, ofreciendo cuantizaciones generadas con importance matrix (imatrix) para preservar calidad. La variante Aggressive está pensada para respuestas directas sin fase previa de "negociación" de cumplimiento. Es relevante ahora porque combina tres piezas poco habituales en un mismo repo: cuantizaciones K_P propias (que el widget de compatibilidad de hardware de Hugging Face no reconoce), soporte multimodal con vídeo y un drafter de difusión por bloques que promete hasta ~3x de velocidad en generación de un solo stream.

La licencia es `apache-2.0-with-hauhaucs-attribution` (etiquetada como `other` en el Hub), lo que añade un requisito de atribución a HauhauCS sobre la licencia Apache 2.0 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 27.854.794.240 (~27,85B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, Q3_K_P, Q3_K_M, IQ4_XS, IQ3_M, IQ3_XS, IQ2_M; mmproj F16; drafter DFlash-2 en Q8_0 y Q4_K |
| Idiomas soportados | Inglés y multilingüe (sin lista detallada) |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiqueta Hub: other) |
| Formato de pesos | GGUF (este repo); BF16 safetensors en repo separado |

Tamaños de los principales artefactos GGUF:

| Fichero | Cuantización | BPW | Tamaño |
|---|---|---:|---:|
| Q8_K_P | Q8_K_P | 10,13 | 35,28 GB |
| Q6_K_P | Q6_K_P | 7,59 | 26,43 GB |
| Q5_K_P | Q5_K_P | 6,52 | 22,71 GB |
| Q4_K_P | Q4_K_P | 5,29 | 18,44 GB |
| Q3_K_P | Q3_K_P | 4,52 | 15,76 GB |
| IQ4_XS | IQ4_XS | 4,39 | 15,30 GB |
| IQ3_M | IQ3_M | 3,71 | 12,92 GB |
| Q2_K_P | Q2_K_P | 3,63 | 12,64 GB |
| IQ3_XS | IQ3_XS | 3,41 | 11,89 GB |
| IQ2_M | IQ2_M | 2,84 | 9,91 GB |
| mmproj f16 | proyector multimodal | — | 3,85 GB |
| DFlash-2 Q8_0 | drafter especulativo | — | 2,96 GB |
| DFlash-2 Q4_K | drafter especulativo | — | 1,65 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de ~27,85B parámetros con capacidad multimodal (entrada de imagen y vídeo mediante proyector `mmproj`). El repo no documenta el número de capas, dimensión oculta, mecanismo de atención ni detalles del codificador visual; todos esos datos figuran como no disponibles. Tampoco se especifica la longitud de contexto nativa.

En entrenamiento, la model card indica explícitamente que no se han modificado datasets ni capacidades respecto al modelo original: es un proceso de "uncensoring" sobre Muse-Glimmer-1.5-30B, sin datos sobre número de tokens, composición del dataset ni si hubo RLHF/DPO en el modelo base. La innovación técnica destacable del paquete es el drafter DFlash-2 (2,8B) de difusión por bloques para decodificación especulativa, que el autor cifra en hasta ~3x de aceleración en generación de un solo stream con `llama.cpp` estándar. Las cuantizaciones K_P son un esquema propio del autor; advierte de que la cuantización GGUF estándar incurre en pérdida de calidad en esta arquitectura, por lo que recomienda usar sus K_P en lugar de convertir pesos uno mismo.

## Capacidades

- Generación de texto conversacional y de rol (roleplay), con etiquetas de razonamiento propias del modelo base (no detalladas).
- Comprensión de imagen y vídeo mediante el proyector `mmproj` F16 (pipeline `image-text-to-text`).
- Programación y tareas agénticas, según las etiquetas del repo (`coding`, `agentic`).
- Decodificación especulativa integrada mediante el drafter DFlash-2, con soporte en `llama.cpp`.
- Multilingüe, aunque la model card solo declara inglés y "multilingual" sin enumerar idiomas.
- Comportamiento "uncensored": el autor afirma 0/465 rechazos en su evaluación; la variante Aggressive puede añadir avisos breves heredados del entrenamiento del modelo base, pero genera el contenido completo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explícito de tool calling ni de modo thinking; no disponible.

## Casos de uso

- Asistentes conversacionales sin filtros para investigación en seguridad y evaluación de sesgos: el modelo permite estudiar respuestas que otros modelos rechazan, lo que facilita análisis de robustez y de alineación en entornos controlados.
- Roleplay y narrativa interactiva: la variante Aggressive evita fases de negociación de cumplimiento, lo que reduce latencia percibida en conversaciones multi-turno de ficción.
- Análisis de imagen y vídeo en local: con el `mmproj` F16 se pueden describir fotogramas, extraer texto de capturas o resumir clips sin depender de APIs externas.
- Aceleración de inferencia en `llama.cpp`: el drafter DFlash-2 Q4_K (1,65 GB) se carga junto al modelo principal para reducir el tiempo por token en generación de un solo stream, útil en estaciones de trabajo con una sola GPU.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_XS (11,89 GB) e IQ2_M (9,91 GB) permiten ejecutar el modelo en GPUs de 12-16 GB de VRAM, aunque con pérdida de calidad frente a Q4_K_P o superiores.
- Generación de código y tareas agénticas en pipelines internos: las etiquetas `coding` y `agentic` sugieren uso en automatización de tareas de desarrollo, siempre que se valide el comportamiento sin censura antes de producción.
- Evaluación comparativa de cuantizaciones: el rango K_P e IQ permite medir el impacto de BPW (de 2,84 a 10,13) sobre calidad en una misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única cifra de rendimiento aportada por el autor es la aceleración de hasta ~3x en generación de un solo stream con el drafter DFlash-2, sin datos de throughput absoluto ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): ~9,9 GB con IQ2_M, ~11,9 GB con IQ3_XS, ~15,3 GB con IQ4_XS, ~18,4 GB con Q4_K_P, ~22,7 GB con Q5_K_P, ~26,4 GB con Q6_K_P y ~35,3 GB con Q8_K_P.
- Sumar ~3,85 GB si se usa el proyector multimodal F16, y ~1,65-2,96 GB si se usa el drafter DFlash-2.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_K_P y Q6_K_P con contexto amplio; RTX 4090 (24 GB) para Q5_K_P o Q4_K_P; RTX 4080/4070 Ti (16 GB) para IQ4_XS o Q3_K_P; GPUs de 12 GB para IQ3_XS o IQ2_M.
- Cabe en GPU de consumo: sí, desde 12 GB con cuantizaciones IQ bajas; en 24 GB con Q4_K_P/Q5_K_P y margen para KV cache.
- Opciones de despliegue: `llama.cpp` (recomendado por el autor, con soporte de DFlash-2 y `mmproj`); para vLLM, SGLang o servidores personalizados hay que usar el repo BF16 Safetensors separado.
- Latencia y throughput: no disponibles salvo la mejora relativa de hasta ~3x con el drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive | ~27,85B denso | No disponible | Imagen y vídeo | apache-2.0-with-hauhaucs-attribution | GGUF en este repo; BF16 en repo separado |
| Muse-Glimmer-1.5-30B (base, meta-models) | ~27,85B denso | No disponible | Imagen y vídeo | No disponible en la información | Referenciado como modelo base |
| Alternativas de ~30B denso multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Alucinación: al ser una variante sin censura, el modelo puede generar contenido dañino, inexacto o inventado sin señales de rechazo; requiere filtrado y supervisión en producción.
- Sesgos: no se documentan evaluaciones de sesgo; el proceso de uncensoring puede amplificar sesgos del modelo base.
- Idiomas: solo se declara inglés y "multilingual" sin lista; el rendimiento en castellano no está verificado.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia: `apache-2.0-with-hauhaucs-attribution` añade una obligación de atribución a HauhauCS sobre Apache 2.0; hay que revisar el fichero LICENSE antes de uso comercial.
- Calidad de cuantización: el autor advierte de que la cuantización GGUF estándar pierde calidad en esta arquitectura; las cuantizaciones IQ2_M e IQ3_XS son agresivas y pueden degradar el rendimiento.
- Compatibilidad: el widget de hardware de Hugging Face no reconoce las cuantizaciones K_P y puede ocultar ficheros; hay que consultar "Files and versions".
- Repo con 0 descargas y 5 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.
- La variante Aggressive puede añadir avisos breves heredados del entrenamiento del modelo base, aunque no son rechazos.
- No se documenta soporte de tool calling ni de modo thinking; no asumir su disponibilidad.

## Enlaces

- Repo GGUF: https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive
- Repo BF16 Safetensors: https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Discord del autor: https://discord.gg/SZ5vacTXYf
