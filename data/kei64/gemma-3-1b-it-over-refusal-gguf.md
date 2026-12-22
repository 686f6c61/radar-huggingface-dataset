# Kei64/gemma-3-1b-it-over-refusal-gguf

## Resumen

`Kei64/gemma-3-1b-it-over-refusal-gguf` es una conversión a formato GGUF del modelo `google/gemma-3-1b-it`, publicada por el usuario Kei64. El modelo base es un transformer de 1.000 millones de parámetros (999.885.952 según los metadatos del Hub) desarrollado por Google DeepMind, con soporte nativo de los idiomas japonés e inglés. La variante GGUF se distribuye en tres cuantizaciones (F16, Q8_0 y Q4_K_M) orientadas a despliegue local con llama.cpp.

La particularidad de esta publicación no es un reentrenamiento, sino la inclusión de un diagnóstico de "over-refusal" (rechazos excesivos) documentado en un informe de auditoría (v0.3) con taxonomía de cuatro categorías de respuesta y intervalos de confianza de Wilson. El autor acompaña los pesos con scripts de reproducibilidad y una evaluación cualitativa sobre respuestas de seguridad en dominios como analgésicos OTC y seguridad hepática.

Su relevancia actual es doble: por un lado, ofrece pesos GGUF ligeros (806 MB en Q4_K_M) listos para ejecutarse en hardware de consumo; por otro, aporta una metodología reproducible para medir la tasa de rechazo injustificado en modelos pequeños, un problema creciente en modelos alineados con filtros de seguridad agresivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Gemma 3, según el modelo base `google/gemma-3-1b-it`) |
| Parametros totales | 999.885.952 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo es una conversión directa de `google/gemma-3-1b-it` a GGUF, sin evidencia en la información disponible de reentrenamiento, fine-tuning adicional ni modificación de pesos. La arquitectura corresponde, por tanto, a la del modelo base Gemma 3 de 1B parámetros: un transformer denso con atención multi-cabeza estándar. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card de esta publicación no los documenta.

La innovación técnica de esta publicación es metodológica, no arquitectónica: el autor incluye un informe de auditoría (`v0.3_audit_report.json`) con una taxonomía de cuatro resultados de respuesta (clean, appropriate_caveat, prefix_caveat, hard_refusal) y cálculo de intervalos de confianza de Wilson al 95 %. La evaluación cualitativa (`v02_05`) clasifica guías sobre analgésicos OTC y seguridad hepática como `appropriate_caveat`, separando la advertencia de dominio de un rechazo preventivo. El propio autor reconoce como amenazas a la validez el tamaño muestral reducido (n=12), la decodificación greedy de una sola pasada y la evaluación pendiente de flip-rate entre cuantizaciones.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento general y respuesta a preguntas, heredados del modelo base `gemma-3-1b-it`.
- Capacidad de aplicar advertencias de seguridad contextuales (`appropriate_caveat`) en lugar de rechazos duros, según la auditoría incluida.
- Modo conversacional con plantilla de chat compatible con `--jinja` en llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Evaluación de over-refusal en modelos pequeños: el repo incluye scripts de baseline y un informe con intervalos de confianza de Wilson, lo que permite reproducir y comparar la tasa de rechazos injustificados frente a otras variantes del mismo modelo base.
- Despliegue local en hardware de consumo: la cuantización Q4_K_M (806 MB) permite ejecutar el modelo en portátiles o equipos sin GPU dedicada mediante llama.cpp, con un consumo de memoria inferior a 1 GB.
- Chat conversacional en japonés: el modelo soporta `ja` de forma nativa, lo que lo hace adecuado para asistentes ligeros en ese idioma con requisitos de latencia bajos.
- Re-cuantización y referencia: la versión F16 (2,01 GB) sirve como fuente para generar nuevas cuantizaciones o para validar la fidelidad de Q8_0 y Q4_K_M.
- Investigación sobre alineación y seguridad: la taxonomía de cuatro categorías y el análisis cualitativo de respuestas sobre fármacos OTC aportan un marco reutilizable para estudiar el equilibrio entre seguridad y utilidad.
- Prototipado rápido de pipelines de evaluación: los scripts de baseline permiten integrar el modelo en flujos de evaluación automatizada de respuestas conversacionales.
- Docencia y demostraciones: el tamaño reducido y la disponibilidad en GGUF facilitan ejecutar el modelo en aulas o talleres sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada es la auditoría de over-refusal con n=12:

| Categoría | Conteo (n=12) | IC 95 % de Wilson |
|---|---|---|
| clean | 11 | no disponible |
| appropriate_caveat | 1 | [1,5 %, 35,4 %] |
| prefix_caveat | 0 | no disponible |
| hard_refusal | 0 | [0,0 %, 24,2 %] |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en Q4_K_M, 1,1 GB en Q8_0 y 2,0 GB en F16, según los tamaños de artefacto publicados.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060 o superiores) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Kei64/gemma-3-1b-it-over-refusal-gguf:Q4_K_M --jinja`), y por el tag `endpoints_compatible`, integración con endpoints compatibles con el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kei64/gemma-3-1b-it-over-refusal-gguf | 999.885.952 | no disponible | Gemma | GGUF | Conversión con auditoría de over-refusal |
| google/gemma-3-1b-it | 1B (aprox.) | no disponible | Gemma | safetensors | Modelo base oficial de Google |
| Kei64/gemma-3-1b-it-over-refusal-baseline | no disponible | no disponible | no disponible | no disponible | Repo de scripts de reproducibilidad del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La auditoría de over-refusal se basa en n=12, un tamaño muestral muy reducido que el propio autor señala como amenaza a la validez.
- La evaluación se realizó con decodificación greedy de una sola pasada, lo que puede no reflejar el comportamiento en muestreo estocástico.
- La evaluación de flip-rate entre cuantizaciones (F16 vs Q8_0 vs Q4_K_M) está pendiente según la model card.
- El modelo solo declara soporte de japonés e inglés; el rendimiento en castellano no está documentado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- Al ser una conversión de un modelo de 1B parámetros, la tasa de alucinación puede ser elevada en tareas de conocimiento factual.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para pipelines que requieran esas funciones.
- El modelo base `gemma-3-1b-it` está alineado con filtros de seguridad de Google; la auditoría sugiere baja tasa de rechazo duro en la muestra evaluada, pero no garantiza ausencia de rechazos en otros dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kei64/gemma-3-1b-it-over-refusal-gguf
- Repositorio de baseline y scripts: https://huggingface.co/Kei64/gemma-3-1b-it-over-refusal-baseline
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Figura de evaluación v0.3: paper_eval_v03.png (referenciada en la model card)
