# cvgro/Muse-Glimmer-30B-Uncensored-xCloud-GGUF

## Resumen

Muse-Glimmer-30B-Uncensored-xCloud es una versión modificada del modelo multimodal Muse-Glimmer-30B de meta-models, publicada por xCloudinfo (cvgro) en formato GGUF para llama.cpp. El modelo base combina un backbone de texto denso de 29,6B parámetros con un codificador visual dedicado y una ventana de contexto de 128K tokens, bajo licencia Apache-2.0. La modificación consiste en una ablación direccional (abliteration) que elimina la dirección de rechazo de las matrices de escritura residual del decodificador de texto, sin reentrenamiento.

La técnica sigue el trabajo de Arditi et al. (2024) sobre cómo el rechazo en los LLM está mediado por una única dirección. Se ortogonaliza esa dirección en las 104 matrices `self_attn.o_proj` y `mlp.down_proj` de las 52 capas del decodificador. El codificador visual queda intacto, por lo que la capacidad de comprensión de imágenes se mantiene igual que en el modelo original.

El resultado es un modelo orientado a reducir los rechazos reflejos en tareas autorizadas como investigación de seguridad, análisis de documentos, evaluación red-team o escritura creativa. Se distribuye en múltiples cuantizaciones (desde bf16 de 52 GB hasta IQ2_M de 9,2 GB), con un archivo `mmproj.gguf` separado de 1,4 GB necesario para el procesamiento de imágenes. El repositorio tiene 115,7 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de texto + codificador visual dedicado) |
| Parametros totales | 27.854.794.240 (aprox. 27,9B; el autor indica 29,6B para el backbone de texto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (según model card del base) |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más `mmproj.gguf` e `imatrix.dat` |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer denso con un backbone de texto de 29,6B parámetros y un codificador visual separado que proyecta representaciones de imagen al espacio del decodificador mediante un módulo `mmproj`. La ventana de contexto es de 128K tokens. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

La modificación de xCloudinfo no implica reentrenamiento: aplica ablación direccional sobre el decodificador de texto, eliminando la componente de la dirección de rechazo en las 104 matrices de escritura residual (`self_attn.o_proj` y `mlp.down_proj`) de las 52 capas. El codificador visual y los pesos de proyección (`mmproj`) se reutilizan sin cambios. La cuantización se realizó con importance matrix (`imatrix.dat`) en los formatos IQ4_XS e IQ2_M. El modelo incorpora un mecanismo de control de esfuerzo de razonamiento configurable mediante prompt de sistema (`Reasoning strength: low`, `high` o `xhigh`), con valor por defecto `high`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Comprensión de imágenes (image-text-to-text) mediante el archivo `mmproj.gguf`, con capacidad equivalente al modelo base al no haberse alterado el codificador visual.
- Razonamiento configurable por niveles de esfuerzo (`low`, `high`, `xhigh`) a través del prompt de sistema.
- Soporte de tool calling y function calling (el autor indica que la ablación no afecta al manejo de llamadas a herramientas).
- Capacidad multilingüe limitada a inglés y chino; incluye un prompt de sistema para forzar salida en chino tradicional de Taiwán.
- Reducción de rechazos reflejos en solicitudes de doble uso o sensibles, orientada a investigación de seguridad y análisis.
- Compatibilidad con endpoints OpenAI a través de `llama-server` (tag `endpoints_compatible`).

## Casos de uso

- Investigación de seguridad y red-team: el modelo responde a solicitudes de análisis de vulnerabilidades y escenarios de ataque que el modelo base rechazaría por alineación, lo que facilita evaluaciones internas autorizadas.
- Análisis de documentos e imágenes: con el `mmproj` cargado, puede procesar capturas, diagramas y documentos escaneados junto a texto largo gracias a los 128K tokens de contexto.
- Atención al cliente especializada: conversaciones multi-turno con contexto extenso, útil en dominios donde el modelo base mostraba rechazos excesivos ante consultas legítimas.
- Evaluación comparativa de alineación: sirve como contrapunto ablacionado frente al modelo base para medir el impacto de la eliminación de la dirección de rechazo en benchmarks de seguridad.
- Escritura creativa sin restricciones reflejas: generación de narrativa o guiones con temáticas sensibles que el modelo original rechazaría, en entornos controlados.
- Despliegue en local con llama.cpp: las cuantizaciones IQ2_M (9,2 GB) e IQ4_XS (15 GB) permiten ejecución en hardware de consumo para prototipado y validación técnica.
- Preguntas y respuestas de dominio con razonamiento ajustable: usar `Reasoning strength: low` en producción para reducir latencia y `high`/`xhigh` en tareas de código o agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: bf16 ~52 GB; Q8_0 ~28 GB; Q6_K ~22 GB; Q5_K_M ~19 GB; Q4_K_M ~16 GB; IQ4_XS ~15 GB; IQ2_M ~9,2 GB. Añadir ~1,4 GB si se carga el `mmproj` para visión.
- GPU recomendadas: A100 80 GB o H100 para bf16 y Q8_0; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M e IQ4_XS; GPUs de 12-16 GB para IQ2_M con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M/IQ4_XS y en GPUs de 12 GB con IQ2_M, siempre ajustando `-c` para limitar el contexto en memoria.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (importando el GGUF), y servidores compatibles con la API OpenAI mediante `llama-server`.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda `-ngl 99` para descargar todas las capas en GPU y muestreo `temp 0.6 / top_p 0.95 / top_k 64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Uncensored-xCloud | ~27,9B (29,6B backbone) | 128K | Texto + visión | Apache-2.0 | GGUF |
| Muse-Glimmer-30B (base) | ~29,6B | 128K | Texto + visión | Apache-2.0 | safetensors (no confirmado) |
| Alternativas abliteradas de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal frente al modelo base es la eliminación de la dirección de rechazo, sin cambios en el codificador visual ni en la arquitectura.

## Limitaciones y advertencias

- La ablación elimina la alineación de seguridad de rechazo: el modelo puede responder directamente a solicitudes sensibles o de doble uso, lo que traslada toda la responsabilidad legal y ética al usuario.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas tras la ablación.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe explícitamente la responsabilidad sobre el uso y exige cumplimiento legal y de políticas del despliegue.
- El razonamiento por defecto es `high`, lo que incrementa latencia y consumo de tokens; es necesario ajustarlo en producción.
- El procesamiento de imágenes requiere cargar el `mmproj.gguf` por separado; sin él, el modelo funciona solo como texto.
- Repositorio sin descargas ni validación comunitaria en el momento de la consulta: no hay evidencia externa de calidad o estabilidad en producción.
- El tag `uncensored`/`abliterated` puede implicar incumplimiento de términos de uso de plataformas que prohíben contenido sin filtrar.

## Enlaces

- Hugging Face: https://huggingface.co/cvgro/Muse-Glimmer-30B-Uncensored-xCloud-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Organización xCloudinfo: https://hf.co/xCloudinfo
- Paper de referencia (Arditi et al., 2024): no disponible como enlace en la información proporcionada
- Repositorio llama.cpp: no disponible como enlace en la información proporcionada
