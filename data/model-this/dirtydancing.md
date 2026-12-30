# model-this/dirtydancing

## Resumen

`model-this/dirtydancing` es un adaptador LoRA de la librería diffusers (0,4 GB en el repositorio) entrenado sobre el modelo base `Lightricks/LTX-2.3`, un modelo de generación de vídeo de Lightricks. El adaptador se publica con la etiqueta `lora` y está pensado para inyectar un estilo o concepto concreto en las generaciones del modelo base, sin necesidad de reentrenar ni redistribuir los pesos completos.

Según la model card, el concepto entrenado es "Some dirty dancing, mostly a tease", es decir, movimientos de baile sensual. La activación se realiza mediante la palabra de disparo (`trigger word`) `dirtydancing` con un peso o fuerza recomendada de `1.0`. El repositorio se creó el 27 de diciembre de 2026 y tiene 26 descargas y 0 likes en el momento de redactar esta ficha.

Su relevancia práctica es acotada: se trata de un LoRA comunitario, no de un modelo de propósito general, por lo que su interés está en demostrar el flujo de adaptación de LTX-2.3 mediante diffusers y en servir como ejemplo de personalización ligera de generación de vídeo con licencia `ltx-community` heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre LTX-2.3 (modelo de difusión para vídeo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | ltx-community (`other`, enlace a `LICENSE` en el repo) |
| Formato de pesos | safetensors (librería diffusers), 0.4 GB en el repositorio |

## Arquitectura y entrenamiento

El artefacto es un LoRA (Low-Rank Adaptation) diseñado para cargarse sobre `Lightricks/LTX-2.3`, un modelo base de generación de vídeo de la familia LTX de Lightricks. La model card no detalla la arquitectura del modelo base, el tipo de adaptadores (atención, proyecciones cruzadas, etc.) ni la configuración de entrenamiento (rank, alpha, learning rate, pasos, número de vídeos). Tampoco indica si se entrenó mediante DreamBooth, captions automáticas o texto libre.

No se dispone de información sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO (no aplicable en generación de vídeo por difusión) ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El único hiperparámetro documentado es el peso recomendado de aplicación (`strength` 1.0) y la palabra de disparo `dirtydancing`.

## Capacidades

- Generación de vídeo a partir de texto o prompt dentro del pipeline del modelo base `Lightricks/LTX-2.3` (el LoRA no es un modelo independiente).
- Aplicación de un estilo/concepto de movimiento de baile sensual mediante la palabra de disparo `dirtydancing`.
- Compatibilidad con la librería `diffusers`, que permite cargarlo y componerlo con el modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo propias del LoRA.
- No se documentan modos especiales (thinking, audio, visión) más allá de las del modelo base.

## Casos de uso

- Generación de clips de baile en vídeos creativos: aplicar el LoRA sobre LTX-2.3 con el prompt que incluya `dirtydancing` para producir clips con ese estilo de movimiento, útil en animación publicitaria o contenido de redes sociales.
- Prototipado de sistemas de personalización de vídeo: servir como ejemplo mínimo (0,4 GB) para validar pipelines de carga de LoRA sobre LTX-2.3 en proyectos de investigación de difusión.
- Composición de adaptadores: combinarlo con otros LoRA de LTX-2.3 para estudiar el efecto de la superposición de conceptos en generación de vídeo.
- Pruebas de control de estilo y estabilidad: evaluar cómo varía la generación al cambiar el `strength` alrededor de 1.0 (por debajo atenúa el efecto, por encima suele degradar la coherencia temporal).
- Demos docentes sobre LoRA en modelos de difusión de vídeo: ilustra con un caso real el concepto de adaptador de bajo rango y palabra de disparo.
- Investigación sobre sesgos y contenido sensible en modelos de difusión: el propio ejemplo permite estudiar cómo se transfieren conceptos sexualizados en modelos open source y qué salvaguardas son necesarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el LoRA solo: inferior a 1 GB (peso del repositorio: 0,4 GB). La VRAM real de inferencia vendrá determinada por el modelo base `Lightricks/LTX-2.3` y por la resolución y duración del vídeo, datos no disponibles.
- GPU recomendadas: no disponibles; dependen del modelo base LTX-2.3 (se recomienda consultar su ficha antes de dimensionar hardware).
- Compatibilidad con GPU consumer: no confirmada en la información proporcionada.
- Opciones de despliegue: `diffusers` (indicado por el campo `library_name: diffusers`); no consta soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un LoRA de difusión de vídeo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `model-this/dirtydancing` | no disponible | no disponible | sin benchmarks publicados | ltx-community | HF, 26 descargas |
| `Lightricks/LTX-2.3` (modelo base) | no disponible | no disponible | no disponible | no disponible | HF |
| Otros LoRA de LTX-2.3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de suficientes datos para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Se trata de un LoRA comunitario sin benchmarks ni evaluación publicada; su calidad y consistencia no están garantizadas más allá de la descripción de la model card.
- El contenido entrenado es de carácter sexualizado ("dirty dancing"), con riesgo de producir material sensible o inapropiado; conviene aplicar moderación y salvaguardas en despliegues reales.
- La licencia `ltx-community` (etiqueta `other`, con `LICENSE` en el repositorio) condiciona el uso; debe revisarse antes de cualquier uso comercial, ya que las restricciones del modelo base pueden transferirse al adaptador.
- No funciona de forma autónoma: requiere cargar el modelo base LTX-2.3 y cumplir sus requisitos de VRAM y contexto.
- Riesgo de alucinación y sesgos propios del modelo base no cuantificados en la información disponible.
- El repositorio es muy reciente (diciembre de 2026) y tiene muy poca adopción (26 descargas, 0 likes), por lo que no hay evidencia comunitaria de estabilidad.
- No se documentan idiomas soportados derivados del prompting; la model card no incluye ejemplos de prompts de referencia más allá de "Some dirty dancing, mostly a tease".

## Enlaces

- Hugging Face: https://huggingface.co/model-this/dirtydancing
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- Licencia (`LICENSE` en el repositorio): https://huggingface.co/model-this/dirtydancing/blob/main/LICENSE
- Documentación de LoRA en diffusers: https://huggingface.co/docs/diffusers/training/lora
